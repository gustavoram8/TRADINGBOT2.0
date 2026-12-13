#!/usr/bin/env bash
# Hace que nginx (y por tanto el sitio) vea la IP REAL del visitante en vez de
# la del borde de Cloudflare. Solo se cree la cabecera CF-Connecting-IP cuando
# la conexión viene de una IP de Cloudflare (lista oficial, bajada ahora).
# Si nginx no acepta la configuración, se borra y no se recarga nada.
#   bash tools/cloudflare_realip.sh
set -euo pipefail
CONF=/etc/nginx/conf.d/cloudflare_realip.conf
TMP=$(mktemp)
{
  echo "# Generado por tools/cloudflare_realip.sh — $(date -u +%F)"
  for v in ips-v4 ips-v6; do
    curl -fsS --max-time 20 "https://www.cloudflare.com/$v" | grep -E '^[0-9a-f:.]+/[0-9]+$' \
      | sed 's/^/set_real_ip_from /; s/$/;/'
  done
  echo "real_ip_header CF-Connecting-IP;"
} > "$TMP"
N=$(grep -c '^set_real_ip_from' "$TMP" || true)
if [ "$N" -lt 10 ]; then echo "No se pudo bajar la lista de Cloudflare ($N rangos). Nada cambiado."; rm -f "$TMP"; exit 1; fi
cp "$TMP" "$CONF"; rm -f "$TMP"
if nginx -t 2>/dev/null; then
  systemctl reload nginx && echo "OK: $N rangos de Cloudflare. nginx recargado."
else
  rm -f "$CONF"; echo "nginx rechazó la configuración; la quité y no recargué nada."; exit 1
fi
