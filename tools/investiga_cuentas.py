#!/usr/bin/env python3
"""¿Cómo consiguió una cuenta lo que tiene? Pedidos, eventos y cupones. SOLO LEE.

    cd /var/www/TRADINGBOT2.0 && venv/bin/python tools/investiga_cuentas.py 799 818 547
    cd /var/www/TRADINGBOT2.0 && venv/bin/python tools/investiga_cuentas.py --admins 2026-12-13

Al final lista los cupones con descuento alto que siguen activos (la vía más
corta a un plan gratis).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
import app as A  # noqa: E402


def admins(desde):
    """Todo lo que hicieron las cuentas de ADMIN desde esa fecha (UTC)."""
    from datetime import datetime
    d = datetime.strptime(desde, '%Y-%m-%d')
    with A.app.app_context():
        for u in A.User.query.filter_by(is_admin=True).all():
            print('\n' + '=' * 78)
            print('ADMIN #%s %s <%s> 2FA=%s' % (u.id, u.username, u.email,
                  'sí' if getattr(u, 'totp_confirmed_at', None) else 'NO'))
            for e in (A.AuditEvent.query.filter(A.AuditEvent.user_id == u.id,
                                                A.AuditEvent.created_at >= d)
                      .order_by(A.AuditEvent.created_at).all()):
                print('   %s %-26s ok=%s %s' % (e.created_at, e.event_type, e.success,
                                               (e.detail or '')[:150]))
            print('-- aparatos conocidos:')
            for k in A.KnownDevice.query.filter_by(user_id=u.id).order_by(A.KnownDevice.created_at).all():
                print('   alta %s · visto %s · %s' % (k.created_at, k.last_seen_at, (k.ua or '')[:90]))


def main(ids):
    with A.app.app_context():
        for uid in ids:
            u = A.db.session.get(A.User, uid)
            print('\n' + '=' * 78)
            if not u:
                print('#%s no existe' % uid)
                continue
            print('#%s %s <%s> plan=%s ciclo=%s vence=%s verificado=%s admin=%s baneado=%s'
                  % (u.id, u.username, u.email, u.plan, u.plan_cycle,
                     u.plan_expires_at, u.email_verified, u.is_admin, u.is_banned))
            print('   creada %s · plan desde %s' % (u.created_at, u.plan_started_at))
            print('-- pedidos:')
            for o in A.Order.query.filter_by(user_id=uid).order_by(A.Order.id).all():
                print('   #%s %s/%s base=%s desc=%s%% final=%s estado=%s método=%s cupón=%s ref=%s creado=%s pagado=%s'
                      % (o.id, o.plan, o.billing_cycle, o.base_price, o.discount_pct,
                         o.final_price, o.status, o.payment_method, o.promo_code,
                         getattr(o, 'provider_ref', None), o.created_at,
                         getattr(o, 'paid_at', None)))
            print('-- eventos:')
            for e in (A.AuditEvent.query.filter_by(user_id=uid)
                      .order_by(A.AuditEvent.created_at).all()):
                print('   %s %-26s ok=%s %s' % (e.created_at, e.event_type, e.success,
                                               (e.detail or '')[:150]))
        print('\n' + '=' * 78)
        print('CUPONES ACTIVOS CON 50% O MÁS:')
        for p in (A.PromoCode.query.filter(A.PromoCode.active.is_(True),
                                           A.PromoCode.discount_pct >= 50)
                  .order_by(A.PromoCode.discount_pct.desc()).all()):
            print('   %-20s %s%% válido=%s usos=%s/%s solo_para_usuario=%s vence=%s'
                  % (p.code, p.discount_pct, p.valid_for, p.uses_count, p.max_uses,
                     p.restrict_user_id, p.expires_at))


if __name__ == '__main__':
    if sys.argv[1:2] == ['--admins']:
        admins(sys.argv[2] if len(sys.argv) > 2 else '2026-12-13')
    else:
        main([int(x) for x in sys.argv[1:]] or [799, 818])
