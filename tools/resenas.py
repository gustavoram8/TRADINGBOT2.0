#!/usr/bin/env python3
"""Ver y retirar reseñas, y bajar una cuenta a Free, sobre la base REAL.

    venv/bin/python tools/resenas.py                    # lista (solo lee)
    venv/bin/python tools/resenas.py --retirar 1        # despublica la reseña #1
    venv/bin/python tools/resenas.py --free Prueba24    # baja esa cuenta a Free

⚠️ Por qué existe: un `python -c "import app"` lanzado desde la carpeta raíz NO
encuentra scalpel/.env (python-dotenv busca en la carpeta actual cuando no hay
archivo de script) y abre la base SQLite vieja de desarrollo. Desde un archivo
en tools/ sí se carga el .env bueno. Se imprime qué base se está usando para
que no vuelva a pasar en silencio.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
import app as A  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--retirar', type=int)
    ap.add_argument('--free')
    a = ap.parse_args()
    with A.app.app_context():
        motor = A.db.engine.url.get_backend_name()
        print('Base de datos: %s%s' % (motor, '' if motor == 'postgresql'
                                       else '  ⚠️ NO ES LA DE PRODUCCIÓN'))
        if a.retirar:
            t = A.db.session.get(A.Testimonial, a.retirar)
            if not t:
                print('No existe la reseña #%s' % a.retirar)
            else:
                t.published = False
                A.db.session.commit()
                A.record_audit_event('testimonial_unpublished', user_id=t.user_id,
                                     detail='#%s retirada a mano (tools/resenas.py)' % t.id)
                print('Reseña #%s retirada.' % t.id)
        if a.free:
            u = A.User.query.filter(A.db.func.lower(A.User.username) == a.free.lower()).first()
            if not u:
                print('No existe el usuario %s' % a.free)
            elif u.is_admin:
                print('%s es admin: no se toca desde aquí' % u.username)
            else:
                antes = u.plan
                u.plan, u.plan_expires_at, u.plan_cycle = 'free', None, None
                u.cancel_at_period_end = False
                A.db.session.commit()
                A.record_audit_event('admin_set_plan', user_id=u.id,
                                     detail='%s: %s → free (tools/resenas.py)' % (u.username, antes))
                print('%s: %s → free' % (u.username, antes))
        print('\nReseñas:')
        for t in A.Testimonial.query.order_by(A.Testimonial.id).all():
            print('  #%-4s %-20s %s★ %s  %s' % (t.id, (t.display_name or '')[:20], t.rating,
                  'PUBLICADA' if t.published else 'oculta   ', t.created_at))


if __name__ == '__main__':
    main()
