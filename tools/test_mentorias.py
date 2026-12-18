# -*- coding: utf-8 -*-
"""Mentorías, fase 1 (2026-12-08): la oferta nueva, el cobro y los accesos.

    python3 tools/test_mentorias.py

Recorre lo que el dueño decidió con su socio:
  · DOS productos: el curso grabado ($99.99, pago único) y la 1/1 de una hora
    ($99.99, se reserva desde el calendario — fase 2). Los 6 paquetes viejos ya
    no se pueden comprar.
  · El curso se cobra por PayPal o USDT (antes solo sabía Stripe, que está
    apagado: el cliente acababa en "pago pendiente" sin poder pagar).
  · La comunidad es UNA para los dos productos y queda de por vida con
    cualquier compra; las clases, solo con el curso.
  · El chat de la comunidad acepta capturas, privadas y moderadas.
PayPal y el procesador cripto van simulados; nada sale a internet.
"""
import hashlib
import hmac
import io
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'scalpel'))
os.environ['DATABASE_URL'] = 'sqlite:///' + os.path.join(tempfile.mkdtemp(), 'm.db')
os.environ.update(PAYPAL_CLIENT_ID='x', PAYPAL_SECRET='y', PAYPAL_ENV='live',
                  PAYPAL_WEBHOOK_ID='wh-test', MENTORSHIP_ENABLED='1',
                  MENTORSHIP_SALES_OPEN='1',
                  CRYPTO_API_KEY='k', CRYPTO_IPN_SECRET='s3cr3t')
import app as A  # noqa: E402
from flask import g  # noqa: E402

PASS = FAIL = 0
CLAVE = 'Xk9!mQ2#pL5v'


def check(n, c, extra=''):
    global PASS, FAIL
    ok = bool(c)
    PASS += ok
    FAIL += (not ok)
    print('   %-5s %s %s' % ('ok' if ok else 'FALLA', n, extra if not ok else ''))


ESTADO = {'orden': 'PPM-1', 'cripto': 'finished'}


def falso_paypal(method, path, payload=None, request_id=None):
    cap = {'id': ESTADO['orden'], 'status': 'COMPLETED',
           'purchase_units': [{'payments': {'captures': [{
               'id': 'CAPM', 'status': 'COMPLETED',
               'amount': {'value': '99.99', 'currency_code': 'USD'}}]}}]}
    if path.endswith('/v2/checkout/orders'):
        ESTADO['ultimo_pp'] = payload
        return 201, {'id': ESTADO['orden'], 'status': 'CREATED',
                     'links': [{'rel': 'approve', 'href': 'https://paypal.test/ok'}]}
    if '/v1/notifications/verify-webhook-signature' in path:
        return 200, {'verification_status': 'SUCCESS'}
    return (201 if path.endswith('/capture') else 200), cap


def falso_cripto(method, path, payload=None):
    if path == '/invoice':
        ESTADO['ultima_factura'] = payload
        return {'id': 'INV9', 'invoice_url': 'https://cripto.test/pagar'}
    return {'data': [{'payment_status': ESTADO['cripto'], 'actually_paid': 99.99,
                      'pay_currency': 'usdttrc20', 'payin_hash': 'H'}]}


A._paypal_api = falso_paypal
A._crypto_api = falso_cripto
A.moderate_forum_image = lambda b64, ct: {'ok': True}
avisos = []
A._wa_encolar = lambda t: avisos.append(t)
A.WA_PHONE, A.WA_APIKEY = '+0', 'k'
A.MENT_CHAT_DIR = tempfile.mkdtemp()


def cliente(nombre):
    c = A.app.test_client()
    with A.app.app_context():
        g.pop('_login_user', None)
    c.post('/login', data={'identifier': nombre, 'password': CLAVE})
    return c


with A.app.app_context():
    A.db.create_all()

    def usuario(n, admin=False):
        u = A.User(username=n, email=n + '@demo.invalid', plan='free',
                   email_verified=True, is_admin=admin)
        u.set_password(CLAVE)
        A.db.session.add(u)
        A.db.session.commit()
        return u.id
    UCURSO = usuario('alumna')
    UUNO = usuario('unoauno')
    UCRIPTO = usuario('cripto')
    UNADA = usuario('curioso')
    UJEFE = usuario('jefa', admin=True)
    ch = A.MentorshipChannel(name='general', emoji='💬')
    A.db.session.add(ch)
    f = A.MentorshipFolder(name='Módulo 1', position=0)
    A.db.session.add(f)
    A.db.session.commit()
    CANAL, CARPETA = ch.id, f.id

# ── 1 · la oferta ─────────────────────────────────────────────────────────
print('── 1 · la oferta nueva')
c = cliente('alumna')
r = c.get('/improve/plans')
html = r.get_data(as_text=True)
check('los precios se ven SIN llenar el formulario (200)', r.status_code == 200,
      r.status_code)
check('ofrece el curso', 'data-sku="course"' in html)
check('🔴 y ninguno de los 6 paquetes viejos',
      not any('data-sku="%s"' % k in html
              for k in ('library', 'meet_single', 'meet3', 'meet6', 'combo3', 'combo6')))
check('la 1/1 aún no se compra desde aquí (calendario en fase 2)',
      'data-sku="one_on_one"' not in html)
check('dice que NO es asesoría financiera ni promete resultados',
      'p7.reassure' in html)
for sku in ('library', 'combo6', 'one_on_one', 'inventado'):
    r = c.get('/mentorship/checkout?sku=' + sku)
    check('el carrito rechaza "%s" (vuelve a precios)' % sku,
          r.status_code == 302 and '/improve/plans' in r.headers['Location'])
r = c.get('/mentorship/checkout?sku=course')
check('el carrito del curso abre, con PayPal y USDT para elegir',
      r.status_code == 200 and 'value="paypal"' in r.get_data(as_text=True)
      and 'value="crypto"' in r.get_data(as_text=True))

# ── 1b · el programa en DOS páginas (2026-12-13, decisión del dueño) ───────
print('── 1b · dos páginas')
for viejo in ('/improve', '/improve/mindset', '/improve/gap', '/improve/inside'):
    r = c.get(viejo)
    check('%s lleva directo a la oferta' % viejo,
          r.status_code == 302 and r.headers['Location'].endswith('/improve/plans'))
check('la oferta: gancho nuevo, sin "gracias por contarnos" ni nota de idioma vieja',
      'p10.title' in html and 'p6.lead' not in html and 'p6.langNote' not in html)
check('los PRECIOS van antes que el enlace a los mentores',
      html.index('class="pamt"') < html.index('href="/improve/apply"'))
check('los mentores ya NO están en la oferta, solo el enlace',
      'Gabriel Celis' not in html and 'p10.metBtn' in html)
check('"sin reembolso" ya NO va en la tarjeta: es la 1ª condición antes de pagar (dueño, 18-dic)',
      'p7.a6' not in html and 'p7.b6' in html
      and html.index('p9.refund') < html.index('p9.course'))
check('precios a $99.99 en las tarjetas y en el carrito',
      html.count('<span class="pamt">99.99</span>') == 2 and 'data-price="$99.99"' in html)
check('vuelve la introducción y el para quién es / no es',
      all(k in html for k in ('p10.i1a', 'p10.i1b', 'p10.c1', 'p10.i2', 'p10.i3', 'p10.forT', 'p10.f8t', 'p10.notLine')))
import re as _re
check('🔴 la página de planes no dice "mentor(es)" (dueño, 13 y 18-dic)',
      not _re.search(r'\bmentor(e?s)?\b', _re.sub(r'<!--.*?-->', '', html, flags=_re.S), _re.I))
check('las condiciones siguen en la página, plegadas, con enlace a los T&C',
      '<details class="pl-conds">' in html and 'p9.cancel' in html and 'href="/terms"' in html)
h2 = c.get('/improve/apply').get_data(as_text=True)
check('la 2ª página: mentores + formulario',
      'Gabriel Celis' in h2 and 'Mauro Ramírez' in h2 and 'id="apply-form"' in h2)
check('y sin repetir los programas ni el "panorama completo"',
      'p5.prog1pay' not in h2 and 'p5.title' not in h2 and 'p5.langNote' not in h2)
h3 = c.get('/improve/apply?enviada=1').get_data(as_text=True)
check('tras enviar: confirmación y sin formulario',
      'p11.doneTitle' in h3 and 'id="apply-form"' not in h3)
_js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scalpel',
                        'static', 'improve_i18n.js'), encoding='utf-8').read()
import re as _re  # noqa: E402
_pub = ' '.join(v for k, v in _re.findall(r"""['"]((?:p\d+|mco2?|mcart|mlock)\.[A-Za-z0-9_]+)['"]\s*:\s*['"]([^'"]*)""", _js))
check('🔴 en las páginas públicas, ni rastro de mensualidad, $350 ni operativas en vivo',
      _pub and not any(x in _pub for x in ('$350', '/ mes', '/ month', 'operativas en vivo',
                                           'live trading', 'trading en direct', 'ao vivo')))

# ── 2 · sin compra no hay nada ────────────────────────────────────────────
print('── 2 · sin compra, puertas cerradas')
r = c.get('/mentorship/area')
check('el área manda a precios', r.status_code == 302
      and '/improve/plans' in r.headers['Location'])
check('la comunidad responde 403', c.get('/api/ment/channels').status_code == 403)

# ── 3 · compra del curso por PayPal ───────────────────────────────────────
print('── 3 · curso por PayPal')
r = c.post('/mentorship/checkout/create',
           data={'sku': 'course', 'method': 'paypal', 'price': '1'})
check('sin aceptar T&C no avanza', r.status_code == 302
      and 'checkout' in r.headers['Location'] and 'paypal.test' not in r.headers['Location'])
r = c.post('/mentorship/checkout/create',
           data={'sku': 'course', 'method': 'paypal', 'terms_ok': '1', 'price': '1'})
check('🔴 curso sin la casilla de renuncia al desistimiento no avanza', r.status_code == 302
      and 'paypal.test' not in r.headers['Location'], r.headers.get('Location'))
with A.app.app_context():
    check('y no crea pedido', A.MentorshipOrder.query.filter_by(user_id=UCURSO).count() == 0)
r = c.post('/mentorship/checkout/create',
           data={'sku': 'course', 'method': 'paypal', 'terms_ok': '1', 'waiver_ok': '1', 'price': '1'})
check('manda a PayPal', r.status_code == 303 and 'paypal.test' in r.headers['Location'],
      r.headers.get('Location'))
with A.app.app_context():
    o = A.MentorshipOrder.query.filter_by(user_id=UCURSO).first()
    OID = o.id
    check('🔴 al precio del SERVIDOR ($99.99), el "price" del cliente se ignora',
          o.price == 99.99 and o.kind == 'library', (o.price, o.kind))
    check('🔴 el pedido guarda la hora de la renuncia (prueba ante una disputa)', o.waiver_at is not None)
check('PayPal recibe $99.99 y la referencia ment-N',
      ESTADO['ultimo_pp']['purchase_units'][0]['amount']['value'] == '99.99'
      and ESTADO['ultimo_pp']['purchase_units'][0]['custom_id'] == 'ment-%d' % OID)
check('y vuelve a la página de mentorías',
      '/mentorship/paypal/return/%d' % OID
      in json.dumps(ESTADO['ultimo_pp']))
del avisos[:]
r = c.get('/mentorship/paypal/return/%d' % OID)
check('la vuelta captura y manda al estado del pedido',
      r.status_code == 302 and '/mentorship/checkout/status/%d' % OID in r.headers['Location'])
with A.app.app_context():
    o = A.db.session.get(A.MentorshipOrder, OID)
    check('pedido pagado y aplicado', o.status == 'paid' and o.applied_at is not None)
    check('🔴 el plan del sitio NO se tocó', A.db.session.get(A.User, UCURSO).plan == 'free')
    check('sin fila en el libro de planes (no comisiona socio)',
          A.SaleBreakdown.query.count() == 0)
check('UN WhatsApp de venta, que dice Mentoría y $99.99',
      len(avisos) == 1 and 'Mentoría' in avisos[0] and '$99.99' in avisos[0], avisos)
r = c.get('/mentorship/checkout/status/%d' % OID)
check('la página de estado dice que ya está dentro',
      r.status_code == 200 and 'mco.successTitle' in r.get_data(as_text=True))
del avisos[:]
evento = {'event_type': 'PAYMENT.CAPTURE.COMPLETED',
          'resource': {'id': 'CAPM', 'status': 'COMPLETED',
                       'custom_id': 'ment-%d' % OID, 'amount': {'value': '99.99'}}}
for _ in range(2):
    r = c.post('/webhook/paypal', json=evento)
check('el webhook repetido se acepta y NO re-avisa',
      r.status_code == 200 and not avisos, (r.status_code, avisos))

# ── 4 · lo que abre el curso ──────────────────────────────────────────────
print('── 4 · el curso abre clases Y comunidad')
check('área abierta', c.get('/mentorship/area').status_code == 200)
check('clases abiertas', c.get('/api/ment/folder/%d' % CARPETA).status_code == 200)
check('comunidad abierta', c.get('/api/ment/channels').status_code == 200)
s = c.get('/api/ment/summary').get_json()
check('el resumen dice course_access', s.get('course_access') is True, s)
r = c.post('/mentorship/checkout/create',
           data={'sku': 'course', 'method': 'paypal', 'terms_ok': '1', 'waiver_ok': '1'})
with A.app.app_context():
    n = A.MentorshipOrder.query.filter_by(user_id=UCURSO).count()
check('🔴 comprar el curso otra vez NO cobra: lleva al área (%d pedido)' % n,
      r.status_code == 302 and '/mentorship/area' in r.headers['Location'] and n == 1)

# ── 5 · una 1/1 da comunidad de por vida, no clases ───────────────────────
print('── 5 · una 1/1: comunidad sí, clases no')
with A.app.app_context():
    A.db.session.add(A.MentorshipOrder(
        user_id=UUNO, sku='one_on_one', kind='meetings', label='1-on-1',
        price=99.99, status='paid', payment_method='paypal'))
    A.db.session.commit()
u = cliente('unoauno')
check('entra al área', u.get('/mentorship/area').status_code == 200)
check('entra a la comunidad', u.get('/api/ment/channels').status_code == 200)
r = u.get('/api/ment/folder/%d' % CARPETA)
check('🔴 las clases le dicen 403 course_required',
      r.status_code == 403 and r.get_json().get('error') == 'course_required')
check('y las preguntas al mentor también',
      u.get('/api/ment/questions').status_code == 403)
s = u.get('/api/ment/summary').get_json()
check('el resumen no le filtra ni una clase',
      s.get('course_access') is False and s['folders'] == [] and s['latest'] == [])

# ── 6 · el curso por USDT ─────────────────────────────────────────────────
print('── 6 · curso por USDT')
k = cliente('cripto')
r = k.post('/mentorship/checkout/create',
           data={'sku': 'course', 'method': 'crypto', 'terms_ok': '1', 'waiver_ok': '1'})
check('manda a la factura cripto', r.status_code == 303
      and 'cripto.test' in r.headers['Location'], r.headers.get('Location'))
with A.app.app_context():
    o = A.MentorshipOrder.query.filter_by(user_id=UCRIPTO).first()
    KID = o.id
check('factura por $99.99 con referencia mentorship-N',
      ESTADO['ultima_factura']['price_amount'] == 99.99
      and ESTADO['ultima_factura']['order_id'] == 'mentorship-%d' % KID)
check('y vuelve al estado de MENTORÍAS (no al de planes)',
      '/mentorship/checkout/status/%d' % KID in ESTADO['ultima_factura']['success_url'])
ESTADO['cripto'] = 'partially_paid'
r = k.get('/mentorship/checkout/status/%d' % KID)
with A.app.app_context():
    o = A.db.session.get(A.MentorshipOrder, KID)
    check('🔴 un pago PARCIAL no da acceso', o.status == 'pending', o.status)
check('y la página dice que espera el pago',
      'mco.waitTitle' in r.get_data(as_text=True))
ESTADO['cripto'] = 'finished'
cuerpo = {'order_id': 'mentorship-%d' % KID, 'payment_status': 'finished',
          'actually_paid': 99.99, 'pay_currency': 'usdttrc20'}
firma = hmac.new(b's3cr3t', json.dumps(cuerpo, sort_keys=True,
                                       separators=(',', ':')).encode(),
                 hashlib.sha512).hexdigest()
r = k.post('/webhook/crypto', data=json.dumps(cuerpo),
           headers={'x-nowpayments-sig': 'mala', 'Content-Type': 'application/json'})
check('🔴 un aviso con firma falsa se rechaza', r.status_code == 400)
r = k.post('/webhook/crypto', data=json.dumps(cuerpo),
           headers={'x-nowpayments-sig': firma, 'Content-Type': 'application/json'})
with A.app.app_context():
    o = A.db.session.get(A.MentorshipOrder, KID)
    check('el aviso firmado lo paga y aplica',
          r.status_code == 200 and o.status == 'paid' and o.applied_at is not None)
check('y ya ve las clases', k.get('/api/ment/folder/%d' % CARPETA).status_code == 200)

# ── 7 · el barrido rescata al que cerró la pestaña ────────────────────────
print('── 7 · el barrido de /admin')
with A.app.app_context():
    o = A.MentorshipOrder(user_id=UNADA, sku='course', kind='library',
                          label='Recorded course', price=99.99, status='pending',
                          payment_method='paypal', provider_ref='PPM-1')
    A.db.session.add(o)
    A.db.session.commit()
    NID = o.id
    A.payments_sweep()
    o = A.db.session.get(A.MentorshipOrder, NID)
    check('🔴 pagó en PayPal y no volvió: el barrido lo activa',
          o.status == 'paid' and o.applied_at is not None, o.status)

# ── 8 · imágenes en el chat ───────────────────────────────────────────────
print('── 8 · capturas en la comunidad')
png = b'\x89PNG\r\n\x1a\n' + b'0' * 64
r = c.post('/api/ment/channel/%d/message' % CANAL,
           data={'body': 'mi setup', 'image': (io.BytesIO(png), 'g.png', 'image/png')},
           content_type='multipart/form-data')
j = r.get_json() or {}
check('se publica un mensaje con captura', r.status_code == 200
      and (j.get('message') or {}).get('image'), (r.status_code, j))
url = (j.get('message') or {}).get('image') or ''
r = c.post('/api/ment/channel/%d/message' % CANAL,
           data={'body': '', 'image': (io.BytesIO(png), 'g.png', 'image/png')},
           content_type='multipart/form-data')
check('también una captura sin texto', r.status_code == 200)
check('un miembro ve la imagen', c.get(url).status_code == 200)
check('el de la 1/1 (comunidad) también', u.get(url).status_code == 200)
fuera = cliente('jefa')  # admin: sí entra; ahora alguien sin compra:
with A.app.app_context():
    usuario_n = A.User(username='intruso', email='intruso@demo.invalid', plan='free',
                       email_verified=True)
    usuario_n.set_password(CLAVE)
    A.db.session.add(usuario_n)
    A.db.session.commit()
x = cliente('intruso')
check('🔴 alguien sin compra NO ve la imagen (403)', x.get(url).status_code == 403)
check('la imagen no está en /static (es privada)', '/static/' not in url)
A.moderate_forum_image = lambda b64, ct: {'ok': False, 'category': 'offtopic', 'reason': 'x'}
r = c.post('/api/ment/channel/%d/message' % CANAL,
           data={'body': 'hola', 'image': (io.BytesIO(png), 'g.png', 'image/png')},
           content_type='multipart/form-data')
check('una imagen que no es de trading se rechaza (422)',
      r.status_code == 422 and r.get_json().get('reason') == 'not_chart')
r = c.post('/api/ment/channel/%d/message' % CANAL,
           data={'body': 'x', 'image': (io.BytesIO(b'GIF89a'), 'a.gif', 'image/gif')},
           content_type='multipart/form-data')
check('un formato raro se rechaza', r.status_code == 422
      and r.get_json().get('reason') == 'format')
r = c.post('/api/ment/channel/%d/message' % CANAL, json={'body': 'solo texto'})
check('el texto solo sigue funcionando (JSON)', r.status_code == 200)

# ── 9 · en construcción: se ve todo, no se compra nada ────────────────────
print('── 9 · ventas cerradas (en construcción)')
A.MENTORSHIP_SALES_OPEN = False
z = cliente('curioso')
r = z.get('/improve/plans')
h = r.get_data(as_text=True)
check('el público VE los precios', r.status_code == 200)
check('con el aviso de "en construcción"', 'mlock.title' in h)
check('y el botón del curso con candado', 'mlock.btn' in h and 'data-sku="course"' not in h)
r = z.get('/mentorship/checkout?sku=course')
check('🔴 el carrito escrito a mano devuelve a precios',
      r.status_code == 302 and '/improve/plans' in r.headers['Location'])
with A.app.app_context():
    antes = A.MentorshipOrder.query.count()
r = z.post('/mentorship/checkout/create',
           data={'sku': 'course', 'method': 'paypal', 'terms_ok': '1', 'waiver_ok': '1'})
with A.app.app_context():
    despues = A.MentorshipOrder.query.count()
check('🔴 y crear el pago a mano NO crea pedido ni va a PayPal',
      r.status_code == 302 and 'paypal' not in r.headers['Location'] and antes == despues)
r = z.post('/api/improve/apply', json={'name': 'x'})
check('🔴 la solicitud de 1/1 se rechaza (403 soon)',
      r.status_code == 403 and r.get_json().get('error') == 'soon')
t = z.get('/terms').get_data(as_text=True)
check('🔴 la Secc. 20 NUEVA se ve aunque las ventas estén cerradas (la página de planes enlaza aquí)',
      'terms.t20' in t and '20.11 Sessions' in t and 'thirty (30) minutes' not in t)
check('la Secc. 20 dice que los 1/1 son solo en español o inglés',
      'only in Spanish or English' in t)
check('la Secc. 7 ya no habla de paquetes ni de 14 días para reagendar',
      'package price' not in t and 'within fourteen (14) days' not in t)
check('🔴 la Política de Privacidad declara la IP de los formularios (2.6) y la mentoría (2.7)',
      'priv.b2x' in z.get('/privacy').get_data(as_text=True)
      and 'priv.b2m' in z.get('/privacy').get_data(as_text=True))
jefa = cliente('jefa')
h = jefa.get('/improve/plans').get_data(as_text=True)
check('el ADMIN ve el botón real y la nota de vista admin',
      'data-sku="course"' in h and 'mlock.admin' in h and 'mlock.title' not in h)
check('y puede abrir el carrito', jefa.get('/mentorship/checkout?sku=course').status_code == 200)
A.MENTORSHIP_SALES_OPEN = True
check('con ventas abiertas, la Secc. 20 sigue en los términos',
      'terms.t20' in z.get('/terms').get_data(as_text=True))
A.MENTORSHIP_ENABLED = False
t = z.get('/terms').get_data(as_text=True)
check('con el programa apagado, la Secc. 20 y su índice desaparecen',
      'terms.t20' not in t and 'terms.toc20' not in t and 'terms.b7m' not in t)
check('y la Privacidad muestra 2.6 (creadores) y 2.7 (chats de Tessera) pero no 2.8 (mentoría)',
      'priv.b2x' in z.get('/privacy').get_data(as_text=True)
      and 'priv.b2a' in z.get('/privacy').get_data(as_text=True)
      and 'priv.b2m' not in z.get('/privacy').get_data(as_text=True))
A.MENTORSHIP_ENABLED = True

print('\n%d/%d' % (PASS, PASS + FAIL))
sys.exit(1 if FAIL else 0)
