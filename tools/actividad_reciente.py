#!/usr/bin/env python3
"""Qué pasó en las últimas N horas (solo lee, no cambia nada).

    venv/bin/python tools/actividad_reciente.py        # últimas 3 horas
    venv/bin/python tools/actividad_reciente.py 6      # últimas 6 horas

Muestra: reportes de bug, cuentas nuevas y eventos de seguridad, cada uno con
la cuenta que lo hizo y si esa cuenta está baneada / es admin.
"""
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
import app as A  # noqa: E402

HORAS = float(sys.argv[1]) if len(sys.argv) > 1 else 3


def quien(uid, cache={}):
    if uid is None:
        return 'sin cuenta'
    if uid not in cache:
        u = A.db.session.get(A.User, uid)
        if not u:
            cache[uid] = '#%s (no existe)' % uid
        else:
            marcas = []
            if u.is_admin:
                marcas.append('ADMIN')
            if u.is_banned:
                marcas.append('baneada')
            if not u.email_verified:
                marcas.append('sin verificar')
            cache[uid] = '#%s %s <%s> plan=%s %s' % (
                u.id, u.username, u.email, u.plan,
                '[' + ','.join((['ACTIVA'] if not u.is_banned else []) + marcas) + ']')
    return cache[uid]


def main():
    ahora = datetime.now(timezone.utc)
    desde = (ahora - timedelta(hours=HORAS)).replace(tzinfo=None)
    with A.app.app_context():
        motor = A.db.engine.url.get_backend_name()
        print('Base de datos: %s%s' % (motor, '' if motor == 'postgresql'
                                       else '  ⚠️ NO ES LA DE PRODUCCIÓN'))
        print('Ahora: %s UTC — mirando desde %s UTC\n' % (
            ahora.strftime('%Y-%m-%d %H:%M'), desde.strftime('%Y-%m-%d %H:%M')))

        print('== REPORTES DE BUG ==')
        bugs = (A.BugReport.query.filter(A.BugReport.created_at >= desde)
                .order_by(A.BugReport.created_at).all())
        for b in bugs:
            print('  %s  %s' % (str(b.created_at)[:19], quien(b.user_id)))
            print('      dice: %s' % (b.description or '')[:120].replace('\n', ' '))
            print('      navegador: %s' % (b.user_agent or '')[:80])
        if not bugs:
            print('  (ninguno)')

        print('\n== CUENTAS CREADAS ==')
        nuevas = (A.User.query.filter(A.User.created_at >= desde)
                  .order_by(A.User.created_at).all())
        for u in nuevas:
            print('  %s  %s' % (str(u.created_at)[:19], quien(u.id)))
        if not nuevas:
            print('  (ninguna)')

        print('\n== EVENTOS (logins, resets, admin, etc.) ==')
        E = A.AuditEvent
        # Los 300 MÁS RECIENTES (en orden de hora): lo nuevo es lo que importa.
        evs = list(reversed(E.query.filter(E.created_at >= desde)
                            .order_by(E.created_at.desc()).limit(300).all()))
        for e in evs:
            print('  %s  %-22s %s  %s' % (
                str(e.created_at)[:19], e.event_type,
                '' if e.success else 'FALLÓ', quien(e.user_id)))
            if e.detail:
                print('      %s' % e.detail[:140])
        if not evs:
            print('  (ninguno)')

        activas = {b.user_id for b in bugs if b.user_id}
        activas = [uid for uid in activas
                   if (lambda u: u and not u.is_banned)(A.db.session.get(A.User, uid))]
        if activas:
            print('\n⚠️ Cuentas NO baneadas que mandaron bugs: %s' %
                  ', '.join(str(i) for i in sorted(activas)))


if __name__ == '__main__':
    main()
