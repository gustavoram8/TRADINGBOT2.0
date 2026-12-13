#!/usr/bin/env python3
"""Cuentas que huelen a bot, y quién está escribiendo al formulario de contacto.

Uso en el VPS (solo lee la base, no cambia nada, no imprime secretos):
    cd /var/www/TRADINGBOT2.0 && venv/bin/python tools/cuentas_sospechosas.py [días]

Qué mira, por cada cuenta creada en los últimos N días (14 por defecto):
  · si NUNCA verificó el correo (un bot no recibe el código);
  · si comparte la huella del navegador con otras cuentas (mismo aparato);
  · si se creó en ráfaga (varias cuentas en pocos minutos);
  · nombres o correos de prueba ("test", "admin", "<script>", "{{", …);
  · la IP y el navegador del alta (solo para las cuentas creadas DESPUÉS de
    este cambio: antes el sitio no los guardaba).
Al final, los mensajes de /contact de esos días con su IP.
"""
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
import app as A  # noqa: E402

DIAS = int(sys.argv[1]) if len(sys.argv) > 1 else 14
RAFAGA_MIN = 10          # cuentas a menos de esto entre sí = ráfaga
RARO = re.compile(r'test|admin|root|script|\{\{|\$\{|<|>|select |union |\.\./|'
                  r'^x+$|^a+$|asdf|qwer|1234', re.I)


def _utc(d):
    return d if d is None or d.tzinfo else d.replace(tzinfo=timezone.utc)


def main():
    desde = datetime.now(timezone.utc) - timedelta(days=DIAS)
    with A.app.app_context():
        U, FP, AE = A.User, A.BrowserFingerprint, A.AuditEvent
        users = (U.query.filter(U.created_at >= desde.replace(tzinfo=None))
                 .order_by(U.created_at).all())
        if not users:
            # Algunas bases guardan con zona; se reintenta sin quitarla.
            users = U.query.filter(U.created_at >= desde).order_by(U.created_at).all()

        fp_de = {f.user_id: f.fp_hash for f in FP.query.all()}
        cuentas_por_fp = defaultdict(list)
        for uid, h in fp_de.items():
            cuentas_por_fp[h].append(uid)

        alta = {}
        for e in AE.query.filter(AE.event_type == 'register').all():
            alta[e.user_id] = e.detail or ''

        ips = defaultdict(list)
        for uid, det in alta.items():
            m = re.search(r'\[([^\]]*)\]\s*$', det)
            if m:
                ips[m.group(1)].append(uid)

        print('=== CUENTAS CREADAS EN LOS ÚLTIMOS %d DÍAS: %d ===\n' % (DIAS, len(users)))
        sospechosas = 0
        previa = None
        for u in users:
            señales = []
            if not u.email_verified:
                señales.append('sin verificar')
            h = fp_de.get(u.id)
            if h and len(cuentas_por_fp[h]) > 1:
                otras = [x for x in cuentas_por_fp[h] if x != u.id]
                señales.append('mismo aparato que #%s' % ','.join(map(str, otras[:6])))
            c = _utc(u.created_at)
            if previa and c and (c - previa) < timedelta(minutes=RAFAGA_MIN):
                señales.append('ráfaga (<%d min de la anterior)' % RAFAGA_MIN)
            previa = c
            if not u.is_admin and RARO.search(u.username or '') or RARO.search((u.email or '').split('@')[0]):
                señales.append('nombre/correo de prueba')
            det = alta.get(u.id, '')
            m = re.search(r'\[([^\]]*)\]\s*$', det)
            ip = m.group(1) if m else '—'
            if m and len(ips[ip]) > 2:
                señales.append('%d cuentas desde esa IP' % len(ips[ip]))
            ua = det.split(' | ', 1)[1].rsplit(' [', 1)[0] if ' | ' in det else '—'
            if re.search(r'python|curl|wget|go-http|bot|headless|scrap|nuclei|sqlmap|'
                         r'zgrab|httpx|java/', ua, re.I):
                señales.append('navegador AUTOMÁTICO')
            marca = '🚩' if len(señales) >= 2 or 'navegador AUTOMÁTICO' in señales else '  '
            if marca == '🚩':
                sospechosas += 1
            print('%s #%-5s %s  %-20s %-32s plan=%-8s %s' % (
                marca, u.id, c.strftime('%Y-%m-%d %H:%M') if c else '?',
                (u.username or '')[:20], (u.email or '')[:32], u.plan,
                ('· ' + ' · '.join(señales)) if señales else ''))
            if det:
                print('          alta: IP %s · %s' % (ip, ua[:110]))
        print('\n🚩 = 2 señales o más (o navegador automático): %d cuentas' % sospechosas)
        print('(ninguna señal sola prueba nada: mucha gente real tarda en verificar)\n')

        print('=== MENSAJES DE /contact EN LOS ÚLTIMOS %d DÍAS ===' % DIAS)
        msgs = (AE.query.filter(AE.event_type == 'email_contact',
                                AE.created_at >= desde.replace(tzinfo=None))
                .order_by(AE.created_at).all())
        por_ip = defaultdict(int)
        for e in msgs:
            m = re.search(r'\[([^\]]*)\]\s*$', e.detail or '')
            por_ip[m.group(1) if m else '?'] += 1
            print('  %s  %s' % (_utc(e.created_at).strftime('%Y-%m-%d %H:%M'),
                                (e.detail or '')[:120]))
        if por_ip:
            print('\n  Por IP: ' + ' · '.join('%s ×%d' % kv for kv in
                                             sorted(por_ip.items(), key=lambda kv: -kv[1])))


if __name__ == '__main__':
    main()
