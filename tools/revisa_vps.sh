#!/usr/bin/env bash
# Revisión de seguridad del VPS. SOLO LEE: no cambia, no borra, no instala nada.
#   bash tools/revisa_vps.sh
# No imprime secretos: ni la línea environment= de supervisor, ni tokens de git
# (solo dice SI/NO hay uno). Hecho tras el ataque del 2026-12-13.

sec() { printf '\n========== %s ==========\n' "$1"; }
# Registro de SSH, leído UNA vez (los robots lo hacen enorme): solo las líneas
# que importan, de auth.log si existe y del diario de systemd, últimos 60 días.
TMPLOG=$(mktemp); trap 'rm -f "$TMPLOG"' EXIT
{ ls /var/log/auth.log* >/dev/null 2>&1 && zcat -f /var/log/auth.log* 2>/dev/null
  timeout 90 journalctl -u ssh -u sshd --since "60 days ago" --no-pager -q 2>/dev/null
} < /dev/null | grep -a -E "Accepted |Failed password|Invalid user|156\.234\.86\.86" > "$TMPLOG"
logssh() { cat "$TMPLOG"; }

sec "1. ENTRADAS POR SSH QUE FUNCIONARON (todas las del registro)"
logssh | grep "Accepted " \
  | awk '{for(i=1;i<=NF;i++) if($i=="from") ip=$(i+1); for(i=1;i<=NF;i++) if($i=="for") u=$(i+1); print u, ip}' \
  | sort | uniq -c | sort -rn
echo "-- últimas 15, con fecha:"
logssh | grep "Accepted " | tail -15 | cut -c1-140
echo "-- (otra fuente) last -i:"
last -i 2>/dev/null | grep -v "^reboot" | head -15

sec "2. QUIÉN ESTÁ CONECTADO AHORA"
who

sec "3. INTENTOS FALLIDOS DE SSH (las 10 IPs que más lo intentan)"
logssh | grep -E "Failed password|Invalid user" \
  | grep -oE "from [0-9a-f\.:]+" | sort | uniq -c | sort -rn | head -10
echo "(Es normal ver miles: hay robots probando contraseñas en todo internet."
echo " Lo que importa es la sección 1: si alguna entró.)"
echo "-- ¿156.234.86.86 (el atacante) intentó SSH?"
logssh | grep -c "156.234.86.86"

sec "4. CÓMO SE PUEDE ENTRAR POR SSH"
sshd -T 2>/dev/null | grep -E "^(permitrootlogin|passwordauthentication|pubkeyauthentication|port) "

sec "5. LLAVES SSH AUTORIZADAS (de todos los usuarios)"
for f in /root/.ssh/authorized_keys /home/*/.ssh/authorized_keys; do
  [ -f "$f" ] || continue
  echo "-- $f  (modificado: $(date -r "$f" '+%Y-%m-%d %H:%M'))"
  awk '{print "   ", $1, substr($2,1,12)"…", $3}' "$f"
done

sec "6. USUARIOS QUE PUEDEN ENTRAR / CON PODER DE ROOT"
echo "-- con poder de root (uid 0):"; awk -F: '$3==0{print "   ",$1}' /etc/passwd
echo "-- con consola:"; awk -F: '$7!~/(nologin|false|sync)$/{print "   ",$1,$6,$7}' /etc/passwd
echo "-- grupo sudo:"; getent group sudo
echo "-- /etc/passwd modificado: $(date -r /etc/passwd '+%Y-%m-%d %H:%M')"

sec "7. TAREAS PROGRAMADAS"
echo "-- crontab de root:"; crontab -l 2>/dev/null | grep -v "^#" | grep -v "^$" | sed -E "s/([A-Za-z_]+)=(\"[^\"]*\"|[^ ]+)/\1=(oculto)/g" | cut -c1-160
for u in $(awk -F: '$7!~/(nologin|false|sync)$/{print $1}' /etc/passwd); do
  [ "$u" = root ] && continue
  c=$(crontab -l -u "$u" 2>/dev/null | grep -v "^#" | grep -v "^$")
  [ -n "$c" ] && echo "-- crontab de $u:" && echo "$c" | sed -E "s/([A-Za-z_]+)=(\"[^\"]*\"|[^ ]+)/\1=(oculto)/g" | cut -c1-160
done
echo "-- /etc/cron.d:"; ls -la --time-style='+%Y-%m-%d' /etc/cron.d 2>/dev/null | tail -n +4

sec "8. PUERTOS ABIERTOS A INTERNET (qué programa escucha)"
ss -tlnp 2>/dev/null | awk 'NR==1 || $4 !~ /^(127\.|\[::1\])/' | sed -E 's/users:\(\("([^"]+)".*/\1/'

sec "9. PROGRAMAS QUE MÁS CPU USAN"
ps -eo user,pid,pcpu,pmem,etime,comm --sort=-pcpu | head -12

sec "10. PROGRAMAS EJECUTÁNDOSE DESDE CARPETAS RARAS (/tmp, /dev/shm, /var/tmp)"
for p in /proc/[0-9]*; do
  e=$(readlink "$p/exe" 2>/dev/null) || continue
  case "$e" in /tmp/*|/dev/shm/*|/var/tmp/*|*deleted*) echo "   PID ${p#/proc/}: $e";; esac
done
echo "-- archivos ejecutables en esas carpetas:"
timeout 30 find /tmp /dev/shm /var/tmp -type f -perm -u+x 2>/dev/null | head -20

sec "11. ARCHIVOS DEL SISTEMA CAMBIADOS EN LOS ÚLTIMOS 3 DÍAS"
timeout 60 find /etc /usr/bin /usr/sbin /usr/local/bin /root /home -xdev -type f -mtime -3 2>/dev/null \
  | grep -v -E "/\.cache/|/\.npm/|/\.local/share/|\.bash_history$|/etc/supervisor/conf\.d/.*\.bak|/root/\.pm2/|/etc/ld\.so\.cache" | head -40

sec "12. ARCHIVOS DEL SITIO QUE NO VIENEN DE GITHUB"
cd /var/www/TRADINGBOT2.0 2>/dev/null && git status --short | grep -v -E "^\?\? (scalpel/static/uploads|scalpel/uploads|venv|.*\.log$)" | head -30
echo "(Vacío = el código del sitio es exactamente el de GitHub.)"

sec "13. ACCESO A GITHUB DESDE ESTE SERVIDOR (sin mostrar la llave)"
cd /var/www/TRADINGBOT2.0 2>/dev/null && \
  if git config --get remote.origin.url | grep -q "@"; then echo "La dirección del repo LLEVA credencial dentro: SI"; else echo "La dirección del repo lleva credencial: NO"; fi
[ -f /root/.git-credentials ] && echo "/root/.git-credentials existe: SI" || echo "/root/.git-credentials: NO existe"
ls /root/.ssh/ 2>/dev/null | grep -v -E "authorized_keys|known_hosts" | sed 's/^/   llave privada en \/root\/.ssh: /'

sec "14. BLOQUEO DE LA IP DEL ATACANTE"
iptables -S INPUT 2>/dev/null | grep 156.234.86.86 || echo "NO está bloqueada (se perdió con un reinicio)"

echo; echo "Fin. Nada se cambió."
