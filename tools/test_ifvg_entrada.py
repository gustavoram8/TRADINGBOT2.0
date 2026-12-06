"""IFVG en la entrada del trade (regla del dueño, 2026-12-06).

Un IFVG es la ruptura de un FVG; si la vela siguiente vuelve a cerrar
dentro, es FAKEOUT. El laboratorio lo dice AL TICK, sin mirar el futuro."""
import sys
import analizador_lab as L

fallos = 0


def caso(n, c):
    global fallos
    print(('  ✅ ' if c else '  ❌ ') + n)
    fallos += not c


def f(**k):
    return dict(dict(i=3, tipo='bajista', fakeouts=[], invertido_en=None,
                     sin_confirmar=False), **k)


h, a, d = L.ifvg_de_entrada([f(invertido_en=8)], [f(invertido_en=8)], 10, 2, 'long')
caso('ruptura en la 8 y la 9 no volvió: IFVG confirmado al entrar',
     h[1] == 'ifvg' and 'confirmado' in a[0] and not d)
h, a, d = L.ifvg_de_entrada([f(invertido_en=10, sin_confirmar=True)],
                            [f(fakeouts=[10])], 10, 2, 'long')
caso('ruptura en su vela de entrada: sin confirmar, y DESPUÉS fakeout',
     h[1] == 'pendiente' and 'FAKEOUT' in d[0])
h, a, d = L.ifvg_de_entrada([f(invertido_en=10, sin_confirmar=True)],
                            [f(invertido_en=10)], 10, 2, 'long')
caso('ruptura en su vela de entrada que luego aguantó', 'HELD' in d[0])
h, a, d = L.ifvg_de_entrada([f(fakeouts=[7])], [f(fakeouts=[7])], 10, 2, 'long')
caso('el "IFVG" ya era fakeout antes de entrar', h[1] == 'fakeout')
h, a, d = L.ifvg_de_entrada([f(invertido_en=8)], [f(invertido_en=8)], 10, 2, 'short')
caso('un FVG bajista roto no es el IFVG de un SHORT', h is None)
caso('lee "iFVG" en su texto y no confunde con "FVG"',
     L.dice_ifvg('entré en el iFVG de 5m') and not L.dice_ifvg('entré en el FVG'))
print('\n%s' % ('OK' if not fallos else '%d FALLOS' % fallos))
sys.exit(1 if fallos else 0)
