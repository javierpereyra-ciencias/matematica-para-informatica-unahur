# Tema 3 · Divisibilidad entera

[← Volver al índice](../README.md) · [Descargar en PDF](tema-3.pdf)

Ejercicios 1 a 12 de la primera parte de la guía GTP2 (segundo cuatrimestre de 2025). Intentá resolver cada ejercicio antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

**División entera.** Al dividir $`a`$ por $`b`$ (con $`b \neq 0`$) hay un único cociente $`q`$ y un único resto $`r`$ que cumplen:

$`a = b \cdot q + r,`$ con $`0 \le r < |b|`$

El resto **nunca es negativo**, aunque $`a`$ o $`b`$ lo sean.

**Divide a.** $`a \mid b`$ se lee «a divide a b». Significa que $`b = a \cdot k`$ para algún entero $`k`$: la división da resto 0. Si no divide, se escribe $`a \nmid b.`$ El divisor no puede ser 0.

**Ejemplo.** $`3 \mid 12`$ porque $`12 = 3 \cdot 4.`$ En cambio $`5 \nmid 12.`$

**MCD.** Es el mayor entero positivo que divide a los dos números. Se calcula con el **algoritmo de Euclides**: se divide, después se divide el divisor por el resto, y así hasta llegar a resto 0. El último resto distinto de 0 es el MCD.

**Combinación lineal.** El MCD siempre se puede escribir como $`x \cdot a + y \cdot b,`$ con $`x`$ e $`y`$ enteros. Se obtiene recorriendo las divisiones de Euclides de abajo hacia arriba.

**Cómo demostrar.** Casi todas las pruebas siguen el mismo camino: pasar $`a \mid b`$ a $`b = a \cdot k,`$ operar, y sacar factor común para volver a leer «divide».

**Error típico:** creer que unos ejemplos alcanzan para demostrar. Los ejemplos no prueban que algo vale siempre. Pero un solo contraejemplo sí alcanza para probar que **no** vale siempre.

### Ejercicio 3.1

Hallá el cociente y el resto de dividir cada número por 96 y por −96.

**a)** $`527`$

**b)** $`-741`$

**c)** $`29`$

**d)** $`0`$

**e)** $`-14`$

<details>
<summary><b>Ver solución</b></summary>

Buscamos el mayor múltiplo de 96 que no se pase del número. Lo que falta para llegar es el resto.

**a)** $`527 = 96 \cdot 5 + 47`$<br>
$`527 = (-96) \cdot (-5) + 47`$

**b)** $`-741 = 96 \cdot (-8) + 27`$<br>
$`-741 = (-96) \cdot 8 + 27`$

**c)** $`29 = 96 \cdot 0 + 29`$<br>
$`29 = (-96) \cdot 0 + 29`$

**d)** $`0 = 96 \cdot 0 + 0`$<br>
$`0 = (-96) \cdot 0 + 0`$

**e)** $`-14 = 96 \cdot (-1) + 82`$<br>
$`-14 = (-96) \cdot 1 + 82`$

| Número | Dividido 96 | Dividido −96 |
|:-:|:-:|:-:|
| $`527`$ | $`q = 5,`$ $`r = 47`$ | $`q = -5,`$ $`r = 47`$ |
| $`-741`$ | $`q = -8,`$ $`r = 27`$ | $`q = 8,`$ $`r = 27`$ |
| $`29`$ | $`q = 0,`$ $`r = 29`$ | $`q = 0,`$ $`r = 29`$ |
| $`0`$ | $`q = 0,`$ $`r = 0`$ | $`q = 0,`$ $`r = 0`$ |
| $`-14`$ | $`q = -1,`$ $`r = 82`$ | $`q = 1,`$ $`r = 82`$ |

Al cambiar el signo del divisor cambia el signo del cociente, y el resto queda igual.

**Ojo con b y e.** En b, $`741 = 96 \cdot 7 + 69,`$ pero el cociente de $`-741`$ no es $`-7`$: quedaría resto $`-69.`$ Hay que bajar uno más, hasta $`96 \cdot (-8) = -768.`$ De ahí a $`-741`$ faltan 27.

**Al programar:** el operador `%` no siempre da este resto. En C, Java y JavaScript, `-14 % 96` da `-14`. En Python da `82`.

</details>

---

### Ejercicio 3.2

Hallá el cociente $`q`$ y el resto $`r`$ de dividir $`a`$ por $`b.`$

**a)** $`a = 23,`$ $`b = 7`$

**b)** $`a = -115,`$ $`b = 12`$

**c)** $`a = 0,`$ $`b = 42`$

**d)** $`a = 37,`$ $`b = 1`$

**e)** $`a = 434,`$ $`b = 31`$

**f)** $`a = -644,`$ $`b = 85`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`23 = 7 \cdot 3 + 2.`$ **Cociente 3, resto 2.**

**b)** $`-115 = 12 \cdot (-10) + 5.`$ **Cociente −10, resto 5.** Con $`q = -9`$ llegaríamos a $`-108,`$ que se pasa de $`-115.`$

**c)** $`0 = 42 \cdot 0 + 0.`$ **Cociente 0, resto 0.**

**d)** $`37 = 1 \cdot 37 + 0.`$ **Cociente 37, resto 0.** Al dividir por 1 el resto siempre es 0.

**e)** $`434 = 31 \cdot 14 + 0.`$ **Cociente 14, resto 0.** El resto es 0, así que $`31 \mid 434.`$

**f)** $`-644 = 85 \cdot (-8) + 36.`$ **Cociente −8, resto 36.** Con $`q = -7`$ llegaríamos a $`-595,`$ que se pasa de $`-644.`$

</details>

---

### Ejercicio 3.3

Tres personas tienen edades consecutivas. Al dividirlas por 9, dos dan cociente 6 y la otra da cociente 7. ¿Qué edades tienen?

<details>
<summary><b>Ver solución</b></summary>

**Cociente 6:** el número va de $`9 \cdot 6 = 54`$ a $`54 + 8 = 62.`$

**Cociente 7:** el número va de $`9 \cdot 7 = 63`$ a $`63 + 8 = 71.`$

Las edades son seguidas, así que tienen que estar justo donde se pasa de un grupo al otro: entre 62 y 63. Como dos tienen cociente 6, son las dos últimas de ese grupo, 61 y 62. La otra es la primera del siguiente, 63.

**Control:** $`61 = 9 \cdot 6 + 7;`$ $`62 = 9 \cdot 6 + 8;`$ $`63 = 9 \cdot 7 + 0.`$

**Respuesta:** tienen 61, 62 y 63 años.

</details>

---

### Ejercicio 3.4

Sean $`a,`$ $`b,`$ $`c`$ y $`d`$ enteros. Demostrá:

**a)** Si $`a \mid b`$ y $`c \mid d,`$ entonces $`ac \mid db.`$

**b)** Si $`a \mid b,`$ entonces $`ac \mid bc.`$

**c)** Si $`ac \mid bc,`$ entonces $`a \mid b.`$

<details>
<summary><b>Ver solución</b></summary>

Los divisores no pueden ser 0. Por eso en b y c suponemos $`c \neq 0.`$

**a)** Por hipótesis hay enteros $`k`$ y $`m`$ con $`b = a \cdot k`$ y $`d = c \cdot m.`$

Multiplicamos: $`db = (cm) \cdot (ak)`$

Reordenamos: $`db = ac \cdot (km)`$

Como $`km`$ es entero, $`ac \mid db.`$ **Queda demostrado.**

**b)** Por hipótesis $`b = a \cdot k,`$ con $`k`$ entero.

Multiplicamos los dos lados por $`c`$: $`bc = ac \cdot k`$

Entonces $`ac \mid bc.`$ **Queda demostrado.**

**c)** Por hipótesis $`bc = ac \cdot k,`$ con $`k`$ entero.

Pasamos todo a un lado: $`bc - ack = 0`$

Sacamos factor común: $`c \cdot (b - ak) = 0`$

Como $`c \neq 0,`$ el otro factor es 0: $`b = a \cdot k`$

Entonces $`a \mid b.`$ **Queda demostrado.**

**Ojo:** en c hace falta que $`c`$ no sea 0. Es lo que permite «simplificar» la $`c.`$ En el ejercicio 3.5 b se ve qué pasa si es 0.

</details>

---

### Ejercicio 3.5

Encontrá valores enteros de $`a,`$ $`b`$ y $`c`$ que muestren que estas afirmaciones **no** valen siempre.

**a)** $`a \mid (b + c) \to (a \mid b) \lor (a \mid c)`$

**b)** $`(a \mid b) \leftrightarrow (ac \mid bc)`$

**c)** $`(a \mid bc) \to (a \mid b) \lor (a \mid c)`$

**d)** $`(a \mid b) \land (c \mid b) \to (ac \mid b)`$

<details>
<summary><b>Ver solución</b></summary>

Una implicación falla cuando el antecedente es V y el consecuente es F.

**a)** $`a = 5,`$ $`b = 2,`$ $`c = 3.`$

- $`5 \mid (2 + 3),`$ porque $`2 + 3 = 5`$: **V**.
- $`5 \mid 2`$ o $`5 \mid 3`$: **F**.

**b)** Por el ejercicio 3.4, con $`c \neq 0`$ vale siempre. El único caso que puede fallar es $`c = 0.`$ Tomamos $`a = 2,`$ $`b = 4,`$ $`c = 0.`$

- $`2 \mid 4`$: **V**.
- $`ac = 0,`$ y 0 no puede ser divisor. Entonces $`ac \mid bc`$: **F**.

Los dos lados tienen distinto valor.

Hay textos que aceptan $`0 \mid 0,`$ porque $`0 = 0 \cdot k.`$ Con esa definición sirve $`a = 2,`$ $`b = 3,`$ $`c = 0`$: $`2 \mid 3`$ es F, y $`0 \mid 0`$ es V. También falla.

**c)** $`a = 6,`$ $`b = 2,`$ $`c = 3.`$

- $`6 \mid 2 \cdot 3,`$ porque $`2 \cdot 3 = 6`$: **V**.
- $`6 \mid 2`$ o $`6 \mid 3`$: **F**.

**d)** $`a = 4,`$ $`b = 12,`$ $`c = 6.`$

- $`4 \mid 12`$ y $`6 \mid 12`$: **V**.
- $`4 \cdot 6 = 24,`$ y $`24 \mid 12`$: **F**.

**Hay muchas otras respuestas correctas.**

</details>

---

### Ejercicio 3.6

Sean $`a,`$ $`b`$ y $`c`$ enteros positivos con $`a \mid bc.`$ ¿Es seguro que $`a \mid b`$ y $`a \mid c`$? Da ejemplos.

<details>
<summary><b>Ver solución</b></summary>

**No es seguro.** Puede dividir a uno solo, o a ninguno.

- **A uno solo:** $`5 \mid 10 \cdot 3,`$ porque $`30 = 5 \cdot 6.`$ Se cumple $`5 \mid 10,`$ pero $`5 \nmid 3.`$
- **A ninguno:** $`6 \mid 2 \cdot 3,`$ pero $`6 \nmid 2`$ y $`6 \nmid 3.`$ Una parte del 6 está en cada factor.

A veces sí divide a los dos: $`2 \mid 4 \cdot 6,`$ $`2 \mid 4`$ y $`2 \mid 6.`$ Pero no se puede asegurar.

**Para recordar:** si $`a`$ es primo y $`a \mid bc,`$ entonces divide **al menos a uno** de los dos. El 5 es primo; el 6 no.

</details>

---

### Ejercicio 3.7

Sean $`a`$ y $`b`$ enteros positivos. Demostrá que si $`b \mid a`$ y $`b \mid (a + 2),`$ entonces $`b = 1`$ o $`b = 2.`$

<details>
<summary><b>Ver solución</b></summary>

Por hipótesis hay enteros $`k`$ y $`m`$ con:

$`a = b \cdot k`$

$`a + 2 = b \cdot m`$

A la segunda le restamos la primera: $`2 = b \cdot m - b \cdot k`$

Sacamos factor común: $`2 = b \cdot (m - k)`$

Como $`m - k`$ es entero, $`b \mid 2.`$ Los únicos divisores positivos de 2 son 1 y 2.

**Entonces $`b = 1`$ o $`b = 2.`$ Queda demostrado.**

**Los dos casos existen:** con $`a = 4,`$ tanto 1 como 2 dividen a 4 y a 6.

</details>

---

### Ejercicio 3.8

Sea $`n`$ un entero positivo impar. Demostrá que $`8 \mid (n^2 - 1).`$

<details>
<summary><b>Ver solución</b></summary>

Como $`n`$ es impar, $`n = 2k + 1`$ con $`k`$ entero.

Reemplazamos: $`n^2 - 1 = (2k + 1)^2 - 1`$

Desarrollamos el cuadrado: $`n^2 - 1 = 4k^2 + 4k + 1 - 1`$

Sacamos factor común: $`n^2 - 1 = 4 \cdot k \cdot (k + 1)`$

Ahora miramos $`k \cdot (k + 1)`$: son dos números seguidos, así que uno de los dos es par. Su producto es par y se escribe $`2t,`$ con $`t`$ entero.

Reemplazamos: $`n^2 - 1 = 4 \cdot 2t = 8t`$

**Entonces $`8 \mid (n^2 - 1).`$ Queda demostrado.**

**Control con** $`n = 7`$: $`49 - 1 = 48 = 8 \cdot 6.`$

</details>

---

### Ejercicio 3.9

Sean $`a`$ y $`b`$ enteros positivos impares. Demostrá que $`2 \mid (a^2 + b^2),`$ pero $`4 \nmid (a^2 + b^2).`$

<details>
<summary><b>Ver solución</b></summary>

Escribimos $`a = 2k + 1`$ y $`b = 2m + 1,`$ con $`k`$ y $`m`$ enteros. Usamos letras distintas porque $`a`$ y $`b`$ pueden ser distintos.

$`a^2 = 4k^2 + 4k + 1`$

$`b^2 = 4m^2 + 4m + 1`$

Sumamos: $`a^2 + b^2 = 4 \cdot (k^2 + k + m^2 + m) + 2`$

Llamamos $`t`$ al paréntesis, que es entero: $`a^2 + b^2 = 4t + 2`$

**Divide 2:** $`4t + 2 = 2 \cdot (2t + 1),`$ así que $`2 \mid (a^2 + b^2).`$

**No divide 4:** $`4t + 2`$ es justamente una división por 4 con cociente $`t`$ y resto 2. Como el resto no es 0, $`4 \nmid (a^2 + b^2).`$

**Quedan demostradas las dos partes.**

**Control con** $`a = 3`$ y $`b = 5`$: $`9 + 25 = 34 = 4 \cdot 8 + 2.`$

</details>

---

### Ejercicio 3.10

Calculá el MCD de cada par y escribilo como combinación lineal de los dos números.

**a)** $`210`$ y $`567`$

**b)** $`480`$ y $`-176`$

**c)** $`-26`$ y $`0`$

**d)** $`28`$ y $`756`$

**e)** $`1369`$ y $`2597`$

**f)** $`2689`$ y $`4001`$

**g)** $`7982`$ y $`7983`$

<details>
<summary><b>Ver solución</b></summary>

Primero dividimos hasta llegar a resto 0. Después vamos de abajo hacia arriba: en cada renglón reemplazamos el resto más chico por la cuenta de la que salió.

**a)** MCD de $`210`$ y $`567`$

$`567 = 2 \cdot 210 + 147`$<br>
$`210 = 1 \cdot 147 + 63`$<br>
$`147 = 2 \cdot 63 + 21`$<br>
$`63 = 3 \cdot 21 + 0`$

El último resto distinto de 0 es 21. Volvemos hacia arriba:

- $`21 = 147 - 2 \cdot 63`$
- $`21 = 3 \cdot 147 - 2 \cdot 210`$ · *usando* $`63 = 210 - 147`$
- $`21 = 3 \cdot 567 - 8 \cdot 210`$ · *usando* $`147 = 567 - 2 \cdot 210`$

**Respuesta:** el MCD es 21, y $`21 = (-8) \cdot 210 + 3 \cdot 567.`$

**b)** MCD de $`480`$ y $`-176`$

El signo no cambia el MCD. Trabajamos con 480 y 176, y ponemos el signo al final.

$`480 = 2 \cdot 176 + 128`$<br>
$`176 = 1 \cdot 128 + 48`$<br>
$`128 = 2 \cdot 48 + 32`$<br>
$`48 = 1 \cdot 32 + 16`$<br>
$`32 = 2 \cdot 16 + 0`$

El último resto distinto de 0 es 16. Volvemos hacia arriba:

- $`16 = 48 - 32`$
- $`16 = 3 \cdot 48 - 128`$ · *usando* $`32 = 128 - 2 \cdot 48`$
- $`16 = 3 \cdot 176 - 4 \cdot 128`$ · *usando* $`48 = 176 - 128`$
- $`16 = 11 \cdot 176 - 4 \cdot 480`$ · *usando* $`128 = 480 - 2 \cdot 176`$

Como $`11 \cdot 176 = (-11) \cdot (-176),`$ el signo pasa al coeficiente.

**Respuesta:** el MCD es 16, y $`16 = (-4) \cdot 480 + (-11) \cdot (-176).`$

**c)** MCD de $`-26`$ y $`0`$

Todo entero distinto de 0 divide a 0, porque $`0 = n \cdot 0.`$ Entonces buscamos el mayor divisor de $`-26,`$ que es 26.

**Respuesta:** el MCD es 26, y $`26 = (-1) \cdot (-26) + 0 \cdot 0.`$

**d)** MCD de $`28`$ y $`756`$

$`756 = 27 \cdot 28 + 0`$

El resto es 0 en la primera división: $`28 \mid 756.`$ Entonces el MCD es el menor de los dos.

**Respuesta:** el MCD es 28, y $`28 = 1 \cdot 28 + 0 \cdot 756.`$

**e)** MCD de $`1369`$ y $`2597`$

$`2597 = 1 \cdot 1369 + 1228`$<br>
$`1369 = 1 \cdot 1228 + 141`$<br>
$`1228 = 8 \cdot 141 + 100`$<br>
$`141 = 1 \cdot 100 + 41`$<br>
$`100 = 2 \cdot 41 + 18`$<br>
$`41 = 2 \cdot 18 + 5`$<br>
$`18 = 3 \cdot 5 + 3`$<br>
$`5 = 1 \cdot 3 + 2`$<br>
$`3 = 1 \cdot 2 + 1`$<br>
$`2 = 2 \cdot 1 + 0`$

El último resto distinto de 0 es 1. Volvemos hacia arriba:

- $`1 = 3 - 2`$
- $`1 = 2 \cdot 3 - 5`$ · *usando* $`2 = 5 - 3`$
- $`1 = 2 \cdot 18 - 7 \cdot 5`$ · *usando* $`3 = 18 - 3 \cdot 5`$
- $`1 = 16 \cdot 18 - 7 \cdot 41`$ · *usando* $`5 = 41 - 2 \cdot 18`$
- $`1 = 16 \cdot 100 - 39 \cdot 41`$ · *usando* $`18 = 100 - 2 \cdot 41`$
- $`1 = 55 \cdot 100 - 39 \cdot 141`$ · *usando* $`41 = 141 - 100`$
- $`1 = 55 \cdot 1228 - 479 \cdot 141`$ · *usando* $`100 = 1228 - 8 \cdot 141`$
- $`1 = 534 \cdot 1228 - 479 \cdot 1369`$ · *usando* $`141 = 1369 - 1228`$
- $`1 = 534 \cdot 2597 - 1013 \cdot 1369`$ · *usando* $`1228 = 2597 - 1369`$

**Respuesta:** el MCD es 1, y $`1 = (-1013) \cdot 1369 + 534 \cdot 2597.`$

**f)** MCD de $`2689`$ y $`4001`$

$`4001 = 1 \cdot 2689 + 1312`$<br>
$`2689 = 2 \cdot 1312 + 65`$<br>
$`1312 = 20 \cdot 65 + 12`$<br>
$`65 = 5 \cdot 12 + 5`$<br>
$`12 = 2 \cdot 5 + 2`$<br>
$`5 = 2 \cdot 2 + 1`$<br>
$`2 = 2 \cdot 1 + 0`$

El último resto distinto de 0 es 1. Volvemos hacia arriba:

- $`1 = 5 - 2 \cdot 2`$
- $`1 = 5 \cdot 5 - 2 \cdot 12`$ · *usando* $`2 = 12 - 2 \cdot 5`$
- $`1 = 5 \cdot 65 - 27 \cdot 12`$ · *usando* $`5 = 65 - 5 \cdot 12`$
- $`1 = 545 \cdot 65 - 27 \cdot 1312`$ · *usando* $`12 = 1312 - 20 \cdot 65`$
- $`1 = 545 \cdot 2689 - 1117 \cdot 1312`$ · *usando* $`65 = 2689 - 2 \cdot 1312`$
- $`1 = 1662 \cdot 2689 - 1117 \cdot 4001`$ · *usando* $`1312 = 4001 - 2689`$

**Respuesta:** el MCD es 1, y $`1 = 1662 \cdot 2689 + (-1117) \cdot 4001.`$

**g)** MCD de $`7982`$ y $`7983`$

$`7983 = 1 \cdot 7982 + 1`$<br>
$`7982 = 7982 \cdot 1 + 0`$

El último resto distinto de 0 es 1. Se despeja de la primera división: $`1 = 7983 - 7982.`$

**Respuesta:** el MCD es 1, y $`1 = (-1) \cdot 7982 + 1 \cdot 7983.`$ Pasa lo mismo con dos números seguidos cualesquiera.

Cuando el MCD es 1, como en e, f y g, los números se llaman **coprimos**.

La combinación lineal no es única: si llegaste a otros coeficientes, hacé la cuenta y fijate si da el MCD.

</details>

---

### Ejercicio 3.11

Una persona gasta 249 pesos en juguetes. Compra unicornios de 3,30 pesos y dinosaurios de 2,90 pesos. ¿Cuántos compró de cada uno?

<details>
<summary><b>Ver solución</b></summary>

**Planteo.** Llamamos $`u`$ a los unicornios y $`d`$ a los dinosaurios: $`\text{3,30}u + \text{2,90}d = 249`$

Multiplicamos por 10 para trabajar con enteros: $`33u + 29d = 2490`$

**Una solución entera.** Aplicamos Euclides a 33 y 29:

$`33 = 1 \cdot 29 + 4`$<br>
$`29 = 7 \cdot 4 + 1`$

Volvemos hacia arriba: $`1 = 29 - 7 \cdot 4.`$ Reemplazamos $`4 = 33 - 29`$: $`1 = 8 \cdot 29 - 7 \cdot 33`$

Multiplicamos por 2490: $`2490 = 33 \cdot (-17430) + 29 \cdot 19920`$

Da $`u = -17430`$ y $`d = 19920.`$ Cumple la ecuación, pero no puede haber una cantidad negativa.

**Todas las soluciones.** Si sumamos 29 unicornios y sacamos 33 dinosaurios, el total no cambia. Lo hacemos $`t`$ veces:

$`u = -17430 + 29t`$

$`d = 19920 - 33t`$

**Las que sirven.** Ninguna cantidad puede ser negativa:

- $`u \ge 0`$ pide $`t \ge \text{601,03}…`$
- $`d \ge 0`$ pide $`t \le \text{603,63}…`$

Entonces $`t`$ puede ser 602 o 603.

| t | Unicornios | Dinosaurios |
|:-:|:-:|:-:|
| 602 | 28 | 54 |
| 603 | 57 | 21 |

**Control:**

- 28 y 54: $`\text{92,40} + \text{156,60} = 249`$
- 57 y 21: $`\text{188,10} + \text{60,90} = 249`$

**Respuesta:** hay dos posibilidades: **28 unicornios y 54 dinosaurios, o 57 unicornios y 21 dinosaurios.** Con los datos del problema no se puede saber cuál de las dos fue.

</details>

---

### Ejercicio 3.12

Demostrá que todo número par mayor que 2 es la suma de dos primos. (La guía lo deja como desafío, con premio para quien lo logre.)

<details>
<summary><b>Ver solución</b></summary>

**Nadie lo demostró todavía.** Es la **conjetura de Goldbach**, planteada en 1742, y sigue siendo un problema abierto. Acá no hay una solución para mostrar.

Lo que sí se puede hacer es probar casos:

| Par | Sumas de dos primos |
|:-:|---|
| 4 | 2 + 2 |
| 6 | 3 + 3 |
| 8 | 3 + 5 |
| 10 | 3 + 7 ; 5 + 5 |
| 12 | 5 + 7 |
| 14 | 3 + 11 ; 7 + 7 |
| 16 | 3 + 13 ; 5 + 11 |
| 18 | 5 + 13 ; 7 + 11 |
| 20 | 3 + 17 ; 7 + 13 |
| 22 | 3 + 19 ; 5 + 17 ; 11 + 11 |
| 24 | 5 + 19 ; 7 + 17 ; 11 + 13 |
| 26 | 3 + 23 ; 7 + 19 ; 13 + 13 |
| 28 | 5 + 23 ; 11 + 17 |

El programa de este repositorio lo comprobó para todos los pares hasta 10 000. Con computadoras se llegó mucho más lejos, hasta $`4 \cdot 10^{18},`$ y nunca apareció un contraejemplo.

**Por qué no alcanza:** los pares son infinitos. Por más casos que se prueben, siempre quedan otros sin revisar. Para demostrarla hace falta un argumento que sirva para todos, como los de los ejercicios 3.7 a 3.9. Para refutarla alcanzaría con un solo par que falle.

</details>
