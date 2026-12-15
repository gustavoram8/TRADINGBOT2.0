#!/usr/bin/env python3
"""¿El atacante sigue leyendo correos? (solo lee, no cambia nada)

    venv/bin/python tools/rastreo_correos.py          # últimas 48 horas
    venv/bin/python tools/rastreo_correos.py 72       # últimas 72 horas

La prueba la dan dos cosas que solo puede hacer quien LEE el buzón:
  · verificar una cuenta nueva (hay que leer el código que llega por correo);
  · usar un enlace de "olvidé mi contraseña" (hay que abrirlo desde el correo).
Pedir enlaces o crear cuentas sin verificar NO prueba nada: eso lo puede hacer
cualquiera escribiendo una dirección ajena.
"""
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
import app as A  # noqa: E402

HORAS = float(sys.argv[1]) if len(sys.argv) > 1 else 48
PUBLICOS = {'gmail.com', 'hotmail.com', 'outlook.com', 'yahoo.com', 'icloud.com',
            'live.com', 'proton.me', 'protonmail.com', 'msn.com', 'aol.com',
            'hotmail.es', 'yahoo.es', 'outlook.es', 'gmx.com', 'me.com'}


def f(d):
    return d.strftime('%m-%d %H:%M') if d else '—'


with A.app.app_context():
    print('Base de datos:', A.db.engine.url.get_backend_name())
    ahora = datetime.now(timezone.utc).replace(tzinfo=None)
    desde = ahora - timedelta(hours=HORAS)
    print('Ahora: %s UTC — mirando las últimas %g horas (hora Venezuela = UTC−4)\n'
          % (ahora.strftime('%Y-%m-%d %H:%M'), HORAS))
    E = A.AuditEvent

    # ── 1. Cuentas nuevas, agrupadas por dominio del correo ─────────────────
    nuevas = (A.User.query.filter(A.User.created_at >= desde)
              .order_by(A.User.created_at).all())
    por_dom = defaultdict(list)
    for u in nuevas:
        por_dom[(u.email or '').rsplit('@', 1)[-1].lower()].append(u)
    print('== 1. CUENTAS NUEVAS (%d) por dominio ==' % len(nuevas))
    sospechosos = []
    for dom, us in sorted(por_dom.items(), key=lambda x: -len(x[1])):
        ver = [u for u in us if u.email_verified]
        ban = sum(1 for u in us if u.is_banned)
        print('  %-32s %3d cuentas · %3d VERIFICADAS · %3d baneadas · primera %s · última %s'
              % (dom, len(us), len(ver), ban, f(us[0].created_at), f(us[-1].created_at)))
        if ver and dom not in PUBLICOS:
            sospechosos.append((dom, ver))
    print()

    # ── 2. Enlaces de "olvidé mi contraseña": pedidos y USADOS ─────────────
    pedidos = (E.query.filter(E.event_type == 'email_reset', E.created_at >= desde)
               .order_by(E.created_at).all())
    usados = (E.query.filter(E.event_type == 'password_reset', E.created_at >= desde)
              .order_by(E.created_at).all())
    usado_por = defaultdict(list)
    for e in usados:
        usado_por[e.user_id].append(e.created_at)
    agrupado = defaultdict(list)
    for e in pedidos:
        agrupado[(e.detail or '?').split()[0].lower()].append(e)
    print('== 2. ENLACES DE CAMBIO DE CONTRASEÑA (%d pedidos, %d usados) ==' % (len(pedidos), len(usados)))
    for correo, es in sorted(agrupado.items(), key=lambda x: -len(x[1])):
        uid = es[-1].user_id
        u = A.db.session.get(A.User, uid) if uid else None
        uso = usado_por.get(uid, [])
        marca = ('⛔ USADO %d vez/veces (último %s) — alguien LEYÓ ese buzón' % (len(uso), f(uso[-1]))
                 if uso else 'nunca usado — solo le llegó el correo al dueño')
        print('  %-38s pedidos %3d · %s→%s · cuenta %s · %s'
              % (correo[:38], len(es), f(es[0].created_at), f(es[-1].created_at),
                 ('#%d%s' % (u.id, ' (baneada)' if u.is_banned else '')) if u else '—', marca))
    print()

    # ── 3. Registros frenados ───────────────────────────────────────────────
    frenos = E.query.filter(E.event_type == 'register_blocked', E.created_at >= desde).all()
    motivos = defaultdict(int)
    for e in frenos:
        motivos[(e.detail or '?').split()[0]] += 1
    print('== 3. REGISTROS FRENADOS: %d ==' % len(frenos))
    for m, n in sorted(motivos.items(), key=lambda x: -x[1]):
        print('  %-12s %d' % (m, n))
    print()

    # ── 4. Conclusión ───────────────────────────────────────────────────────
    print('== 4. CONCLUSIÓN ==')
    if sospechosos:
        print('  ⚠️  Cuentas VERIFICADAS con correos de dominios propios (no Gmail/Hotmail…).')
        print('     Verificar exige leer el código que llega a ese buzón:')
        for dom, ver in sospechosos:
            ult = max(u.created_at for u in ver)
            print('     · %-30s %d verificadas, la última creada %s UTC' % (dom, len(ver), f(ult)))
            for u in ver[-5:]:
                print('         #%d %s <%s> creada %s%s' % (u.id, u.username, u.email,
                      f(u.created_at), ' (baneada)' if u.is_banned else ''))
    else:
        print('  ✅ Ninguna cuenta nueva verificada con correos de dominios propios.')
    if usados:
        print('  ⚠️  Hubo enlaces de cambio de contraseña USADOS en la ventana (ver sección 2).')
    else:
        print('  ✅ Ningún enlace de cambio de contraseña fue usado en la ventana.')
