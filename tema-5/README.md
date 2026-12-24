# Tema 5 · Conjuntos

[← Volver al índice](../README.md) · [Descargar en PDF](tema-5.pdf)

Ejercicios 1 a 21 de la tercera parte de la guía GTP2 (segundo cuatrimestre de 2025). Intentá resolver cada ejercicio antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

**Pertenece o está incluido.** Es la diferencia más importante del tema:

- $` \in `$ relaciona un **elemento** con un conjunto: $`2  \in  \{1, 2, 3\}`$
- $` \subseteq `$ relaciona un **conjunto** con otro: $`\{2\}  \subseteq  \{1, 2, 3\}`$

$`A  \subseteq  B`$ es V cuando todos los elementos de A están en B.

**Formas de escribir un conjunto.** Por **extensión**, se listan los elementos: $`\{1, 2, 3\}.`$ Por **comprensión**, se da la condición: $`\{x  \in  ℕ : x  \le  3\}.`$

**Conjunto vacío.** Se escribe $`\varnothing `$ y no tiene elementos. Está incluido en todos los conjuntos.

**Operaciones.** U es el conjunto universal: todos los elementos con los que se trabaja.

| Operación | Quiénes quedan |
|:-:|---|
| $`A  \cup  B`$ | los que están en A, en B o en los dos |
| $`A  \cap  B`$ | los que están en los dos |
| $`A - B`$ | los que están en A y no en B |
| $`A^c`$ | los de U que no están en A |

La guía escribe el complemento con una raya arriba o con una c. Acá usamos siempre la c, que se lee mejor cuando hay varios.

**Partes de A.** $`P(A)`$ es el conjunto de todos los subconjuntos de A. Sus elementos son conjuntos. Si A tiene $`n`$ elementos, $`P(A)`$ tiene $`2^n.`$

**Leyes.** Son las mismas del [Tema 1](../tema-1/README.md), con ∩ en lugar de ∧, ∪ en lugar de ∨ y c en lugar de ∼. Las que más se usan:

- **Diferencia:** $`A - B = A  \cap  B^c`$
- **De Morgan:** $`(A  \cup  B)^c = A^c  \cap  B^c`$ y $`(A  \cap  B)^c = A^c  \cup  B^c`$
- **Distributiva:** $`A  \cap  (B  \cup  C) = (A  \cap  B)  \cup  (A  \cap  C)`$
- **Complemento:** $`A  \cap  A^c = \varnothing `$ y $`A  \cup  A^c = U`$

**Números naturales.** La guía usa ℕ₀ cuando incluye el 0. Por eso acá ℕ empieza en 1.

### Ejercicio 5.1

Sean $`A = \{0, 2, 4, 6, 8\},`$ $`B = \{1, 2, 3, 4, 5, 6\}`$ y C el conjunto de los dígitos mayores que 3. Decí si es V o F.

**a)** $`7  \in  B`$

**b)** $`3  \notin  C`$

**c)** $`8  \in  A`$

**d)** $`5  \notin  B`$

**e)** $`0  \in  A`$

**f)** $`9  \notin  C`$

**g)** $`11  \notin  A`$

**h)** $`8  \in  B`$

**i)** $`2  \in  C`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`7  \in  B`$: **F.** B llega hasta 6.

**b)** $`3  \notin  C`$: **V.** 3 no es mayor que 3.

**c)** $`8  \in  A`$: **V.** 

**d)** $`5  \notin  B`$: **F.** El 5 sí está en B.

**e)** $`0  \in  A`$: **V.** 

**f)** $`9  \notin  C`$: **F.** 9 es un dígito mayor que 3, así que está en C.

**g)** $`11  \notin  A`$: **V.** 

**h)** $`8  \in  B`$: **F.** B llega hasta 6.

**i)** $`2  \in  C`$: **F.** 2 no es mayor que 3.

</details>

---

### Ejercicio 5.2

Representá en un mismo diagrama de Venn los conjuntos A, B y C del ejercicio 5.1. El universal U es el conjunto de los dígitos.

<details>
<summary><b>Ver solución</b></summary>

Escribimos todo por extensión: $`U = \{0, 1, 2, …, 9\}`$ y $`C = \{4, 5, 6, 7, 8, 9\}`$

Conviene empezar por el centro y seguir hacia afuera:

- **En los tres:** 4 y 6.
- **Solo en A y B:** 2. **Solo en A y C:** 8. **Solo en B y C:** 5.
- **Solo en A:** 0. **Solo en B:** 1 y 3. **Solo en C:** 7 y 9.
- **Afuera:** ninguno. Los diez dígitos ya están ubicados.

<img src="img/02.png" alt="Diagrama de Venn: dígitos ubicados en A, B y C" width="330">

</details>

---

### Ejercicio 5.3

Sean $`A = \{a, b, c\}`$ y $`B = \{1, 2\}.`$ Decí si es V o F.

**a)** $`\{a, b\}  \subseteq  A`$

**b)** $`\{a\}  \in  A`$

**c)** $`1  \in  B`$

**d)** $`\{1, 2\}  \in  B`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\{a, b\}  \subseteq  A`$: **V.** a y b están en A.

**b)** $`\{a\}  \in  A`$: **F.** El elemento de A es a, no el conjunto $`\{a\}.`$ Lo correcto es $`a  \in  A`$ o $`\{a\}  \subseteq  A.`$

**c)** $`1  \in  B`$: **V.** 

**d)** $`\{1, 2\}  \in  B`$: **F.** Los elementos de B son 1 y 2. El conjunto $`\{1, 2\}`$ está incluido en B: es el propio B.

</details>

---

### Ejercicio 5.4

Sea $`A = \{1, 2, 3\}.`$ Decí si es V o F.

**a)** $`\varnothing   \subseteq  A`$

**b)** $`\varnothing   \in  P(A)`$

**c)** $`\{2, 3\}  \in  P(A)`$

**d)** $`\{2\}  \in  P(A)`$

**e)** $`A  \in  A`$

**f)** $`\varnothing   \in  A`$

**g)** $`\varnothing   \subseteq  P(A)`$

**h)** $`2  \in  P(A)`$

**i)** $`A  \in  P(A)`$

**j)** $`A  \subseteq  A`$

<details>
<summary><b>Ver solución</b></summary>

Primero escribimos las partes de A. Son $`2^3 = 8`$:

- Sin elementos: $`\varnothing `$
- De uno: $`\{1\},`$ $`\{2\},`$ $`\{3\}`$
- De dos: $`\{1, 2\},`$ $`\{1, 3\},`$ $`\{2, 3\}`$
- De tres: $`\{1, 2, 3\}`$

**La clave:** $`X  \in  P(A)`$ quiere decir lo mismo que $`X  \subseteq  A.`$

**a)** $`\varnothing   \subseteq  A`$: **V.** El vacío está incluido en todos los conjuntos.

**b)** $`\varnothing   \in  P(A)`$: **V.** Es la misma idea que en a: es un subconjunto de A.

**c)** $`\{2, 3\}  \in  P(A)`$: **V.** Porque $`\{2, 3\}  \subseteq  A.`$

**d)** $`\{2\}  \in  P(A)`$: **V.** Porque $`\{2\}  \subseteq  A.`$

**e)** $`A  \in  A`$: **F.** Los elementos de A son 1, 2 y 3.

**f)** $`\varnothing   \in  A`$: **F.** El vacío no figura en la lista de elementos de A.

**g)** $`\varnothing   \subseteq  P(A)`$: **V.** $`P(A)`$ también es un conjunto, y el vacío está incluido en todos.

**h)** $`2  \in  P(A)`$: **F.** Los elementos de $`P(A)`$ son conjuntos. Está $`\{2\},`$ pero no 2.

**i)** $`A  \in  P(A)`$: **V.** Porque $`A  \subseteq  A.`$

**j)** $`A  \subseteq  A`$: **V.** Todo conjunto está incluido en sí mismo.

</details>

---

### Ejercicio 5.5

Sea $`A = \{a, \{b\}\}.`$ Decí si es V o F y justificá. (La guía no les pone letra a los incisos.)

**a)** $`\{b\}  \in  P(A)`$

**b)** $`\{a, \{b\}\}  \subseteq  P(A)`$

**c)** $`b  \in  A`$

**d)** $`\{\{b\}\}  \subseteq  A`$

<details>
<summary><b>Ver solución</b></summary>

A tiene **dos** elementos: a, y el conjunto $`\{b\}.`$ Pensalo como una caja que adentro tiene una a y otra caja más chica, con una b.

Sus partes son $`2^2 = 4`$: $`P(A) = \{\varnothing , \{a\}, \{\{b\}\}, \{a, \{b\}\}\}`$

**a)** $`\{b\}  \in  P(A)`$: **F.** Pide $`\{b\}  \subseteq  A,`$ o sea que b sea elemento de A. No lo es: el elemento es $`\{b\}.`$

**b)** $`\{a, \{b\}\}  \subseteq  P(A)`$: **F.** Pide que a sea elemento de $`P(A).`$ Pero los elementos de $`P(A)`$ son conjuntos, y a no figura.

**c)** $`b  \in  A`$: **F.** Está $`\{b\},`$ que no es lo mismo que b.

**d)** $`\{\{b\}\}  \subseteq  A`$: **V.** Su único elemento es $`\{b\},`$ y $`\{b\}  \in  A.`$

</details>

---

### Ejercicio 5.6

Sean $`A = \{1, 2, 3\}`$ y $`B = \{\{1\}, \{4\}, \{1, 3\}, \{2, 4\}\}.`$

**a)** Hallá $`P(A)  \cap  B.`$

**b)** Decí si es V o F: $`\{1, 3\}  \subseteq  A;`$ $`\varnothing   \subseteq  A;`$ $`\{1, 3\}  \in  P(B).`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Buscamos qué elementos de B son subconjuntos de A:

- $`\{1\}`$ sí, porque 1 está en A.
- $`\{4\}`$ no, porque 4 no está en A.
- $`\{1, 3\}`$ sí, porque 1 y 3 están en A.
- $`\{2, 4\}`$ no, porque 4 no está en A.

**Respuesta:** $`P(A)  \cap  B = \{\{1\}, \{1, 3\}\}`$

**b)**

- $`\{1, 3\}  \subseteq  A`$: **V.** 1 y 3 están en A.
- $`\varnothing   \subseteq  A`$: **V.** Vale para todo conjunto.
- $`\{1, 3\}  \in  P(B)`$: **F.** Pide $`\{1, 3\}  \subseteq  B,`$ o sea que 1 y 3 sean elementos de B. Los elementos de B son conjuntos: está $`\{1\},`$ pero no 1.

**Para comparar:** $`\{1, 3\}  \in  B`$ sí es V, porque figura en la lista de B.

</details>

---

### Ejercicio 5.7

Sean U el conjunto de los enteros de 0 a 9, $`A = \{1, 2, 3, 4\},`$ B el conjunto de los enteros de 5 a 8, $`C = \{3, 4, 5, 6\}`$ y $`D = \{3, 4\}.`$ Calculá por extensión y hacé el diagrama de Venn.

**a)** $`A  \cup  B`$

**b)** $`A  \cap  C`$

**c)** $`D  \cap  B`$

**d)** $`A^c`$

**e)** $`A - B`$

**f)** $`D - C`$

**g)** $`C  \cup  D`$

**h)** $`(A  \cap  B)^c`$

<details>
<summary><b>Ver solución</b></summary>

Por extensión, $`U = \{0, 1, …, 9\}`$ y $`B = \{5, 6, 7, 8\}.`$ En cada diagrama, lo pintado es el resultado. Si una zona pintada no tiene números, es que no hay elementos ahí.

**a)** $`A  \cup  B = \{1, 2, 3, 4, 5, 6, 7, 8\}`$

Juntamos los elementos de los dos.

<img src="img/07-a.png" alt="Diagrama de Venn: A ∪ B" width="270">

**b)** $`A  \cap  C = \{3, 4\}`$

Los que se repiten.

<img src="img/07-b.png" alt="Diagrama de Venn: A ∩ C" width="270">

**c)** $`D  \cap  B = \varnothing `$

No tienen elementos en común. Se dice que son **disjuntos**.

<img src="img/07-c.png" alt="Diagrama de Venn: D ∩ B" width="270">

**d)** $`A^c = \{0, 5, 6, 7, 8, 9\}`$

Los de U que no están en A.

<img src="img/07-d.png" alt="Diagrama de Venn: A^c" width="270">

**e)** $`A - B = \{1, 2, 3, 4\}`$

A y B no comparten elementos, así que no se saca nada: queda A.

<img src="img/07-e.png" alt="Diagrama de Venn: A − B" width="270">

**f)** $`D - C = \varnothing `$

Todos los elementos de D están en C, así que no queda ninguno.

<img src="img/07-f.png" alt="Diagrama de Venn: D − C" width="270">

**g)** $`C  \cup  D = \{3, 4, 5, 6\}`$

Como $`D  \subseteq  C,`$ D no agrega nada: queda C.

<img src="img/07-g.png" alt="Diagrama de Venn: C ∪ D" width="270">

**h)** $`(A  \cap  B)^c = \{0, 1, 2, 3, 4, 5, 6, 7, 8, 9\}`$

Como $`A  \cap  B = \varnothing ,`$ el complemento es todo U.

<img src="img/07-h.png" alt="Diagrama de Venn: (A ∩ B)^c" width="270">

</details>

---

### Ejercicio 5.8

Completá las propiedades.

**a)** $`A  \cup  U =`$

**b)** $`A  \cup  \varnothing  =`$

**c)** $`A  \cap  U =`$

**d)** $`A  \cap  \varnothing  =`$

**e)** $`\varnothing ^c =`$

**f)** $`U^c =`$

**g)** $`A^c =`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`A  \cup  U = U.`$ U ya tiene todos los elementos.

**b)** $`A  \cup  \varnothing  = A.`$ El vacío no agrega nada.

**c)** $`A  \cap  U = A.`$ Todos los de A están en U.

**d)** $`A  \cap  \varnothing  = \varnothing .`$ No hay elementos en común.

**e)** $`\varnothing ^c = U.`$ Lo que no está en el vacío es todo.

**f)** $`U^c = \varnothing .`$ No queda nada afuera de U.

**g)** $`A^c = U - A.`$ Son los elementos de U que no están en A.

**Para recordar:** el complemento del complemento devuelve el conjunto original, $`(A^c)^c = A.`$

</details>

---

### Ejercicio 5.9

Escribí por extensión o por comprensión.

**a)** Los números naturales impares menores que 11.

**b)** Los números naturales pares mayores que 10 y menores que 20.

**c)** $`A = \{x  \in  ℕ : 0  \le  x  \le  12\}`$

**d)** $`B = \{x  \in  ℤ : 0  \le  x  \le  12\}`$

**e)** $`C = \{x  \in  ℝ : x^2 - 4 = 0\}`$

**f)** $`D = \{x  \in  ℕ : x^2 - 4 = 0\}`$

**g)** $`E = \{x  \in  ℕ : -7 < 3x - 2  \le  4\}`$

**h)** $`F = \{x  \in  ℝ : x^2 + 3 < 0\}`$

**i)** $`G = \{x  \in  ℕ : x^2 + x - 6 = 0\}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Por extensión: $`\{1, 3, 5, 7, 9\}`$

Por comprensión: $`\{x  \in  ℕ : x`$ es impar y $`x < 11\}`$

**b)** Por extensión: $`\{12, 14, 16, 18\}.`$ El 10 y el 20 no entran.

Por comprensión: $`\{x  \in  ℕ : x`$ es par y $`10 < x < 20\}`$

**c)** $`A = \{1, 2, 3, …, 12\}.`$ El 0 no está, porque acá ℕ empieza en 1. Si tu docente incluye el 0 en ℕ, se agrega.

**d)** $`B = \{0, 1, 2, …, 12\}.`$ El 0 es entero, así que está.

**e)** Despejamos: $`x^2 = 4,`$ así que $`x = 2`$ o $`x = -2.`$

$`C = \{-2, 2\}`$

**f)** Es la misma ecuación, pero −2 no es natural.

$`D = \{2\}`$

**g)** Sumamos 2 en las tres partes: $`-5 < 3x  \le  6`$

Dividimos por 3: $`-5/3 < x  \le  2`$

Los naturales que cumplen son 1 y 2: $`E = \{1, 2\}`$

**h)** $`x^2`$ nunca es negativo, así que $`x^2 + 3`$ es 3 o más. No hay ninguno que cumpla.

$`F = \varnothing `$

**i)** Factoreamos: $`(x - 2) \cdot (x + 3) = 0.`$ Las soluciones son 2 y −3, pero −3 no es natural.

$`G = \{2\}`$

</details>

---

### Ejercicio 5.10

Sean $`U = ℕ,`$ $`A = \{1, 2, 3, 5\},`$ $`B = \{x  \in  ℕ : (x - 5) \cdot (x + 3) = 0\},`$ $`C = \{x  \in  ℕ : x  \le  4\}`$ y D el conjunto de los naturales pares menores que 10.

**a)** Escribí B, C y D por extensión.

**b)** Calculá:

- $`A  \cap  B`$
- $`C  \cap  D`$
- $`B  \cup  C`$
- $`A  \cup  B`$
- $`C^c`$
- $`A - B`$
- $`B - A`$
- $`B - D`$
- $`A  \cup  B  \cup  C^c`$
- $`(A - B)  \cap  (B  \cup  C)`$
- $`C^c  \cup  (B - D)`$

<details>
<summary><b>Ver solución</b></summary>

**a)** En B, el producto da 0 si $`x = 5`$ o $`x = -3.`$ Como −3 no es natural, queda solo el 5.

$`B = \{5\}`$

$`C = \{1, 2, 3, 4\}`$

$`D = \{2, 4, 6, 8\}`$

**b)**

- $`A  \cap  B = \{5\}`$
- $`C  \cap  D = \{2, 4\}`$
- $`B  \cup  C = \{1, 2, 3, 4, 5\}`$
- $`A  \cup  B = \{1, 2, 3, 5\} = A.`$ El 5 ya estaba en A.
- $`C^c = \{5, 6, 7, …\}.`$ Son los naturales mayores que 4.
- $`A - B = \{1, 2, 3\}`$
- $`B - A = \varnothing .`$ El único elemento de B está en A.
- $`B - D = \{5\}.`$ El 5 no está en D.
- $`A  \cup  B  \cup  C^c = \{1, 2, 3, 5, 6, 7, …\}.`$ Están todos los naturales menos el 4.
- $`(A - B)  \cap  (B  \cup  C) = \{1, 2, 3\}.`$ Es $`\{1, 2, 3\}  \cap  \{1, 2, 3, 4, 5\}.`$
- $`C^c  \cup  (B - D) = \{5, 6, 7, …\} = C^c.`$ El 5 ya estaba en $`C^c.`$

</details>

---

### Ejercicio 5.11

Sean $`U = \{a, b, c, d, e, f, g\},`$ $`A = \{a, b, c, d, e\},`$ $`B = \{a, c, e, g\}`$ y $`C = \{b, e, f, g\}.`$ Calculá:

**a)** $`A  \cup  C`$

**b)** $`C - B`$

**c)** $`A^c - B`$

**d)** $`(A - C)^c`$

**e)** $`(A - B^c)^c`$

**f)** $`B  \cap  A`$

**g)** $`B^c`$

**h)** $`B^c  \cup  C`$

**i)** $`C^c  \cap  A`$

**j)** $`(A  \cap  A^c)^c`$

<details>
<summary><b>Ver solución</b></summary>

**a)** **Resultado:** $`A  \cup  C = \{a, b, c, d, e, f, g\}`$ $`= U`$

**b)** **Resultado:** $`C - B = \{b, f\}`$

**c)** $`A^c = \{f, g\}.`$ Le sacamos la g, que está en B. **Resultado:** $`A^c - B = \{f\}`$

**d)** $`A - C = \{a, c, d\}.`$ Tomamos lo que falta de U. **Resultado:** $`(A - C)^c = \{b, e, f, g\}`$

**e)** $`B^c = \{b, d, f\},`$ así que $`A - B^c = \{a, c, e\}.`$ Tomamos lo que falta de U. **Resultado:** $`(A - B^c)^c = \{b, d, f, g\}`$

**f)** **Resultado:** $`B  \cap  A = \{a, c, e\}`$

**g)** **Resultado:** $`B^c = \{b, d, f\}`$

**h)** Es $`\{b, d, f\}  \cup  \{b, e, f, g\}.`$ **Resultado:** $`B^c  \cup  C = \{b, d, e, f, g\}`$

**i)** $`C^c = \{a, c, d\},`$ y los tres están en A. **Resultado:** $`C^c  \cap  A = \{a, c, d\}`$

**j)** $`A  \cap  A^c = \varnothing `$ siempre, y el complemento del vacío es U. **Resultado:** $`(A  \cap  A^c)^c = \{a, b, c, d, e, f, g\}`$ $`= U`$

</details>

---

### Ejercicio 5.12

¿Qué operación representa la parte pintada?

**a)**

<img src="img/12-a.png" alt="Diagrama de Venn: zona pintada del inciso a" width="270">

**b)**

<img src="img/12-b.png" alt="Diagrama de Venn: zona pintada del inciso b" width="270">

**c)**

<img src="img/12-c.png" alt="Diagrama de Venn: zona pintada del inciso c" width="270">

<details>
<summary><b>Ver solución</b></summary>

**a)** Están pintadas las tres zonas donde se cruzan dos conjuntos, con el centro incluido. Son los elementos que están en dos conjuntos o en los tres.

$`(A  \cap  B)  \cup  (A  \cap  C)  \cup  (B  \cap  C)`$

**b)** Hay dos partes separadas:

- Arriba: los que están en A y en B, pero no en C. Es $`(A  \cap  B) - C.`$
- Abajo: los que están solo en C. Es $`C - (A  \cup  B).`$

Las unimos:

$`[(A  \cap  B) - C]  \cup  [C - (A  \cup  B)]`$

**c)** Está pintado todo lo que queda afuera de los tres.

$`(A  \cup  B  \cup  C)^c`$

Por De Morgan, también vale $`A^c  \cap  B^c  \cap  C^c.`$

**Puede haber otras respuestas correctas.** Para comprobar la tuya, mirá si pinta las mismas zonas.

</details>

---

### Ejercicio 5.13

Sean $`A = \{2, 3, 7\}`$ y $`B = \{1, 3, 7\}.`$ Calculá:

**a)** $`|P(A)| - |P(B)|`$

**b)** $`P(A) - P(B)`$

**c)** $`P(A)  \cap  P(B)`$

Las barras indican la cantidad de elementos.

<details>
<summary><b>Ver solución</b></summary>

**a)** A y B tienen 3 elementos cada uno, así que cada uno tiene $`2^3 = 8`$ partes.

$`8 - 8 = 0`$

**b)** Son los subconjuntos de A que no son subconjuntos de B. El único elemento de A que no está en B es el 2, así que son los que tienen el 2:

$`P(A) - P(B)`$ $`= \{\{2\}, \{2, 3\}, \{2, 7\}, \{2, 3, 7\}\}`$

**c)** Son los subconjuntos de los dos a la vez. Solo pueden tener elementos comunes, y $`A  \cap  B = \{3, 7\}`$:

$`P(A)  \cap  P(B) = \{\varnothing , \{3\}, \{7\}, \{3, 7\}\}`$

**Control:** $`4 + 4 = 8,`$ que son todas las partes de A.

**Ojo con a:** que la resta dé 0 no significa que $`P(A)`$ y $`P(B)`$ sean iguales. Tienen la misma cantidad de elementos, pero no los mismos.

</details>

---

### Ejercicio 5.14

Demostrá:

**a)** $`A  \cap  (B  \cup  A)^c = \varnothing `$

**b)** $`(A - B) - C = A - (B  \cup  C)`$

**c)** $`A - (A  \cap  B) = A - B`$

**d)** Si $`A  \subseteq  \varnothing ,`$ entonces $`A = \varnothing `$

**e)** $`[(A^c  \cup  B)  \cap  (B^c  \cup  A)]^c  \cup  (A  \cap  B)`$ $`= A  \cup  B`$

**f)** $`B  \cap  [A^c  \cup  (C  \cap  B^c)^c]^c = \varnothing `$

<details>
<summary><b>Ver solución</b></summary>

Partimos del lado izquierdo y aplicamos una ley por paso hasta llegar al derecho.

**a)**

$`A  \cap  (B  \cup  A)^c`$

$`= A  \cap  (B^c  \cap  A^c)`$ · *De Morgan*

$`= (A  \cap  A^c)  \cap  B^c`$ · *conmutativa y asociativa*

$`= \varnothing   \cap  B^c`$ · *complemento*

$`= \varnothing `$ · *dominación*

**Queda demostrado.**

**b)**

$`(A - B) - C`$

$`= (A  \cap  B^c)  \cap  C^c`$ · *diferencia, dos veces*

$`= A  \cap  (B^c  \cap  C^c)`$ · *asociativa*

$`= A  \cap  (B  \cup  C)^c`$ · *De Morgan*

$`= A - (B  \cup  C)`$ · *diferencia*

**Queda demostrado.**

**c)**

$`A - (A  \cap  B)`$

$`= A  \cap  (A  \cap  B)^c`$ · *diferencia*

$`= A  \cap  (A^c  \cup  B^c)`$ · *De Morgan*

$`= (A  \cap  A^c)  \cup  (A  \cap  B^c)`$ · *distributiva*

$`= \varnothing   \cup  (A  \cap  B^c)`$ · *complemento*

$`= A  \cap  B^c`$ · *identidad*

$`= A - B`$ · *diferencia*

**Queda demostrado.**

**d)**

Dos conjuntos son iguales cuando cada uno está incluido en el otro.

- $`A  \subseteq  \varnothing `$: es el dato.
- $`\varnothing   \subseteq  A`$: vale para todo conjunto.

Se cumplen las dos, así que $`A = \varnothing .`$

**Queda demostrado.**

**e)**

$`[(A^c  \cup  B)  \cap  (B^c  \cup  A)]^c  \cup  (A  \cap  B)`$

$`= (A^c  \cup  B)^c  \cup  (B^c  \cup  A)^c  \cup  (A  \cap  B)`$ · *De Morgan*

$`= (A  \cap  B^c)  \cup  (B  \cap  A^c)  \cup  (A  \cap  B)`$ · *De Morgan y doble complemento*

$`= (A  \cap  B^c)  \cup  [B  \cap  (A^c  \cup  A)]`$ · *distributiva, sacando factor común B*

$`= (A  \cap  B^c)  \cup  (B  \cap  U)`$ · *complemento*

$`= (A  \cap  B^c)  \cup  B`$ · *identidad*

$`= (A  \cup  B)  \cap  (B^c  \cup  B)`$ · *distributiva*

$`= (A  \cup  B)  \cap  U`$ · *complemento*

$`= A  \cup  B`$ · *identidad*

**Queda demostrado.**

**f)**

$`B  \cap  [A^c  \cup  (C  \cap  B^c)^c]^c`$

$`= B  \cap  [A  \cap  (C  \cap  B^c)]`$ · *De Morgan y doble complemento*

$`= (B  \cap  B^c)  \cap  (A  \cap  C)`$ · *conmutativa y asociativa*

$`= \varnothing   \cap  (A  \cap  C)`$ · *complemento*

$`= \varnothing `$ · *dominación*

**Queda demostrado.**

</details>

---

### Ejercicio 5.15

Considerá esta afirmación, para dos conjuntos A y B cualesquiera:

$`A  \cap  (A  \cap  B^c)^c = A - B^c`$

**a)** Representá los dos lados en diagramas de Venn.

**b)** Si es verdadera, demostrala. Si es falsa, da un contraejemplo.

<details>
<summary><b>Ver solución</b></summary>

**a)** **Lado izquierdo.** Primero $`(A  \cap  B^c)^c`$: es todo menos la parte de A que está fuera de B.

<img src="img/15-a.png" alt="Diagrama de Venn: complemento de A intersección complemento de B" width="270">

De eso nos quedamos con lo que está en A:

<img src="img/15-b.png" alt="Diagrama de Venn: lado izquierdo, A intersección B" width="270">

**Lado derecho.** Primero $`B^c,`$ todo lo que está fuera de B:

<img src="img/15-c.png" alt="Diagrama de Venn: complemento de B" width="270">

A los elementos de A les sacamos esos:

<img src="img/15-d.png" alt="Diagrama de Venn: lado derecho, A intersección B" width="270">

Los dos lados pintan la misma zona. Parece verdadera, pero el dibujo orienta: falta demostrarlo.

**b)** **Es verdadera.** Simplificamos cada lado.

**Lado izquierdo:**

$`A  \cap  (A  \cap  B^c)^c`$

$`= A  \cap  (A^c  \cup  B)`$ · *De Morgan y doble complemento*

$`= (A  \cap  A^c)  \cup  (A  \cap  B)`$ · *distributiva*

$`= \varnothing   \cup  (A  \cap  B)`$ · *complemento*

$`= A  \cap  B`$ · *identidad*

**Lado derecho:**

$`A - B^c`$

$`= A  \cap  (B^c)^c`$ · *diferencia*

$`= A  \cap  B`$ · *doble complemento*

Los dos dan $`A  \cap  B.`$ **Queda demostrado.**

</details>

---

### Ejercicio 5.16

Simplificá.

**a)** $`(A - B)  \cup  (A^c  \cap  B^c)  \cup  (A^c  \cap  B)`$

**b)** $`[((A  \cup  B)  \cap  C)^c  \cup  B^c]^c`$

<details>
<summary><b>Ver solución</b></summary>

**a)**

$`(A - B)  \cup  (A^c  \cap  B^c)  \cup  (A^c  \cap  B)`$

$`= (A  \cap  B^c)  \cup  (A^c  \cap  B^c)  \cup  (A^c  \cap  B)`$ · *diferencia*

$`= [(A  \cup  A^c)  \cap  B^c]  \cup  (A^c  \cap  B)`$ · *distributiva, sacando factor común* $`B^c`$

$`= (U  \cap  B^c)  \cup  (A^c  \cap  B)`$ · *complemento*

$`= B^c  \cup  (A^c  \cap  B)`$ · *identidad*

$`= (B^c  \cup  A^c)  \cap  (B^c  \cup  B)`$ · *distributiva*

$`= (B^c  \cup  A^c)  \cap  U`$ · *complemento*

$`= B^c  \cup  A^c`$ · *identidad*

$`= (A  \cap  B)^c`$ · *De Morgan y conmutativa*

**Resultado:** $`(A  \cap  B)^c`$

**b)**

$`[((A  \cup  B)  \cap  C)^c  \cup  B^c]^c`$

$`= [(A  \cup  B)  \cap  C]  \cap  B`$ · *De Morgan y doble complemento*

$`= [B  \cap  (A  \cup  B)]  \cap  C`$ · *conmutativa y asociativa*

$`= B  \cap  C`$ · *absorción*

**Resultado:** $`B  \cap  C`$

</details>

---

### Ejercicio 5.17

En un curso de 20 alumnos, 10 practican básquet, 12 practican fútbol y 6 no practican ninguno de los dos.

**a)** ¿Cuántos practican los dos?

**b)** ¿Cuántos practican uno solo?

**c)** ¿Cuántos practican solo básquet?

<details>
<summary><b>Ver solución</b></summary>

**Los que practican algo:** $`20 - 6 = 14`$

**Los dos:** al sumar $`10 + 12 = 22,`$ los que hacen los dos deportes se cuentan dos veces. Lo que sobra son ellos: $`22 - 14 = 8`$

**Solo básquet:** $`10 - 8 = 2`$

**Solo fútbol:** $`12 - 8 = 4`$

<img src="img/17.png" alt="Diagrama de Venn: solo básquet 2, los dos 8, solo fútbol 4, ninguno 6" width="300">

**Control:** $`2 + 8 + 4 + 6 = 20`$

**Respuestas:** **a)** 8 practican los dos. **b)** $`2 + 4 = 6`$ practican uno solo. **c)** 2 practican solo básquet.

</details>

---

### Ejercicio 5.18

A un grupo de jóvenes le preguntaron si le gustan la bicicleta, la motocicleta y el automóvil. Los resultados:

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

**e)** ¿A cuántos les gustan la bicicleta y el automóvil, pero no la motocicleta?

<details>
<summary><b>Ver solución</b></summary>

**Total:** a cada uno le gusta la motocicleta o no le gusta: $`38 + 61 = 99`$

**Las tres cosas:** la motocicleta tiene 38 en total y ya conocemos tres de sus zonas: $`38 - 5 - 3 - 20 = 10`$

**Solo bicicleta:** a 9 no les gusta el automóvil. Son los de solo motocicleta (5), motocicleta y bicicleta (3), ninguna (1) y solo bicicleta: $`9 - 5 - 3 - 1 = 0`$

**Solo automóvil:** a 72 no les gusta la bicicleta. Son los de solo motocicleta (5), motocicleta y automóvil (20), ninguna (1) y solo automóvil: $`72 - 5 - 20 - 1 = 46`$

**Bicicleta y automóvil, sin motocicleta:** a 61 no les gusta la motocicleta: $`61 - 0 - 46 - 1 = 14`$

<img src="img/18.png" alt="Diagrama de Venn: zonas de bicicleta, motocicleta y automóvil" width="340">

**Control:** $`0 + 5 + 46 + 3 + 14 + 20 + 10 + 1 = 99`$

**Respuestas:** **a)** 99. **b)** 0. **c)** 46. **d)** 10. **e)** 14.

</details>

---

### Ejercicio 5.19

Un restaurante tiene 30 clientes y ofrece helado de frutilla, vainilla y limón. Cada uno puede servirse uno o dos gustos, pero no los tres. Se sirvieron:

- Frutilla: 20
- Vainilla: 10
- Limón: 15
- Frutilla y limón: 10
- Frutilla y vainilla: 5
- Solo limón: 2

**a)** ¿Cuántos eligieron solo frutilla?

**b)** ¿Cuántos eligieron vainilla y limón?

**c)** ¿Cuántos no comieron helado?

Resolvelo con un gráfico.

<details>
<summary><b>Ver solución</b></summary>

El centro vale 0, porque nadie puede servirse los tres gustos.

**Solo frutilla:** $`20 - 10 - 5 = 5`$

**Vainilla y limón:** del limón conocemos las otras zonas: $`15 - 10 - 2 = 3`$

**Solo vainilla:** $`10 - 5 - 3 = 2`$

**Los que comieron helado:** $`5 + 2 + 2 + 5 + 10 + 3 = 27`$

**Los que no comieron:** $`30 - 27 = 3`$

<img src="img/19.png" alt="Diagrama de Venn: zonas de frutilla, vainilla y limón" width="340">

**Respuestas:** **a)** 5. **b)** 3. **c)** 3.

</details>

---

### Ejercicio 5.20

En una provincia, los colegios son pequeños o grandes, privados o estatales, y mixtos o no mixtos. Se sabe que hay:

- 16 pequeños, privados y mixtos
- 200 mixtos; de ellos, 60 son privados y 36 son pequeños
- 150 privados; de ellos, 10 son pequeños y no mixtos
- 20 estatales, grandes y no mixtos
- 50 pequeños no mixtos

**a)** ¿Cuántos colegios hay en total?

**b)** ¿Cuántos pequeños y mixtos son estatales?

**c)** ¿Cuántos privados y mixtos son grandes?

<details>
<summary><b>Ver solución</b></summary>

Usamos tres conjuntos: pequeños, privados y mixtos. Los grandes son los que quedan fuera de «pequeños», y los estatales, los que quedan fuera de «privados».

**Los tres:** 16

**Pequeños y mixtos, estatales:** $`36 - 16 = 20`$

**Privados y mixtos, grandes:** $`60 - 16 = 44`$

**Solo mixtos:** $`200 - 16 - 20 - 44 = 120`$

**Pequeños y privados, no mixtos:** 10

**Solo privados:** $`150 - 16 - 44 - 10 = 80`$

**Solo pequeños:** $`50 - 10 = 40`$

**Afuera** (estatales, grandes y no mixtos): 20

<img src="img/20.png" alt="Diagrama de Venn: zonas de colegios pequeños, privados y mixtos" width="340">

**Total:** $`200 + 80 + 40 + 10 + 20 = 350.`$ Son los 200 mixtos más los que no son mixtos.

**Respuestas:** **a)** 350. **b)** 20. **c)** 44.

</details>

---

### Ejercicio 5.21

A 370 personas les preguntaron por tres talleres: teatro, danza y poesía. Los resultados:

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

Justificá con el diagrama.

<details>
<summary><b>Ver solución</b></summary>

Los que marcaron dos talleres incluyen a los 20 que marcaron los tres. Por eso restamos 20 en cada par:

**Teatro y danza, sin poesía:** $`100 - 20 = 80`$

**Danza y poesía, sin teatro:** $`40 - 20 = 20`$

**Teatro y poesía, sin danza:** $`25 - 20 = 5`$

**Solo poesía:** $`150 - 20 - 20 - 5 = 105`$

**Solo teatro:** es lo que falta para llegar a 370. Las zonas que ya conocemos suman $`20 + 80 + 20 + 5 + 105 + 60 + 20 = 310,`$ así que quedan $`370 - 310 = 60`$

<img src="img/21.png" alt="Diagrama de Venn: zonas de teatro, danza y poesía" width="340">

**Danza en total:** $`60 + 80 + 20 + 20 = 180`$

**Un solo taller:** $`60 + 60 + 105 = 225`$

**Respuestas:** **a)** 60. **b)** 180. **c)** 225.

</details>
