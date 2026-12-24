# Tema 4 · Funciones proposicionales y cuantificadores

[← Volver al índice](../README.md) · [Descargar en PDF](tema-4.pdf)

Ejercicios 1 a 5 de la segunda parte de la guía GTP2 (segundo cuatrimestre de 2025). Intentá resolver cada ejercicio antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

**Función proposicional.** Es una expresión con una variable, como $`P(x)`$: «x es par». Sola no es verdadera ni falsa. Se vuelve proposición de dos maneras:

- **Reemplazando** la variable: $`P(4)`$ es V y $`P(5)`$ es F.
- **Cuantificando** la variable, con ∀ o ∃.

| Símbolo | Se lee | Es V cuando |
|:-:|---|---|
| ∀ | para todo | la cumplen todos |
| ∃ | existe al menos uno | la cumple uno o más |

Los dos puntos se leen «se cumple que» o «tal que». La guía a veces usa una barra (/) en ese lugar.

**Cómo decidir si es V o F**

- Para probar que un **∀ es falso** alcanza con un contraejemplo.
- Para probar que un **∃ es verdadero** alcanza con un ejemplo.
- Para probar que un ∀ es verdadero, o que un ∃ es falso, hay que revisar todos los casos.

**Cómo negar.** Cambia el cuantificador y se niega lo que sigue:

- $`\text{∼}[\forall x: P(x)] \equiv \exists x: \text{∼}P(x)`$
- $`\text{∼}[\exists x: P(x)] \equiv \forall x: \text{∼}P(x)`$

La negación siempre tiene el valor de verdad contrario.

**Error típico:** creer que lo contrario de «todos cumplen» es «ninguno cumple». Lo contrario es «**al menos uno no** cumple».

**Conjuntos de números:** $`ℕ`$ naturales, $`ℤ`$ enteros, $`ℚ`$ racionales, $`ℝ`$ reales. El signo + arriba deja solo los positivos: $`ℤ^+,`$ $`ℝ^+.`$

### Ejercicio 4.1

Escribí con funciones proposicionales. Usá cuantificadores cuando haga falta.

**a)** 1 es par.

**b)** 9 es impar.

**c)** Roberto es psicólogo.

**d)** Eugenia no está distraída.

**e)** Todos los números reales son positivos.

**f)** Algunos números enteros son múltiplos de 7.

**g)** Ningún triángulo es cuadrado.

**h)** Todos los números racionales tienen coseno negativo.

**i)** Nadie es perfecto.

<details>
<summary><b>Ver solución</b></summary>

**De a a d se habla de alguien o algo en particular.** No hace falta cuantificar: se reemplaza la variable.

**a)** $`P(x)`$: «x es par». **Queda** $`P(1).`$ Es falsa.

**b)** $`I(x)`$: «x es impar». **Queda** $`I(9).`$ Es verdadera.

**c)** $`S(x)`$: «x es psicólogo»; r: Roberto. **Queda** $`S(r).`$

**d)** $`D(x)`$: «x está distraída»; e: Eugenia. **Queda** $`\text{∼}D(e).`$

**De e a i se habla de todos, de algunos o de ninguno.** Hace falta un cuantificador.

**e)** «Todos» pide ∀. **Queda** $`\forall x \in ℝ: x > 0.`$ Es falsa: el 0 no es positivo.

**f)** «Algunos» pide ∃. **Queda** $`\exists x \in ℤ: 7 \mid x.`$ Es verdadera, por ejemplo con 14.

**g)** $`T(x)`$: «x es un triángulo»; $`C(x)`$: «x es un cuadrado». Decir «ninguno» es decir que todos los triángulos **no** son cuadrados. **Queda** $`\forall x: T(x) \to \text{∼}C(x)`$

También vale $`\text{∼}[\exists x: T(x) \land C(x)]`$: no existe una figura que sea las dos cosas. Es verdadera.

**h)** **Queda** $`\forall x \in ℚ: \cos\,x < 0.`$ Es falsa: 0 es racional y $`\cos\,0 = 1.`$

**i)** $`P(x)`$: «x es perfecto», donde x es una persona. **Queda** $`\forall x: \text{∼}P(x)`$

También vale $`\text{∼}[\exists x: P(x)]`$: no existe una persona perfecta.

**Ojo:** «nadie es perfecto» no es $`\text{∼}[\forall x: P(x)].`$ Eso dice «no todos son perfectos», y deja abierta la posibilidad de que alguno lo sea.

</details>

---

### Ejercicio 4.2

Decí si cada proposición es verdadera o falsa.

**a)** $`\forall x \in ℤ: x^2 \ge 0`$

**b)** $`\forall x \in ℝ: \text{sen}\,x > 0`$

**c)** $`\exists x \in ℕ: x`$ es par

**d)** $`\exists x \in ℝ: x^4 > -9`$

<details>
<summary><b>Ver solución</b></summary>

**a) Verdadera.** Un entero por sí mismo nunca da negativo: si es positivo o negativo, el cuadrado es positivo, y $`0^2 = 0.`$

**b) Falsa.** Contraejemplo: $`x = 0.`$ Como $`\text{sen}\,0 = 0,`$ no es mayor que 0.

**c) Verdadera.** Ejemplo: $`x = 2.`$

**d) Verdadera.** Ejemplo: $`x = 0,`$ porque $`0 > -9.`$

En d la cumplen todos los reales, porque $`x^4`$ nunca es negativo. Eso no molesta: ∃ pide **al menos uno**.

</details>

---

### Ejercicio 4.3

Escribí cada premisa en símbolos, negala y pasá la negación a palabras. Después decí si la premisa y su negación son V o F.

**a)** El cuadrado de todo número real es mayor que 2.

**b)** Hay enteros cuyo cubo, aumentado en 1, es igual al cubo del siguiente.

**c)** Todo número real cuyo cuadrado es menor que 9 está entre −3 y 3.

**d)** Algunos números reales tienen logaritmo negativo.

**e)** Todo número real positivo tiene tangente positiva.

<details>
<summary><b>Ver solución</b></summary>

**a)**

- **Premisa:** $`\forall x \in ℝ: x^2 > 2.`$ **Falsa:** con $`x = 1`$ da $`1 > 2,`$ que no se cumple.
- **Negación:** $`\exists x \in ℝ: x^2 \le 2.`$ **Verdadera:** sirve ese mismo 1.
- **En palabras:** hay al menos un número real cuyo cuadrado es menor o igual que 2.

**b)**

- **Premisa:** $`\exists x \in ℤ: x^3 + 1 = (x + 1)^3.`$ **Verdadera:** con $`x = 0`$ da $`1 = 1.`$
- **Negación:** $`\forall x \in ℤ: x^3 + 1 \neq (x + 1)^3.`$ **Falsa:** el 0 es un contraejemplo.
- **En palabras:** para todo entero, su cubo aumentado en 1 es distinto del cubo del siguiente.

¿Cuáles la cumplen? Desarrollamos el cubo: $`x^3 + 1 = x^3 + 3x^2 + 3x + 1`$

Simplificamos: $`0 = 3x \cdot (x + 1)`$

Son exactamente dos: 0 y −1.

**c)**

- **Premisa:** $`\forall x \in ℝ: x^2 < 9 \to -3 < x < 3.`$ **Verdadera:** si $`x \ge 3`$ o $`x \le -3,`$ el cuadrado es 9 o más. Entonces, si es menor que 9, x está entre −3 y 3.
- **Negación:** $`\exists x \in ℝ: x^2 < 9 \land (x \le -3 \lor x \ge 3).`$ **Falsa.**
- **En palabras:** hay al menos un número real cuyo cuadrado es menor que 9 y que no está entre −3 y 3.

Al negar una implicación queda el antecedente **y** la negación del consecuente: $`\text{∼}(p \to q) \equiv p \land \text{∼}q`$

**d)** El logaritmo solo existe para números positivos, así que x se toma en $`ℝ^+.`$

- **Premisa:** $`\exists x \in ℝ^+: \log\,x < 0.`$ **Verdadera:** $`\log\,\text{0,1} = -1.`$
- **Negación:** $`\forall x \in ℝ^+: \log\,x \ge 0.`$ **Falsa:** 0,1 es un contraejemplo.
- **En palabras:** el logaritmo de todo número real positivo es mayor o igual que 0.

**e)** Hablamos de los x positivos que tienen tangente (en $`\pi/2,`$ por ejemplo, no existe).

- **Premisa:** $`\forall x \in ℝ^+: \tan\,x > 0.`$ **Falsa:** $`\tan\,(3\pi/4) = -1.`$
- **Negación:** $`\exists x \in ℝ^+: \tan\,x \le 0.`$ **Verdadera:** sirve $`3\pi/4.`$
- **En palabras:** hay al menos un número real positivo cuya tangente es menor o igual que 0.

**Resumen**

| Inciso | Premisa | Negación |
|:-:|:-:|:-:|
| a | F | V |
| b | V | F |
| c | V | F |
| d | V | F |
| e | F | V |

</details>

---

### Ejercicio 4.4

Sea $`A = \{x \in ℤ : x \in [0, 5]\}.`$ Decí si cada proposición es verdadera o falsa.

**a)** $`\forall x \in A: x^2 - 5x + 6 = 0`$

**b)** $`\exists x \in A: x^3 + x^2 - 2x = 0`$

**c)** $`\forall x \in A, \exists y \in A: x + y = 4`$

<details>
<summary><b>Ver solución</b></summary>

Primero escribimos los elementos. Son los enteros de 0 a 5, con los extremos incluidos: $`A = \{0, 1, 2, 3, 4, 5\}`$

**a) Falsa.** Contraejemplo: con $`x = 0`$ da $`6 = 0,`$ que no se cumple. Solo la cumplen 2 y 3, y ∀ pide que la cumplan todos.

**b) Verdadera.** Ejemplo: con $`x = 0`$ da $`0 = 0.`$

Si queremos encontrarlos todos, sacamos factor común: $`x \cdot (x^2 + x - 2) = 0`$

Factoreamos el paréntesis: $`x \cdot (x - 1) \cdot (x + 2) = 0`$

Las soluciones son 0, 1 y −2. De ellas, 0 y 1 están en A.

**c) Falsa.** Para cada x buscamos su y, que tiene que ser $`y = 4 - x`$:

| x | y | ¿y está en A? |
|:-:|:-:|:-:|
| 0 | 4 | sí |
| 1 | 3 | sí |
| 2 | 2 | sí |
| 3 | 1 | sí |
| 4 | 0 | sí |
| 5 | −1 | **no** |

El 5 es un contraejemplo: necesitaría $`y = -1,`$ que no está en A.

</details>

---

### Ejercicio 4.5

Sea $`B = \{x : x \in ℤ^+, x \le 4\}.`$ Decí si cada proposición es verdadera o falsa, y escribí su negación.

**a)** $`\forall x \in B: x - 1 < 2`$

**b)** $`\forall x \in B, \exists y \in B: x^2 + y^2 \ge 8`$

**c)** $`\exists x \in B, \exists y \in B: x - y = 0`$

<details>
<summary><b>Ver solución</b></summary>

Los elementos son los enteros positivos hasta 4: $`B = \{1, 2, 3, 4\}.`$ El 0 no está, porque no es positivo.

Cuando hay dos cuantificadores, al negar cambian **los dos**, y se mantiene el orden.

**a) Falsa.** Contraejemplo: con $`x = 3`$ da $`2 < 2,`$ que no se cumple.

**Negación:** $`\exists x \in B: x - 1 \ge 2.`$ Es verdadera, con ese mismo 3.

**b) Verdadera.** Para cualquier x elegimos $`y = 4.`$ Como $`y^2 = 16,`$ la suma ya pasa de 8:

| x | y | Suma |
|:-:|:-:|:-:|
| 1 | 4 | 1 + 16 = 17 |
| 2 | 4 | 4 + 16 = 20 |
| 3 | 4 | 9 + 16 = 25 |
| 4 | 4 | 16 + 16 = 32 |

**Negación:** $`\exists x \in B, \forall y \in B: x^2 + y^2 < 8.`$ Es falsa.

**c) Verdadera.** Ejemplo: $`x = 1,`$ $`y = 1.`$ Nada obliga a que x e y sean distintos.

**Negación:** $`\forall x \in B, \forall y \in B: x - y \neq 0.`$ Es falsa.

**Ojo con el orden.** En b, primero nos dan x y después elegimos y. Si el orden fuera $`\exists y, \forall x,`$ un mismo y tendría que servir para todos los x. Acá también se cumple, con $`y = 4,`$ pero en general son afirmaciones distintas.

</details>
