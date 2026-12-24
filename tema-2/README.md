# Tema 2 · Razonamientos deductivos

[← Volver al índice](../README.md) · [Descargar en PDF](tema-2.pdf)

Ejercicios 1 a 4 de la segunda parte de la guía GTP1 (segundo cuatrimestre de 2025). Intentá resolver cada ejercicio antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

Un **razonamiento** tiene premisas y una conclusión. No es verdadero ni falso: es **válido** o **no válido**. Es válido cuando es imposible que todas las premisas sean verdaderas y la conclusión, falsa.

Se puede probar de dos maneras:

- **Con la tabla de verdad** del condicional asociado: todas las premisas unidas con ∧, y la conclusión después de la flecha. Si es una tautología, el razonamiento es válido.
- **Con reglas de inferencia:** se avanza desde las premisas hasta la conclusión, justificando cada paso.

| Regla | De | Se deduce |
|---|---|:-:|
| Modus ponens | $`p \to q`$ ; $`p`$ | $`q`$ |
| Modus tollens | $`p \to q`$ ; $`\text{∼}q`$ | $`\text{∼}p`$ |
| Silogismo hipotético | $`p \to q`$ ; $`q \to r`$ | $`p \to r`$ |
| Silogismo disyuntivo | $`p \lor q`$ ; $`\text{∼}p`$ | $`q`$ |
| Adición | $`p`$ | $`p \lor q`$ |
| Simplificación | $`p \land q`$ | $`p`$ |
| Conjunción | $`p`$ ; $`q`$ | $`p \land q`$ |

En las pruebas también usamos las leyes lógicas del [Tema 1](../tema-1/README.md), como De Morgan e involución.

**Error típico:** de $`p \to q`$ y $`q`$ **no** se deduce $`p.`$ Que se cumpla el resultado no asegura que se haya cumplido esa condición.

Para mostrar que un razonamiento **no** es válido, las reglas no sirven: hace falta un **contraejemplo**, un caso con premisas verdaderas y conclusión falsa.

### Ejercicio 2.1

Demostrá con tablas de verdad la validez de las reglas de inferencia.

<details>
<summary><b>Ver solución</b></summary>

Para cada regla armamos el condicional asociado. La última columna, en negrita, tiene que dar siempre V. En el celular, deslizá la tabla hacia el costado para verla entera.

**Modus ponens**

| $`p`$ | $`q`$ | $`p \to q`$ | $`(p \to q) \land p`$ | $`(p \to q) \land p \to q`$ |
|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | **V** |
| V | F | F | F | **V** |
| F | V | V | F | **V** |
| F | F | V | F | **V** |

**Modus tollens**

| $`p`$ | $`q`$ | $`p \to q`$ | $`\text{∼}q`$ | $`(p \to q) \land \text{∼}q`$ | $`\text{∼}p`$ | $`(p \to q) \land \text{∼}q \to \text{∼}p`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | F | F | F | **V** |
| V | F | F | V | F | F | **V** |
| F | V | V | F | F | V | **V** |
| F | F | V | V | V | V | **V** |

**Silogismo hipotético**

| $`p`$ | $`q`$ | $`r`$ | $`p \to q`$ | $`q \to r`$ | $`(p \to q) \land (q \to r)`$ | $`p \to r`$ | $`(p \to q) \land (q \to r) \to (p \to r)`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | V | V | V | **V** |
| V | V | F | V | F | F | F | **V** |
| V | F | V | F | V | F | V | **V** |
| V | F | F | F | V | F | F | **V** |
| F | V | V | V | V | V | V | **V** |
| F | V | F | V | F | F | V | **V** |
| F | F | V | V | V | V | V | **V** |
| F | F | F | V | V | V | V | **V** |

**Silogismo disyuntivo**

| $`p`$ | $`q`$ | $`p \lor q`$ | $`\text{∼}p`$ | $`(p \lor q) \land \text{∼}p`$ | $`(p \lor q) \land \text{∼}p \to q`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | F | F | **V** |
| V | F | V | F | F | **V** |
| F | V | V | V | V | **V** |
| F | F | F | V | F | **V** |

**Adición**

| $`p`$ | $`q`$ | $`p \lor q`$ | $`p \to p \lor q`$ |
|:-:|:-:|:-:|:-:|
| V | V | V | **V** |
| V | F | V | **V** |
| F | V | V | **V** |
| F | F | F | **V** |

**Simplificación**

| $`p`$ | $`q`$ | $`p \land q`$ | $`p \land q \to p`$ |
|:-:|:-:|:-:|:-:|
| V | V | V | **V** |
| V | F | F | **V** |
| F | V | F | **V** |
| F | F | F | **V** |

**Conjunción**

| $`p`$ | $`q`$ | $`p \land q`$ | $`p \land q \to p \land q`$ |
|:-:|:-:|:-:|:-:|
| V | V | V | **V** |
| V | F | F | **V** |
| F | V | F | **V** |
| F | F | F | **V** |

En las siete tablas la última columna es toda V. Son tautologías: **las siete reglas son válidas.**

</details>

---

### Ejercicio 2.2

Probá la validez de estos razonamientos. El signo ∴ se lee «por lo tanto» y marca la conclusión.

**a)**

$`p \land q`$<br>
$`p \land q \to r`$<br>
$`r \to s`$<br>
**∴** $`s`$

**b)**

$`g \lor (h \to y)`$<br>
$`\text{∼}g \land \text{∼}y`$<br>
**∴** $`\text{∼}h`$

**c)**

$`m \to \text{∼}p`$<br>
$`\text{∼}p \to n`$<br>
$`m`$<br>
**∴** $`\text{∼}\text{∼}n`$

**d)**

$`b \land c`$<br>
$`b \to d`$<br>
**∴** $`b \land d`$

**e)**

$`(p \to q) \lor s`$<br>
$`(p \to q) \to r`$<br>
$`\text{∼}s \land t`$<br>
$`r \lor p \to w`$<br>
**∴** $`w \land t`$

**f)**

$`p \land q`$<br>
$`\text{∼}\text{∼}q \to r`$<br>
$`s \to \text{∼}r`$<br>
$`\text{∼}s \lor w \to t`$<br>
**∴** $`o \lor t`$

**g)**

$`p \land q`$<br>
$`r \to \text{∼}q`$<br>
$`r \lor t`$<br>
$`\text{∼}s \to \text{∼}t`$<br>
**∴** $`s`$

**h)**

$`h \land w`$<br>
$`\text{∼}q \to \text{∼}p`$<br>
$`\text{∼}(r \lor t) \lor s`$<br>
$`(p \to q) \to r`$<br>
**∴** $`s \land h`$

**i)**

$`q \leftrightarrow s`$<br>
$`p \lor t`$<br>
$`t \lor w \to h`$<br>
$`p \to \text{∼}(q \to s)`$<br>
**∴** $`t \land h`$

**j)**

$`p \to q`$<br>
$`q \to r`$<br>
$`s \to \text{∼}r`$<br>
$`p`$<br>
**∴** $`\text{∼}s`$

**k)**

$`\text{∼}p \lor q \to r`$<br>
$`r \to s \lor t`$<br>
$`\text{∼}s \land \text{∼}u`$<br>
$`\text{∼}u \to \text{∼}t`$<br>
**∴** $`p`$

<details>
<summary><b>Ver solución</b></summary>

Partimos de las premisas y agregamos renglones hasta llegar a la conclusión. Los números indican qué renglones usa cada paso. Hay más de un camino correcto.

**a)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \land q`$ | Premisa |
| 2 | $`p \land q \to r`$ | Premisa |
| 3 | $`r \to s`$ | Premisa |
| 4 | $`r`$ | Modus ponens en 2 y 1 |
| 5 | $`s`$ | Modus ponens en 3 y 4 |

**b)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`g \lor (h \to y)`$ | Premisa |
| 2 | $`\text{∼}g \land \text{∼}y`$ | Premisa |
| 3 | $`\text{∼}g`$ | Simplificación en 2 |
| 4 | $`h \to y`$ | Silogismo disyuntivo en 1 y 3 |
| 5 | $`\text{∼}y`$ | Simplificación en 2 |
| 6 | $`\text{∼}h`$ | Modus tollens en 4 y 5 |

**c)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`m \to \text{∼}p`$ | Premisa |
| 2 | $`\text{∼}p \to n`$ | Premisa |
| 3 | $`m`$ | Premisa |
| 4 | $`m \to n`$ | Silogismo hipotético en 1 y 2 |
| 5 | $`n`$ | Modus ponens en 4 y 3 |
| 6 | $`\text{∼}\text{∼}n`$ | Involución en 5 |

**d)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`b \land c`$ | Premisa |
| 2 | $`b \to d`$ | Premisa |
| 3 | $`b`$ | Simplificación en 1 |
| 4 | $`d`$ | Modus ponens en 2 y 3 |
| 5 | $`b \land d`$ | Conjunción en 3 y 4 |

**e)** La implicación $`p \to q`$ aparece entera en las dos primeras premisas, así que la tratamos como un bloque.

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`(p \to q) \lor s`$ | Premisa |
| 2 | $`(p \to q) \to r`$ | Premisa |
| 3 | $`\text{∼}s \land t`$ | Premisa |
| 4 | $`r \lor p \to w`$ | Premisa |
| 5 | $`\text{∼}s`$ | Simplificación en 3 |
| 6 | $`p \to q`$ | Silogismo disyuntivo en 1 y 5 |
| 7 | $`r`$ | Modus ponens en 2 y 6 |
| 8 | $`r \lor p`$ | Adición en 7 |
| 9 | $`w`$ | Modus ponens en 4 y 8 |
| 10 | $`t`$ | Simplificación en 3 |
| 11 | $`w \land t`$ | Conjunción en 9 y 10 |

**f)** La letra o no está en ninguna premisa: aparece recién al final, por adición.

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \land q`$ | Premisa |
| 2 | $`\text{∼}\text{∼}q \to r`$ | Premisa |
| 3 | $`s \to \text{∼}r`$ | Premisa |
| 4 | $`\text{∼}s \lor w \to t`$ | Premisa |
| 5 | $`q`$ | Simplificación en 1 |
| 6 | $`\text{∼}\text{∼}q`$ | Involución en 5 |
| 7 | $`r`$ | Modus ponens en 2 y 6 |
| 8 | $`\text{∼}\text{∼}r`$ | Involución en 7 |
| 9 | $`\text{∼}s`$ | Modus tollens en 3 y 8 |
| 10 | $`\text{∼}s \lor w`$ | Adición en 9 |
| 11 | $`t`$ | Modus ponens en 4 y 10 |
| 12 | $`o \lor t`$ | Adición en 11 |

**g)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \land q`$ | Premisa |
| 2 | $`r \to \text{∼}q`$ | Premisa |
| 3 | $`r \lor t`$ | Premisa |
| 4 | $`\text{∼}s \to \text{∼}t`$ | Premisa |
| 5 | $`q`$ | Simplificación en 1 |
| 6 | $`\text{∼}\text{∼}q`$ | Involución en 5 |
| 7 | $`\text{∼}r`$ | Modus tollens en 2 y 6 |
| 8 | $`t`$ | Silogismo disyuntivo en 3 y 7 |
| 9 | $`\text{∼}\text{∼}t`$ | Involución en 8 |
| 10 | $`\text{∼}\text{∼}s`$ | Modus tollens en 4 y 9 |
| 11 | $`s`$ | Involución en 10 |

**h)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`h \land w`$ | Premisa |
| 2 | $`\text{∼}q \to \text{∼}p`$ | Premisa |
| 3 | $`\text{∼}(r \lor t) \lor s`$ | Premisa |
| 4 | $`(p \to q) \to r`$ | Premisa |
| 5 | $`p \to q`$ | Contrarrecíproca en 2 |
| 6 | $`r`$ | Modus ponens en 4 y 5 |
| 7 | $`r \lor t`$ | Adición en 6 |
| 8 | $`\text{∼}\text{∼}(r \lor t)`$ | Involución en 7 |
| 9 | $`s`$ | Silogismo disyuntivo en 3 y 8 |
| 10 | $`h`$ | Simplificación en 1 |
| 11 | $`s \land h`$ | Conjunción en 9 y 10 |

**i)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`q \leftrightarrow s`$ | Premisa |
| 2 | $`p \lor t`$ | Premisa |
| 3 | $`t \lor w \to h`$ | Premisa |
| 4 | $`p \to \text{∼}(q \to s)`$ | Premisa |
| 5 | $`(q \to s) \land (s \to q)`$ | Bicondicional en 1 |
| 6 | $`q \to s`$ | Simplificación en 5 |
| 7 | $`\text{∼}\text{∼}(q \to s)`$ | Involución en 6 |
| 8 | $`\text{∼}p`$ | Modus tollens en 4 y 7 |
| 9 | $`t`$ | Silogismo disyuntivo en 2 y 8 |
| 10 | $`t \lor w`$ | Adición en 9 |
| 11 | $`h`$ | Modus ponens en 3 y 10 |
| 12 | $`t \land h`$ | Conjunción en 9 y 11 |

**j)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \to q`$ | Premisa |
| 2 | $`q \to r`$ | Premisa |
| 3 | $`s \to \text{∼}r`$ | Premisa |
| 4 | $`p`$ | Premisa |
| 5 | $`p \to r`$ | Silogismo hipotético en 1 y 2 |
| 6 | $`r`$ | Modus ponens en 5 y 4 |
| 7 | $`\text{∼}\text{∼}r`$ | Involución en 6 |
| 8 | $`\text{∼}s`$ | Modus tollens en 3 y 7 |

**k)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`\text{∼}p \lor q \to r`$ | Premisa |
| 2 | $`r \to s \lor t`$ | Premisa |
| 3 | $`\text{∼}s \land \text{∼}u`$ | Premisa |
| 4 | $`\text{∼}u \to \text{∼}t`$ | Premisa |
| 5 | $`\text{∼}s`$ | Simplificación en 3 |
| 6 | $`\text{∼}u`$ | Simplificación en 3 |
| 7 | $`\text{∼}t`$ | Modus ponens en 4 y 6 |
| 8 | $`\text{∼}s \land \text{∼}t`$ | Conjunción en 5 y 7 |
| 9 | $`\text{∼}(s \lor t)`$ | De Morgan en 8 |
| 10 | $`\text{∼}r`$ | Modus tollens en 2 y 9 |
| 11 | $`\text{∼}(\text{∼}p \lor q)`$ | Modus tollens en 1 y 10 |
| 12 | $`\text{∼}\text{∼}p \land \text{∼}q`$ | De Morgan en 11 |
| 13 | $`\text{∼}\text{∼}p`$ | Simplificación en 12 |
| 14 | $`p`$ | Involución en 13 |

En todos llegamos a la conclusión: **los once razonamientos son válidos.**

</details>

---

### Ejercicio 2.3

Pasá a símbolos y justificá con reglas de inferencia.

**a)** Si Rosa obtiene el puesto de supervisora y trabaja mucho, obtendrá un aumento. Si obtiene un aumento, comprará un auto nuevo. No compró un auto nuevo. Por lo tanto, no obtuvo el puesto o no trabajó mucho.

**b)** Si Claudio consiguió la bibliografía o alcanzó a leerla, se presentará al examen. No se presentó. Luego, no consiguió la bibliografía.

**c)** Si el participante pasa la primera prueba, gana un premio o pasa a la ronda final. Pasa la primera prueba y no gana un premio. Luego, pasa a la ronda final.

**d)** No es cierto que haya granizado y llovido torrencialmente. Granizó. Luego, no llovió torrencialmente.

**e)** Si voy al cine, no estudio. Estudio o limpio mi cuarto. No limpié mi cuarto. Por lo tanto, no voy al cine.

<details>
<summary><b>Ver solución</b></summary>

**a)** p: «obtiene el puesto»; q: «trabaja mucho»; r: «obtiene un aumento»; s: «compra un auto nuevo».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \land q \to r`$ | Premisa |
| 2 | $`r \to s`$ | Premisa |
| 3 | $`\text{∼}s`$ | Premisa |
| 4 | $`\text{∼}r`$ | Modus tollens en 2 y 3 |
| 5 | $`\text{∼}(p \land q)`$ | Modus tollens en 1 y 4 |
| 6 | $`\text{∼}p \lor \text{∼}q`$ | De Morgan en 5 |

**b)** p: «consiguió la bibliografía»; q: «alcanzó a leerla»; r: «se presenta al examen».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \lor q \to r`$ | Premisa |
| 2 | $`\text{∼}r`$ | Premisa |
| 3 | $`\text{∼}(p \lor q)`$ | Modus tollens en 1 y 2 |
| 4 | $`\text{∼}p \land \text{∼}q`$ | De Morgan en 3 |
| 5 | $`\text{∼}p`$ | Simplificación en 4 |

**c)** p: «pasa la primera prueba»; q: «gana un premio»; r: «pasa a la ronda final».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \to q \lor r`$ | Premisa |
| 2 | $`p \land \text{∼}q`$ | Premisa |
| 3 | $`p`$ | Simplificación en 2 |
| 4 | $`q \lor r`$ | Modus ponens en 1 y 3 |
| 5 | $`\text{∼}q`$ | Simplificación en 2 |
| 6 | $`r`$ | Silogismo disyuntivo en 4 y 5 |

**d)** p: «granizó»; q: «llovió torrencialmente».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`\text{∼}(p \land q)`$ | Premisa |
| 2 | $`p`$ | Premisa |
| 3 | $`\text{∼}p \lor \text{∼}q`$ | De Morgan en 1 |
| 4 | $`\text{∼}\text{∼}p`$ | Involución en 2 |
| 5 | $`\text{∼}q`$ | Silogismo disyuntivo en 3 y 4 |

**e)** p: «voy al cine»; q: «estudio»; r: «limpio mi cuarto».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \to \text{∼}q`$ | Premisa |
| 2 | $`q \lor r`$ | Premisa |
| 3 | $`\text{∼}r`$ | Premisa |
| 4 | $`q`$ | Silogismo disyuntivo en 2 y 3 |
| 5 | $`\text{∼}\text{∼}q`$ | Involución en 4 |
| 6 | $`\text{∼}p`$ | Modus tollens en 1 y 5 |

**Los cinco razonamientos son válidos.**

</details>

---

### Ejercicio 2.4

Estos razonamientos **no** son válidos. Da un contraejemplo de cada uno: un caso con premisas verdaderas y conclusión falsa.

**a)**

$`p \to q`$<br>
$`q`$<br>
**∴** $`p`$

**b)**

$`p \to q`$<br>
$`\text{∼}p`$<br>
**∴** $`q`$

**c)**

$`p \lor q`$<br>
$`p`$<br>
**∴** $`\text{∼}q`$

<details>
<summary><b>Ver solución</b></summary>

Primero buscamos los valores de p y q que dan premisas V y conclusión F. Después inventamos un ejemplo con esos valores.

**a)** La conclusión p tiene que ser F y la premisa q, V. Con eso $`p \to q`$ es V.

p: «10 es múltiplo de 4» (F); q: «10 es par» (V).

- Si 10 es múltiplo de 4, entonces 10 es par: **V**.
- 10 es par: **V**.
- Conclusión, 10 es múltiplo de 4: **F**.

**b)** La conclusión q tiene que ser F. La premisa $`\text{∼}p`$ es V, así que p es F. Con eso $`p \to q`$ es V.

p: «7 es múltiplo de 4» (F); q: «7 es par» (F).

- Si 7 es múltiplo de 4, entonces 7 es par: **V**.
- 7 no es múltiplo de 4: **V**.
- Conclusión, 7 es par: **F**.

**c)** La conclusión $`\text{∼}q`$ tiene que ser F, así que q es V. La premisa p también es V.

p: «6 es par» (V); q: «6 es múltiplo de 3» (V).

- 6 es par o 6 es múltiplo de 3: **V**.
- 6 es par: **V**.
- Conclusión, 6 no es múltiplo de 3: **F**.

Este último error viene de leer el «o» como excluyente: en $`p \lor q`$ pueden cumplirse las dos.

</details>
