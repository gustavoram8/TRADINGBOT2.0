# -*- coding: utf-8 -*-
"""De píxel a PRECIO: leer el eje y ajustar la escala, tolerando lecturas malas.

    # en el VPS (necesita la clave):
    python3 tools/eje_precio.py --imagen docs/capturas_prueba/mnq_5m_zoom.png \\
        --modelo gemini:gemini-flash-latest
    # sin red, con etiquetas ya leídas:
    python3 tools/eje_precio.py --etiquetas 257:7676,489:7648

🔴 NO TOCA EL ANALIZADOR. Vive en tools/, no lo importa la app.

═══ POR QUÉ HACE FALTA ═══
La cadena ya dice *"cerró por debajo del nivel"* comparando píxeles, y para eso
no hace falta ningún precio. Pero para **enseñárselo a un cliente** hay que
poder escribir *"perforó 29.428,50"*, y eso exige la escala.

═══ POR QUÉ NO BASTA CON LEER DOS ETIQUETAS ═══
🔴 Un solo dígito mal leído destruye la escala entera, en silencio. Leer
`29.550` como `29.556` mueve todos los precios del gráfico y nadie se entera:
el resultado sigue pareciendo un número razonable. Y es un fallo que pasa: es
OCR sobre texto pequeño.

🔑 **EL SEGURO ES LA REDUNDANCIA, NO LA CONFIANZA.** Un eje de precios tiene
muchas etiquetas y todas caen sobre la MISMA recta: si a un precio le
corresponde una altura, a los demás les corresponde la suya con el mismo factor.
Así que se prueban todos los pares posibles, cada par propone una recta, y gana
**la recta que más etiquetas confirma**. Una lectura mala no tiene con quién
ponerse de acuerdo y se queda sola. Con seis etiquetas y una mala, el consenso
lo forman las cinco buenas.

⚠️ Se exige un mínimo de etiquetas de acuerdo (`MIN_ACUERDO`). Si no se llega,
**se devuelve None y el analizador habla sin precios**, que es lo correcto:
mejor decir "cerró por debajo del nivel" que inventarse una cifra.
"""
from __future__ import print_function

import argparse
import os
import re
import sys

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'tools'))

# Cuánto puede desviarse una etiqueta de la recta para contar como de acuerdo.
TOLERANCIA_PX = 2.0
# Etiquetas que tienen que confirmar la recta para darla por buena.
# 🔴 Y ADEMÁS UNA FRACCIÓN. Con un mínimo absoluto de 3 se aceptó una escala
# con **4 apoyos de 31 etiquetas**: cuatro lecturas cualesquiera casi siempre
# se pueden alinear por casualidad, así que ese "consenso" no valía nada y la
# escala salió mal sin que nada chillara. En una lectura sana la mayoría cae en
# la recta — sobre la captura del MNQ fueron 22 de 26.
MIN_ACUERDO = 3
FRACCION_ACUERDO = 0.40
# Píxeles de margen a la IZQUIERDA del eje al recortarlo, para no cortar dígitos.
MARGEN_EJE = 60
# Ancho máximo de la tira del eje. Un eje de precios mide 50-90 px; más que
# esto es gráfico colándose.
ANCHO_EJE = 200
# Filas mínimas para que una banda de tinta cuente como etiqueta.
ALTO_ETIQUETA = 5
# Alto máximo de cada trozo que se le manda al modelo, en veces su ancho. Una
# tira de proporción 7:1 le descoloca las coordenadas; a 3:1 ya no.
PROPORCION = 3.0


def ajusta(etiquetas):
    """`etiquetas` = [(y_px, precio)] → (precio_por_px, precio_en_y0, apoyos).

    Devuelve None si no hay consenso suficiente."""
    pts = [(float(y), float(p)) for y, p in etiquetas]
    if len(pts) < MIN_ACUERDO:
        return None
    mejor = None
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (y1, p1), (y2, p2) = pts[i], pts[j]
            if abs(y1 - y2) < 1e-6 or abs(p1 - p2) < 1e-9:
                continue
            m = (p2 - p1) / (y2 - y1)          # precio por píxel (negativo)
            b = p1 - m * y1
            # cuántas etiquetas caen sobre esa recta, medido EN PÍXELES
            apoyos = [(y, p) for (y, p) in pts
                      if abs((p - b) / m - y) <= TOLERANCIA_PX]
            if mejor is None or len(apoyos) > len(mejor[2]):
                mejor = (m, b, apoyos)
    minimo = max(MIN_ACUERDO, int(round(FRACCION_ACUERDO * len(pts))))
    if mejor is None or len(mejor[2]) < minimo:
        return None
    # refinado por mínimos cuadrados SOLO con los que están de acuerdo
    ys = [y for y, _ in mejor[2]]
    ps = [p for _, p in mejor[2]]
    n = len(ys)
    my = sum(ys) / n
    mp = sum(ps) / n
    sxy = sum((y - my) * (p - mp) for y, p in zip(ys, ps))
    sxx = sum((y - my) ** 2 for y in ys)
    if abs(sxx) < 1e-9:
        return None
    m = sxy / sxx
    b = mp - m * my
    return {'por_px': m, 'base': b, 'apoyos': len(mejor[2]),
            'total': len(pts),
            'precio': (lambda y: m * y + b)}


def _numero(txt):
    """'29.550,75' o '29,550.75' o '7676' → float. None si no es un precio."""
    t = txt.strip().replace(' ', '')
    if not re.match(r'^[\d.,]+$', t) or not re.search(r'\d', t):
        return None
    # el ÚLTIMO separador con 1-2 dígitos detrás es el decimal
    m = re.search(r'[.,](\d{1,2})$', t)
    if m:
        ent = re.sub(r'[.,]', '', t[:m.start()])
        return float('%s.%s' % (ent, m.group(1))) if ent else None
    ent = re.sub(r'[.,]', '', t)
    return float(ent) if ent else None


def _numero_en_contexto(lab, todas):
    """Como `_numero`, pero sabiendo cómo están escritas las DEMÁS etiquetas
    del mismo eje.

    🔴 (2026-12-06, `mnq_mobile.jpg`) En el móvil la barra de herramientas de
    TradingView TAPA la mitad derecha del eje: "27,760.00" se ve "27,76". Leída
    sola, "27,76" es un decimal (27,76) y el eje sale con dos grupos de
    números incompatibles — 27.800 y 27,76 — sin consenso. Y el peligro de
    verdad: el grupo de "27,xx" es coherente ENTRE SÍ, así que en otra captura
    podía ganar y dar una escala falsa EN SILENCIO.
    🔑 Si en el mismo eje hay etiquetas COMPLETAS con separador de miles
    ("27,800.00") y esta usa ese mismo separador seguido de solo dos cifras,
    es una etiqueta CORTADA: 27,76 → 27.760. El consenso decide después si
    cuadra (medido: 10 de 21 de acuerdo, antes 0)."""
    m = re.match(r'^(\d{1,3})([.,])(\d{2})$', lab.strip())
    if m:
        miles = set()
        for t in todas:
            c = re.match(r'^\d{1,3}([.,])\d{3}([.,])\d{1,2}$', t.strip())
            if c and c.group(1) != c.group(2):
                miles.add(c.group(1))
        if m.group(2) in miles:
            return float(int(m.group(1)) * 1000 + int(m.group(3)) * 10)
    return _numero(lab)


def _pide():
    return ('En esta imagen hay un eje de precios vertical. Devuelve SOLO un '
            'array JSON con TODAS las etiquetas numéricas del eje, sin '
            'inventarte ninguna. Cada elemento: '
            '{"box_2d": [ymin, xmin, ymax, xmax], "label": "el número tal cual '
            'aparece"} con las coordenadas normalizadas de 0 a 1000.')


def bandas_del_eje(a, x0, x1):
    """Las ALTURAS de cada etiqueta del eje, medidas en píxeles.

    🔴 POR QUÉ NO SE LE PIDEN AL MODELO (medido 2026-09-05). Se le mandó la tira
    del eje y devolvió los 26 números **bien leídos** pero **mal situados**: dijo
    que 29.428,50 estaba en y=673 cuando esa etiqueta es la línea de BE, que se
    mide en la imagen en **y=496**. 177 px de error. La tira es de 348×2625 y con
    una proporción tan extrema su sentido del espacio se descompone.

    🔑 El reparto correcto es el mismo de siempre: **el modelo pone los dígitos,
    los píxeles ponen la posición.** Una etiqueta del eje es una banda de filas
    que se apartan del fondo, y eso se mide sin ambigüedad.

    ⚠️ Solo se miran las columnas del eje, NO las del gráfico: metiendo velas en
    la cuenta, todas las filas dan positivo y salen dos bandas gigantes en vez de
    veinticinco."""
    tira = a[:, x0:x1]
    H = tira.shape[0]
    pl = tira[:, :, 0] * 65536 + tira[:, :, 1] * 256 + tira[:, :, 2]
    filas = np.zeros(H, int)
    for y in range(H):
        v, c = np.unique(pl[y], return_counts=True)
        filas[y] = int((pl[y] != v[c.argmax()]).sum())
    umbral = max(3, int(0.12 * tira.shape[1]))
    marca = filas > umbral
    out, y = [], 0
    while y < H:
        if marca[y]:
            i = y
            while y < H and marca[y]:
                y += 1
            if y - i >= ALTO_ETIQUETA:
                out.append((i + y - 1) / 2.0)
        else:
            y += 1
    return out


def bandas_mejor_franja(a, x0, x1, ancho=60, paso=10):
    """Las alturas de las etiquetas, buscando la FRANJA de columnas donde
    mejor se ven: la que da más bandas.

    🔴 POR QUÉ (2026-12-06, `mnq_mobile.jpg`, captura de MÓVIL). La franja fija
    de la derecha del eje cayó DEBAJO de la barra de herramientas de
    TradingView, que en el móvil tapa medio eje: salieron 7 "etiquetas" (los
    iconos) donde hay más de 20, y las lecturas se pegaron todas a dos
    alturas. Medido: en la franja 744-804 salen las 20 etiquetas reales, a su
    altura (212 = 27,800 · 1280 = 27,320 · 1549 = 27,200 …); en 878-924, los
    iconos. Solo se usa en el segundo intento (`escala_del_eje`)."""
    mejor = []
    for xa in range(x0, max(x0 + 1, x1 - ancho + 1), paso):
        b = bandas_del_eje(a, xa, min(x1, xa + ancho))
        if len(b) > len(mejor):
            mejor = b
    return mejor


def _tira_del_eje(ruta, destino, escala=3, ancho=False):
    """Recorta SOLO la franja del eje de precios y la amplía.

    🔴 DOS RAZONES, las dos aprendidas a golpes:
    (a) Las etiquetas viven en una tira de ~56 px a la derecha de un gráfico de
        1816. Mandar la imagen entera las deja en migajas — es la misma regla de
        las 8 milésimas que ya nos mordió con las velas, aplicada al texto.
    (b) El borde del panel de velas no se adivina: lo da `recorta_grafico`, que
        encuentra dónde deja de latir la periodicidad. A la derecha de ahí está
        el eje.
    Se amplía ×3 porque el OCR de un modelo mejora con el tamaño, y ampliar no
    inventa información: solo deja de tirarla."""
    import importlib.util
    from PIL import Image
    spec = importlib.util.spec_from_file_location(
        'rg', os.path.join(RAIZ, 'tools', 'recorta_grafico.py'))
    rg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rg)
    im = Image.open(ruta).convert('RGB')
    W, H = im.size
    p = rg.panel(ruta)
    x0 = p['x1'] if p else int(W * 0.90)
    if W - x0 < 24:                      # el panel se comió el eje
        x0 = max(0, W - int(W * 0.08))
    # 🔴 MARGEN A LA IZQUIERDA, Y NO ES COSMÉTICO. Sin él el recorte empezaba
    # justo en el borde del panel y **cortaba el primer dígito**: 29.560,00
    # llegaba como 9.560,00. Y ese fallo el consenso NO lo caza, porque a TODAS
    # las etiquetas les falta el mismo dígito, así que concuerdan entre sí: la
    # pendiente sale bien y el precio sale desplazado 20.000 puntos, en
    # silencio. Es el único fallo de este método que no se detecta solo.
    # 🔴 Y NO MÁS ANCHA DE LA CUENTA. El margen se calculaba en proporción a lo
    # que quedaba a la derecha del panel, y eso explota cuando el panel se pasa
    # (se eligió que se pasara a propósito, ver recorta_grafico): en la captura
    # del OTE el panel acaba en 1120 sobre una imagen de 1817, así que la "tira
    # del eje" salía de 1254 px — media pantalla de gráfico. El modelo leyó 31
    # "etiquetas", la mayoría basura del propio gráfico, y la escala se fue.
    # Un eje de precios mide 50-90 px: la tira nunca necesita más de ANCHO_EJE.
    x0 = max(x0 - MARGEN_EJE, W - ANCHO_EJE)
    # 🔴 SEGUNDO INTENTO (`ancho`): el panel se pasó y el recorte cortó los
    #    primeros dígitos. En `mnq_mobile.jpg` el panel "acababa" en 880 y las
    #    etiquetas empiezan en 767: "27,800.00" llegó como "800.00" a TODAS.
    #    Se recorta la franja entera de ANCHO_EJE, sin fiarse del panel.
    if ancho:
        x0 = W - ANCHO_EJE
    x0 = max(0, min(x0, W - 24))
    tira = im.crop((x0, 0, W, H))
    tira = tira.resize((tira.width * escala, tira.height * escala), Image.LANCZOS)
    tira.save(destino)
    return x0, H


def escala_del_eje(prov, modelo, ruta):
    """(escala, etiquetas): primero la lectura de siempre y, SOLO si no hay
    consenso, un segundo intento con el recorte ancho y las bandas buscadas
    por franjas. Lo que ya funcionaba (capturas de computadora) no cambia:
    el segundo intento no se llama si el primero sale bien."""
    et, _ = lee(prov, modelo, ruta)
    r = ajusta(et)
    if r:
        return r, et
    et2, _ = lee(prov, modelo, ruta, ancho=True)
    r2 = ajusta(et2)
    if r2:
        print('   eje: el primer recorte no dio consenso; con el recorte '
              'ancho, %d de %d etiquetas de acuerdo' % (r2['apoyos'],
                                                        r2['total']))
        return r2, et2
    return None, et


def lee(prov, modelo, ruta, escala=3, ancho=False):
    """Etiquetas del eje: los dígitos los pone el modelo, la altura los píxeles.

    🔴 Y SE MANDA POR TROZOS. Con la tira entera (proporción 7:1) el modelo
    situó 29.428,50 a 177 px de donde está. Partida en trozos de proporción 3:1
    el error cae a unos pocos píxeles, y con eso basta: solo hace falta que cada
    lectura quede MÁS CERCA de su banda que de la vecina, porque después se
    ENGANCHA a la banda medida en píxeles y la altura pasa a ser exacta."""
    import importlib.util
    from PIL import Image
    spec = importlib.util.spec_from_file_location(
        'ci', os.path.join(RAIZ, 'tools', 'cajas_ia.py'))
    ci = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ci)
    carpeta = os.path.join(RAIZ, 'out', 'lee_grafico')
    if not os.path.isdir(carpeta):
        os.makedirs(carpeta)
    destino = os.path.join(carpeta, '_eje%s.png' % ('_ancho' if ancho else ''))
    x0, H = _tira_del_eje(ruta, destino, escala, ancho=ancho)

    a = np.asarray(Image.open(ruta).convert('RGB')).astype(int)
    W = a.shape[1]
    # las bandas se miden SOLO en las columnas del eje, sin el gráfico
    if ancho:
        bandas = bandas_mejor_franja(a, x0, W)
    else:
        bandas = bandas_del_eje(a, max(x0, W - int((W - x0) * 0.45)), W)
    tira = Image.open(destino)
    alto_trozo = int(PROPORCION * tira.width)
    trozos = max(1, int(round(tira.height / float(alto_trozo))))
    alto_trozo = int(np.ceil(tira.height / float(trozos)))

    crudo, brutas = [], []
    for k in range(trozos):
        t0, t1 = k * alto_trozo, min(tira.height, (k + 1) * alto_trozo)
        parte = os.path.join(carpeta, '_eje%s_%d.png'
                             % ('_ancho' if ancho else '', k))
        tira.crop((0, t0, tira.width, t1)).save(parte)
        txt = ci._pregunta(prov, modelo, ci._clave(prov), parte,
                           pregunta=_pide())
        crudo.append(txt)
        for m in re.finditer(
                r'"box_2d"\s*:\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*'
                r'(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\]\s*,\s*"label"\s*:\s*"([^"]*)"',
                txt):
            # y del trozo → y de la tira → y de la imagen original
            ym, _xm, yM, _xM, lab = m.groups()
            y = (float(ym) + float(yM)) / 2.0 / 1000.0 * (t1 - t0) + t0
            brutas.append((y / float(escala), lab))
    brutas = [(y, p) for y, p in
              ((y, _numero_en_contexto(lab, [l for _y, l in brutas]))
               for y, lab in brutas) if p is not None]

    # 🔑 ENGANCHE: cada lectura se lleva a la banda medida más cercana. Si no
    # hay ninguna cerca, la lectura se descarta — es texto que no era del eje.
    if not bandas:
        return brutas, '\n'.join(crudo)
    tol = max(6.0, np.median(np.diff(sorted(bandas))) / 2.0) if len(bandas) > 1 else 12.0
    out = []
    for y, precio in brutas:
        b = min(bandas, key=lambda v: abs(v - y))
        if abs(b - y) <= tol:
            out.append((b, precio))
    return out, '\n'.join(crudo)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--imagen')
    ap.add_argument('--modelo', metavar='PROVEEDOR:MODELO')
    ap.add_argument('--etiquetas', help='y:precio,y:precio,... ya leídas')
    a = ap.parse_args()
    if a.etiquetas:
        et = []
        for p in a.etiquetas.split(','):
            y, _, pr = p.partition(':')
            et.append((float(y), _numero(pr)))
    else:
        if not (a.imagen and a.modelo):
            raise SystemExit('hace falta --etiquetas, o --imagen y --modelo.')
        prov, _, modelo = a.modelo.partition(':')
        _r, et = escala_del_eje(prov, modelo, a.imagen)
        crudo = ''
        print('%d etiquetas leídas' % len(et))
        for y, p in sorted(et):
            print('   y=%7.1f  →  %s' % (y, p))
        if not et:
            print(crudo[:500])
    r = ajusta(et)
    if not r:
        print('\n🔴 SIN CONSENSO: no se puede fijar la escala. El analizador '
              'debe hablar SIN precios en vez de inventarse uno.')
        sys.exit(1)
    print('\n✅ escala: %.4f por píxel · %d de %d etiquetas de acuerdo'
          % (r['por_px'], r['apoyos'], r['total']))
    if r['apoyos'] < r['total']:
        print('   ⚠️ %d etiqueta(s) descartada(s) por no caer en la recta — '
              'eso es OCR fallando, y es justo lo que este método absorbe.'
              % (r['total'] - r['apoyos']))
