"""Tema 3: divisibilidad entera (GTP2, primera parte, ejercicios 1 a 12)."""
import re
from math import gcd
from paginas import ex, incisos, sec, tema


def M(t):
    """$…$ pasa a la forma de fórmula que usa GitHub. El punto de multiplicar se escribe ·"""
    return re.sub(r'\$([^$]+)\$', lambda g: '$`' + g[1].replace('·', r' \cdot ') + '`$', t)


def s(n): return f'({n})' if n < 0 else str(n)


def division(a, b):
    """Cociente y resto de la división entera: 0 ≤ r < |b|."""
    r = a % abs(b); q = (a - r) // b
    assert a == b * q + r and 0 <= r < abs(b)
    return q, r


def cuenta(a, b):
    q, r = division(a, b)
    return f'${a} = {s(b)}·{s(q)} + {r}$'


def por(k, n): return str(n) if k == 1 else f'{k}·{n}'


def comb(x, a, y, b):
    """x·a + y·b con el término positivo adelante y sin escribir los unos."""
    if x < 0: x, a, y, b = y, b, x, a
    return por(x, a) + (' - ' if y < 0 else ' + ') + por(abs(y), b)


def euclides(a, b):
    """Divisiones sucesivas y camino de vuelta, para a > b > 0. Devuelve textos, MCD y coeficientes."""
    pasos, m, n = [], a, b
    while n: pasos.append((m, n, *division(m, n))); m, n = n, m % n
    assert m == gcd(a, b)
    ida = '<br>\n'.join(f'${A} = {q}·{B} + {r}$' for A, B, q, r in pasos)
    A, B, q, r = pasos[-2]; x, y = 1, -q
    vuelta = [f'${m} = {comb(x, A, y, B)}$']
    for A, B, q, r in reversed(pasos[:-2]):      # el resto r se reemplaza por A − q·B
        x, y = y, x - y * q
        assert x * A + y * B == m
        vuelta.append(f'${m} = {comb(x, A, y, B)}$ · *usando* ${r} = {A} - {por(q, B)}$')
    return ida, '\n'.join('- ' + v for v in vuelta), m, x, y


tema(3, 'Divisibilidad entera', 'Ejercicios 1 a 12 de la primera parte de la guía GTP2 (segundo cuatrimestre de 2025).')

sec('Lo que hay que saber', M(r'''**División entera.** Al dividir $a$ por $b$ (con $b \neq 0$) hay un único cociente $q$ y un único resto $r$ que cumplen:

$a = b·q + r$, con $0 \le r < |b|$

El resto **nunca es negativo**, aunque $a$ o $b$ lo sean.

**Divide a.** $a \mid b$ se lee «a divide a b». Significa que $b = a·k$ para algún entero $k$: la división da resto 0. Si no divide, se escribe $a \nmid b$. El divisor no puede ser 0.

**Ejemplo.** $3 \mid 12$ porque $12 = 3·4$. En cambio $5 \nmid 12$.

**MCD.** Es el mayor entero positivo que divide a los dos números. Se calcula con el **algoritmo de Euclides**: se divide, después se divide el divisor por el resto, y así hasta llegar a resto 0. El último resto distinto de 0 es el MCD.

**Combinación lineal.** El MCD siempre se puede escribir como $x·a + y·b$, con $x$ e $y$ enteros. Se obtiene recorriendo las divisiones de Euclides de abajo hacia arriba.

**Cómo demostrar.** Casi todas las pruebas siguen el mismo camino: pasar $a \mid b$ a $b = a·k$, operar, y sacar factor común para volver a leer «divide».

**Error típico:** creer que unos ejemplos alcanzan para demostrar. Los ejemplos no prueban que algo vale siempre. Pero un solo contraejemplo sí alcanza para probar que **no** vale siempre.'''))

L = {'a': 527, 'b': -741, 'c': 29, 'd': 0, 'e': -14}
ex('3.1', 'Hallá el cociente y el resto de dividir cada número por 96 y por −96.\n\n' + incisos({k: M(f'${v}$') for k, v in L.items()}),
   M('''Buscamos el mayor múltiplo de 96 que no se pase del número. Lo que falta para llegar es el resto.

''' + incisos({k: cuenta(v, 96) + '<br>\n' + cuenta(v, -96) for k, v in L.items()}) + '''

| Número | Dividido 96 | Dividido −96 |
|:-:|:-:|:-:|
''' + '\n'.join(f'| ${v}$ | $q = {division(v, 96)[0]}$, $r = {division(v, 96)[1]}$ | $q = {division(v, -96)[0]}$, $r = {division(v, -96)[1]}$ |' for v in L.values()) + '''

Al cambiar el signo del divisor cambia el signo del cociente, y el resto queda igual.

**Ojo con b y e.** En b, $741 = 96·7 + 69$, pero el cociente de $-741$ no es $-7$: quedaría resto $-69$. Hay que bajar uno más, hasta $96·(-8) = -768$. De ahí a $-741$ faltan 27.

**Al programar:** el operador `%` no siempre da este resto. En C, Java y JavaScript, `-14 % 96` da `-14`. En Python da `82`.'''))

L = {'a': (23, 7), 'b': (-115, 12), 'c': (0, 42), 'd': (37, 1), 'e': (434, 31), 'f': (-644, 85)}
nota = {'b': 'Con $q = -9$ llegaríamos a $-108$, que se pasa de $-115$.', 'd': 'Al dividir por 1 el resto siempre es 0.', 'e': 'El resto es 0, así que $31 \\mid 434$.', 'f': 'Con $q = -7$ llegaríamos a $-595$, que se pasa de $-644$.'}
ex('3.2', M('Hallá el cociente $q$ y el resto $r$ de dividir $a$ por $b$.\n\n' + incisos({k: f'$a = {a}$, $b = {b}$' for k, (a, b) in L.items()})),
   M(incisos({k: f'{cuenta(a, b)}. **Cociente {str(division(a, b)[0]).replace("-", "−")}, resto {division(a, b)[1]}.** {nota.get(k, "")}'.rstrip() for k, (a, b) in L.items()})))

assert [n for n in range(200) if sorted(x // 9 for x in (n, n + 1, n + 2)) == [6, 6, 7]] == [61]
ex('3.3', 'Tres personas tienen edades consecutivas. Al dividirlas por 9, dos dan cociente 6 y la otra da cociente 7. ¿Qué edades tienen?',
   M('''**Cociente 6:** el número va de $9·6 = 54$ a $54 + 8 = 62$.

**Cociente 7:** el número va de $9·7 = 63$ a $63 + 8 = 71$.

Las edades son seguidas, así que tienen que estar justo donde se pasa de un grupo al otro: entre 62 y 63. Como dos tienen cociente 6, son las dos últimas de ese grupo, 61 y 62. La otra es la primera del siguiente, 63.

**Control:** $61 = 9·6 + 7$; $62 = 9·6 + 8$; $63 = 9·7 + 0$.

**Respuesta:** tienen 61, 62 y 63 años.'''))

ex('3.4', M(r'''Sean $a$, $b$, $c$ y $d$ enteros. Demostrá:

**a)** Si $a \mid b$ y $c \mid d$, entonces $ac \mid db$.

**b)** Si $a \mid b$, entonces $ac \mid bc$.

**c)** Si $ac \mid bc$, entonces $a \mid b$.'''),
   M(r'''Los divisores no pueden ser 0. Por eso en b y c suponemos $c \neq 0$.

**a)** Por hipótesis hay enteros $k$ y $m$ con $b = a·k$ y $d = c·m$.

Multiplicamos: $db = (cm)·(ak)$

Reordenamos: $db = ac·(km)$

Como $km$ es entero, $ac \mid db$. **Queda demostrado.**

**b)** Por hipótesis $b = a·k$, con $k$ entero.

Multiplicamos los dos lados por $c$: $bc = ac·k$

Entonces $ac \mid bc$. **Queda demostrado.**

**c)** Por hipótesis $bc = ac·k$, con $k$ entero.

Pasamos todo a un lado: $bc - ack = 0$

Sacamos factor común: $c·(b - ak) = 0$

Como $c \neq 0$, el otro factor es 0: $b = a·k$

Entonces $a \mid b$. **Queda demostrado.**

**Ojo:** en c hace falta que $c$ no sea 0. Es lo que permite «simplificar» la $c$. En el ejercicio 3.5 b se ve qué pasa si es 0.'''))


def div(a, b): return b % a == 0


assert div(5, 2 + 3) and not div(5, 2) and not div(5, 3)
assert div(6, 2 * 3) and not div(6, 2) and not div(6, 3)
assert div(4, 12) and div(6, 12) and not div(24, 12) and div(2, 4) and not div(2, 3)
ex('3.5', M(r'''Encontrá valores enteros de $a$, $b$ y $c$ que muestren que estas afirmaciones **no** valen siempre.

**a)** $a \mid (b + c) \to (a \mid b) \lor (a \mid c)$

**b)** $(a \mid b) \leftrightarrow (ac \mid bc)$

**c)** $(a \mid bc) \to (a \mid b) \lor (a \mid c)$

**d)** $(a \mid b) \land (c \mid b) \to (ac \mid b)$'''),
   M(r'''Una implicación falla cuando el antecedente es V y el consecuente es F.

**a)** $a = 5$, $b = 2$, $c = 3$.

- $5 \mid (2 + 3)$, porque $2 + 3 = 5$: **V**.
- $5 \mid 2$ o $5 \mid 3$: **F**.

**b)** Por el ejercicio 3.4, con $c \neq 0$ vale siempre. El único caso que puede fallar es $c = 0$. Tomamos $a = 2$, $b = 4$, $c = 0$.

- $2 \mid 4$: **V**.
- $ac = 0$, y 0 no puede ser divisor. Entonces $ac \mid bc$: **F**.

Los dos lados tienen distinto valor.

Hay textos que aceptan $0 \mid 0$, porque $0 = 0·k$. Con esa definición sirve $a = 2$, $b = 3$, $c = 0$: $2 \mid 3$ es F, y $0 \mid 0$ es V. También falla.

**c)** $a = 6$, $b = 2$, $c = 3$.

- $6 \mid 2·3$, porque $2·3 = 6$: **V**.
- $6 \mid 2$ o $6 \mid 3$: **F**.

**d)** $a = 4$, $b = 12$, $c = 6$.

- $4 \mid 12$ y $6 \mid 12$: **V**.
- $4·6 = 24$, y $24 \mid 12$: **F**.

**Hay muchas otras respuestas correctas.**'''))

assert div(5, 10 * 3) and div(5, 10) and not div(5, 3)
ex('3.6', M(r'Sean $a$, $b$ y $c$ enteros positivos con $a \mid bc$. ¿Es seguro que $a \mid b$ y $a \mid c$? Da ejemplos.'),
   M(r'''**No es seguro.** Puede dividir a uno solo, o a ninguno.

- **A uno solo:** $5 \mid 10·3$, porque $30 = 5·6$. Se cumple $5 \mid 10$, pero $5 \nmid 3$.
- **A ninguno:** $6 \mid 2·3$, pero $6 \nmid 2$ y $6 \nmid 3$. Una parte del 6 está en cada factor.

A veces sí divide a los dos: $2 \mid 4·6$, $2 \mid 4$ y $2 \mid 6$. Pero no se puede asegurar.

**Para recordar:** si $a$ es primo y $a \mid bc$, entonces divide **al menos a uno** de los dos. El 5 es primo; el 6 no.'''))

for a in range(1, 300):
    for b in range(1, a + 3): assert not (div(b, a) and div(b, a + 2)) or b in (1, 2)
ex('3.7', M(r'Sean $a$ y $b$ enteros positivos. Demostrá que si $b \mid a$ y $b \mid (a + 2)$, entonces $b = 1$ o $b = 2$.'),
   M(r'''Por hipótesis hay enteros $k$ y $m$ con:

$a = b·k$

$a + 2 = b·m$

A la segunda le restamos la primera: $2 = b·m - b·k$

Sacamos factor común: $2 = b·(m - k)$

Como $m - k$ es entero, $b \mid 2$. Los únicos divisores positivos de 2 son 1 y 2.

**Entonces $b = 1$ o $b = 2$. Queda demostrado.**

**Los dos casos existen:** con $a = 4$, tanto 1 como 2 dividen a 4 y a 6.'''))

assert all((n * n - 1) % 8 == 0 for n in range(1, 2001, 2))
ex('3.8', M(r'Sea $n$ un entero positivo impar. Demostrá que $8 \mid (n^2 - 1)$.'),
   M(r'''Como $n$ es impar, $n = 2k + 1$ con $k$ entero.

Reemplazamos: $n^2 - 1 = (2k + 1)^2 - 1$

Desarrollamos el cuadrado: $n^2 - 1 = 4k^2 + 4k + 1 - 1$

Sacamos factor común: $n^2 - 1 = 4·k·(k + 1)$

Ahora miramos $k·(k + 1)$: son dos números seguidos, así que uno de los dos es par. Su producto es par y se escribe $2t$, con $t$ entero.

Reemplazamos: $n^2 - 1 = 4·2t = 8t$

**Entonces $8 \mid (n^2 - 1)$. Queda demostrado.**

**Control con** $n = 7$: $49 - 1 = 48 = 8·6$.'''))

assert all((a * a + b * b) % 4 == 2 for a in range(1, 100, 2) for b in range(1, 100, 2))
ex('3.9', M(r'Sean $a$ y $b$ enteros positivos impares. Demostrá que $2 \mid (a^2 + b^2)$, pero $4 \nmid (a^2 + b^2)$.'),
   M(r'''Escribimos $a = 2k + 1$ y $b = 2m + 1$, con $k$ y $m$ enteros. Usamos letras distintas porque $a$ y $b$ pueden ser distintos.

$a^2 = 4k^2 + 4k + 1$

$b^2 = 4m^2 + 4m + 1$

Sumamos: $a^2 + b^2 = 4·(k^2 + k + m^2 + m) + 2$

Llamamos $t$ al paréntesis, que es entero: $a^2 + b^2 = 4t + 2$

**Divide 2:** $4t + 2 = 2·(2t + 1)$, así que $2 \mid (a^2 + b^2)$.

**No divide 4:** $4t + 2$ es justamente una división por 4 con cociente $t$ y resto 2. Como el resto no es 0, $4 \nmid (a^2 + b^2)$.

**Quedan demostradas las dos partes.**

**Control con** $a = 3$ y $b = 5$: $9 + 25 = 34 = 4·8 + 2$.'''))


def mcd(a, b, previo='', cierre=''):
    """Inciso resuelto con Euclides; al final lo escribe con a y b en el orden y con el signo de la consigna."""
    ida, vuelta, m, x, y = euclides(max(abs(a), abs(b)), min(abs(a), abs(b)))
    if abs(a) < abs(b): x, y = y, x
    x, y = x if a > 0 else -x, y if b > 0 else -y
    assert x * a + y * b == m == gcd(a, b)
    return (previo + ida + f'\n\nEl último resto distinto de 0 es {m}. Volvemos hacia arriba:\n\n' + vuelta
            + f'\n\n{cierre}**Respuesta:** el MCD es {m}, y ${m} = {s(x)}·{s(a)} + {s(y)}·{s(b)}$.')


assert gcd(-26, 0) == 26 and gcd(28, 756) == 28 and 756 == 28 * 27
S = {'a': mcd(210, 567),
     'b': mcd(480, -176, 'El signo no cambia el MCD. Trabajamos con 480 y 176, y ponemos el signo al final.\n\n', 'Como $11·176 = (-11)·(-176)$, el signo pasa al coeficiente.\n\n'),
     'c': r'''Todo entero distinto de 0 divide a 0, porque $0 = n·0$. Entonces buscamos el mayor divisor de $-26$, que es 26.

**Respuesta:** el MCD es 26, y $26 = (-1)·(-26) + 0·0$.''',
     'd': r'''$756 = 27·28 + 0$

El resto es 0 en la primera división: $28 \mid 756$. Entonces el MCD es el menor de los dos.

**Respuesta:** el MCD es 28, y $28 = 1·28 + 0·756$.''',
     'e': mcd(1369, 2597), 'f': mcd(2689, 4001),
     'g': r'''$7983 = 1·7982 + 1$<br>
$7982 = 7982·1 + 0$

El último resto distinto de 0 es 1. Se despeja de la primera división: $1 = 7983 - 7982$.

**Respuesta:** el MCD es 1, y $1 = (-1)·7982 + 1·7983$. Pasa lo mismo con dos números seguidos cualesquiera.'''}
P = {'a': (210, 567), 'b': (480, -176), 'c': (-26, 0), 'd': (28, 756), 'e': (1369, 2597), 'f': (2689, 4001), 'g': (7982, 7983)}
ex('3.10', M('Calculá el MCD de cada par y escribilo como combinación lineal de los dos números.\n\n' + incisos({k: f'${a}$ y ${b}$' for k, (a, b) in P.items()})),
   M('Primero dividimos hasta llegar a resto 0. Después vamos de abajo hacia arriba: en cada renglón reemplazamos el resto más chico por la cuenta de la que salió.\n\n'
     + '\n\n'.join(f'**{k})** MCD de ${P[k][0]}$ y ${P[k][1]}$\n\n{t}' for k, t in S.items())
     + '\n\nCuando el MCD es 1, como en e, f y g, los números se llaman **coprimos**.\n\nLa combinación lineal no es única: si llegaste a otros coeficientes, hacé la cuenta y fijate si da el MCD.'))

assert [(u, (2490 - 33 * u) // 29) for u in range(76) if (2490 - 33 * u) % 29 == 0] == [(28, 54), (57, 21)]
assert 33 * -17430 + 29 * 19920 == 2490 and (-17430 + 29 * 602, 19920 - 33 * 602) == (28, 54)
ex('3.11', 'Una persona gasta 249 pesos en juguetes. Compra unicornios de 3,30 pesos y dinosaurios de 2,90 pesos. ¿Cuántos compró de cada uno?',
   M(r'''**Planteo.** Llamamos $u$ a los unicornios y $d$ a los dinosaurios: $3{,}30u + 2{,}90d = 249$

Multiplicamos por 10 para trabajar con enteros: $33u + 29d = 2490$

**Una solución entera.** Aplicamos Euclides a 33 y 29:

$33 = 1·29 + 4$<br>
$29 = 7·4 + 1$

Volvemos hacia arriba: $1 = 29 - 7·4$. Reemplazamos $4 = 33 - 29$: $1 = 8·29 - 7·33$

Multiplicamos por 2490: $2490 = 33·(-17430) + 29·19920$

Da $u = -17430$ y $d = 19920$. Cumple la ecuación, pero no puede haber una cantidad negativa.

**Todas las soluciones.** Si sumamos 29 unicornios y sacamos 33 dinosaurios, el total no cambia. Lo hacemos $t$ veces:

$u = -17430 + 29t$

$d = 19920 - 33t$

**Las que sirven.** Ninguna cantidad puede ser negativa:

- $u \ge 0$ pide $t \ge 601{,}03…$
- $d \ge 0$ pide $t \le 603{,}63…$

Entonces $t$ puede ser 602 o 603.

| t | Unicornios | Dinosaurios |
|:-:|:-:|:-:|
| 602 | 28 | 54 |
| 603 | 57 | 21 |

**Control:**

- 28 y 54: $92{,}40 + 156{,}60 = 249$
- 57 y 21: $188{,}10 + 60{,}90 = 249$

**Respuesta:** hay dos posibilidades: **28 unicornios y 54 dinosaurios, o 57 unicornios y 21 dinosaurios.** Con los datos del problema no se puede saber cuál de las dos fue.'''))

T = 10000
primo = [False, False] + [True] * (T - 1)
for i in range(2, 101):
    if primo[i]: primo[i * i::i] = [False] * len(primo[i * i::i])


def sumas(n): return [(p, n - p) for p in range(2, n // 2 + 1) if primo[p] and primo[n - p]]


assert all(any(primo[p] and primo[n - p] for p in range(2, n // 2 + 1)) for n in range(4, T + 1, 2))
ex('3.12', 'Demostrá que todo número par mayor que 2 es la suma de dos primos. (La guía lo deja como desafío, con premio para quien lo logre.)',
   M(r'''**Nadie lo demostró todavía.** Es la **conjetura de Goldbach**, planteada en 1742, y sigue siendo un problema abierto. Acá no hay una solución para mostrar.

Lo que sí se puede hacer es probar casos:

| Par | Sumas de dos primos |
|:-:|---|
''' + '\n'.join(f"| {n} | {' ; '.join(f'{p} + {q}' for p, q in sumas(n))} |" for n in range(4, 30, 2)) + r'''

El programa de este repositorio lo comprobó para todos los pares hasta 10 000. Con computadoras se llegó mucho más lejos, hasta $4·10^{18}$, y nunca apareció un contraejemplo.

**Por qué no alcanza:** los pares son infinitos. Por más casos que se prueben, siempre quedan otros sin revisar. Para demostrarla hace falta un argumento que sirva para todos, como los de los ejercicios 3.7 a 3.9. Para refutarla alcanzaría con un solo par que falle.'''))
