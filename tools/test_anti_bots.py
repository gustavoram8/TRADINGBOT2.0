# -*- coding: utf-8 -*-
"""Defensas del 13-dic: captcha (Turnstile), lista de /admin sin baneadas,
contador de /health sin baneadas y tope global de análisis gratis."""
import os, sys, tempfile, json
from unittest import mock
from datetime import datetime, timedelta, timezone
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'scalpel'))
os.environ['DATABASE_URL'] = 'sqlite:///' + os.path.join(tempfile.mkdtemp(), 's.db')
os.environ['FREE_ANALISIS_DIA'] = '3'
import app as A

PASS = FAIL = 0
def check(n, c, extra=''):
    global PASS, FAIL
    ok = bool(c); PASS += ok; FAIL += (not ok)
    print('  %-5s %s %s' % ('ok' if ok else 'FALLA', n, extra if not ok else ''))

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120'}
with A.app.app_context():
    A.db.create_all()
    adm = A.User(username='jefe', email='jefe@demo.invalid', plan='premium',
                 email_verified=True, is_admin=True)
    adm.set_password('Xk9!mQ2#pL5v')
    malo = A.User(username='cuentamala', email='m@demo.invalid', plan='free',
                  email_verified=True, is_banned=True)
    malo.set_password('Xk9!mQ2#pL5v')
    bueno = A.User(username='clientebueno', email='b@demo.invalid', plan='free',
                   email_verified=True)
    bueno.set_password('Xk9!mQ2#pL5v')
    A.db.session.add_all([adm, malo, bueno]); A.db.session.commit()

def registrar(c, extra=None):
    d = {'username': 'nuevo%d' % registrar.n, 'email': 'nuevo%d@gmail.com' % registrar.n,
         'password': 'Zq8#rT4!vW2m', 'accept_terms': '1', 'birth_date': '1990-01-01'}
    registrar.n += 1
    d.update(extra or {})
    return c.post('/register', data=d, headers=UA)
registrar.n = 1

print('— captcha APAGADO (sin claves): todo como antes —')
with A.app.test_client() as c:
    r = c.get('/register', headers=UA)
    check('registro sin widget', b'cf-turnstile' not in r.data)
    r = registrar(c)
    check('registro normal pasa (302)', r.status_code == 302, r.status_code)

print('— captcha ENCENDIDO —')
A.TURNSTILE_SITE_KEY, A.TURNSTILE_SECRET_KEY, A.TURNSTILE_ON = 'clave-publica', 'secreta', True
with A.app.test_client() as c:
    r = c.get('/register', headers=UA)
    check('registro muestra el widget', b'cf-turnstile' in r.data and b'clave-publica' in r.data)
    check('la clave secreta NO sale en la página', b'secreta' not in r.data)
    r = c.get('/contact', headers=UA)
    check('contacto muestra el widget', b'cf-turnstile' in r.data)
    r = registrar(c)
    check('sin token: rechazado', r.status_code == 200 and b'reg.errCaptcha' in r.data, r.status_code)

    class Resp:
        def __init__(self, ok): self.ok = ok
        def read(self): return json.dumps({'success': self.ok}).encode()
        def __enter__(self): return self
        def __exit__(self, *a): pass
    with mock.patch.object(A.urllib.request, 'urlopen', return_value=Resp(False)):
        r = registrar(c, {'cf-turnstile-response': 'falso'})
        check('token falso: rechazado', r.status_code == 200 and b'reg.errCaptcha' in r.data, r.status_code)
    with mock.patch.object(A.urllib.request, 'urlopen', return_value=Resp(True)):
        r = registrar(c, {'cf-turnstile-response': 'bueno'})
        check('token válido: se crea la cuenta', r.status_code == 302, r.status_code)
    with mock.patch.object(A.urllib.request, 'urlopen', side_effect=OSError('caído')):
        r = registrar(c, {'cf-turnstile-response': 'x'})
        check('Cloudflare caído: deja pasar', r.status_code == 302, r.status_code)
with A.app.test_client() as c:
    r = c.post('/contact', data={'name': 'a', 'email': 'a@gmail.com', 'category': 'Other',
                                 'message': 'hola'}, headers=UA)
    check('contacto sin token: rechazado', b'contact.errCaptcha' in r.data)
A.TURNSTILE_ON = False

print('— /admin y /health sin baneadas —')
with A.app.test_client() as c:
    c.post('/login', data={'identifier': 'jefe', 'password': 'Xk9!mQ2#pL5v'}, headers=UA)
    r = c.get('/admin', headers=UA)
    check('admin abre', r.status_code == 200, r.status_code)
    check('la baneada NO aparece', b'cuentamala' not in r.data)
    check('la real SÍ aparece', b'clientebueno' in r.data)
    check('avisa de las ocultas', 'cuentas baneadas ocultas'.encode() in r.data)
    r = c.get('/admin?baneadas=1', headers=UA)
    check('con ?baneadas=1 aparece', b'cuentamala' in r.data)
    r = c.get('/health')
    with A.app.app_context():
        total = A.User.query.count()
    check('/health no cuenta baneadas', r.get_json()['users_total'] == total - 1,
          (r.get_json()['users_total'], total))

print('— tope global de análisis gratis (3 para la prueba) —')
with A.app.app_context():
    otros = []
    for i in range(3):
        u = A.User(username='free%d' % i, email='f%d@demo.invalid' % i, plan='free', email_verified=True)
        u.set_password('Xk9!mQ2#pL5v'); A.db.session.add(u); otros.append(u)
    A.db.session.commit()
    for u in otros[:2]:
        A.db.session.add(A.UsageLog(user_id=u.id))
    A.db.session.commit()
    with A.app.test_request_context():
        A.login_user(A.User.query.filter_by(username='clientebueno').first())
        check('con 2 usados en el día, un free nuevo pasa', A.check_rate_limit() is None)
    A.db.session.add(A.UsageLog(user_id=otros[2].id)); A.db.session.commit()
    with A.app.test_request_context():
        A.login_user(A.User.query.filter_by(username='clientebueno').first())
        lim = A.check_rate_limit()
        check('con 3 usados, el siguiente free se frena', lim is not None and lim['remaining_seconds'] > 0, lim)
    with A.app.test_request_context():
        A.login_user(A.User.query.filter_by(username='jefe').first())
        check('una cuenta de pago NO se frena', A.check_rate_limit() is None)

print('\n%d ok, %d fallas' % (PASS, FAIL))
sys.exit(1 if FAIL else 0)
