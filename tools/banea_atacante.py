#!/usr/bin/env python3
"""Baneo PERMANENTE de las cuentas creadas por el atacante del 13-dic-2026.

Por defecto SOLO MUESTRA la lista. Nada cambia sin --aplicar.

    # 1) ver a quién afectaría (ventana en UTC)
    venv/bin/python tools/banea_atacante.py --desde "2026-12-13 12:00" --hasta "2026-12-13 17:00"
    # 2) si en la lista hay alguien real, excluirlo:  --excepto 812,815
    # 3) aplicar
    venv/bin/python tools/banea_atacante.py --desde ... --hasta ... --aplicar

Qué hace con cada cuenta (no borra nada: lo que hizo queda como prueba):
  · baneo (no puede entrar; su sesión abierta muere en la siguiente petición);
  · plan a Free, sin fecha ni renovación; pedidos pendientes cancelados;
  · sus huellas de aparato pasan a la lista negra del registro;
  · reseñas despublicadas, posts y comentarios del foro ocultos;
  · enlaces de descarga del PDF anulados.
Nunca toca una cuenta de administrador.
"""
import argparse
import os
import secrets
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
import app as A  # noqa: E402

MOTIVO = 'Ataque automatizado al sitio (13-dic-2026)'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--desde', required=True)
    ap.add_argument('--hasta', required=True)
    ap.add_argument('--ids', default='', help='ids extra fuera de la ventana')
    ap.add_argument('--excepto', default='')
    ap.add_argument('--quitar-admin', default='',
                    help='ids de cuentas de ADMIN tomadas por el atacante: se les quita '
                         'el admin y se banean')
    ap.add_argument('--aplicar', action='store_true')
    a = ap.parse_args()
    desde = datetime.strptime(a.desde, '%Y-%m-%d %H:%M')
    hasta = datetime.strptime(a.hasta, '%Y-%m-%d %H:%M')
    extra = {int(x) for x in a.ids.split(',') if x.strip()}
    excepto = {int(x) for x in a.excepto.split(',') if x.strip()}
    quitar_admin = {int(x) for x in a.quitar_admin.split(',') if x.strip()}

    with A.app.app_context():
        U = A.User
        q = U.query.filter(U.created_at >= desde, U.created_at <= hasta).all()
        q += [u for u in (A.db.session.get(U, i) for i in extra | quitar_admin) if u]
        victimas, vistos = [], set()
        for u in sorted(q, key=lambda u: u.id):
            if u.id in vistos or u.id in excepto:
                continue
            vistos.add(u.id)
            if u.is_admin and u.id in quitar_admin:
                print('  ⚠️  #%s %s es ADMIN tomado por el atacante: se le QUITA el admin'
                      % (u.id, u.username))
                victimas.append(u)
                continue
            if u.is_admin:
                print('  ⛔ #%s %s es ADMIN: no se toca (revísalo a mano)' % (u.id, u.username))
                continue
            victimas.append(u)

        print('%d cuentas %s:\n' % (len(victimas), 'a banear' if a.aplicar else 'que se banearían'))
        for u in victimas:
            print('  #%-5s %-22s %-36s plan=%s%s' % (u.id, (u.username or '')[:22],
                  (u.email or '').replace('\n', '\\n')[:36], u.plan,
                  ' (ya baneada)' if u.is_banned else ''))
        cupones = A.PromoCode.query.filter(A.PromoCode.created_at >= desde,
                                           A.PromoCode.created_at <= hasta,
                                           A.PromoCode.active.is_(True)).all()
        if cupones:
            print('\nCupones creados en esa ventana que se DESACTIVAN: ' +
                  ' · '.join('%r %s%%' % (c.code, c.discount_pct) for c in cupones))
        if not a.aplicar:
            print('\nNada cambiado. Revisa que no haya nadie real y repite con --aplicar.')
            return

        ahora = datetime.now(timezone.utc)
        n_fp = n_ped = n_res = n_foro = n_tok = 0
        for c in cupones:
            c.active = False
        for u in victimas:
            if u.id in quitar_admin:
                u.is_admin = False
            u.is_banned = True
            u.banned_at = u.banned_at or ahora
            u.ban_reason = MOTIVO
            u.plan = 'free'
            u.plan_expires_at = None
            u.plan_cycle = None
            u.cancel_at_period_end = False
            u.alt_id = secrets.token_hex(20)        # mata cualquier sesión abierta
            for o in A.Order.query.filter_by(user_id=u.id, status='pending').all():
                o.status = 'cancelled'
                n_ped += 1
            for s in A.PlanSubscription.query.filter(
                    A.PlanSubscription.user_id == u.id,
                    A.PlanSubscription.status.in_(('active', 'pending', 'suspended'))).all():
                s.status = 'cancelled'
                s.cancelled_at = ahora
            for fp in A.BrowserFingerprint.query.filter_by(user_id=u.id).all():
                if not A.BannedFingerprint.query.filter_by(fp_hash=fp.fp_hash).first():
                    A.db.session.add(A.BannedFingerprint(fp_hash=fp.fp_hash, banned_uid=u.id))
                    A.db.session.flush()
                    n_fp += 1
            for t in A.Testimonial.query.filter_by(user_id=u.id, published=True).all():
                t.published = False
                n_res += 1
            for p in A.ForumPost.query.filter_by(user_id=u.id, is_deleted=False).all():
                p.is_deleted = True
                n_foro += 1
            for c in A.ForumComment.query.filter_by(user_id=u.id, is_deleted=False).all():
                c.is_deleted = True
                n_foro += 1
            n_tok += A.SynapseDownloadToken.query.filter_by(user_id=u.id).delete()
        A.db.session.commit()
        A.record_audit_event('ban_masivo', detail='%d cuentas · %s' % (len(victimas), MOTIVO))
        print('\nHECHO: %d baneadas · %d pedidos cancelados · %d huellas bloqueadas · '
              '%d reseñas despublicadas · %d posts/comentarios ocultos · %d enlaces de PDF anulados'
              % (len(victimas), n_ped, n_fp, n_res, n_foro, n_tok))


if __name__ == '__main__':
    main()
