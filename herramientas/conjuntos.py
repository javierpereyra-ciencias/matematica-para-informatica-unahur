"""Operaciones con conjuntos, simplificaciones comprobadas y diagramas de Venn.

Escritura: ∪ unión, ∩ intersección, − diferencia, ^c complemento, ∅ vacío, U universal.
"""
import re
from itertools import product
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def evaluar(e, env):
    """Calcula una expresión. env: letra → conjunto; tiene que incluir U. Sin paréntesis no deja mezclar operaciones."""
    t = re.findall(r'\^c|[A-Z∪∩−∅()\[\]]', e); i = 0
    assert ''.join(t) == e.replace(' ', ''), e

    def atomo():
        nonlocal i
        x = t[i]; i += 1
        if x in '([':
            r = expr(); assert t[i] == {'(': ')', '[': ']'}[x], e; i += 1
        else: r = set() if x == '∅' else set(env[x])
        while i < len(t) and t[i] == '^c': r = set(env['U']) - r; i += 1
        return r

    def expr():
        nonlocal i
        r, op = atomo(), None
        while i < len(t) and t[i] in '∪∩−':
            assert op is None or (op == t[i] and op != '−'), 'faltan paréntesis: ' + e
            op = t[i]; i += 1; b = atomo()
            r = r | b if op == '∪' else r & b if op == '∩' else r - b
        return r

    r = expr(); assert i == len(t), e
    return r


def zonas(n): return list(product((True, False), repeat=n))


def generales(n=3):
    """Conjuntos que ocupan todas las zonas posibles del diagrama: si una igualdad vale acá, vale siempre."""
    z = zonas(n)
    return {'U': set(z), **{'ABC'[k]: {x for x in z if x[k]} for k in range(n)}}


def iguales(a, b): return evaluar(a, generales()) == evaluar(b, generales())


def cadena(inicio, *pasos):
    """Igualdades encadenadas con la ley de cada paso. Se detiene si un paso no es igual al anterior."""
    r = [f'${inicio}$']; previo = inicio
    for e, ley in pasos:
        assert iguales(previo, e), (previo, e)
        # GitHub no dibuja una fórmula al final de la cursiva: va afuera.
        r.append(f'$= {e}$ · ' + re.sub(r' (\$[^$]+\$)\*$', r'* \1', f'*{ley}*')); previo = e
    return '\n\n'.join(r)


LINEA, AZUL, RELLENO = '#1f2937', '#1d4ed8', '#bfdbfe'
FORMA = {
    1: dict(c=[(0, 0)], r=1, x=2, y=(-1.4, 1.6), nombre=[(-.95, 1.15)], zona={(1,): (0, 0), (0,): (1.45, -1)}),
    2: dict(c=[(-.6, 0), (.6, 0)], r=1, x=2, y=(-1.4, 1.6), nombre=[(-1, 1.22), (1, 1.22)],
            zona={(1, 0): (-1, 0), (0, 1): (1, 0), (1, 1): (0, 0), (0, 0): (1.6, -1.12)}),
    3: dict(c=[(-.55, .4), (.55, .4), (0, -.5)], r=.95, x=2, y=(-1.95, 1.8), nombre=[(-.9, 1.52), (.9, 1.52), (0, -1.68)],
            zona={(1, 0, 0): (-.95, .68), (0, 1, 0): (.95, .68), (0, 0, 1): (0, -.98), (1, 1, 0): (0, .82), (1, 0, 1): (-.55, -.17),
                  (0, 1, 1): (.55, -.17), (1, 1, 1): (0, .1), (0, 0, 0): (1.6, -1.5)}),
}


def venn(archivo, nombres, sombra=None, dentro=None, env=None):
    """Diagrama de 1, 2 o 3 conjuntos. sombra: expresión con A, B, C. dentro: zona → texto; env: conjuntos para ubicar sus elementos."""
    n = len(nombres); f = FORMA[n]; X, Y = f['x'], f['y']
    fig, ax = plt.subplots(figsize=(2 * X * 1.05, (Y[1] - Y[0]) * 1.05))
    if sombra:
        marcadas = evaluar(sombra, generales(n))
        gx, gy = np.meshgrid(np.linspace(-X, X, 1400), np.linspace(*Y, 1400))
        d = [(gx - x) ** 2 + (gy - y) ** 2 < f['r'] ** 2 for x, y in f['c']]
        m = np.zeros(gx.shape, bool)
        for z in marcadas: m |= np.logical_and.reduce([a if v else ~a for a, v in zip(d, z)])
        ax.contourf(gx, gy, m, levels=[.5, 1.5], colors=[RELLENO])
    ax.add_patch(plt.Rectangle((-X, Y[0]), 2 * X, Y[1] - Y[0], fill=False, ec=LINEA, lw=2.4))
    for c in f['c']: ax.add_patch(plt.Circle(c, f['r'], fill=False, ec=LINEA, lw=2))
    for p, t in zip(f['nombre'], nombres): ax.text(*p, t, ha='center', va='center', fontsize=15, color=AZUL)
    ax.text(-X + .13, Y[1] - .2, 'U', ha='center', va='center', fontsize=13, color=LINEA)
    if env:
        dentro = {}
        for e in sorted(env['U']):
            dentro.setdefault(tuple(e in env[k] for k in nombres), []).append(str(e))
        # Los de afuera van en una sola línea, abajo a la derecha.
        dentro = {z: ', '.join(v) if not any(z) else '\n'.join(', '.join(v[i:i + 2]) for i in range(0, len(v), 2)) for z, v in dentro.items()}
    for z, t in (dentro or {}).items():
        fuera = not any(z)
        x, y = (X - .12, Y[0] + .19) if fuera else f['zona'][tuple(map(int, z))]
        ax.text(x, y, t, ha='right' if fuera else 'center', va='center', fontsize=15, color=LINEA)
    ax.set_xlim(-X - .04, X + .04); ax.set_ylim(Y[0] - .04, Y[1] + .04); ax.set_aspect('equal'); ax.axis('off')
    archivo.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(archivo, dpi=130, bbox_inches='tight', pad_inches=.05, facecolor='white', metadata={'Software': None}); plt.close(fig)
