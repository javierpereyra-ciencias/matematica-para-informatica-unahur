"""Fórmulas lógicas: lectura, tablas de verdad, simplificaciones, deducciones y circuitos.

Escritura: ~ negación, & y, | o, ^ o excluyente, > implicación, = doble implicación, T y F constantes.
Cada función comprueba con todas las combinaciones de V y F; si algo no cierra, el programa se detiene.
"""
import re
from itertools import product
from pathlib import Path

TEX = {'&': r'\land', '|': r'\lor', '^': r'\veebar', '>': r'\to', '=': r'\leftrightarrow'}
UNI = {'&': '∧', '|': '∨', '^': '⊻', '>': '→', '=': '↔'}


def leer(t):
    """Devuelve la fórmula como árbol. Los paréntesis escritos se conservan."""
    s = re.findall(r'[A-Za-z]|[~&|^>=()]', t); i = 0

    def nivel(signos, abajo):
        nonlocal i
        partes = [abajo()]; op = None
        while i < len(s) and s[i] in signos:
            assert op in (None, s[i]), f'faltan paréntesis en {t}'
            op = s[i]; i += 1; partes.append(abajo())
        assert op not in ('>', '=') or len(partes) == 2, f'faltan paréntesis en {t}'
        return (op, *partes) if op else partes[0]

    def atomo():
        nonlocal i
        c = s[i]; i += 1
        if c == '~': return ('~', atomo())
        if c == '(':
            r = nivel('=', cond); assert s[i] == ')', t; i += 1
            return r
        return c

    def cond(): return nivel('>', lambda: nivel('&|^', atomo))
    r = nivel('=', cond); assert i == len(s), t
    return r


def arbol(f): return leer(f) if isinstance(f, str) and len(f) > 1 else f


def valor(f, v):
    if isinstance(f, str): return True if f == 'T' else False if f == 'F' else v[f]
    a = [valor(x, v) for x in f[1:]]
    return {'~': lambda: not a[0], '&': lambda: all(a), '|': lambda: any(a), '^': lambda: sum(a) == 1,
            '>': lambda: not a[0] or a[1], '=': lambda: a[0] == a[1]}[f[0]]()


def letras(*fs): return sorted({c for f in fs for c in re.findall('[a-z]', repr(arbol(f)))})


def casos(*fs):
    L = letras(*fs)
    return [dict(zip(L, c)) for c in product([True, False], repeat=len(L))]


def _escribir(f, signos, no, abre, cierra):
    def e(x, padre):
        if isinstance(x, str): return x if x not in 'TF' or signos is UNI else rf'\mathrm{{{x}}}'
        if x[0] == '~': return no + e(x[1], '~')
        r = f' {signos[x[0]]} '.join(e(y, x[0]) for y in x[1:])
        if padre is None or (padre in '>=' and x[0] in '&|^'): return r
        return f'{abre[1]}{r}{cierra[1]}' if '(' in r else f'{abre[0]}{r}{cierra[0]}'
    return e(f, None)


def uni(f): return _escribir(arbol(f), UNI, '¬', '([', ')]')


def tex(f, ancho=17):
    """Fórmula para GitHub. Las largas se parten en el conectivo principal, para el celular."""
    f = arbol(f); t = _escribir(f, TEX, r'\neg ', '([', ')]')
    if len(re.sub(r'\s', '', uni(f))) > ancho and f[0] in TEX:
        ps = []
        for k, x in enumerate(f[1:]):
            q = tex_suelto(x, f[0]); ps.append(q if k == 0 else rf'{{}}{TEX[f[0]]} {q}')
        return ' '.join(f'$`{p}`$' for p in ps)
    return f'$`{t}`$'


def tex_suelto(x, padre):
    marco = (padre, x, 'z')
    return _escribir(marco, TEX, r'\neg ', '([', ')]').rsplit(f' {TEX[padre]} z', 1)[0]


def F(t):
    """En un texto, {fórmula} pasa a ser fórmula dibujada."""
    partes = re.split(r'(\$`.*?`\$)', t)      # lo que ya es fórmula no se toca
    return ''.join(p if i % 2 else re.sub(r'\{([^{}]+)\}', lambda g: tex(g[1]), p) for i, p in enumerate(partes))


def equivalentes(a, b): return all(valor(arbol(a), v) == valor(arbol(b), v) for v in casos(a, b))
def se_deduce(premisas, c): return all(valor(arbol(c), v) for v in casos(*premisas, c) if all(valor(arbol(p), v) for p in premisas))


def clase(f):
    r = {valor(arbol(f), v) for v in casos(f)}
    return 'tautología' if r == {True} else 'contradicción (falacia)' if r == {False} else 'contingencia'


def tabla(*fs):
    """Tabla de verdad con una columna por cada parte de las fórmulas. La última va en negrita."""
    cols = []

    def juntar(x):
        if isinstance(x, str): return
        for y in x[1:]: juntar(y)
        if x not in cols: cols.append(x)
    for f in fs: juntar(arbol(f))
    destacadas = [arbol(f) for f in fs]
    cols.sort(key=lambda c: c in destacadas)
    L = letras(*fs)
    filas = ['| ' + ' | '.join([f'$`{x}`$' for x in L] + [f"$`{_escribir(c, TEX, chr(92) + 'neg ', '([', ')]')}`$" for c in cols]) + ' |',
             '|' + ':-:|' * (len(L) + len(cols))]
    for v in casos(*fs):
        filas.append('| ' + ' | '.join(['V' if v[x] else 'F' for x in L]
                     + [('**%s**' if c in destacadas else '%s') % ('V' if valor(c, v) else 'F') for c in cols]) + ' |')
    return '\n'.join(filas)


def cadena(inicio, *pasos):
    """Simplificación: cada paso es (fórmula, ley). Comprueba que cada uno equivale al anterior."""
    r = [tex(inicio)]; antes = inicio
    for f, ley in pasos:
        assert equivalentes(antes, f), f'no equivalen: {antes} y {f}'
        r.append(rf'$`\equiv`$ {tex(f)} · *{ley}*'); antes = f
    return '\n\n'.join(r)


def deduccion(premisas, conclusion, *pasos):
    """Prueba por reglas de inferencia. Cada paso es (fórmula, regla, renglones que usa)."""
    fs = list(premisas)
    filas = ['| N.º | Proposición | Justificación |', '|:-:|:--|:--|']
    filas += [f'| {i} | {tex(p, 99)} | Premisa |' for i, p in enumerate(fs, 1)]
    for f, regla, usa in pasos:
        assert max(usa) <= len(fs) and se_deduce([fs[k - 1] for k in usa], f), f'no se deduce: {f} de {usa}'
        fs.append(f)
        filas.append(f"| {len(fs)} | {tex(f, 99)} | {regla} en {' y '.join(map(str, usa))} |")
    assert arbol(fs[-1]) == arbol(conclusion) and se_deduce(premisas, conclusion), conclusion
    assert any(all(valor(arbol(p), v) for p in premisas) for v in casos(*premisas, conclusion)), 'premisas incompatibles'
    return '\n'.join(filas)


def planteo(premisas, conclusion):
    """Premisas en renglones y la conclusión debajo de la línea."""
    return ('$`\\begin{array}{l}' + r' \\ '.join(_escribir(arbol(p), TEX, r'\neg ', '([', ')]') for p in premisas)
            + r' \\ \hline ' + r'\therefore\ ' + _escribir(arbol(conclusion), TEX, r'\neg ', '([', ')]') + '\\end{array}`$')


def circuito(f, archivo):
    """Dibuja la red: «y» en serie, «o» en paralelo, cada letra es un interruptor."""
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    f = arbol(f)

    def medida(x):
        if isinstance(x, str) or x[0] == '~': return 1.7, 1.15
        ms = [medida(y) for y in x[1:]]
        assert x[0] in '&|', f'no es un circuito: {uni(f)}'
        if x[0] == '&': return sum(a for a, _ in ms), max(b for _, b in ms)
        return max(a for a, _ in ms) + .7, sum(b for _, b in ms)
    W, H = medida(f)
    fig, ax = plt.subplots(figsize=((W + 1.6) * .78, (H + .25) * .78)); ax.axis('off'); ax.set_aspect('equal')
    tinta = '#1f2937'

    def linea(*p): ax.plot(*zip(*p), color=tinta, lw=1.7, solid_capstyle='round')

    def poner(x, x0, y, w):
        if isinstance(x, str) or x[0] == '~':
            assert isinstance(x, str) or isinstance(x[1], str), f'interruptor compuesto: {uni(x)}'
            c = x0 + w / 2
            linea((x0, y), (c - .3, y)); linea((c - .3, y), (c + .22, y + .34)); linea((c + .3, y), (x0 + w, y))
            ax.plot([c - .3, c + .3], [y, y], 'o', color=tinta, ms=4.5)
            ax.text(c, y - .18, uni(x), ha='center', va='top', fontsize=15, color='#1d4ed8', family='DejaVu Sans')
        elif x[0] == '&':
            libre = w - medida(x)[0]
            for h in x[1:]:
                a = medida(h)[0] + libre / (len(x) - 1); poner(h, x0, y, a); x0 += a
        else:
            alto = medida(x)[1]; arriba = y + alto / 2; ys = []
            for h in x[1:]:
                a = medida(h)[1]; yy = arriba - a / 2; arriba -= a; ys.append(yy)
                linea((x0 + .35, yy), (x0 + .35, yy)); poner(h, x0 + .35, yy, w - .7)
            linea((x0, y), (x0 + .35, y)); linea((x0 + w - .35, y), (x0 + w, y))
            for xx in (x0 + .35, x0 + w - .35): linea((xx, max(*ys, y)), (xx, min(*ys, y)))
    linea((-.6, 0), (0, 0)); linea((W, 0), (W + .6, 0)); poner(f, 0, 0, W)
    ax.plot([-.6, W + .6], [0, 0], 'o', color='white', mec=tinta, ms=7, mew=1.5)
    ax.set_xlim(-.8, W + .8); ax.set_ylim(-H / 2 - .15, H / 2 + .1)
    archivo = Path(archivo); archivo.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(archivo, dpi=130, facecolor='white', bbox_inches='tight', pad_inches=.08); plt.close(fig)
