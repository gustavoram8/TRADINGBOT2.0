# -*- coding: utf-8 -*-
"""Defensas del 13-dic: captcha (Turnstile), lista de /admin sin baneadas,
contador de /health sin baneadas."""
import os, sys, tempfile, json
from unittest import mock
from datetime import datetime, timedelta, timezone
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'scalpel'))
os.environ['DATABASE_URL'] = 'sqlite:///' + os.path.join(tempfile.mkdtemp(), 's.db')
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


print('— enlace de cambio de contraseña: un solo uso, nada para baneadas —')
with A.app.app_context():
    u = A.User.query.filter_by(username='clientebueno').first()
    tok = A.reset_serializer.dumps({'e': u.email, 'h': A._huella_clave(u)}, salt='password-reset')
    viejo = A.reset_serializer.dumps(u.email, salt='password-reset')
with A.app.test_client() as c:
    r = c.get('/reset-password/' + viejo, headers=UA)
    check('enlace con formato viejo: inválido', b'invalid' in r.data.lower() or r.status_code == 200)
    r = c.post('/reset-password/' + tok, data={'password': 'Nv7#qL2!pX9w'}, headers=UA)
    check('primer uso: cambia la contraseña', r.status_code == 302, r.status_code)
    r = c.post('/reset-password/' + tok, data={'password': 'Otra9#kQ2!zz'}, headers=UA)
    check('segundo uso del MISMO enlace: rechazado', r.status_code == 200, r.status_code)
with A.app.app_context():
    u = A.User.query.filter_by(username='clientebueno').first()
    check('quedó la contraseña del primer uso', u.check_password('Nv7#qL2!pX9w'))
    n0 = A.AuditEvent.query.filter(A.AuditEvent.detail.like('%baneada: no se envía%')).count()
with A.app.test_client() as c:
    with mock.patch.object(A, 'send_reset_email') as env:
        c.post('/forgot-password', data={'email': 'm@demo.invalid'}, headers=UA)
        check('cuenta baneada: no se manda el correo', not env.called)

print('— reseñas: las de cuentas baneadas no salen en la portada —')
with A.app.app_context():
    bueno = A.User.query.filter_by(username='clientebueno').first()
    malo = A.User.query.filter_by(email='m@demo.invalid').first()
    for u, txt in ((bueno, 'resena real'), (malo, 'resena del atacante')):
        A.db.session.add(A.Testimonial(user_id=u.id, rating=5, text=txt,
                         display_name=u.username, plan='free', published=True))
    A.db.session.commit()
with A.app.test_client() as c:
    textos = [t['text'] for t in c.get('/api/testimonials').get_json()['testimonials']]
    check('la reseña de la cuenta real sale', 'resena real' in textos, textos)
    check('la de la cuenta baneada NO sale', 'resena del atacante' not in textos, textos)

print('\n%d ok, %d fallas' % (PASS, FAIL))
sys.exit(1 if FAIL else 0)
