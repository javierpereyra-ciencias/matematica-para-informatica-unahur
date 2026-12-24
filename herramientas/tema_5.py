"""Tema 5: conjuntos (GTP2, tercera parte, ejercicios 1 a 21)."""
import re
from itertools import combinations
from conjuntos import cadena, evaluar, generales, iguales, venn
from paginas import RAIZ, M, ex, incisos, sec, tema


def C(t):
    """Como M, pero adentro de $…$ las llaves son llaves de conjunto."""
    return M(re.sub(r'\$([^$]+)\$', lambda g: '$' + g[1].replace('{', r'\{').replace('}', r'\}') + '$', t))


def conj(s):
    return '∅' if not s else '{' + ', '.join(map(str, sorted(s))) + '}'


def dib(nombre, texto, nombres, ancho=270, **k):
    venn(RAIZ / 'tema-5' / 'img' / f'{nombre}.png', nombres, **k)
    return f'<img src="img/{nombre}.png" alt="Diagrama de Venn: {texto}" width="{ancho}">'


def vf(consigna, filas):
    """filas: letra → (afirmación, valor calculado, motivo)."""
    return (C(consigna + '\n\n' + incisos({k: f'${a}$' for k, (a, _, _) in filas.items()})),
            C(incisos({k: f'${a}$: **{"V" if v else "F"}.** {m}' for k, (a, v, m) in filas.items()})))


def partes(s): return {frozenset(c) for n in range(len(s) + 1) for c in combinations(s, n)}


tema(5, 'Conjuntos', 'Ejercicios 1 a 21 de la tercera parte de la guía GTP2 (segundo cuatrimestre de 2025).')

sec('Lo que hay que saber', C(r'''**Pertenece o está incluido.** Es la diferencia más importante del tema:

- $∈$ relaciona un **elemento** con un conjunto: $2 ∈ {1, 2, 3}$
- $⊆$ relaciona un **conjunto** con otro: ${2} ⊆ {1, 2, 3}$

$A ⊆ B$ es V cuando todos los elementos de A están en B.

**Formas de escribir un conjunto.** Por **extensión**, se listan los elementos: ${1, 2, 3}$. Por **comprensión**, se da la condición: ${x ∈ ℕ : x ≤ 3}$.

**Conjunto vacío.** Se escribe $∅$ y no tiene elementos. Está incluido en todos los conjuntos.

**Operaciones.** U es el conjunto universal: todos los elementos con los que se trabaja.

| Operación | Quiénes quedan |
|:-:|---|
| $A ∪ B$ | los que están en A, en B o en los dos |
| $A ∩ B$ | los que están en los dos |
| $A − B$ | los que están en A y no en B |
| $A^c$ | los de U que no están en A |

La guía escribe el complemento con una raya arriba o con una c. Acá usamos siempre la c, que se lee mejor cuando hay varios.

**Partes de A.** $P(A)$ es el conjunto de todos los subconjuntos de A. Sus elementos son conjuntos. Si A tiene $n$ elementos, $P(A)$ tiene $2^n$.

**Leyes.** Son las mismas del [Tema 1](../tema-1/README.md), con ∩ en lugar de ∧, ∪ en lugar de ∨ y c en lugar de ∼. Las que más se usan:

- **Diferencia:** $A − B = A ∩ B^c$
- **De Morgan:** $(A ∪ B)^c = A^c ∩ B^c$ y $(A ∩ B)^c = A^c ∪ B^c$
- **Distributiva:** $A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)$
- **Complemento:** $A ∩ A^c = ∅$ y $A ∪ A^c = U$

**Números naturales.** La guía usa ℕ₀ cuando incluye el 0. Por eso acá ℕ empieza en 1.'''))
for a, b in [('A−B', 'A∩B^c'), ('(A∪B)^c', 'A^c∩B^c'), ('(A∩B)^c', 'A^c∪B^c'), ('A∩(B∪C)', '(A∩B)∪(A∩C)'), ('A∩A^c', '∅'), ('A∪A^c', 'U')]: assert iguales(a, b)

# ---------------------------------------------------------------- 1 y 2
E = dict(U=set(range(10)), A={0, 2, 4, 6, 8}, B=set(range(1, 7)), C={x for x in range(10) if x > 3})
A, B, K = E['A'], E['B'], E['C']
ex('5.1', *vf('Sean $A = {0, 2, 4, 6, 8}$, $B = {1, 2, 3, 4, 5, 6}$ y C el conjunto de los dígitos mayores que 3. Decí si es V o F.', {
    'a': ('7 ∈ B', 7 in B, 'B llega hasta 6.'), 'b': ('3 ∉ C', 3 not in K, '3 no es mayor que 3.'), 'c': ('8 ∈ A', 8 in A, ''),
    'd': ('5 ∉ B', 5 not in B, 'El 5 sí está en B.'), 'e': ('0 ∈ A', 0 in A, ''), 'f': ('9 ∉ C', 9 not in K, '9 es un dígito mayor que 3, así que está en C.'),
    'g': ('11 ∉ A', 11 not in A, ''), 'h': ('8 ∈ B', 8 in B, 'B llega hasta 6.'), 'i': ('2 ∈ C', 2 in K, '2 no es mayor que 3.')}))

ex('5.2', C('Representá en un mismo diagrama de Venn los conjuntos A, B y C del ejercicio 5.1. El universal U es el conjunto de los dígitos.'),
   C('''Escribimos todo por extensión: $U = {0, 1, 2, …, 9}$ y $C = {4, 5, 6, 7, 8, 9}$

Conviene empezar por el centro y seguir hacia afuera:

- **En los tres:** 4 y 6.
- **Solo en A y B:** 2. **Solo en A y C:** 8. **Solo en B y C:** 5.
- **Solo en A:** 0. **Solo en B:** 1 y 3. **Solo en C:** 7 y 9.
- **Afuera:** ninguno. Los diez dígitos ya están ubicados.

''') + dib('02', 'dígitos ubicados en A, B y C', ['A', 'B', 'C'], 330, env=E))
assert A & B & K == {4, 6} and (A & B) - K == {2} and (A & K) - B == {8} and (B & K) - A == {5} and A | B | K == E['U']

# ---------------------------------------------------------------- 3 a 6
A, B = set('abc'), {1, 2}
ex('5.3', *vf('Sean $A = {a, b, c}$ y $B = {1, 2}$. Decí si es V o F.', {
    'a': ('{a, b} ⊆ A', set('ab') <= A, 'a y b están en A.'),
    'b': ('{a} ∈ A', frozenset('a') in A, 'El elemento de A es a, no el conjunto ${a}$. Lo correcto es $a ∈ A$ o ${a} ⊆ A$.'),
    'c': ('1 ∈ B', 1 in B, ''),
    'd': ('{1, 2} ∈ B', frozenset({1, 2}) in B, 'Los elementos de B son 1 y 2. El conjunto ${1, 2}$ está incluido en B: es el propio B.')}))

A = {1, 2, 3}; PA = partes(A); fs = frozenset
assert len(PA) == 8
c, s = vf('Sea $A = {1, 2, 3}$. Decí si es V o F.', {
    'a': ('∅ ⊆ A', set() <= A, 'El vacío está incluido en todos los conjuntos.'),
    'b': ('∅ ∈ P(A)', fs() in PA, 'Es la misma idea que en a: es un subconjunto de A.'),
    'c': ('{2, 3} ∈ P(A)', fs({2, 3}) in PA, 'Porque ${2, 3} ⊆ A$.'), 'd': ('{2} ∈ P(A)', fs({2}) in PA, 'Porque ${2} ⊆ A$.'),
    'e': ('A ∈ A', fs(A) in A, 'Los elementos de A son 1, 2 y 3.'), 'f': ('∅ ∈ A', fs() in A, 'El vacío no figura en la lista de elementos de A.'),
    'g': ('∅ ⊆ P(A)', set() <= PA, '$P(A)$ también es un conjunto, y el vacío está incluido en todos.'),
    'h': ('2 ∈ P(A)', 2 in PA, 'Los elementos de $P(A)$ son conjuntos. Está ${2}$, pero no 2.'),
    'i': ('A ∈ P(A)', fs(A) in PA, 'Porque $A ⊆ A$.'), 'j': ('A ⊆ A', A <= A, 'Todo conjunto está incluido en sí mismo.')})
ex('5.4', c, C('''Primero escribimos las partes de A. Son $2^3 = 8$:

- Sin elementos: $∅$
- De uno: ${1}$, ${2}$, ${3}$
- De dos: ${1, 2}$, ${1, 3}$, ${2, 3}$
- De tres: ${1, 2, 3}$

**La clave:** $X ∈ P(A)$ quiere decir lo mismo que $X ⊆ A$.

''') + s)

b = fs('b'); A = {'a', b}; PA = partes(A)
c, s = vf('Sea $A = {a, {b}}$. Decí si es V o F y justificá. (La guía no les pone letra a los incisos.)', {
    'a': ('{b} ∈ P(A)', b in PA, 'Pide ${b} ⊆ A$, o sea que b sea elemento de A. No lo es: el elemento es ${b}$.'),
    'b': ('{a, {b}} ⊆ P(A)', A <= PA, 'Pide que a sea elemento de $P(A)$. Pero los elementos de $P(A)$ son conjuntos, y a no figura.'),
    'c': ('b ∈ A', 'b' in A, 'Está ${b}$, que no es lo mismo que b.'),
    'd': ('{{b}} ⊆ A', {b} <= A, 'Su único elemento es ${b}$, y ${b} ∈ A$.')})
assert PA == {fs(), fs('a'), fs({b}), fs(A)}
ex('5.5', c, C('''A tiene **dos** elementos: a, y el conjunto ${b}$. Pensalo como una caja que adentro tiene una a y otra caja más chica, con una b.

Sus partes son $2^2 = 4$: $P(A) = {∅, {a}, {{b}}, {a, {b}}}$

''') + s)

A, B = {1, 2, 3}, {fs({1}), fs({4}), fs({1, 3}), fs({2, 4})}
assert partes(A) & B == {fs({1}), fs({1, 3})} and {1, 3} <= A and set() <= A and fs({1, 3}) not in partes(B)
ex('5.6', C('''Sean $A = {1, 2, 3}$ y $B = {{1}, {4}, {1, 3}, {2, 4}}$.

**a)** Hallá $P(A) ∩ B$.

**b)** Decí si es V o F: ${1, 3} ⊆ A$; $∅ ⊆ A$; ${1, 3} ∈ P(B)$.'''),
   C('''**a)** Buscamos qué elementos de B son subconjuntos de A:

- ${1}$ sí, porque 1 está en A.
- ${4}$ no, porque 4 no está en A.
- ${1, 3}$ sí, porque 1 y 3 están en A.
- ${2, 4}$ no, porque 4 no está en A.

**Respuesta:** $P(A) ∩ B = {{1}, {1, 3}}$

**b)**

- ${1, 3} ⊆ A$: **V.** 1 y 3 están en A.
- $∅ ⊆ A$: **V.** Vale para todo conjunto.
- ${1, 3} ∈ P(B)$: **F.** Pide ${1, 3} ⊆ B$, o sea que 1 y 3 sean elementos de B. Los elementos de B son conjuntos: está ${1}$, pero no 1.

**Para comparar:** ${1, 3} ∈ B$ sí es V, porque figura en la lista de B.'''))

# ---------------------------------------------------------------- 7 y 8
E = dict(U=set(range(10)), A={1, 2, 3, 4}, B={5, 6, 7, 8}, C={3, 4, 5, 6}, D={3, 4})
L = {'a': ('A ∪ B', 'AB', 'Juntamos los elementos de los dos.'), 'b': ('A ∩ C', 'AC', 'Los que se repiten.'),
     'c': ('D ∩ B', 'DB', 'No tienen elementos en común. Se dice que son **disjuntos**.'), 'd': ('A^c', 'A', 'Los de U que no están en A.'),
     'e': ('A − B', 'AB', 'A y B no comparten elementos, así que no se saca nada: queda A.'),
     'f': ('D − C', 'DC', 'Todos los elementos de D están en C, así que no queda ninguno.'),
     'g': ('C ∪ D', 'CD', 'Como $D ⊆ C$, D no agrega nada: queda C.'), 'h': ('(A ∩ B)^c', 'AB', 'Como $A ∩ B = ∅$, el complemento es todo U.')}
R7 = {k: evaluar(e, E) for k, (e, _, _) in L.items()}
assert R7 == {'a': set(range(1, 9)), 'b': {3, 4}, 'c': set(), 'd': {0, 5, 6, 7, 8, 9}, 'e': E['A'], 'f': set(), 'g': E['C'], 'h': E['U']}


def dib7(k):
    e, letras, _ = L[k]
    generica = e
    for viejo, nuevo in zip(letras, 'ABC'): generica = generica.replace(viejo, nuevo.lower())
    generica = generica.replace('a', 'A').replace('b', 'B').replace('^C', '^c')
    return dib(f'07-{k}', e, list(letras), sombra=generica, env={x: E[x] for x in 'U' + letras})


ex('5.7', C('Sean U el conjunto de los enteros de 0 a 9, $A = {1, 2, 3, 4}$, B el conjunto de los enteros de 5 a 8, $C = {3, 4, 5, 6}$ y $D = {3, 4}$. Calculá por extensión y hacé el diagrama de Venn.\n\n'
             + incisos({k: f'${e}$' for k, (e, _, _) in L.items()})),
   C('Por extensión, $U = {0, 1, …, 9}$ y $B = {5, 6, 7, 8}$. En cada diagrama, lo pintado es el resultado. Si una zona pintada no tiene números, es que no hay elementos ahí.\n\n'
     + '\n\n'.join(f'**{k})** ${e} = {conj(R7[k])}$\n\n{m}\n\n{dib7(k)}' for k, (e, _, m) in L.items())))

for a_, b_ in [('A∪U', 'U'), ('A∪∅', 'A'), ('A∩U', 'A'), ('A∩∅', '∅'), ('∅^c', 'U'), ('U^c', '∅'), ('A^c', 'U−A'), ('(A^c)^c', 'A')]: assert iguales(a_, b_)
ex('5.8', C('Completá las propiedades.\n\n' + incisos({k: f'${v} =$' for k, v in zip('abcdefg', ['A ∪ U', 'A ∪ ∅', 'A ∩ U', 'A ∩ ∅', '∅^c', 'U^c', 'A^c'])})),
   C('''**a)** $A ∪ U = U$. U ya tiene todos los elementos.

**b)** $A ∪ ∅ = A$. El vacío no agrega nada.

**c)** $A ∩ U = A$. Todos los de A están en U.

**d)** $A ∩ ∅ = ∅$. No hay elementos en común.

**e)** $∅^c = U$. Lo que no está en el vacío es todo.

**f)** $U^c = ∅$. No queda nada afuera de U.

**g)** $A^c = U − A$. Son los elementos de U que no están en A.

**Para recordar:** el complemento del complemento devuelve el conjunto original, $(A^c)^c = A$.'''))

# ---------------------------------------------------------------- 9 a 11
N, Z = range(1, 200), range(-200, 200)
assert [x for x in N if x % 2 and x < 11] == [1, 3, 5, 7, 9] and [x for x in N if x % 2 == 0 and 10 < x < 20] == [12, 14, 16, 18]
assert [x for x in Z if x * x == 4] == [-2, 2] and [x for x in N if -7 < 3 * x - 2 <= 4] == [1, 2] and [x for x in N if x * x + x - 6 == 0] == [2]
ex('5.9', C('''Escribí por extensión o por comprensión.

**a)** Los números naturales impares menores que 11.

**b)** Los números naturales pares mayores que 10 y menores que 20.

**c)** $A = {x ∈ ℕ : 0 ≤ x ≤ 12}$

**d)** $B = {x ∈ ℤ : 0 ≤ x ≤ 12}$

**e)** $C = {x ∈ ℝ : x^2 − 4 = 0}$

**f)** $D = {x ∈ ℕ : x^2 − 4 = 0}$

**g)** $E = {x ∈ ℕ : −7 < 3x − 2 ≤ 4}$

**h)** $F = {x ∈ ℝ : x^2 + 3 < 0}$

**i)** $G = {x ∈ ℕ : x^2 + x − 6 = 0}$'''),
   C('''**a)** Por extensión: ${1, 3, 5, 7, 9}$

Por comprensión: ${x ∈ ℕ : x$ es impar y $x < 11}$

**b)** Por extensión: ${12, 14, 16, 18}$. El 10 y el 20 no entran.

Por comprensión: ${x ∈ ℕ : x$ es par y $10 < x < 20}$

**c)** $A = {1, 2, 3, …, 12}$. El 0 no está, porque acá ℕ empieza en 1. Si tu docente incluye el 0 en ℕ, se agrega.

**d)** $B = {0, 1, 2, …, 12}$. El 0 es entero, así que está.

**e)** Despejamos: $x^2 = 4$, así que $x = 2$ o $x = −2$.

$C = {−2, 2}$

**f)** Es la misma ecuación, pero −2 no es natural.

$D = {2}$

**g)** Sumamos 2 en las tres partes: $−5 < 3x ≤ 6$

Dividimos por 3: $−5/3 < x ≤ 2$

Los naturales que cumplen son 1 y 2: $E = {1, 2}$

**h)** $x^2$ nunca es negativo, así que $x^2 + 3$ es 3 o más. No hay ninguno que cumpla.

$F = ∅$

**i)** Factoreamos: $(x − 2)·(x + 3) = 0$. Las soluciones son 2 y −3, pero −3 no es natural.

$G = {2}$'''))

E = dict(U=set(N), A={1, 2, 3, 5}, B={x for x in N if (x - 5) * (x + 3) == 0}, C={x for x in N if x <= 4}, D={x for x in N if x % 2 == 0 and x < 10})
assert (E['B'], E['C'], E['D']) == ({5}, {1, 2, 3, 4}, {2, 4, 6, 8})
Q = [('A ∩ B', '{5}', {5}, ''), ('C ∩ D', '{2, 4}', {2, 4}, ''), ('B ∪ C', '{1, 2, 3, 4, 5}', {1, 2, 3, 4, 5}, ''),
     ('A ∪ B', '{1, 2, 3, 5} = A', E['A'], 'El 5 ya estaba en A.'), ('C^c', '{5, 6, 7, …}', set(N) - {1, 2, 3, 4}, 'Son los naturales mayores que 4.'),
     ('A − B', '{1, 2, 3}', {1, 2, 3}, ''), ('B − A', '∅', set(), 'El único elemento de B está en A.'), ('B − D', '{5}', {5}, 'El 5 no está en D.'),
     ('A ∪ B ∪ C^c', '{1, 2, 3, 5, 6, 7, …}', set(N) - {4}, 'Están todos los naturales menos el 4.'),
     ('(A − B) ∩ (B ∪ C)', '{1, 2, 3}', {1, 2, 3}, 'Es ${1, 2, 3} ∩ {1, 2, 3, 4, 5}$.'),
     ('C^c ∪ (B − D)', '{5, 6, 7, …} = C^c', set(N) - {1, 2, 3, 4}, 'El 5 ya estaba en $C^c$.')]
for e, _, r, _ in Q: assert evaluar(e, E) == r, e
ex('5.10', C('''Sean $U = ℕ$, $A = {1, 2, 3, 5}$, $B = {x ∈ ℕ : (x − 5)·(x + 3) = 0}$, $C = {x ∈ ℕ : x ≤ 4}$ y D el conjunto de los naturales pares menores que 10.

**a)** Escribí B, C y D por extensión.

**b)** Calculá:

''' + '\n'.join(f'- ${e}$' for e, *_ in Q)),
   C('''**a)** En B, el producto da 0 si $x = 5$ o $x = −3$. Como −3 no es natural, queda solo el 5.

$B = {5}$

$C = {1, 2, 3, 4}$

$D = {2, 4, 6, 8}$

**b)**

''' + '\n'.join(f'- ${e} = {r}${". " + m if m else ""}' for e, r, _, m in Q)))

E = dict(U=set('abcdefg'), A=set('abcde'), B=set('aceg'), C=set('befg'))
Q = {'a': ('A ∪ C', ''), 'b': ('C − B', ''), 'c': ('A^c − B', '$A^c = {f, g}$. Le sacamos la g, que está en B.'),
     'd': ('(A − C)^c', '$A − C = {a, c, d}$. Tomamos lo que falta de U.'),
     'e': ('(A − B^c)^c', '$B^c = {b, d, f}$, así que $A − B^c = {a, c, e}$. Tomamos lo que falta de U.'), 'f': ('B ∩ A', ''), 'g': ('B^c', ''),
     'h': ('B^c ∪ C', 'Es ${b, d, f} ∪ {b, e, f, g}$.'), 'i': ('C^c ∩ A', '$C^c = {a, c, d}$, y los tres están en A.'),
     'j': ('(A ∩ A^c)^c', '$A ∩ A^c = ∅$ siempre, y el complemento del vacío es U.')}
esperado = dict(a='abcdefg', b='bf', c='f', d='befg', e='bdfg', f='ace', g='bdf', h='bdefg', i='acd', j='abcdefg')
for k, (e, _) in Q.items(): assert evaluar(e, E) == set(esperado[k]), k
for e, r in [('A^c', 'fg'), ('A − C', 'acd'), ('A − B^c', 'ace'), ('C^c', 'acd')]: assert evaluar(e, E) == set(r)
ex('5.11', C('Sean $U = {a, b, c, d, e, f, g}$, $A = {a, b, c, d, e}$, $B = {a, c, e, g}$ y $C = {b, e, f, g}$. Calculá:\n\n' + incisos({k: f'${e}$' for k, (e, _) in Q.items()})),
   C(incisos({k: (m + ' ' if m else '') + f'**Resultado:** ${e} = {conj(evaluar(e, E))}$' + (' $= U$' if evaluar(e, E) == E['U'] else '') for k, (e, m) in Q.items()})))

# ---------------------------------------------------------------- 12 y 13
S = {'a': '(A ∩ B) ∪ (A ∩ C) ∪ (B ∩ C)', 'b': '[(A ∩ B) − C] ∪ [C − (A ∪ B)]', 'c': '(A ∪ B ∪ C)^c'}
ex('5.12', C('¿Qué operación representa la parte pintada?\n\n' + '\n\n'.join(f'**{k})**\n\n' + dib(f'12-{k}', f'zona pintada del inciso {k}', ['A', 'B', 'C'], sombra=e) for k, e in S.items())),
   C(f'''**a)** Están pintadas las tres zonas donde se cruzan dos conjuntos, con el centro incluido. Son los elementos que están en dos conjuntos o en los tres.

${S['a']}$

**b)** Hay dos partes separadas:

- Arriba: los que están en A y en B, pero no en C. Es $(A ∩ B) − C$.
- Abajo: los que están solo en C. Es $C − (A ∪ B)$.

Las unimos:

${S['b']}$

**c)** Está pintado todo lo que queda afuera de los tres.

${S['c']}$

Por De Morgan, también vale $A^c ∩ B^c ∩ C^c$.

**Puede haber otras respuestas correctas.** Para comprobar la tuya, mirá si pinta las mismas zonas.'''))
assert iguales(S['c'], 'A^c∩B^c∩C^c')

A, B = {2, 3, 7}, {1, 3, 7}
assert partes(A) - partes(B) == {fs(x) for x in ({2}, {2, 3}, {2, 7}, {2, 3, 7})} and partes(A) & partes(B) == partes({3, 7})
ex('5.13', C('''Sean $A = {2, 3, 7}$ y $B = {1, 3, 7}$. Calculá:

**a)** $|P(A)| − |P(B)|$

**b)** $P(A) − P(B)$

**c)** $P(A) ∩ P(B)$

Las barras indican la cantidad de elementos.'''),
   C('''**a)** A y B tienen 3 elementos cada uno, así que cada uno tiene $2^3 = 8$ partes.

$8 − 8 = 0$

**b)** Son los subconjuntos de A que no son subconjuntos de B. El único elemento de A que no está en B es el 2, así que son los que tienen el 2:

$P(A) − P(B)$ $= {{2}, {2, 3}, {2, 7}, {2, 3, 7}}$

**c)** Son los subconjuntos de los dos a la vez. Solo pueden tener elementos comunes, y $A ∩ B = {3, 7}$:

$P(A) ∩ P(B) = {∅, {3}, {7}, {3, 7}}$

**Control:** $4 + 4 = 8$, que son todas las partes de A.

**Ojo con a:** que la resta dé 0 no significa que $P(A)$ y $P(B)$ sean iguales. Tienen la misma cantidad de elementos, pero no los mismos.'''))

# ---------------------------------------------------------------- 14 a 16
DM, DI, DIF, CO, NE, ID, IN = 'De Morgan', 'distributiva', 'diferencia', 'conmutativa y asociativa', 'complemento', 'identidad', 'doble complemento'
D = {
    'a': cadena('A ∩ (B ∪ A)^c', ('A ∩ (B^c ∩ A^c)', DM), ('(A ∩ A^c) ∩ B^c', CO), ('∅ ∩ B^c', NE), ('∅', 'dominación')),
    'b': cadena('(A − B) − C', ('(A ∩ B^c) ∩ C^c', DIF + ', dos veces'), ('A ∩ (B^c ∩ C^c)', 'asociativa'), ('A ∩ (B ∪ C)^c', DM), ('A − (B ∪ C)', DIF)),
    'c': cadena('A − (A ∩ B)', ('A ∩ (A ∩ B)^c', DIF), ('A ∩ (A^c ∪ B^c)', DM), ('(A ∩ A^c) ∪ (A ∩ B^c)', DI), ('∅ ∪ (A ∩ B^c)', NE), ('A ∩ B^c', ID), ('A − B', DIF)),
    'e': cadena('[(A^c ∪ B) ∩ (B^c ∪ A)]^c ∪ (A ∩ B)', ('(A^c ∪ B)^c ∪ (B^c ∪ A)^c ∪ (A ∩ B)', DM), ('(A ∩ B^c) ∪ (B ∩ A^c) ∪ (A ∩ B)', DM + ' y ' + IN),
                ('(A ∩ B^c) ∪ [B ∩ (A^c ∪ A)]', DI + ', sacando factor común B'), ('(A ∩ B^c) ∪ (B ∩ U)', NE), ('(A ∩ B^c) ∪ B', ID),
                ('(A ∪ B) ∩ (B^c ∪ B)', DI), ('(A ∪ B) ∩ U', NE), ('A ∪ B', ID)),
    'f': cadena('B ∩ [A^c ∪ (C ∩ B^c)^c]^c', ('B ∩ [A ∩ (C ∩ B^c)]', DM + ' y ' + IN), ('(B ∩ B^c) ∩ (A ∩ C)', CO), ('∅ ∩ (A ∩ C)', NE), ('∅', 'dominación')),
}
D['d'] = '''Dos conjuntos son iguales cuando cada uno está incluido en el otro.

- $A ⊆ ∅$: es el dato.
- $∅ ⊆ A$: vale para todo conjunto.

Se cumplen las dos, así que $A = ∅$.'''
T14 = {'a': '$A ∩ (B ∪ A)^c = ∅$', 'b': '$(A − B) − C = A − (B ∪ C)$', 'c': '$A − (A ∩ B) = A − B$', 'd': 'Si $A ⊆ ∅$, entonces $A = ∅$',
       'e': '$[(A^c ∪ B) ∩ (B^c ∪ A)]^c ∪ (A ∩ B)$ $= A ∪ B$', 'f': '$B ∩ [A^c ∪ (C ∩ B^c)^c]^c = ∅$'}
ex('5.14', C('Demostrá:\n\n' + incisos(T14)),
   C('Partimos del lado izquierdo y aplicamos una ley por paso hasta llegar al derecho.\n\n' + '\n\n'.join(f'**{k})**\n\n{D[k]}\n\n**Queda demostrado.**' for k in 'abcdef')))

g = generales(2)
assert evaluar('A∩(A∩B^c)^c', g) == evaluar('A−B^c', g) == evaluar('A∩B', g)
ex('5.15', C('''Considerá esta afirmación, para dos conjuntos A y B cualesquiera:

$A ∩ (A ∩ B^c)^c = A − B^c$

**a)** Representá los dos lados en diagramas de Venn.

**b)** Si es verdadera, demostrala. Si es falsa, da un contraejemplo.'''),
   C('**a)** **Lado izquierdo.** Primero $(A ∩ B^c)^c$: es todo menos la parte de A que está fuera de B.\n\n' + dib('15-a', 'complemento de A intersección complemento de B', ['A', 'B'], sombra='(A∩B^c)^c')
     + '\n\nDe eso nos quedamos con lo que está en A:\n\n' + dib('15-b', 'lado izquierdo, A intersección B', ['A', 'B'], sombra='A∩(A∩B^c)^c')
     + '\n\n**Lado derecho.** Primero $B^c$, todo lo que está fuera de B:\n\n' + dib('15-c', 'complemento de B', ['A', 'B'], sombra='B^c')
     + '\n\nA los elementos de A les sacamos esos:\n\n' + dib('15-d', 'lado derecho, A intersección B', ['A', 'B'], sombra='A−B^c')
     + '\n\nLos dos lados pintan la misma zona. Parece verdadera, pero el dibujo orienta: falta demostrarlo.\n\n**b)** **Es verdadera.** Simplificamos cada lado.\n\n**Lado izquierdo:**\n\n'
     + cadena('A ∩ (A ∩ B^c)^c', ('A ∩ (A^c ∪ B)', DM + ' y ' + IN), ('(A ∩ A^c) ∪ (A ∩ B)', DI), ('∅ ∪ (A ∩ B)', NE), ('A ∩ B', ID))
     + '\n\n**Lado derecho:**\n\n' + cadena('A − B^c', ('A ∩ (B^c)^c', DIF), ('A ∩ B', IN)) + '\n\nLos dos dan $A ∩ B$. **Queda demostrado.**'))

ex('5.16', C('Simplificá.\n\n**a)** $(A − B) ∪ (A^c ∩ B^c) ∪ (A^c ∩ B)$\n\n**b)** $[((A ∪ B) ∩ C)^c ∪ B^c]^c$'),
   C('**a)**\n\n' + cadena('(A − B) ∪ (A^c ∩ B^c) ∪ (A^c ∩ B)', ('(A ∩ B^c) ∪ (A^c ∩ B^c) ∪ (A^c ∩ B)', DIF), ('[(A ∪ A^c) ∩ B^c] ∪ (A^c ∩ B)', DI + ', sacando factor común $B^c$'),
                             ('(U ∩ B^c) ∪ (A^c ∩ B)', NE), ('B^c ∪ (A^c ∩ B)', ID), ('(B^c ∪ A^c) ∩ (B^c ∪ B)', DI), ('(B^c ∪ A^c) ∩ U', NE), ('B^c ∪ A^c', ID), ('(A ∩ B)^c', DM + ' y conmutativa'))
     + '\n\n**Resultado:** $(A ∩ B)^c$\n\n**b)**\n\n' + cadena('[((A ∪ B) ∩ C)^c ∪ B^c]^c', ('[(A ∪ B) ∩ C] ∩ B', DM + ' y ' + IN), ('[B ∩ (A ∪ B)] ∩ C', CO), ('B ∩ C', 'absorción'))
     + '\n\n**Resultado:** $B ∩ C$'))


# ---------------------------------------------------------------- 17 a 21: se guarda cuánto hay en cada zona y se controlan todos los datos
def suma(z, f): return sum(v for k, v in z.items() if f(*k))


z = {(1, 0): 2, (0, 1): 4, (1, 1): 8, (0, 0): 6}
assert suma(z, lambda b, f: 1) == 20 and suma(z, lambda b, f: b) == 10 and suma(z, lambda b, f: f) == 12
ex('5.17', '''En un curso de 20 alumnos, 10 practican básquet, 12 practican fútbol y 6 no practican ninguno de los dos.

**a)** ¿Cuántos practican los dos?

**b)** ¿Cuántos practican uno solo?

**c)** ¿Cuántos practican solo básquet?''',
   C('''**Los que practican algo:** $20 − 6 = 14$

**Los dos:** al sumar $10 + 12 = 22$, los que hacen los dos deportes se cuentan dos veces. Lo que sobra son ellos: $22 − 14 = 8$

**Solo básquet:** $10 − 8 = 2$

**Solo fútbol:** $12 − 8 = 4$

''') + dib('17', 'solo básquet 2, los dos 8, solo fútbol 4, ninguno 6', ['Básquet', 'Fútbol'], 300, dentro=z) + C('''

**Control:** $2 + 8 + 4 + 6 = 20$

**Respuestas:** **a)** 8 practican los dos. **b)** $2 + 4 = 6$ practican uno solo. **c)** 2 practican solo básquet.'''))

z = {(1, 0, 0): 0, (0, 1, 0): 5, (0, 0, 1): 46, (1, 1, 0): 3, (1, 0, 1): 14, (0, 1, 1): 20, (1, 1, 1): 10, (0, 0, 0): 1}      # bicicleta, motocicleta, automóvil
assert suma(z, lambda b, m, a: m) == 38 and suma(z, lambda b, m, a: not a) == 9 and suma(z, lambda b, m, a: not b) == 72 and suma(z, lambda b, m, a: not m) == 61 and sum(z.values()) == 99
ex('5.18', '''A un grupo de jóvenes le preguntaron si le gustan la bicicleta, la motocicleta y el automóvil. Los resultados:

- Solo motocicleta: 5
- Motocicleta: 38
- No les gusta el automóvil: 9
- Motocicleta y bicicleta, pero no automóvil: 3
- Motocicleta y automóvil, pero no bicicleta: 20
- No les gusta la bicicleta: 72
- Ninguna de las tres: 1
- No les gusta la motocicleta: 61

**a)** ¿A cuántos entrevistaron?

**b)** ¿A cuántos les gusta solo la bicicleta?

**c)** ¿A cuántos les gusta solo el automóvil?

**d)** ¿A cuántos les gustan las tres cosas?

**e)** ¿A cuántos les gustan la bicicleta y el automóvil, pero no la motocicleta?''',
   C('''**Total:** a cada uno le gusta la motocicleta o no le gusta: $38 + 61 = 99$

**Las tres cosas:** la motocicleta tiene 38 en total y ya conocemos tres de sus zonas: $38 − 5 − 3 − 20 = 10$

**Solo bicicleta:** a 9 no les gusta el automóvil. Son los de solo motocicleta (5), motocicleta y bicicleta (3), ninguna (1) y solo bicicleta: $9 − 5 − 3 − 1 = 0$

**Solo automóvil:** a 72 no les gusta la bicicleta. Son los de solo motocicleta (5), motocicleta y automóvil (20), ninguna (1) y solo automóvil: $72 − 5 − 20 − 1 = 46$

**Bicicleta y automóvil, sin motocicleta:** a 61 no les gusta la motocicleta: $61 − 0 − 46 − 1 = 14$

''') + dib('18', 'zonas de bicicleta, motocicleta y automóvil', ['Bicicleta', 'Motocicleta', 'Automóvil'], 340, dentro=z) + C('''

**Control:** $0 + 5 + 46 + 3 + 14 + 20 + 10 + 1 = 99$

**Respuestas:** **a)** 99. **b)** 0. **c)** 46. **d)** 10. **e)** 14.'''))

z = {(1, 0, 0): 5, (0, 1, 0): 2, (0, 0, 1): 2, (1, 1, 0): 5, (1, 0, 1): 10, (0, 1, 1): 3, (1, 1, 1): 0, (0, 0, 0): 3}      # frutilla, vainilla, limón
assert suma(z, lambda f, v, l: f) == 20 and suma(z, lambda f, v, l: v) == 10 and suma(z, lambda f, v, l: l) == 15 and sum(z.values()) == 30
ex('5.19', '''Un restaurante tiene 30 clientes y ofrece helado de frutilla, vainilla y limón. Cada uno puede servirse uno o dos gustos, pero no los tres. Se sirvieron:

- Frutilla: 20
- Vainilla: 10
- Limón: 15
- Frutilla y limón: 10
- Frutilla y vainilla: 5
- Solo limón: 2

**a)** ¿Cuántos eligieron solo frutilla?

**b)** ¿Cuántos eligieron vainilla y limón?

**c)** ¿Cuántos no comieron helado?

Resolvelo con un gráfico.''',
   C('''El centro vale 0, porque nadie puede servirse los tres gustos.

**Solo frutilla:** $20 − 10 − 5 = 5$

**Vainilla y limón:** del limón conocemos las otras zonas: $15 − 10 − 2 = 3$

**Solo vainilla:** $10 − 5 − 3 = 2$

**Los que comieron helado:** $5 + 2 + 2 + 5 + 10 + 3 = 27$

**Los que no comieron:** $30 − 27 = 3$

''') + dib('19', 'zonas de frutilla, vainilla y limón', ['Frutilla', 'Vainilla', 'Limón'], 340, dentro=z) + '''

**Respuestas:** **a)** 5. **b)** 3. **c)** 3.''')

z = {(1, 0, 0): 40, (0, 1, 0): 80, (0, 0, 1): 120, (1, 1, 0): 10, (1, 0, 1): 20, (0, 1, 1): 44, (1, 1, 1): 16, (0, 0, 0): 20}      # pequeños, privados, mixtos
assert suma(z, lambda p, v, m: m) == 200 and suma(z, lambda p, v, m: m and v) == 60 and suma(z, lambda p, v, m: m and p) == 36
assert suma(z, lambda p, v, m: v) == 150 and suma(z, lambda p, v, m: p and not m) == 50 and sum(z.values()) == 350
ex('5.20', '''En una provincia, los colegios son pequeños o grandes, privados o estatales, y mixtos o no mixtos. Se sabe que hay:

- 16 pequeños, privados y mixtos
- 200 mixtos; de ellos, 60 son privados y 36 son pequeños
- 150 privados; de ellos, 10 son pequeños y no mixtos
- 20 estatales, grandes y no mixtos
- 50 pequeños no mixtos

**a)** ¿Cuántos colegios hay en total?

**b)** ¿Cuántos pequeños y mixtos son estatales?

**c)** ¿Cuántos privados y mixtos son grandes?''',
   C('''Usamos tres conjuntos: pequeños, privados y mixtos. Los grandes son los que quedan fuera de «pequeños», y los estatales, los que quedan fuera de «privados».

**Los tres:** 16

**Pequeños y mixtos, estatales:** $36 − 16 = 20$

**Privados y mixtos, grandes:** $60 − 16 = 44$

**Solo mixtos:** $200 − 16 − 20 − 44 = 120$

**Pequeños y privados, no mixtos:** 10

**Solo privados:** $150 − 16 − 44 − 10 = 80$

**Solo pequeños:** $50 − 10 = 40$

**Afuera** (estatales, grandes y no mixtos): 20

''') + dib('20', 'zonas de colegios pequeños, privados y mixtos', ['Pequeños', 'Privados', 'Mixtos'], 340, dentro=z) + C('''

**Total:** $200 + 80 + 40 + 10 + 20 = 350$. Son los 200 mixtos más los que no son mixtos.

**Respuestas:** **a)** 350. **b)** 20. **c)** 44.'''))

z = {(1, 0, 0): 60, (0, 1, 0): 60, (0, 0, 1): 105, (1, 1, 0): 80, (1, 0, 1): 5, (0, 1, 1): 20, (1, 1, 1): 20, (0, 0, 0): 20}      # teatro, danza, poesía
assert sum(z.values()) == 370 and suma(z, lambda t, d, p: t and d) == 100 and suma(z, lambda t, d, p: d and p) == 40 and suma(z, lambda t, d, p: t and p) == 25 and suma(z, lambda t, d, p: p) == 150
assert suma(z, lambda t, d, p: d) == 180 and suma(z, lambda t, d, p: t + d + p == 1) == 225
ex('5.21', '''A 370 personas les preguntaron por tres talleres: teatro, danza y poesía. Los resultados:

- Teatro y danza: 100
- Los tres: 20
- Solo danza: 60
- Danza y poesía: 40
- Teatro y poesía: 25
- Poesía: 150
- Ninguno: 20

**a)** ¿A cuántas les gusta solo el teatro?

**b)** ¿A cuántas les gusta la danza en total?

**c)** ¿A cuántas les gusta un solo taller?

Justificá con el diagrama.''',
   C('''Los que marcaron dos talleres incluyen a los 20 que marcaron los tres. Por eso restamos 20 en cada par:

**Teatro y danza, sin poesía:** $100 − 20 = 80$

**Danza y poesía, sin teatro:** $40 − 20 = 20$

**Teatro y poesía, sin danza:** $25 − 20 = 5$

**Solo poesía:** $150 − 20 − 20 − 5 = 105$

**Solo teatro:** es lo que falta para llegar a 370. Las zonas que ya conocemos suman $20 + 80 + 20 + 5 + 105 + 60 + 20 = 310$, así que quedan $370 − 310 = 60$

''') + dib('21', 'zonas de teatro, danza y poesía', ['Teatro', 'Danza', 'Poesía'], 340, dentro=z) + C('''

**Danza en total:** $60 + 80 + 20 + 20 = 180$

**Un solo taller:** $60 + 60 + 105 = 225$

**Respuestas:** **a)** 60. **b)** 180. **c)** 225.'''))
