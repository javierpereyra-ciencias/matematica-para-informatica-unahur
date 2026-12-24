"""Arma las páginas: encabezados, consignas y soluciones plegables."""
import re
from pathlib import Path
from logica import F, NO, circuito, uni

RAIZ = Path(__file__).resolve().parents[1]
paginas = {}
actual = None


def M(t):
    """$…$ pasa a la forma de fórmula que usa GitHub. Adentro se pueden escribir los signos de la lista directamente."""
    signos = {'·': r' \cdot ', '~': NO, '∀': r'\forall ', '∃': r'\exists ', '∪': r' \cup ', '∩': r' \cap ', '−': '-', '∈': r' \in ',
              '∉': r' \notin ', '⊆': r' \subseteq ', '∅': r'\varnothing ', '≤': r' \le ', '≥': r' \ge '}
    t = re.sub(r'(\d+)\{,\}(\d+)', r'\\text{\1,\2}', t)      # como texto: si no, GitHub separa la coma decimal
    return re.sub(r'\$([^$]+)\$', lambda g: '$`' + ''.join(signos.get(c, c) for c in g[1]) + '`$', t)


def tema(n, titulo, fuente):
    global actual
    actual = n
    paginas[n] = [f'# Tema {n} · {titulo}\n\n[← Volver al índice](../README.md) · [Descargar en PDF](tema-{n}.pdf)\n\n'
                  f'{fuente} Intentá resolver cada ejercicio antes de abrir la solución.\n\n'
                  '> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.\n']


def sec(titulo, cuerpo=''):
    paginas[actual].append(f'## {titulo}\n' + (f'\n{F(cuerpo)}\n' if cuerpo else ''))


def ex(num, consigna, solucion):
    paginas[actual].append(f'### Ejercicio {num}\n\n{F(consigna)}\n\n<details>\n<summary><b>Ver solución</b></summary>\n\n{F(solucion)}\n\n</details>\n')


def incisos(d, sep='\n\n'):
    """d: letra → texto."""
    return '\n\n'.join(f'**{k})** {t}' for k, t in d.items())


def red(f, nombre, ancho=None):
    """Dibuja el circuito y devuelve la imagen para la página."""
    circuito(f, RAIZ / f'tema-{actual}' / 'img' / f'{nombre}.png')
    return f'<img src="img/{nombre}.png" alt="Circuito de {uni(f)}"' + (f' width="{ancho}"' if ancho else '') + '>'


def escribir():
    for n, partes in paginas.items():
        t = ''
        for i, p in enumerate(partes):
            t += ('' if i == 0 else '\n' if partes[i - 1].startswith('## ') else '\n---\n\n') + p
        t = re.sub(r'`\$([.,;])(?=\s)', r'\1`$', t)      # la puntuación va adentro, para que no quede sola en otro renglón
        d = RAIZ / f'tema-{n}'; d.mkdir(exist_ok=True)
        (d / 'README.md').write_text(t, encoding='utf-8', newline='\n')
    print('Temas:', len(paginas), '· ejercicios:', sum(p.startswith('### ') for ps in paginas.values() for p in ps))
