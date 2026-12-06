# -*- coding: utf-8 -*-
"""EL ANALIZADOR DEL SITIO, EN LABORATORIO — para comparar sin tocarlo.

    python3 tools/analizador_lab.py --imagen docs/capturas_prueba/mes_ote_perdedor.png \\
        --construccion docs/capturas_prueba/mes_ote_construccion.txt \\
        --columnas @out/analizador2/columnas_mes_ote_perdedor.txt

🔴 NO TOCA EL ANALIZADOR DEL SITIO, y no lo importa. Solo LEE `scalpel/app.py`.

═══ QUÉ HACE Y POR QUÉ ASÍ ═══
La pregunta que decide si el analizador 2.0 vale la pena no es "¿mide bien las
velas?" —eso ya está medido— sino **"¿cambia lo que el analizador le responde a
un trader?"**. Y eso solo se contesta poniendo las respuestas una al lado de la
otra sobre el MISMO trade. Aquí se producen tres:

  A · como corre hoy en el sitio
  B · con la cláusula de verificación ENCENDIDA (existe ya, apagada por
      defecto: `ANALYZE_VERIFY_CLAIMS`). Es la alternativa BARATA a todo
      nuestro trabajo y hay que probarla ANTES de defenderlo.
  C · con el BLOQUE DE HECHOS medido delante

🔑 B puede salir de dos formas y las dos son datos: que el modelo diga
honestamente "no puedo verificarlo" (bien, pero deja de responder), o que
**afirme que lo verificó sin poder** — que es peor que ahora. Medimos en agosto
que GPT-4o no sabe comparar dos alturas: pedirle que compruebe un nivel es
pedirle justo lo que no hace.

═══ POR QUÉ SE EXTRAE EL PROMPT EN VEZ DE COPIARLO ═══
🔴 `import app` NO se hace: importar la aplicación arranca la base de datos de
PRODUCCIÓN. Se lee el archivo, se saca por AST solo lo que hace falta
(`SYSTEM_PROMPT`, `VERIFY_CLAIMS_CLAUSE`, `build_system_prompt`,
`normalize_chart_image` y sus constantes) y se ejecuta en un espacio aislado.

⚠️ Y no se copia y pega: si el dueño cambia el prompt del sitio, este
laboratorio cambia con él. Un prompt duplicado a mano se desincroniza en una
semana y a partir de ahí la comparación miente.

⚠️ La imagen se normaliza EXACTAMENTE igual que en el sitio, así que la
captura de 1817 px baja a 1280 antes de enviarse. Es lo que el analizador ve
de verdad; medir sobre la grande y comparar contra otra cosa sería trampa.

═══ LO QUE ESTAS VARIANTES YA CONTESTARON (2026-09-10) ═══
Dos preguntas que llevaban días abiertas quedan cerradas con medición:

🔴 **La IA NO deduce.** La variante F le entrega SOLO la tabla de las 149 velas
   medidas —máximo, mínimo, apertura y cierre de cada una— y ningún hecho
   calculado. Su respuesta no cita ni una sola vela: habla de "no mostró un
   desplazamiento claro" y "asegúrate de que las confluencias estén visibles".
   Con los números delante no saca ni un BOS.
   → El catálogo de hechos NO es un atajo: es la única vía. Todo lo que se
     quiera que el analizador sepa decir hay que calcularlo en código.

✅ **Pero SÍ usa los hechos, si se le dice DÓNDE mirar.** La misma corrida, sin
   el ancla de la entrada, citaba "BOS alcista en la vela 19 y en la 35" — el
   principio del gráfico, cien velas antes del trade. Con `--entrada 144`:
   «el cierre de la vela 143 muestra un BOS bajista, señal de advertencia para
   una posición larga» y «el FVG alcista de la 142 fue invalidado en la 143».
   Un solo cambio movió la respuesta de genérica a específica.

⚠️ Y lo que sigue sin resolverse: esos hechos salen de velas que la cadena aún
   mide mal. La FORMA de la respuesta ya es correcta; el CONTENIDO todavía no es
   de fiar. Queda un solo frente, que es medir bien.
"""
from __future__ import print_function

import argparse
import ast
import base64
import io
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(RAIZ, 'scalpel', 'app.py')
sys.path.insert(0, os.path.join(RAIZ, 'tools'))

ASIGNACIONES = {'SYSTEM_PROMPT', 'VERIFY_CLAIMS_CLAUSE', 'MODEL',
                'ANALYZE_IMG_DETAIL', 'ANALYZE_IMG_MAX_PX',
                'ANALYZE_IMG_HARD_PX'}
FUNCIONES = {'build_system_prompt', 'normalize_chart_image'}
CLASES = {'ImageTooLarge'}


class _Log(object):
    def warning(self, *a, **k):
        pass


def del_sitio():
    """Saca del `app.py` REAL las piezas del analizador, sin ejecutarlo."""
    from PIL import Image
    fuente = io.open(APP, encoding='utf-8').read()
    arbol = ast.parse(fuente)
    ns = {'os': os, 're': re, 'io': io, 'base64': base64, 'Image': Image,
          'app': type('X', (), {'logger': _Log()})()}
    for nodo in arbol.body:
        quiero = False
        if isinstance(nodo, ast.Assign):
            quiero = any(isinstance(t, ast.Name) and t.id in ASIGNACIONES
                         for t in nodo.targets)
        elif isinstance(nodo, ast.FunctionDef):
            quiero = nodo.name in FUNCIONES
        elif isinstance(nodo, ast.ClassDef):
            quiero = nodo.name in CLASES
        if quiero:
            mod = ast.Module(body=[nodo], type_ignores=[])
            exec(compile(mod, APP, 'exec'), ns)
    faltan = (ASIGNACIONES | FUNCIONES | CLASES) - set(ns)
    if faltan:
        raise SystemExit('no se pudo extraer de app.py: %s' % sorted(faltan))
    return ns


def mensaje_usuario(datos, notas, hechos=None, tabla=None, entrada=None):
    """La MISMA plantilla que arma el sitio, más el bloque de hechos si lo hay.

    🔑 El bloque va al PRINCIPIO y dicho como lo que es: medido, no
    interpretado. Puesto al final se lee como un apéndice y el modelo lo
    ignora; puesto delante y con esa etiqueta, es el suelo sobre el que
    razona."""
    bloque = ''
    if notas:
        bloque = ('\nTRADER\'S TRADE CONSTRUCTION (what the trader saw and why '
                  'they took this trade):\n"""\n%s\n"""\n'
                  'This is the trader\'s own account of how they built the '
                  'trade — their reasoning, the levels they identified, what '
                  'they were waiting for, and how they decided to enter. Treat '
                  'this as their declared thesis. Your job is to:\n'
                  '1. Evaluate whether what they described is visible and '
                  'consistent with what you see on the chart.\n'
                  '2. Contrast their declared construction against the actual '
                  'price action — where does the chart confirm their thesis? '
                  'Where does it diverge or show something they may not have '
                  'accounted for?\n'
                  '3. Be specific: if they say they identified a FVG or OB at a '
                  'certain point, look for it on the chart and comment on its '
                  'quality. If they mention a liquidity sweep, verify whether '
                  'it looks like a clean sweep with displacement on the chart.\n'
                  'Do NOT simply repeat their construction back — analyze and '
                  'contrast it.' % notas)
    cabeza = ''
    if entrada:
        # 🔴 LO QUE FALTABA, Y ERA LA RAÍZ (2026-09-10). Sin saber DÓNDE entró
        #    el trader, ningún hecho es más relevante que otro: el modelo recibe
        #    treinta y cuatro líneas ordenadas de la vela 1 a la 149 y comenta
        #    las primeras. Medido sobre este mismo trade: citó "BOS alcista en
        #    la vela 19 y en la 35" cuando la entrada fue la 144 — cien velas
        #    antes, y ni una palabra de lo que pasó donde entró.
        #    El sitio YA le pide al cliente que marque entrada y salida con
        #    flechas; `flechas.py` las localiza desde hace días. Solo faltaba
        #    esto: decírselo.
        cabeza += ('THE TRADE ITSELF — this is the anchor of your whole '
                   'analysis:\n%s\n\n' % entrada)
    if hechos:
        cabeza = (
            'MEASURED FACTS ABOUT THIS EXACT SCREENSHOT (computed from the '
            'pixels by a separate tool, NOT read off the image by you). These '
            'are arithmetic, not interpretation: candle highs, lows and closes '
            'were measured and the events below follow from comparing those '
            'numbers. Treat them as ground truth about what price did, and '
            'never contradict them. They do not tell you what the trade means '
            '— that is your job.\n\n%s\n\n'
            'Anything NOT listed here was not measured: do not assume its '
            'absence proves anything.\n'
            'HARD RULE: you may cite ONLY the candles and levels that appear '
            'in that list, exactly as written. NEVER introduce a candle number '
            'or a price level of your own — not from the image, not from the '
            'trader\'s notes, not inferred. If you want to talk about '
            'something you see but cannot cite from the list, describe it in '
            'words without numbering it. Inventing a reference is the single '
            'worst thing you can do here, because the trader will trust it as '
            'measured.\n\n' % hechos)
    if tabla:
        cabeza += tabla + '\n\n'
    # 🔴 LA DIRECCIÓN PUEDE NO SABERSE, y entonces NO se puede escribir "this
    #    was a short trade — anchor your entire analysis to that fact". Cazado
    #    el 17-oct: con los valores por defecto viejos el laboratorio le juraba
    #    al modelo que un trade LARGO era corto, y el informe entero salió
    #    anclado a esa mentira.
    if str(datos.get('direction', '')).startswith('NOT PROVIDED'):
        ancla = ('\nThe trade DIRECTION is unknown — the trader did not state '
                 'it. 🔴 Do NOT guess it and do NOT write as if it were long '
                 'or short. Describe what the measured facts show and say '
                 'plainly that the direction was not provided. Analyze it ')
    else:
        ancla = ('\nThis was a %(direction)s trade — anchor your entire '
                 'analysis to that fact. Locate where the trader entered and '
                 'exited on the chart using the %(direction)s direction as '
                 'your reference. Analyze it ' % datos)
    return (cabeza + 'Trade submitted for retrospective, educational analysis '
            '(approach: %(approach)s):\n\n'
            'Instrument: %(instrument)s\n'
            'DIRECTION (ground truth — the trader took a %(direction)s '
            'position): %(direction)s\n'
            'Session: %(session)s\n'
            'Result: %(result)s\n'
            'HTF Bias held: %(htf)s\n'
            'Traded aligned with HTF bias: %(aligned)s\n'
            'Approach / model used: %(approach)s\n'
            'Confluences identified by trader: %(confluences)s\n'
            % datos + bloque + ancla +
            'through the trader\'s stated approach (%(approach)s) via the '
            'METHODOLOGY ROUTER — if the approach is OTE / Std Dev, lead with '
            'the dedicated OTE / Standard Deviation lens (its distinct '
            'fib-driven trigger), not a generic ICT read. Identify possible '
            'setup considerations — or confirm if the setup was technically '
            'sound and this may have been within normal statistical variance.'
            '\n\nLANGUAGE: Write your entire response in %(idioma)s. Keep '
            'ICT-specific terms and acronyms (FVG, IFVG, OTE, CHoCH, MSS, BOS, '
            'OB, SMT, BSL, SSL, EQH, EQL, Kill Zone, Silver Bullet, etc.) in '
            'their standard English form, but write all explanatory prose in '
            '%(idioma)s.' % datos)


def tabla_ohlc(r):
    """LA TABLA DE VELAS MEDIDAS, tal cual, para que el modelo la tenga.

    🔴 POR QUÉ EXISTE (2026-09-07, a raíz de una pregunta del dueño que da en
    el clavo): medimos 102 velas con su máximo, mínimo, apertura y cierre… y le
    entregábamos once frases. Textualmente: «es como tener una ametralladora y
    decidir usar una pistola».

    El catálogo de hechos solo cubre lo que YO decidí calcular. Todo lo demás
    —una media móvil, una compresión que no llega a mi umbral, cualquier lectura
    que a él se le ocurra y a mí no— queda fuera para siempre. Con la tabla
    delante, el modelo puede contestar preguntas que nuestro catálogo no cubre.

    🔑 Y no contradice lo medido en agosto. Lo que GPT-4o hace por azar es
    comparar DOS ALTURAS EN UNA IMAGEN. Comparar dos números en una tabla de
    texto es otra tarea completamente distinta, y en esa sí es competente.

    ⚠️ Sin escala del eje la tabla va en unidades relativas y se dice: siguen
    sirviendo para ordenar y comparar, que es lo único que se le pide."""
    esc = r['escala']
    filas = []
    # ⚠️ La serie va en unidades de -y, o sea NEGATIVAS. Comparar sigue
    #    funcionando, pero una tabla de números negativos invita a que el
    #    modelo se líe con los signos justo en la operación que le pedimos.
    #    Se desplaza para que el mínimo del gráfico sea 0.
    base = min(min(v[1], v[2]) for v in r['ohlc']) if r['ohlc'] else 0
    for i, v in enumerate(r['ohlc']):
        o, h, l, c = v
        if esc:
            o, h, l, c = [esc['precio'](-x) for x in (o, h, l, c)]
            filas.append('%3d | %9.2f %9.2f %9.2f %9.2f' % (i, o, h, l, c))
        else:
            o, h, l, c = [x - base for x in (o, h, l, c)]
            filas.append('%3d | %7.0f %7.0f %7.0f %7.0f' % (i, o, h, l, c))
    cab = ('MEASURED CANDLE TABLE — every candle in this screenshot, measured '
           'from the pixels (open, high, low, close). Candle 0 is the leftmost.'
           '\n%s\n'
           'Use this table for ANY comparison of levels. Do NOT judge whether '
           'one thing is above or below another by looking at the image — read '
           'it off these numbers. If a question can be answered from this '
           'table, answering it from the picture instead is an error.\n\n'
           'idx |      open      high       low     close\n'
           % ('Values are in PRICE.' if esc else
              'NOTE: the price axis could not be read reliably, so these are '
              'RELATIVE units — higher number = higher on the chart. They are '
              'still exact for comparing and ordering; just never present them '
              'to the trader as prices.'))
    return cab + '\n'.join(filas)


def _vela_de(texto):
    """El número de vela de una línea del bloque, para poder ordenarla."""
    m = re.search(r'candles? (\d+)', texto)
    return int(m.group(1)) if m else None


def _velas_de(texto):
    """TODAS las velas que menciona una línea.

    ⚠️ Hace falta además de `_vela_de` porque una línea habla de dos momentos:
    *"FVG de la vela 145 — quedó INVALIDADO en la vela 149"*. Para ordenar vale
    la primera; para decidir **de qué lado de la entrada cae el hecho** vale la
    ÚLTIMA, que es cuando el hecho terminó de ocurrir."""
    return [int(x) for x in re.findall(r'candles? (\d+)', texto)]


# Cuántas velas antes de la entrada y después de la salida entran en la ventana
# del trade. Antes se mira más: lo que monta el trade pasa ANTES de entrar.
ANTES, DESPUES = 8, 2


def nivel_de_entrada(texto):
    """El nivel de su fib en el que dice que entró, leído de su texto.

    "entré en el nivel 0,5 de mi fib" · "lo tomé en el 0.705 del fib" ·
    "entry at the 0.62 level". Solo números entre 0 y 1 pegados a la palabra
    nivel/level o a fib/OTE; si hay más de uno distinto, NO se adivina."""
    pat = (r'(?:nivel|level)\s+(?:del?\s+)?(0[.,]\d{1,3}|1(?:[.,]0+)?)'
           r'|(0[.,]\d{1,3})\s*(?:de|del|of)?\s*(?:mi|my|la|el|su)?\s*'
           r'(?:fib|fibo|ote)'
           r'|(0[.,]\d{1,3})\s+(?:level|nivel)')
    hallados = set()
    for m in re.finditer(pat, texto, re.I):
        v = float((m.group(1) or m.group(2) or m.group(3)).replace(',', '.'))
        if 0 <= v <= 1:
            hallados.add(v)
    return hallados.pop() if len(hallados) == 1 else None


def dice_ifvg(texto):
    """¿Dice el trader que entró en un IFVG? ("IFVG", "iFVG", "I-FVG")."""
    return bool(re.search(r'\bi-?fvgs?\b', texto or '', re.I))


def ifvg_de_entrada(fvg_v, fvg_todo, entrada, ini, direccion=None):
    """El IFVG en el que entró el trader, AL TICK, sin mirar el futuro.

    🔴 DEFINICIÓN DEL DUEÑO (2026-12-06): *"un IFVG es simplemente el
    rompimiento de un FVG"* — no es una zona que se espera respetada. Y una
    ruptura cuya vela siguiente vuelve a cerrar dentro es FAKEOUT, no IFVG.

    `fvg_v` son los FVG calculados SOLO hasta la entrada (lo que él veía);
    `fvg_todo`, con el gráfico entero (para decir qué le pasó DESPUÉS a esa
    misma ruptura). Se busca la ruptura más reciente entre `ini` y `entrada`;
    con dirección, solo la que va a su favor (un LONG entra en un FVG BAJISTA
    roto hacia arriba). Devuelve (líneas antes/al entrar, líneas después)."""
    d = (direccion or '').strip().lower()
    quiere = None
    if d.startswith(('long', 'compra', 'buy', 'alc')):
        quiere = 'bajista'
    elif d.startswith(('short', 'venta', 'sell', 'baj')):
        quiere = 'alcista'
    cand = []
    for f in fvg_v:
        if quiere and f['tipo'] != quiere:
            continue
        for j in f.get('fakeouts', []):
            if ini <= j <= entrada:
                cand.append((j, 'fakeout', f))
        j = f.get('invertido_en')
        if j is not None and ini <= j <= entrada:
            cand.append((j, 'pendiente' if f.get('sin_confirmar') else 'ifvg',
                         f))
    if not cand:
        return None, [], []
    j, que, f = max(cand, key=lambda c: c[0])
    nombre = 'el FVG %s de la vela %d' % (f['tipo'], f['i'])
    al = []
    if que == 'ifvg':
        al.append('HIS IFVG: %s fue roto por el CIERRE de la vela %d y la '
                  'vela %d NO volvió a cerrar dentro: era un IFVG confirmado '
                  'ANTES de su entrada (vela %d).' % (nombre, j, j + 1,
                                                       entrada))
    elif que == 'pendiente':
        al.append('HIS IFVG: %s fue roto por el CIERRE de su misma vela de '
                  'entrada (%d). Al entrar todavía NO estaba confirmado: '
                  'faltaba ver si la vela siguiente volvía a cerrar dentro '
                  '(eso sería FAKEOUT).' % (nombre, j))
    else:
        al.append('HIS "IFVG" WAS A FAKEOUT: %s fue roto por el cierre de la '
                  'vela %d, pero la vela %d volvió a cerrar DENTRO del FVG, '
                  'antes de su entrada (vela %d). Por la regla de fakeout, '
                  'eso NO era un IFVG cuando entró.' % (nombre, j, j + 1,
                                                        entrada))
    despues = []
    if que == 'pendiente':
        mismo = [g for g in fvg_todo if g['i'] == f['i']
                 and g['tipo'] == f['tipo']]
        if mismo and j in mismo[0].get('fakeouts', []):
            despues.append('HIS IFVG TURNED INTO A FAKEOUT: la vela %d volvió '
                           'a cerrar DENTRO de %s, así que la ruptura de su '
                           'vela de entrada (%d) no se sostuvo.'
                           % (j + 1, nombre, j))
        elif mismo and mismo[0].get('invertido_en') == j and \
                not mismo[0].get('sin_confirmar'):
            despues.append('HIS IFVG HELD: la vela %d NO volvió a cerrar '
                           'dentro de %s; la ruptura de su vela de entrada '
                           'quedó confirmada como IFVG.' % (j + 1, nombre))
    return (j, que, f), al, despues


def _lado_del_trade(direccion):
    """Qué lado del gráfico es el del OBJETIVO y cuál el del STOP.

    🔴 (2026-12-06, `mnq_mobile`, un LONG) El bloque decía "DOL: ARRIBA nada
    sin tomar; ABAJO 1 nivel con el camino ESTORBADO por 2 zonas (HRL)", y las
    variantes C y E escribieron que había "resistencia en el camino hacia el
    objetivo". Esas zonas estaban ABAJO: del lado de su STOP. Es un hecho que
    el laboratorio YA SABE (la dirección la da el trader), así que se escribe
    en vez de dejar que el modelo lo deduzca."""
    d = (direccion or '').strip().lower()
    if d in ('long', 'buy', 'compra', 'largo', 'alcista'):
        obj, stop = 'ABOVE', 'BELOW'
    elif d in ('short', 'sell', 'venta', 'corto', 'bajista'):
        obj, stop = 'BELOW', 'ABOVE'
    else:
        return []
    return ['WHICH SIDE IS WHICH: the trader was %s, so their TARGET was %s '
            'the entry and their STOP was %s it. Liquidity, levels and zones '
            '%s the entry are on the side of their STOP, not of their target: '
            'nothing %s can have stood in the way of their target. Only what '
            'lies %s stood between them and their take profit.'
            % (d.upper(), obj, stop, stop, stop, obj), '']


_CAMINO = (r' y con el camino (?:ESTORBADO por \d+ zona\(s\) contraria\(s\)'
           r'|LIMPIO) EN ESE MOMENTO \((?:HRL|LRL)\)')
_HRL_LINEA = (r' · (?:HRL|LRL) medido en la última vela: hay \d+ zona\(s\) '
              r'contraria\(s\) en el camino \([^)]*\)'
              r'| · (?:HRL|LRL) medido en la última vela: camino limpio')


def _sin_camino_del_stop(t, direccion):
    """Quita la etiqueta HRL/LRL de la liquidez que está del lado del STOP.

    🔴 (2026-12-06, `mnq_mobile`, LONG) Con la línea "WHICH SIDE IS WHICH"
    escrita EN EL BLOQUE, las variantes C y E SIGUIERON escribiendo "HRL en el
    camino hacia el objetivo" con las zonas de ABAJO — y la E añadió "no
    fueron tocados, pero podrían haber influido". Es la lección del 09-sep:
    decirle a un modelo que no use un dato y dárselo igual no funciona. O es
    un hecho y entra, o no entra. El HRL/LRL describe el camino HACIA ese
    nivel; del lado del stop no dice nada sobre el objetivo y solo confunde.
    Se conservan el nivel, su estado (tomada / sin tomar) y la distancia."""
    d = (direccion or '').strip().lower()
    if d in ('long', 'buy', 'compra', 'largo', 'alcista'):
        sigla, lado = 'SSL', 'ABAJO'
    elif d in ('short', 'sell', 'venta', 'corto', 'bajista'):
        sigla, lado = 'BSL', 'ARRIBA'
    else:
        return t
    if ' %s ' % sigla in t:
        t = re.sub(_HRL_LINEA, '', t)
    if t.lstrip().startswith('DOL ') or ' DOL en ' in t:
        # El tramo de ese lado va de "ABAJO " hasta el "; " que lo separa del
        # otro lado (o hasta el final). ⚠️ No se corta en el primer punto: los
        # precios llevan punto de miles ("27.289,26").
        ini = t.find('%s ' % lado)
        if ini >= 0:
            fin = t.find('; ', ini)
            fin = len(t) if fin < 0 else fin
            tramo = re.sub(_CAMINO, '', t[ini:fin])
            tramo = tramo.replace('%s ' % lado,
                                  '%s (the side of their STOP) ' % lado, 1)
            t = t[:ini] + tramo + t[fin:]
    return t


def bloque_de_hechos(imagen, columnas, prov=None, modelo=None, completo=False,
                     entrada=None, salida=None, rango=None, paso=None,
                     nivel=None, direccion=None, ifvg=False):
    """El bloque de hechos de `analizador2`, en texto plano y SIN PÍXELES.

    🔴 LAS COORDENADAS EN PÍXELES HAY QUE QUITARLAS, y por poco se cuelan. El
    bloque las trae —"vela 25 (x=188)"— referidas a la captura ORIGINAL de
    1817 px, pero el analizador recibe la imagen reducida a 1280 (lo hace el
    propio sitio, para acotar el coste de visión). Un x=188 de una imagen que
    él no está viendo no es solo inútil: es una invitación a que lo use y se
    equivoque, y encima con nuestra autoridad detrás.
    Se sustituyen por la POSICIÓN de la vela contando desde la izquierda, que
    sí es localizable mirando el gráfico y no depende de la resolución."""
    import analizador2 as A2
    # 🔑 SIN `--columnas`, SE BUSCAN LAS YA GUARDADAS ANTES DE GASTAR CUOTA.
    #    `A2.guarda_columnas` las escribe en out/analizador2/columnas_<img>.txt
    #    tras la primera corrida, así que la segunda vez sobre la misma captura
    #    es instantánea y gratis. Antes había que acordarse de la ruta y
    #    escribirla a mano — y el 17-oct se le dio al dueño una ruta
    #    equivocada, que es justo el error que esto hace imposible.
    if columnas:
        cajas = A2.lee_columnas(columnas)
    else:
        guardadas = A2._archivo_columnas(imagen)
        if os.path.exists(guardadas):
            print('   columnas reutilizadas de %s' % guardadas)
            cajas = A2.lee_columnas('@' + guardadas)
        else:
            cajas = None          # que se las pida al modelo y las guarde
    # 🔴 CON EL MODELO, PARA QUE HAYA PRECIOS. Sin él no hay escala del eje y el
    #    bloque sale diciendo "la vela 44 hizo un BOS" — un número que el modelo
    #    NO puede situar, porque está mirando una imagen y no puede contar 44
    #    velas. Con precio sí: "BOS bajista atravesando 7.720,67" es localizable.
    #    La lectura del eje está cacheada, así que no cuesta cuota.
    # 🔑 `ref=entrada`: EL DOL SE MIRA DESDE LA VELA EN LA QUE ÉL ENTRÓ, no
    #    desde el final del gráfico. Es la única referencia con la que la
    #    pregunta tiene sentido — *"¿qué liquidez quedaba sin tomar cuando
    #    apreté el botón?"*—, y además corta el futuro: `HG.dol` trabaja sobre
    #    la serie recortada ahí, así que ni un nivel ni un obstáculo posterior
    #    puede colarse. Juzgar una entrada con el gráfico de después es la forma
    #    más fácil de parecer brillante y no servirle de nada a nadie.
    #    Sin `--entrada` la referencia es la última vela, que es lo correcto
    #    cuando lo que se describe es el gráfico y no una decisión.
    # 🔑 VERBOSO CUANDO HAY QUE PEDIR LAS COLUMNAS. Pedírselas al modelo tarda
    #    MINUTOS por tira, y con `verboso=False` el programa se quedaba mudo
    #    todo ese rato: el dueño no podía distinguir "está trabajando" de "se
    #    colgó". Con el archivo ya hecho es instantáneo y no hace falta ruido.
    r = A2.analiza(imagen, prov=prov, modelo=modelo, cajas=cajas,
                   verboso=(cajas is None), ref=entrada, rango=rango, paso=paso,
                   nivel=nivel)
    firmes, marcados = A2.bloque(r['velas'], r['hechos'], r['escala'])
    total = len(r['velas'])

    def limpia(par):
        t = re.sub(r'vela (\d+) \(x=\d+\)',
                   lambda m: 'candle %s of %d (counting from the left)'
                             % (m.group(1), total), par[1])
        t = re.sub(r'la vela (\d+)', lambda m: 'candle %s' % m.group(1), t)
        return (par[0], t)

    firmes = [limpia(p) for p in firmes]
    marcados = [limpia(p) for p in marcados]
    # 🔴 LA LISTA DE "NO VERIFICADOS" NO ENTRA EN EL PROMPT. Medido en la
    # primera comparación real: se la dimos etiquetada como "menciónalos solo
    # como posibilidades, nunca como hecho", y el modelo cogió de ahí la vela
    # 79 —un FVG bajista— y la presentó como **BOS alcista confirmado**. Decirle
    # a un modelo de lenguaje "esto no te lo creas" y dárselo igual no funciona:
    # una vez dentro del contexto, lo usa. O es un hecho y entra, o no entra.
    # Los no verificados se siguen calculando y se devuelven aparte, para
    # seguir midiéndolos y para enseñárselos al DUEÑO — nunca al modelo.
    lineas = []
    if entrada is not None:
        # 🔴 LA VENTANA SE PARTE EN TRES, Y ESTE ES EL CAMBIO QUE CONVIERTE UNA
        # LISTA DE HECHOS EN UNA RESPUESTA A *POR QUÉ FALLÓ*.
        #
        # Qué pasaba antes, medido leyendo la salida real: la ventana era UNA
        # lista de la vela 141 a la 164 y el modelo escribió que el trade no
        # llegó a su objetivo por *"un OB bajista en la vela 156 y un FVG
        # bajista en la vela 159"*. El trader entró en la **149**. Le estaba
        # reprochando cosas que aparecieron SIETE VELAS DESPUÉS de apretar el
        # botón — hindsight con cara de análisis, que es la forma más rápida de
        # perder la confianza de alguien que sabe leer un gráfico.
        #
        # ⚠️ Y no bastó con ETIQUETAR los relojes dentro de cada línea (se probó
        #    esa misma mañana: "medido en la última vela" / "en ese momento").
        #    El modelo las junta igual. Etiquetar no es separar: hay que ponerlas
        #    en secciones distintas, con encabezados que digan qué se puede
        #    concluir de cada una.
        #
        # 🔑 EL CORTE SE HACE POR LA ÚLTIMA VELA QUE MENCIONA LA LÍNEA, no por
        #    la primera. Un FVG nacido en la 145 **e invalidado en la 149** no
        #    es "lo que veía antes de entrar": es lo que le pasó JUSTO al
        #    entrar, y en el caso real es la respuesta entera — su vela de
        #    entrada es la que rompió la zona alcista en la que se apoyaba.
        #    Con el corte por la primera vela, ese hecho caía en "contexto".
        fin = (salida if salida is not None else entrada) + DESPUES
        ini = entrada - ANTES
        antes, durante, despues = [], [], []
        # 🔴 (2026-12-06) LAS SECCIONES (1) Y (2) SE CALCULAN SOLO CON LAS
        #    VELAS HASTA LA ENTRADA — el gráfico tal como lo veía el trader. Antes
        #    salían del gráfico ENTERO y se colaba el futuro por tres puertas,
        #    las tres cazadas en `mnq_mobile`:
        #    · "estructura mixta, HH en la vela 32": confirmar ese giro exige
        #      las velas 33-35, posteriores a la entrada;
        #    · "HRL: 6 zonas en el camino (… FVG de la 33)": contadas en la
        #      ÚLTIMA vela, y la IA escribió que le estorbaban al entrar;
        #    · el FVG alcista grande de la 31, en el que ESTABA su entrada,
        #      salía solo en "después" (su línea acaba en la 36, donde murió):
        #      se perdía que al entrar estaba dentro y se estaba respetando.
        #    Ahora una zona que existía al entrar sale en (1) con su estado EN
        #    ESE MOMENTO, y en (3) con lo que le pasó después.
        o_v = r['ohlc'][:entrada + 1]
        h_v = A2.hechos(o_v, ref=entrada, rango=rango, nivel=nivel)
        f_v, m_v = A2.bloque(r['velas'][:entrada + 1], h_v, r['escala'])
        vistos = set()
        for _f, t in [limpia(p) for p in f_v + m_v]:
            vs = _velas_de(t)
            if not vs or not (ini <= min(vs) <= entrada or
                              ini <= max(vs) <= entrada):
                continue
            (antes if max(vs) < entrada else durante).append(t)
            vistos.add(t)
        for _f, t in firmes + marcados:
            vs = _velas_de(t)
            if not vs or t in vistos or max(vs) <= entrada:
                continue
            if ini <= min(vs) <= fin or ini <= max(vs) <= fin:
                despues.append(t)
        # 🔑 IFVG AL TICK (2026-12-06): si él dice que entró en un IFVG, el
        #    laboratorio lo busca en el gráfico tal como lo veía y dice si era
        #    IFVG, IFVG sin confirmar o FAKEOUT — y en (3), qué le pasó.
        if ifvg:
            hall, al, tras = ifvg_de_entrada(
                h_v.get('fvg', []), r['hechos'].get('fvg', []), entrada, ini,
                direccion)
            if not completo: print('   · IFVG de la entrada: %s' % (
                'no encontré ninguna ruptura de FVG entre la vela %d y la %d'
                % (ini, entrada) if hall is None else
                '%s en la vela %d (FVG %s de la vela %d)'
                % (hall[1], hall[0], hall[2]['tipo'], hall[2]['i'])))
            durante += al
            despues += tras
        antes = [_sin_camino_del_stop(t, direccion) for t in antes]
        durante = [_sin_camino_del_stop(t, direccion) for t in durante]
        despues = [_sin_camino_del_stop(t, direccion) for t in despues]
        for l in (antes, durante, despues):
            l.sort(key=_vela_de)
        lineas += [
            'THE TRADE. The trader ENTERED on candle %d%s. The facts around '
            'that trade are split into three groups on purpose, and the '
            'difference between them decides what you are allowed to '
            'conclude:' % (entrada, '' if salida is None
                           else ' and EXITED on candle %d' % salida), '',
            ] + _lado_del_trade(direccion) + [
            '(1) WHAT WAS ALREADY ON THE CHART BEFORE THEY ENTERED (candles %d '
            'to %d). This — and ONLY this — is what they could have used to '
            'make the decision. Any criticism of their entry has to come from '
            'here:' % (ini, entrada - 1)]
        lineas += ['  - ' + t for t in antes] or ['  - (nothing measured)']
        lineas += ['',
                   '(2) WHAT THEIR OWN ENTRY CANDLE (%d) DID. Read this '
                   'carefully: if their entry candle itself broke or '
                   'invalidated something, that is usually the answer to why '
                   'the trade failed:' % entrada]
        lineas += ['  - ' + t for t in durante] or ['  - (nothing measured)']
        lineas += ['',
                   '(3) WHAT HAPPENED AFTER THEY WERE ALREADY IN (candles %d '
                   'to %d). 🔴 They could NOT see any of this when they '
                   'entered. Use it to explain what killed the trade, NEVER to '
                   'say they should have known:' % (entrada + 1, fin)]
        lineas += ['  🔴 A ZONE (FVG or order block) ONLY INTERACTED WITH THE '
                   'TRADE IF THE PRICE TOUCHED IT after the entry — its line '
                   'says so (touched / respected / crossed / filled / '
                   'invalidated, with the candle). A zone the price NEVER '
                   'reached between the entry and the exit did NOT influence '
                   'the result: do NOT cite it as a cause, an obstacle or a '
                   'resistance that "may have" stopped the price.']
        lineas += ['  - ' + t for t in despues] or ['  - (nothing measured)']
        lineas += ['']
    lineas += ['ALL MEASURED FACTS, in order (verified, >=90%% accuracy):']
    lineas += ['  - ' + t for _f, t in firmes] or ['  - (none)']
    # 🔴 EL "NO SE SABE" VA ESCRITO, no se deja en blanco. Sin anclas el bloque
    #    sale sin premium/discount, y un hueco callado delante de una tabla de
    #    velas se rellena solo — es la misma lección que la ventana en tres:
    #    etiquetar no es separar, y el silencio no es una instrucción.
    if not rango:
        lineas += ['', A2.AVISO_SIN_RANGO]
    if completo:
        # 🔑 Este segundo bloque NO es la lista "sin verificar" que fracasó en
        #    la prueba C. Aquella no estaba medida y se pedía desconfianza.
        #    Estas líneas están medidas una por una y CADA UNA LLEVA SU TASA DE
        #    ACIERTO al lado: 83% no es "quizá", es un número del banco.
        lineas += ['', 'ALSO MEASURED, each with its measured hit rate. State '
                       'these as measurements, not certainties — if a line says '
                       '83%, say it looks like X rather than asserting X. The '
                       'same citation rule applies: quote them exactly, invent '
                       'nothing:']
        extra = [t for _f, t in marcados]
        if entrada is not None:
            # 🔴 (2026-12-06) Esta lista va con el gráfico ENTERO: sus HRL/LRL
            #    están "medidos en la última vela", o sea DESPUÉS del trade. La
            #    variante E sacaba de aquí "HRL en el camino hacia el objetivo"
            #    aunque las secciones del trade ya no lo traían.
            extra = [re.sub(_HRL_LINEA, '', _sin_camino_del_stop(t, direccion))
                     for t in extra]
        lineas += ['  - ' + t for t in extra] or ['  - (none)']
    return '\n'.join(lineas), r, marcados


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--imagen', required=True)
    # 🔑 OPCIONAL A PROPÓSITO (2026-10-17, a petición del dueño). Mandó su
    #    sexta captura SIN contarnos el trade —*"para ver qué logra detectar o
    #    analizar por sí solo"*— y es la prueba más limpia que se puede hacer:
    #    las variantes que fracasaron en la 1ª comparación real NO analizaban,
    #    le REPETÍAN al trader sus propias confluencias. Sin su texto delante,
    #    copiar es imposible. `mensaje_usuario` ya trataba `notas` vacías.
    ap.add_argument('--construccion',
                    help='archivo de texto con la construcción del trade')
    ap.add_argument('--columnas', help='@ruta de las columnas ya obtenidas; '
                                       'sin esto no se puede hacer la variante C')
    # 🔴 NINGUNO LLEVA YA EL CONTENIDO DE UN TRADE CONCRETO. Hasta el 17-oct
    #    `--confluencias` venía con "MSS, OTE 0.5 retracement, stacked bearish
    #    FVGs (1H, 15m, 5m), HTF bearish bias" — las confluencias del trade de
    #    SEPTIEMBRE, cableadas como valor por defecto. Así que la "prueba a
    #    ciegas" de su captura nueva **no fue a ciegas**: fue PEOR, porque a la
    #    IA se le entregó como cierta la tesis de otro trade de otro día, y
    #    escribió "el trader mencionó FVGs bajistas apilados en 1H, 15m y 5m"
    #    sobre un gráfico donde nadie dijo eso. Lo cazó el dueño leyendo la
    #    salida; el comando no lo delataba por ningún lado.
    # 🔑 Un valor por defecto que describe un caso concreto es una MENTIRA con
    #    apariencia de configuración: no se ve en el comando, no sale en la
    #    salida, y el modelo la trata como un hecho que le dio el trader.
    ap.add_argument('--instrumento')
    ap.add_argument('--direccion')
    ap.add_argument('--ifvg', action='store_true',
                    help='entró en un IFVG (si su texto dice "IFVG" se activa '
                         'solo)')
    ap.add_argument('--sesion')
    ap.add_argument('--resultado')
    ap.add_argument('--htf')
    ap.add_argument('--alineado')
    ap.add_argument('--approach')
    ap.add_argument('--confluencias')
    ap.add_argument('--idioma', default='Spanish')
    ap.add_argument('--modelo', metavar='PROVEEDOR:MODELO',
                    help='para leer el eje y que el bloque lleve PRECIOS')
    ap.add_argument('--solo', help='corre solo estas variantes, p.ej. C')
    ap.add_argument('--entrada', type=int,
                    help='número de vela donde entró el trader (lo da '
                         '`flechas.py`). Sin esto el modelo no sabe cuál de los '
                         'hechos es el de SU trade y comenta los primeros.')
    # ⚠️ `--salida` ya estaba cogido para el archivo de salida. La vela va como
    #    `--vela-salida`; el choque reventaba el programa al arrancar.
    ap.add_argument('--vela-salida', type=int, dest='vela_salida',
                    help='número de vela donde salió el trader')
    # 🔑 LA FLECHA SE SEÑALA EN PÍXELES, NO EN NÚMERO DE VELA. `flechas.py` da
    #    la x de cada flecha del gráfico, pero traducirla a número de vela
    #    exigía reconstruir la rejilla a mano. Con esto se le pasa la x y el
    #    programa busca a qué vela pertenece — que es lo que ya sabe hacer.
    #    ⚠️ `flechas.py` encuentra TODAS las manchas con forma de flecha (9 en
    #    la captura de octubre) y se equivoca al elegir cuál es la entrada, así
    #    que la x la confirma una persona mirando el gráfico.
    ap.add_argument('--entrada-x', type=int, dest='entrada_x',
                    help='x en píxeles de la flecha de ENTRADA; se traduce a '
                         'número de vela')
    ap.add_argument('--salida-x', type=int, dest='salida_x',
                    help='x en píxeles de la flecha de SALIDA')
    # 🔴 LAS DOS ANCLAS DE SU FIB, por número de vela (decisión del dueño,
    #    2026-09-17). SIN ESTO el bloque NO dice premium/discount/OTE: el rango
    #    operativo no es un hecho medible, es la elección del trader, y dos
    #    lecturas legítimas del mismo gráfico dan veredictos opuestos.
    ap.add_argument('--rango', metavar='BAJO,ALTO',
                    help='las dos velas donde EL TRADER ancló su fib, p.ej. '
                         '117,120 (mínimo de la primera, máximo de la '
                         'segunda). Sin esto no se afirma premium/discount.')
    # 🔴 MULETA DE LABORATORIO, no una solución: ver `A2.analiza`. El
    #    estimador del paso falla en 3 de las 6 capturas reales del dueño y eso
    #    tapa todo lo demás. Midiendo el paso por fuera (eje de tiempo, o
    #    contando velas) se puede probar el ANÁLISIS sin esperar a arreglarlo.
    # 🔴 EL NIVEL DE SU FIB EN EL QUE ENTRÓ (2026-12-06). Con `--rango`, el
    #    precio de entrada se calcula AL TICK desde sus anclas. Si no se pasa,
    #    se busca en su construcción ("entré en el nivel 0,5 de mi fib") y se
    #    IMPRIME lo que se leyó, para que se vea y se pueda corregir.
    ap.add_argument('--nivel', type=float,
                    help='nivel de su fib en el que entró, p.ej. 0.5 o 0.705')
    ap.add_argument('--paso', type=float,
                    help='px entre vela y vela, medidos a mano, para saltarse '
                         'al estimador (p.ej. 5.84). Muleta de laboratorio.')
    ap.add_argument('--sin-eje', action='store_true', dest='sin_eje',
                    help='corre aunque no se pueda leer el eje (prueba '
                         'DEGRADADA: sin precios)')
    ap.add_argument('--salida', default=os.path.join(RAIZ, 'out',
                                                     'comparativa.md'))
    a = ap.parse_args()

    sitio = del_sitio()
    notas = (io.open(a.construccion, encoding='utf-8').read().strip()
             if a.construccion else '')
    # 🔑 "NOT PROVIDED" EXPLÍCITO, nunca un relleno plausible. Vacío invita a
    #    inventar; el dato de otro trade miente con nuestra autoridad detrás.
    ND = 'NOT PROVIDED — the trader did not state this. Do NOT assume a value.'
    datos = {'instrument': a.instrumento or ND, 'direction': a.direccion or ND,
             'session': a.sesion or ND, 'result': a.resultado or ND,
             'htf': a.htf or ND, 'aligned': a.alineado or ND,
             'approach': a.approach or ND,
             'confluences': a.confluencias or ND, 'idioma': a.idioma}

    # Las flechas en píxeles → números de vela, antes de nada más.
    if a.entrada_x or a.salida_x:
        import analizador2 as _A2
        _cols = _A2._archivo_columnas(a.imagen)
        if not os.path.exists(_cols):
            raise SystemExit('🔴 --entrada-x necesita las columnas ya '
                             'obtenidas. Corre una vez sin ella primero.')
        _r0 = _A2.analiza(a.imagen, cajas=_A2.lee_columnas('@' + _cols),
                          verboso=False, paso=a.paso)

        def _vela_en(x):
            for i, c in enumerate(_r0['velas']):
                if c['x0'] - 2 <= x <= c['x1'] + 2:
                    return i
            return None
        if a.entrada_x:
            a.entrada = _vela_en(a.entrada_x)
            print('   flecha de entrada en x=%d → vela %s'
                  % (a.entrada_x, a.entrada))
        if a.salida_x:
            a.vela_salida = _vela_en(a.salida_x)
            print('   flecha de salida  en x=%d → vela %s'
                  % (a.salida_x, a.vela_salida))
        if a.entrada is None:
            raise SystemExit('🔴 ninguna vela cae en esa x. ¿Seguro que es la '
                             'flecha de entrada?')

    if not a.ifvg and notas and dice_ifvg(notas):
        a.ifvg = True
        print('   · su texto dice que entró en un IFVG: lo busco en el gráfico')
    if a.nivel is None and a.rango and notas:
        a.nivel = nivel_de_entrada(notas)
        if a.nivel is not None:
            print('   nivel de entrada leído de su construcción: %s de su fib'
                  % ('%g' % a.nivel).replace('.', ','))
    hechos_txt = None
    # 🔴 ANTES ERA `if a.columnas:` A SECAS, y sin archivo de columnas el
    #    programa se saltaba el bloque de hechos EN SILENCIO: las variantes C y
    #    E salían vacías y aun así imprimía "guardado en …" como si todo
    #    hubiera ido bien. Le pasó al dueño el 17-oct con su captura nueva.
    #    Es el mismo fallo que el guard de "sin eje" de veinte líneas más
    #    abajo, que ya existía — una prueba degradada que no se anuncia es peor
    #    que una que falla.
    if a.columnas or a.modelo:
        prov = modelo = None
        if a.modelo:
            prov, _, modelo = a.modelo.partition(':')
        rango = None
        if a.rango:
            try:
                rango = tuple(int(x) for x in a.rango.split(','))
                if len(rango) != 2:
                    raise ValueError
            except ValueError:
                raise SystemExit('--rango va como BAJO,ALTO (p.ej. 117,120)')
        hechos_txt, _r, _marcados = bloque_de_hechos(
            a.imagen, a.columnas, prov, modelo,
            entrada=a.entrada, salida=a.vela_salida, rango=rango,
            paso=a.paso, nivel=a.nivel, direccion=a.direccion,
            ifvg=a.ifvg)
        completo_txt, _r2, _m2 = bloque_de_hechos(
            a.imagen, a.columnas, prov, modelo, completo=True,
            entrada=a.entrada, salida=a.vela_salida, rango=rango,
            paso=a.paso, nivel=a.nivel, direccion=a.direccion,
            ifvg=a.ifvg)
        tabla_txt = tabla_ohlc(_r)
        # 🔴 SIN EJE, LA PRUEBA NO VALE Y HAY QUE PARAR. Corrió entera el
        #    08-sep con el modelo de Gemini retirado: el bloque salió sin
        #    precios, la tabla en unidades relativas, y las dos respuestas
        #    parecían un resultado legítimo. Una prueba degradada que no se
        #    anuncia es peor que una que falla.
        if not _r['escala']:
            print('\n🔴 SIN ESCALA DE PRECIOS — la prueba NO es válida y no se '
                  'lanza.\n   El bloque saldría con números de vela que el '
                  'modelo no puede situar\n   mirando la imagen, y la tabla en '
                  'unidades relativas.\n   Comprueba el modelo de Gemini: '
                  'python3 tools/cajas_ia.py --modelos gemini\n   (o pásale '
                  '--sin-eje si de verdad quieres correrla degradada).')
            if not a.sin_eje:
                raise SystemExit(1)
        print('[hechos] %d verificados · escala del eje: %s'
              % (hechos_txt.count('\n  - '),
                 'SÍ (con precios)' if _r['escala'] else
                 '🔴 NO — el bloque sale sin precios y la prueba pierde valor'))
        # 🔴 SE BUSCA UN PRECIO DE VERDAD, NO UNA PISTA. Este aviso saltaba con
        #    el eje leído y la línea de arriba diciendo "SÍ (con precios)" —
        #    dos mensajes seguidos que se contradicen, que es peor que no
        #    avisar: el que lo lee ya no sabe cuál creerse.
        #    Miraba `'en 7' not in texto`, un 7 metido a mano cuando las pruebas
        #    eran del MES (7.7xx); con el MNQ en 29.xxx no podía acertar nunca.
        #    Y miraba la SEGUNDA LÍNEA del bloque, que desde que la ventana va
        #    en tres secciones está en blanco.
        #    Ahora busca el formato que produce `_fmt` (29.594,64) en cualquier
        #    parte, que es lo único que significa "aquí hay precios".
        if not re.search(r'\d[\d.]*,\d{2}', hechos_txt):
            print('⚠️  El bloque sale SIN PRECIOS: ninguna línea trae una cifra. '
                  'Un número de vela el modelo no lo puede situar mirando la '
                  'imagen — la prueba pierde valor.')

    # 🔑 La frase que ancla el análisis. Va arriba del todo del mensaje.
    ENTRADA = [None]
    if a.entrada is not None:
        ENTRADA[0] = ('The trader ENTERED on candle %d%s. Everything you say '
                      'about their decision has to be about what was visible '
                      'AT AND BEFORE that candle; what happened after it is '
                      'the outcome, not the reason.'
                      % (a.entrada,
                         '' if a.vela_salida is None
                         else ' and EXITED on candle %d' % a.vela_salida))
        print('[trade] entrada en la vela %s · salida en la %s'
              % (a.entrada, a.vela_salida))

    crudo = open(a.imagen, 'rb').read()
    tipo = 'image/png' if a.imagen.lower().endswith('.png') else 'image/jpeg'
    crudo, tipo = sitio['normalize_chart_image'](crudo, tipo)
    b64 = base64.b64encode(crudo).decode('ascii')

    # 🔴 UNA SESIÓN SSH NO HEREDA LAS VARIABLES DE SUPERVISOR, y en producción
    #    la clave de OpenAI vive justo ahí, no en el entorno ni en el `.env`.
    #    Mirar solo `os.environ` hacía caer al respaldo de GitHub Models —cuyo
    #    host ni siquiera resuelve DNS en el VPS— y la corrida moría con un
    #    'Name or service not known' que parece un problema de red y no lo es.
    #    ⚠️ Está DOCUMENTADO en `agudeza_visual._clave`, con la advertencia de
    #    que este mismo error casi hace cambiar de modelo por nada. Se reutiliza
    #    ese buscador en vez de repetir la trampa: entorno → scalpel/.env →
    #    línea `environment=` del conf de supervisor.
    # 🔴 SI SE PIDIERON VARIANTES QUE NECESITAN EL BLOQUE Y NO HAY BLOQUE, SE
    #    PARA. Sin esto el programa corría entero, no imprimía ni una variante
    #    y terminaba con un "guardado en …" tranquilizador. Le pasó al dueño el
    #    17-oct: pidió `--solo C,E` sin `--columnas`, no salió NADA, y el
    #    programa no dijo por qué. Un silencio con cara de éxito es el peor
    #    resultado posible de una prueba.
    if a.solo and not hechos_txt:
        piden = set(x.strip().upper() for x in a.solo.split(','))
        if piden & set('CDEF'):
            raise SystemExit(
                '🔴 Las variantes %s necesitan el bloque de hechos y no se pudo '
                'construir.\n   Falta --columnas @ruta, o --modelo para que se '
                'las pida al modelo.' % ','.join(sorted(piden & set('CDEF'))))

    import importlib.util
    _sp = importlib.util.spec_from_file_location(
        'ag', os.path.join(RAIZ, 'tools', 'agudeza_visual.py'))
    _ag = importlib.util.module_from_spec(_sp)
    _sp.loader.exec_module(_ag)
    from openai import OpenAI
    try:
        clave = _ag._clave('openai')
    except SystemExit:
        clave = ''
    if clave:
        cliente, backend = OpenAI(api_key=clave), 'openai'
    else:
        cliente = OpenAI(base_url='https://models.inference.ai.azure.com',
                         api_key=_ag._clave('github'))
        backend = 'github'
    # nunca la clave: solo qué backend salió
    print('[IA] backend=%s modelo=%s' % (backend, sitio['MODEL']))
    if backend != 'openai':
        print('⚠️  Sin OPENAI_API_KEY se usa GitHub Models, que en este VPS no '
              'resuelve. Si esto falla, no es la prueba: es la clave.')

    variantes = [('A', 'como corre hoy', False, None),
                 ('B', 'con la cláusula de verificación ENCENDIDA', True, None)]
    # D = C corregido: solo hechos verificados y prohibido inventar referencias
    if hechos_txt:
        variantes.append(('C', 'con el BLOQUE DE HECHOS medido', False,
                          hechos_txt))
        variantes.append(('D', 'hechos verificados + cláusula + prohibido '
                               'inventar referencias', True, hechos_txt))
    if hechos_txt:
        variantes.append(('E', 'TODO: bloque completo con sus tasas + la tabla '
                               'de velas medidas + cláusula', True,
                          completo_txt, tabla_txt))
        # 🔴 F ES LA PRUEBA LIMPIA, y existe por una objeción del dueño que era
        #    correcta: en E le damos la tabla PERO TAMBIÉN nuestras líneas de
        #    acumulación, liquidez y manipulación ya calculadas. Si entonces
        #    nombra la acumulación, no prueba que sepa deducirla: prueba que
        #    sabe copiar. Textualmente: «a mí me interesa que la IA sepa deducir
        #    cuándo hay acumulación, en dónde y cuándo no».
        #    F le da SOLO la tabla de velas medidas. Cero hechos, cero pistas,
        #    ni una palabra sobre acumulación. Lo que diga, lo dedujo él.
        #    ⚠️ Y sirve en las dos direcciones: si en F inventa una acumulación
        #    donde no la hay, eso también se ve — que es la otra mitad de lo
        #    que pidió, "y cuándo no".
        variantes.append(('F', 'SOLO la tabla de velas medidas: ¿lo deduce '
                               'sin que se lo digamos?', True, None, tabla_txt))
    variantes = [(v + (None,))[:5] for v in variantes]
    if a.solo:
        quiero = set(a.solo.upper().replace(',', ' ').split())
        variantes = [v for v in variantes if v[0] in quiero]

    salida = ['# Comparativa del analizador — %s\n' % os.path.basename(a.imagen)]
    if hechos_txt:
        salida += ['## Bloque de hechos que se le entrega en C\n',
                   '```\n%s\n```\n' % hechos_txt]
    for letra, titulo, verificar, hechos, tabla in variantes:
        sitio['ANALYZE_VERIFY_CLAIMS'] = verificar
        sistema = sitio['build_system_prompt'](a.approach)
        usuario = mensaje_usuario(datos, notas, hechos, tabla, ENTRADA[0])
        print('\n─── %s · %s ───' % (letra, titulo))
        r = cliente.chat.completions.create(
            model=sitio['MODEL'],
            messages=[{'role': 'system', 'content': sistema},
                      {'role': 'user', 'content': [
                          {'type': 'text', 'text': usuario},
                          {'type': 'image_url', 'image_url': {
                              'url': 'data:%s;base64,%s' % (tipo, b64),
                              'detail': sitio['ANALYZE_IMG_DETAIL']}}]}],
            max_tokens=900, temperature=0.3)
        txt = r.choices[0].message.content
        print(txt)
        salida.append('\n## %s · %s\n\n%s\n' % (letra, titulo, txt))
        # 🔑 AUDITORÍA AUTOMÁTICA: ¿citó alguna vela que no estaba en la lista?
        # Es la comprobación que a mano se me pasó la primera vez.
        if hechos and letra in ('C', 'D', 'E'):
            dados = set(re.findall(r'candle (\d+)', hechos))
            citados = set(re.findall(r'vela[s]? (\d+)', txt))
            inventados = sorted(citados - dados, key=int)
            print('   [auditoría] velas citadas que NO estaban en el bloque: %s'
                  % (', '.join(inventados) if inventados else 'ninguna ✅'))
            salida.append('\n> auditoría — velas inventadas: %s\n'
                          % (', '.join(inventados) if inventados else 'ninguna'))

    carpeta = os.path.dirname(a.salida)
    if carpeta and not os.path.isdir(carpeta):
        os.makedirs(carpeta)
    io.open(a.salida, 'w', encoding='utf-8').write('\n'.join(salida))
    print('\nguardado en %s' % a.salida)


if __name__ == '__main__':
    main()
