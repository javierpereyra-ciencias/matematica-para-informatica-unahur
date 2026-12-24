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
| Modus tollens | $`p \to q`$ ; $`\neg q`$ | $`\neg p`$ |
| Silogismo hipotético | $`p \to q`$ ; $`q \to r`$ | $`p \to r`$ |
| Silogismo disyuntivo | $`p \lor q`$ ; $`\neg p`$ | $`q`$ |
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

| $`p`$ | $`q`$ | $`p \to q`$ | $`\neg q`$ | $`(p \to q) \land \neg q`$ | $`\neg p`$ | $`(p \to q) \land \neg q \to \neg p`$ |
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

| $`p`$ | $`q`$ | $`p \lor q`$ | $`\neg p`$ | $`(p \lor q) \land \neg p`$ | $`(p \lor q) \land \neg p \to q`$ |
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

Probá la validez de estos razonamientos.

**a)**

$`\begin{array}{l}p \land q \\ p \land q \to r \\ r \to s \\ \hline \therefore\ s\end{array}`$

**b)**

$`\begin{array}{l}g \lor (h \to y) \\ \neg g \land \neg y \\ \hline \therefore\ \neg h\end{array}`$

**c)**

$`\begin{array}{l}m \to \neg p \\ \neg p \to n \\ m \\ \hline \therefore\ \neg \neg n\end{array}`$

**d)**

$`\begin{array}{l}b \land c \\ b \to d \\ \hline \therefore\ b \land d\end{array}`$

**e)**

$`\begin{array}{l}(p \to q) \lor s \\ (p \to q) \to r \\ \neg s \land t \\ r \lor p \to w \\ \hline \therefore\ w \land t\end{array}`$

**f)**

$`\begin{array}{l}p \land q \\ \neg \neg q \to r \\ s \to \neg r \\ \neg s \lor w \to t \\ \hline \therefore\ o \lor t\end{array}`$

**g)**

$`\begin{array}{l}p \land q \\ r \to \neg q \\ r \lor t \\ \neg s \to \neg t \\ \hline \therefore\ s\end{array}`$

**h)**

$`\begin{array}{l}h \land w \\ \neg q \to \neg p \\ \neg (r \lor t) \lor s \\ (p \to q) \to r \\ \hline \therefore\ s \land h\end{array}`$

**i)**

$`\begin{array}{l}q \leftrightarrow s \\ p \lor t \\ t \lor w \to h \\ p \to \neg (q \to s) \\ \hline \therefore\ t \land h\end{array}`$

**j)**

$`\begin{array}{l}p \to q \\ q \to r \\ s \to \neg r \\ p \\ \hline \therefore\ \neg s\end{array}`$

**k)**

$`\begin{array}{l}\neg p \lor q \to r \\ r \to s \lor t \\ \neg s \land \neg u \\ \neg u \to \neg t \\ \hline \therefore\ p\end{array}`$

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
| 2 | $`\neg g \land \neg y`$ | Premisa |
| 3 | $`\neg g`$ | Simplificación en 2 |
| 4 | $`h \to y`$ | Silogismo disyuntivo en 1 y 3 |
| 5 | $`\neg y`$ | Simplificación en 2 |
| 6 | $`\neg h`$ | Modus tollens en 4 y 5 |

**c)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`m \to \neg p`$ | Premisa |
| 2 | $`\neg p \to n`$ | Premisa |
| 3 | $`m`$ | Premisa |
| 4 | $`m \to n`$ | Silogismo hipotético en 1 y 2 |
| 5 | $`n`$ | Modus ponens en 4 y 3 |
| 6 | $`\neg \neg n`$ | Involución en 5 |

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
| 3 | $`\neg s \land t`$ | Premisa |
| 4 | $`r \lor p \to w`$ | Premisa |
| 5 | $`\neg s`$ | Simplificación en 3 |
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
| 2 | $`\neg \neg q \to r`$ | Premisa |
| 3 | $`s \to \neg r`$ | Premisa |
| 4 | $`\neg s \lor w \to t`$ | Premisa |
| 5 | $`q`$ | Simplificación en 1 |
| 6 | $`\neg \neg q`$ | Involución en 5 |
| 7 | $`r`$ | Modus ponens en 2 y 6 |
| 8 | $`\neg \neg r`$ | Involución en 7 |
| 9 | $`\neg s`$ | Modus tollens en 3 y 8 |
| 10 | $`\neg s \lor w`$ | Adición en 9 |
| 11 | $`t`$ | Modus ponens en 4 y 10 |
| 12 | $`o \lor t`$ | Adición en 11 |

**g)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \land q`$ | Premisa |
| 2 | $`r \to \neg q`$ | Premisa |
| 3 | $`r \lor t`$ | Premisa |
| 4 | $`\neg s \to \neg t`$ | Premisa |
| 5 | $`q`$ | Simplificación en 1 |
| 6 | $`\neg \neg q`$ | Involución en 5 |
| 7 | $`\neg r`$ | Modus tollens en 2 y 6 |
| 8 | $`t`$ | Silogismo disyuntivo en 3 y 7 |
| 9 | $`\neg \neg t`$ | Involución en 8 |
| 10 | $`\neg \neg s`$ | Modus tollens en 4 y 9 |
| 11 | $`s`$ | Involución en 10 |

**h)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`h \land w`$ | Premisa |
| 2 | $`\neg q \to \neg p`$ | Premisa |
| 3 | $`\neg (r \lor t) \lor s`$ | Premisa |
| 4 | $`(p \to q) \to r`$ | Premisa |
| 5 | $`p \to q`$ | Contrarrecíproca en 2 |
| 6 | $`r`$ | Modus ponens en 4 y 5 |
| 7 | $`r \lor t`$ | Adición en 6 |
| 8 | $`\neg \neg (r \lor t)`$ | Involución en 7 |
| 9 | $`s`$ | Silogismo disyuntivo en 3 y 8 |
| 10 | $`h`$ | Simplificación en 1 |
| 11 | $`s \land h`$ | Conjunción en 9 y 10 |

**i)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`q \leftrightarrow s`$ | Premisa |
| 2 | $`p \lor t`$ | Premisa |
| 3 | $`t \lor w \to h`$ | Premisa |
| 4 | $`p \to \neg (q \to s)`$ | Premisa |
| 5 | $`(q \to s) \land (s \to q)`$ | Bicondicional en 1 |
| 6 | $`q \to s`$ | Simplificación en 5 |
| 7 | $`\neg \neg (q \to s)`$ | Involución en 6 |
| 8 | $`\neg p`$ | Modus tollens en 4 y 7 |
| 9 | $`t`$ | Silogismo disyuntivo en 2 y 8 |
| 10 | $`t \lor w`$ | Adición en 9 |
| 11 | $`h`$ | Modus ponens en 3 y 10 |
| 12 | $`t \land h`$ | Conjunción en 9 y 11 |

**j)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \to q`$ | Premisa |
| 2 | $`q \to r`$ | Premisa |
| 3 | $`s \to \neg r`$ | Premisa |
| 4 | $`p`$ | Premisa |
| 5 | $`p \to r`$ | Silogismo hipotético en 1 y 2 |
| 6 | $`r`$ | Modus ponens en 5 y 4 |
| 7 | $`\neg \neg r`$ | Involución en 6 |
| 8 | $`\neg s`$ | Modus tollens en 3 y 7 |

**k)**

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`\neg p \lor q \to r`$ | Premisa |
| 2 | $`r \to s \lor t`$ | Premisa |
| 3 | $`\neg s \land \neg u`$ | Premisa |
| 4 | $`\neg u \to \neg t`$ | Premisa |
| 5 | $`\neg s`$ | Simplificación en 3 |
| 6 | $`\neg u`$ | Simplificación en 3 |
| 7 | $`\neg t`$ | Modus ponens en 4 y 6 |
| 8 | $`\neg s \land \neg t`$ | Conjunción en 5 y 7 |
| 9 | $`\neg (s \lor t)`$ | De Morgan en 8 |
| 10 | $`\neg r`$ | Modus tollens en 2 y 9 |
| 11 | $`\neg (\neg p \lor q)`$ | Modus tollens en 1 y 10 |
| 12 | $`\neg \neg p \land \neg q`$ | De Morgan en 11 |
| 13 | $`\neg \neg p`$ | Simplificación en 12 |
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
| 3 | $`\neg s`$ | Premisa |
| 4 | $`\neg r`$ | Modus tollens en 2 y 3 |
| 5 | $`\neg (p \land q)`$ | Modus tollens en 1 y 4 |
| 6 | $`\neg p \lor \neg q`$ | De Morgan en 5 |

**b)** p: «consiguió la bibliografía»; q: «alcanzó a leerla»; r: «se presenta al examen».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \lor q \to r`$ | Premisa |
| 2 | $`\neg r`$ | Premisa |
| 3 | $`\neg (p \lor q)`$ | Modus tollens en 1 y 2 |
| 4 | $`\neg p \land \neg q`$ | De Morgan en 3 |
| 5 | $`\neg p`$ | Simplificación en 4 |

**c)** p: «pasa la primera prueba»; q: «gana un premio»; r: «pasa a la ronda final».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \to q \lor r`$ | Premisa |
| 2 | $`p \land \neg q`$ | Premisa |
| 3 | $`p`$ | Simplificación en 2 |
| 4 | $`q \lor r`$ | Modus ponens en 1 y 3 |
| 5 | $`\neg q`$ | Simplificación en 2 |
| 6 | $`r`$ | Silogismo disyuntivo en 4 y 5 |

**d)** p: «granizó»; q: «llovió torrencialmente».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`\neg (p \land q)`$ | Premisa |
| 2 | $`p`$ | Premisa |
| 3 | $`\neg p \lor \neg q`$ | De Morgan en 1 |
| 4 | $`\neg \neg p`$ | Involución en 2 |
| 5 | $`\neg q`$ | Silogismo disyuntivo en 3 y 4 |

**e)** p: «voy al cine»; q: «estudio»; r: «limpio mi cuarto».

| N.º | Proposición | Justificación |
|:-:|:--|:--|
| 1 | $`p \to \neg q`$ | Premisa |
| 2 | $`q \lor r`$ | Premisa |
| 3 | $`\neg r`$ | Premisa |
| 4 | $`q`$ | Silogismo disyuntivo en 2 y 3 |
| 5 | $`\neg \neg q`$ | Involución en 4 |
| 6 | $`\neg p`$ | Modus tollens en 1 y 5 |

**Los cinco razonamientos son válidos.**

</details>

---

### Ejercicio 2.4

Estos razonamientos **no** son válidos. Da un contraejemplo de cada uno: un caso con premisas verdaderas y conclusión falsa.

**a)**

$`\begin{array}{l}p \to q \\ q \\ \hline \therefore\ p\end{array}`$

**b)**

$`\begin{array}{l}p \to q \\ \neg p \\ \hline \therefore\ q\end{array}`$

**c)**

$`\begin{array}{l}p \lor q \\ p \\ \hline \therefore\ \neg q\end{array}`$

<details>
<summary><b>Ver solución</b></summary>

Primero buscamos los valores de p y q que dan premisas V y conclusión F. Después inventamos un ejemplo con esos valores.

**a)** La conclusión p tiene que ser F y la premisa q, V. Con eso $`p \to q`$ es V.

p: «10 es múltiplo de 4» (F); q: «10 es par» (V).

- Si 10 es múltiplo de 4, entonces 10 es par: **V**.
- 10 es par: **V**.
- Conclusión, 10 es múltiplo de 4: **F**.

**b)** La conclusión q tiene que ser F. La premisa $`\neg p`$ es V, así que p es F. Con eso $`p \to q`$ es V.

p: «7 es múltiplo de 4» (F); q: «7 es par» (F).

- Si 7 es múltiplo de 4, entonces 7 es par: **V**.
- 7 no es múltiplo de 4: **V**.
- Conclusión, 7 es par: **F**.

**c)** La conclusión $`\neg q`$ tiene que ser F, así que q es V. La premisa p también es V.

p: «6 es par» (V); q: «6 es múltiplo de 3» (V).

- 6 es par o 6 es múltiplo de 3: **V**.
- 6 es par: **V**.
- Conclusión, 6 no es múltiplo de 3: **F**.

Este último error viene de leer el «o» como excluyente: en $`p \lor q`$ pueden cumplirse las dos.

</details>
