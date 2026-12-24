# Tema 1 · Lógica proposicional

[← Volver al índice](../README.md) · [Descargar en PDF](tema-1.pdf)

Ejercicios 1 a 13 de la guía GTP1 (segundo cuatrimestre de 2025). Intentá resolver cada ejercicio antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

Una **proposición** es una oración que afirma algo y es verdadera (V) o falsa (F), pero no las dos cosas. Las preguntas, las órdenes y las exclamaciones no son proposiciones.

| Conectivo | Se lee | Cuándo es verdadera |
|:-:|---|---|
| $`{\sim}p`$ | no p | cuando p es falsa |
| $`p \land q`$ | p y q | solo si las dos son verdaderas |
| $`p \lor q`$ | p o q | si al menos una es verdadera |
| $`p \veebar q`$ | o bien p, o bien q | si exactamente una es verdadera |
| $`p \to q`$ | si p, entonces q | siempre, salvo que p sea V y q sea F |
| $`p \leftrightarrow q`$ | p si y solo si q | si las dos tienen el mismo valor |

La negación se escribe con ∼, como en la guía; en otros textos aparece como ¬. La implicación va con →, que en la guía es ⇒. Significan lo mismo.

**Orden:** primero ∼, después ∧ y ∨, después →, y al final ↔.

**Tautología:** da siempre V. **Contradicción o falacia:** da siempre F. **Contingencia:** a veces V y a veces F.

**Error típico:** creer que $`p \to q`$ es falsa cuando p es falsa. Si no se cumple la condición, no se rompió ninguna promesa: la implicación es verdadera.

**Leyes lógicas.** T es una proposición siempre verdadera y F, una siempre falsa.

| Ley | Con ∧ | Con ∨ |
|---|---|---|
| Idempotencia | $`p \land p`$ ≡ $`p`$ | $`p \lor p`$ ≡ $`p`$ |
| Identidad | $`p \land \mathrm{T}`$ ≡ $`p`$ | $`p \lor \mathrm{F}`$ ≡ $`p`$ |
| Dominación | $`p \land \mathrm{F}`$ ≡ $`\mathrm{F}`$ | $`p \lor \mathrm{T}`$ ≡ $`\mathrm{T}`$ |
| Negación | $`p \land {\sim}p`$ ≡ $`\mathrm{F}`$ | $`p \lor {\sim}p`$ ≡ $`\mathrm{T}`$ |
| Absorción | $`p \land (p \lor q)`$ ≡ $`p`$ | $`p \lor (p \land q)`$ ≡ $`p`$ |
| De Morgan | $`{\sim}(p \land q)`$ ≡ $`{\sim}p \lor {\sim}q`$ | $`{\sim}(p \lor q)`$ ≡ $`{\sim}p \land {\sim}q`$ |
| Distributiva | $`p \land (q \lor r)`$ ≡ $`(p \land q) \lor (p \land r)`$ | $`p \lor (q \land r)`$ ≡ $`(p \lor q) \land (p \lor r)`$ |

Además: **involución**, $`{\sim}{\sim}p`$ ≡ $`p;`$ **condicional**, $`p \to q`$ ≡ $`{\sim}p \lor q;`$ **bicondicional**, $`p \leftrightarrow q`$ ≡ $`(p \to q) \land (q \to p).`$ También valen la conmutativa y la asociativa.

## Proposiciones

### Ejercicio 1.1

¿Cuáles de estas expresiones son proposiciones?

**a)** En 1996 Menem era presidente de la Argentina.

**b)** Y + 5 es un entero positivo.

**c)** ¡Qué lindo día!

**d)** 20 es múltiplo de 3.

**e)** ¿Cuál es tu nombre?

**f)** ¡No te vayas!

**g)** La capital de la provincia del Chaco es Posadas.

**h)** 5 es un número natural.

<details>
<summary><b>Ver solución</b></summary>

La pregunta es siempre la misma: ¿se puede decir que es verdadera o falsa?

**a)** **Es proposición**, verdadera.

**b)** **No es proposición.** Depende de cuánto vale Y, que no está dicho.

**c)** **No es proposición:** es una exclamación.

**d)** **Es proposición**, falsa: 20 dividido 3 tiene resto 2.

**e)** **No es proposición:** es una pregunta.

**f)** **No es proposición:** es un pedido.

**g)** **Es proposición**, falsa: la capital del Chaco es Resistencia.

**h)** **Es proposición**, verdadera.

**Respuesta:** son proposiciones a, d, g y h. Una proposición falsa también es una proposición.

</details>

---

### Ejercicio 1.2

Sean p: «termino el trabajo temprano», q: «jugaré al tenis con amigos», r: «el día está soleado», s: «hay mucha humedad». Pasá al lenguaje coloquial:

**a)** $`p \to q`$

**b)** $`r \land {\sim}s \leftrightarrow q`$

**c)** $`{\sim}(p \land q)`$

**d)** $`{\sim}p \land {\sim}q`$

**e)** $`r \lor (p \land q)`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Si termino el trabajo temprano, entonces jugaré al tenis con amigos.

**b)** El día está soleado y no hay mucha humedad si y solo si jugaré al tenis con amigos.

**c)** No es cierto que termine el trabajo temprano y juegue al tenis con amigos.

**d)** No termino el trabajo temprano y no jugaré al tenis con amigos.

**e)** El día está soleado, o termino el trabajo temprano y jugaré al tenis con amigos.

**Ojo con c y d:** no dicen lo mismo. En c alcanza con que falle una de las dos cosas; en d fallan las dos.

</details>

---

### Ejercicio 1.3

Escribí en símbolos:

**a)** Si Juan practica todos los días estacionar, podrá rendir bien el examen de manejo.

**b)** Arreglo mi computadora o pago mi alquiler.

**c)** La música y el arte nos llenan el espíritu.

**d)** O bien voy a tu casa o bien voy al teatro.

**e)** Voy a tu casa o al teatro.

**f)** Paula puede transitar si usa el cinturón de seguridad.

**g)** Un número es impar si y solo si no es múltiplo de dos.

**h)** Sarmiento no fue presidente argentino.

**i)** La tecnología, la biología y la antropología son campos de investigación.

<details>
<summary><b>Ver solución</b></summary>

En cada inciso elegimos las letras de nuevo.

**a)** p: «Juan practica todos los días estacionar»; q: «Juan podrá rendir bien el examen». **Queda** $`p \to q.`$

**b)** p: «arreglo mi computadora»; q: «pago mi alquiler». **Queda** $`p \lor q.`$

**c)** p: «la música nos llena el espíritu»; q: «el arte nos llena el espíritu». **Queda** $`p \land q.`$

**d)** p: «voy a tu casa»; q: «voy al teatro». «O bien… o bien…» excluye que pasen las dos cosas. **Queda** $`p \veebar q.`$

**e)** Con las mismas letras, ese «o» no excluye que haga las dos cosas. **Queda** $`p \lor q.`$

**f)** p: «Paula usa el cinturón»; q: «Paula puede transitar». La condición es lo que viene después del «si», aunque esté escrita al final. **Queda** $`p \to q.`$

**g)** p: «el número es impar»; q: «el número es múltiplo de dos». **Queda** $`p \leftrightarrow {\sim}q.`$

**h)** p: «Sarmiento fue presidente argentino». **Queda** $`{\sim}p.`$ (Es falsa, porque Sarmiento sí fue presidente.)

**i)** p, q y r: «la tecnología / la biología / la antropología es un campo de investigación». **Queda** $`p \land q \land r.`$

</details>

---

## Operaciones lógicas y tablas de verdad

### Ejercicio 1.4

Sabiendo que p es F, q es V, r es V y s es F, hallá el valor de verdad de:

**a)** $`p \land {\sim}q \to r \lor s`$

**b)** $`p \land ({\sim}q \to r \lor s)`$

**c)** $`{\sim}(p \lor q) \leftrightarrow p \land r`$

**d)** $`(q \lor r) \land {\sim}s`$

<details>
<summary><b>Ver solución</b></summary>

Reemplazamos cada letra por su valor y resolvemos de adentro hacia afuera.

**a)** $`p \land {\sim}q`$ es F ∧ F = F. Con el antecedente falso, la implicación es verdadera. **V**

**b)** Es una conjunción y su primera parte, p, es F. **F**

**c)** $`p \lor q`$ es V, entonces $`{\sim}(p \lor q)`$ es F. Y $`p \land r`$ es F ∧ V = F. Los dos lados son iguales. **V**

**d)** $`q \lor r`$ es V y $`{\sim}s`$ es V. **V**

**Para comparar:** a y b tienen los mismos símbolos. Los paréntesis cambian el resultado.

</details>

---

### Ejercicio 1.5

¿Alcanza la información para conocer el valor de verdad?

**a)** $`q \lor {\sim}q \leftrightarrow r,`$ con r verdadera

**b)** $`{\sim}p \to (t \lor q) \land s,`$ con p falsa

**c)** $`{\sim}p \to (t \lor q) \land s,`$ con p verdadera

**d)** $`(t \land s) \lor {\sim}p \to q \lor t,`$ con q verdadera

**e)** $`(p \to q) \to r,`$ con r verdadera

**f)** $`p \lor q \leftrightarrow {\sim}p \land {\sim}q,`$ con q verdadera

<details>
<summary><b>Ver solución</b></summary>

**a)** $`q \lor {\sim}q`$ siempre es V, y r también. V ↔ V. **Alcanza: es V.**

**b)** $`{\sim}p`$ es V, así que todo depende de $`(t \lor q) \land s.`$ Si t, q y s son V, da V; si s es F, da F. **No alcanza.**

**c)** $`{\sim}p`$ es F. Con antecedente falso, la implicación es verdadera. **Alcanza: es V.**

**d)** Como q es V, $`q \lor t`$ es V. Con consecuente verdadero, la implicación es verdadera. **Alcanza: es V.**

**e)** El consecuente r es V. **Alcanza: es V.**

**f)** $`p \lor q`$ es V porque q es V. $`{\sim}q`$ es F, entonces $`{\sim}p \land {\sim}q`$ es F. V ↔ F. **Alcanza: es F.**

</details>

---

### Ejercicio 1.6

Sabiendo que q es verdadera, hallá todos los valores de p, r y s que hacen verdadera a:

$`[q \to ({\sim}p \lor r) \land {\sim}s]`$ $`{}\land ({\sim}s \to {\sim}r \land q)`$

<details>
<summary><b>Ver solución</b></summary>

Es una conjunción: las dos partes tienen que ser verdaderas.

**Primera parte.** Como q es V, tiene que ser V $`({\sim}p \lor r) \land {\sim}s.`$ Entonces $`{\sim}s`$ es V, o sea **s es F**, y además $`{\sim}p \lor r`$ es V.

**Segunda parte.** Como $`{\sim}s`$ es V, tiene que ser V $`{\sim}r \land q.`$ Entonces **r es F**.

**Volvemos a la primera.** $`{\sim}p \lor r`$ es V con r falsa, así que $`{\sim}p`$ es V: **p es F**.

**Respuesta:** hay una sola asignación: p, r y s son las tres falsas.

</details>

---

### Ejercicio 1.7

Sabiendo que $`p \to q`$ es falsa, hallá el valor de verdad de:

**a)** $`p \lor q`$

**b)** $`{\sim}p \land q`$

**c)** $`p \land q`$

<details>
<summary><b>Ver solución</b></summary>

Una implicación es falsa en un solo caso: antecedente V y consecuente F. Entonces p es V y q es F.

**a)** V ∨ F = **V**

**b)** F ∧ F = **F**

**c)** V ∧ F = **F**

</details>

---

### Ejercicio 1.8

Hallá todos los valores de las proposiciones simples que hacen **falsas** a:

**a)** $`(p \land q) \land r \to s \lor t`$

**b)** $`p \land (q \land r) \to s \land {\sim}t`$

<details>
<summary><b>Ver solución</b></summary>

Para que una implicación sea falsa, el antecedente tiene que ser V y el consecuente F.

**a)** El antecedente es una conjunción: p, q y r son V. El consecuente $`s \lor t`$ es F solo si s y t son F.

**Respuesta:** p, q y r verdaderas; s y t falsas. Es el único caso.

**b)** Otra vez p, q y r son V. El consecuente $`s \land {\sim}t`$ es V solo con s V y t F, así que es F en los otros tres casos.

**Respuesta:** p, q y r verdaderas, con:

| s | t |
|:-:|:-:|
| V | V |
| F | V |
| F | F |

</details>

---

### Ejercicio 1.9

Hacé la tabla de verdad y decidí si es tautología, falacia o contingencia. (Los incisos llevan las letras de la guía.)

**a)** $`p \leftrightarrow {\sim}p`$

**b)** $`(p \to q) \land {\sim}q \to {\sim}p`$

**c)** $`(p \lor q) \land r \to p \land {\sim}q`$

**d)** $`p \land q \to p \lor q`$

**i)** $`{\sim}(p \lor {\sim}p)`$

**j)** $`p \to p \land q`$

**k)** $`(p \to q) \land (q \to r) \to (p \to r)`$

<details>
<summary><b>Ver solución</b></summary>

Miramos la última columna, en negrita: todas V es tautología, todas F es falacia, y mezcladas es contingencia. En el celular, deslizá la tabla hacia el costado para verla entera.

**a)**

| $`p`$ | $`{\sim}p`$ | $`p \leftrightarrow {\sim}p`$ |
|:-:|:-:|:-:|
| V | F | **F** |
| F | V | **F** |

**Es una contradicción (falacia).** Una proposición y su negación nunca tienen el mismo valor.

**b)**

| $`p`$ | $`q`$ | $`p \to q`$ | $`{\sim}q`$ | $`(p \to q) \land {\sim}q`$ | $`{\sim}p`$ | $`(p \to q) \land {\sim}q \to {\sim}p`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | F | F | F | **V** |
| V | F | F | V | F | F | **V** |
| F | V | V | F | F | V | **V** |
| F | F | V | V | V | V | **V** |

**Es una tautología.** Es la regla llamada *modus tollens*, que se usa en el Tema 2.

**c)**

| $`p`$ | $`q`$ | $`r`$ | $`p \lor q`$ | $`(p \lor q) \land r`$ | $`{\sim}q`$ | $`p \land {\sim}q`$ | $`(p \lor q) \land r \to p \land {\sim}q`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | V | F | F | **F** |
| V | V | F | V | F | F | F | **V** |
| V | F | V | V | V | V | V | **V** |
| V | F | F | V | F | V | V | **V** |
| F | V | V | V | V | F | F | **F** |
| F | V | F | V | F | F | F | **V** |
| F | F | V | F | F | V | F | **V** |
| F | F | F | F | F | V | F | **V** |

**Es una contingencia.** Por ejemplo, da F cuando las tres son V.

**d)**

| $`p`$ | $`q`$ | $`p \land q`$ | $`p \lor q`$ | $`p \land q \to p \lor q`$ |
|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | **V** |
| V | F | F | V | **V** |
| F | V | F | V | **V** |
| F | F | F | F | **V** |

**Es una tautología.**

**i)**

| $`p`$ | $`{\sim}p`$ | $`p \lor {\sim}p`$ | $`{\sim}(p \lor {\sim}p)`$ |
|:-:|:-:|:-:|:-:|
| V | F | V | **F** |
| F | V | V | **F** |

**Es una contradicción (falacia).** Niega algo que es siempre verdadero.

**j)**

| $`p`$ | $`q`$ | $`p \land q`$ | $`p \to p \land q`$ |
|:-:|:-:|:-:|:-:|
| V | V | V | **V** |
| V | F | F | **F** |
| F | V | F | **V** |
| F | F | F | **V** |

**Es una contingencia.** Da F cuando p es V y q es F.

**k)**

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

**Es una tautología.** Es la regla llamada *silogismo hipotético*.

</details>

---

## Leyes lógicas, simplificaciones y circuitos

En un circuito, cada letra es un interruptor: cerrado (V) deja pasar la corriente y abierto (F) no. Dos interruptores **en serie**, uno detrás del otro, son $`p \land q.`$ Dos **en paralelo**, uno en cada rama, son $`p \lor q.`$

### Ejercicio 1.10

Demostrá estas equivalencias. (Los incisos llevan las letras de la guía.)

**a)** $`p \to q`$ ≡ $`{\sim}(p \land {\sim}q)`$

**b)** $`p \lor (q \land r)`$ ≡ $`(p \lor q) \land (p \lor r)`$

**c)** $`(p \land q) \land r`$ ≡ $`p \land (q \land r)`$

**d)** $`{\sim}(p \lor q)`$ ≡ $`{\sim}p \land {\sim}q`$

**l)** $`p \leftrightarrow q`$ ≡ $`(p \to q) \land (q \to p)`$

<details>
<summary><b>Ver solución</b></summary>

Dos proposiciones son equivalentes si sus tablas dan lo mismo en todas las filas. Comparamos las dos columnas en negrita.

**a)**

| $`p`$ | $`q`$ | $`{\sim}q`$ | $`p \land {\sim}q`$ | $`p \to q`$ | $`{\sim}(p \land {\sim}q)`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | F | F | **V** | **V** |
| V | F | V | V | **F** | **F** |
| F | V | F | F | **V** | **V** |
| F | F | V | F | **V** | **V** |

También sale con leyes:

$`p \to q`$

$`\equiv`$ $`{\sim}p \lor q`$ · *condicional*

$`\equiv`$ $`{\sim}p \lor {\sim}{\sim}q`$ · *involución*

$`\equiv`$ $`{\sim}(p \land {\sim}q)`$ · *De Morgan*

**b)**

| $`p`$ | $`q`$ | $`r`$ | $`q \land r`$ | $`p \lor q`$ | $`p \lor r`$ | $`p \lor (q \land r)`$ | $`(p \lor q) \land (p \lor r)`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | V | V | **V** | **V** |
| V | V | F | F | V | V | **V** | **V** |
| V | F | V | F | V | V | **V** | **V** |
| V | F | F | F | V | V | **V** | **V** |
| F | V | V | V | V | V | **V** | **V** |
| F | V | F | F | V | F | **F** | **F** |
| F | F | V | F | F | V | **F** | **F** |
| F | F | F | F | F | F | **F** | **F** |

**c)**

| $`p`$ | $`q`$ | $`r`$ | $`p \land q`$ | $`q \land r`$ | $`(p \land q) \land r`$ | $`p \land (q \land r)`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | V | **V** | **V** |
| V | V | F | V | F | **F** | **F** |
| V | F | V | F | F | **F** | **F** |
| V | F | F | F | F | **F** | **F** |
| F | V | V | F | V | **F** | **F** |
| F | V | F | F | F | **F** | **F** |
| F | F | V | F | F | **F** | **F** |
| F | F | F | F | F | **F** | **F** |

**d)**

| $`p`$ | $`q`$ | $`p \lor q`$ | $`{\sim}p`$ | $`{\sim}q`$ | $`{\sim}(p \lor q)`$ | $`{\sim}p \land {\sim}q`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | F | F | **F** | **F** |
| V | F | V | F | V | **F** | **F** |
| F | V | V | V | F | **F** | **F** |
| F | F | F | V | V | **V** | **V** |

**l)**

| $`p`$ | $`q`$ | $`p \to q`$ | $`q \to p`$ | $`p \leftrightarrow q`$ | $`(p \to q) \land (q \to p)`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | V | V | **V** | **V** |
| V | F | F | V | **F** | **F** |
| F | V | V | F | **F** | **F** |
| F | F | V | V | **V** | **V** |

En los cinco casos las dos columnas son iguales: **las equivalencias quedan demostradas.** La b es una de las distributivas; la c, la asociativa; la d, una de De Morgan, y la l, la del bicondicional.

</details>

---

### Ejercicio 1.11

Simplificá con leyes lógicas, indicá qué ley usás en cada paso y dibujá el circuito. (Los incisos llevan las letras de la guía.)

**a)** $`{\sim}({\sim}p \lor {\sim}q)`$

**b)** $`{\sim}(p \lor q) \lor ({\sim}p \land q)`$

**c)** $`(p \land {\sim}q)`$ $`{}\lor ({\sim}p \land q)`$ $`{}\lor ({\sim}p \land {\sim}q)`$

**d)** $`[({\sim}p \to q) \land r]`$ $`{}\lor (q \land r)`$ $`{}\lor {\sim}({\sim}p \lor {\sim}r)`$

**e)** $`[(s \land q) \lor (t \land q)]`$ $`{}\land (s \lor t \to q)`$

**m)** $`(p \leftrightarrow q)`$ $`{}\land ({\sim}p \lor q)`$ $`{}\land {\sim}(p \land {\sim}q)`$

<details>
<summary><b>Ver solución</b></summary>

Cada circuito corresponde a la expresión ya simplificada.

**a)** $`{\sim}({\sim}p \lor {\sim}q)`$

$`\equiv`$ $`{\sim}{\sim}p \land {\sim}{\sim}q`$ · *De Morgan*

$`\equiv`$ $`p \land q`$ · *involución*

**Resultado:** $`p \land q.`$ Dos interruptores en serie.

<img src="img/11-a.png" alt="Circuito de p ∧ q">

**b)** $`{\sim}(p \lor q) \lor ({\sim}p \land q)`$

$`\equiv`$ $`({\sim}p \land {\sim}q) \lor ({\sim}p \land q)`$ · *De Morgan*

$`\equiv`$ $`{\sim}p \land ({\sim}q \lor q)`$ · *distributiva, sacando factor común ∼p*

$`\equiv`$ $`{\sim}p \land \mathrm{T}`$ · *negación*

$`\equiv`$ $`{\sim}p`$ · *identidad*

**Resultado:** $`{\sim}p.`$ Un solo interruptor, que está cerrado cuando p es F.

<img src="img/11-b.png" alt="Circuito de ∼p">

**c)** $`(p \land {\sim}q)`$ $`{}\lor ({\sim}p \land q)`$ $`{}\lor ({\sim}p \land {\sim}q)`$

$`\equiv`$ $`(p \land {\sim}q)`$ $`{}\lor [{\sim}p \land (q \lor {\sim}q)]`$ · *distributiva*

$`\equiv`$ $`(p \land {\sim}q) \lor {\sim}p`$ · *negación e identidad*

$`\equiv`$ $`(p \lor {\sim}p) \land ({\sim}q \lor {\sim}p)`$ · *distributiva*

$`\equiv`$ $`{\sim}q \lor {\sim}p`$ · *negación e identidad*

$`\equiv`$ $`{\sim}p \lor {\sim}q`$ · *conmutativa*

**Resultado:** $`{\sim}p \lor {\sim}q.`$ Dos interruptores en paralelo.

<img src="img/11-c.png" alt="Circuito de ∼p ∨ ∼q">

**d)** $`[({\sim}p \to q) \land r]`$ $`{}\lor (q \land r)`$ $`{}\lor {\sim}({\sim}p \lor {\sim}r)`$

$`\equiv`$ $`[(p \lor q) \land r]`$ $`{}\lor (q \land r)`$ $`{}\lor (p \land r)`$ · *condicional, De Morgan e involución*

$`\equiv`$ $`[(p \lor q) \lor q \lor p] \land r`$ · *distributiva*

$`\equiv`$ $`(p \lor q) \land r`$ · *asociativa, conmutativa e idempotencia*

**Resultado:** $`(p \lor q) \land r.`$

<img src="img/11-d.png" alt="Circuito de (p ∨ q) ∧ r">

**e)** $`[(s \land q) \lor (t \land q)]`$ $`{}\land (s \lor t \to q)`$

$`\equiv`$ $`[(s \lor t) \land q] \land (s \lor t \to q)`$ · *distributiva*

$`\equiv`$ $`[(s \lor t) \land q]`$ $`{}\land [{\sim}(s \lor t) \lor q]`$ · *condicional*

$`\equiv`$ $`(s \lor t)`$ $`{}\land [q \land [{\sim}(s \lor t) \lor q]]`$ · *asociativa*

$`\equiv`$ $`(s \lor t) \land q`$ · *absorción*

**Resultado:** $`(s \lor t) \land q.`$

<img src="img/11-e.png" alt="Circuito de (s ∨ t) ∧ q">

**m)** $`(p \leftrightarrow q)`$ $`{}\land ({\sim}p \lor q)`$ $`{}\land {\sim}(p \land {\sim}q)`$

$`\equiv`$ $`(p \leftrightarrow q)`$ $`{}\land ({\sim}p \lor q)`$ $`{}\land ({\sim}p \lor q)`$ · *De Morgan e involución*

$`\equiv`$ $`(p \leftrightarrow q) \land ({\sim}p \lor q)`$ · *idempotencia*

$`\equiv`$ $`[(p \to q) \land (q \to p)]`$ $`{}\land ({\sim}p \lor q)`$ · *bicondicional*

$`\equiv`$ $`[({\sim}p \lor q) \land ({\sim}q \lor p)]`$ $`{}\land ({\sim}p \lor q)`$ · *condicional*

$`\equiv`$ $`({\sim}p \lor q) \land ({\sim}q \lor p)`$ · *conmutativa, asociativa e idempotencia*

**Resultado:** $`({\sim}p \lor q) \land ({\sim}q \lor p).`$ Es lo mismo que $`p \leftrightarrow q`$: la expresión original se reduce a su primera parte.

<img src="img/11-m.png" alt="Circuito de (∼p ∨ q) ∧ (∼q ∨ p)">

</details>

---

### Ejercicio 1.12

¿Qué proposición representa cada circuito? Después, simplificala.

**a)**

<img src="img/12-a.png" alt="Circuito de (p ∧ ∼q) ∨ [(p ∨ r) ∧ q]">

**b)**

<img src="img/12-b.png" alt="Circuito de (p ∧ q) ∨ (p ∧ ∼q) ∨ (∼p ∧ ∼q)">

**c)**

<img src="img/12-c.png" alt="Circuito de (∼p ∧ r) ∨ (q ∧ r) ∨ ∼r">

**d)**

<img src="img/12-d.png" alt="Circuito de [(p ∧ q) ∨ [(∼p ∧ ∼q) ∨ q]] ∧ p">

<details>
<summary><b>Ver solución</b></summary>

**a)** Arriba hay p y ∼q en serie. Abajo, p y r en paralelo, y todo eso en serie con q.

$`(p \land {\sim}q) \lor [(p \lor r) \land q]`$

$`\equiv`$ $`(p \land {\sim}q)`$ $`{}\lor (p \land q)`$ $`{}\lor (r \land q)`$ · *distributiva*

$`\equiv`$ $`[p \land ({\sim}q \lor q)] \lor (r \land q)`$ · *distributiva, sacando factor común p*

$`\equiv`$ $`p \lor (r \land q)`$ · *negación e identidad*

$`\equiv`$ $`p \lor (q \land r)`$ · *conmutativa*

**Resultado:** $`p \lor (q \land r).`$ El circuito equivalente es:

<img src="img/12-a-simple.png" alt="Circuito de p ∨ (q ∧ r)">

**b)** Son tres ramas en paralelo, cada una con dos interruptores en serie.

$`(p \land q)`$ $`{}\lor (p \land {\sim}q)`$ $`{}\lor ({\sim}p \land {\sim}q)`$

$`\equiv`$ $`[p \land (q \lor {\sim}q)]`$ $`{}\lor ({\sim}p \land {\sim}q)`$ · *distributiva*

$`\equiv`$ $`p \lor ({\sim}p \land {\sim}q)`$ · *negación e identidad*

$`\equiv`$ $`(p \lor {\sim}p) \land (p \lor {\sim}q)`$ · *distributiva*

$`\equiv`$ $`p \lor {\sim}q`$ · *negación e identidad*

**Resultado:** $`p \lor {\sim}q.`$ El circuito equivalente es:

<img src="img/12-b-simple.png" alt="Circuito de p ∨ ∼q">

**c)** Son tres ramas en paralelo; la última tiene un solo interruptor.

$`({\sim}p \land r) \lor (q \land r) \lor {\sim}r`$

$`\equiv`$ $`[({\sim}p \lor q) \land r] \lor {\sim}r`$ · *distributiva*

$`\equiv`$ $`[({\sim}p \lor q) \lor {\sim}r]`$ $`{}\land (r \lor {\sim}r)`$ · *distributiva*

$`\equiv`$ $`({\sim}p \lor q) \lor {\sim}r`$ · *negación e identidad*

$`\equiv`$ $`{\sim}p \lor q \lor {\sim}r`$ · *asociativa*

**Resultado:** $`{\sim}p \lor q \lor {\sim}r.`$ El circuito equivalente es:

<img src="img/12-c-simple.png" alt="Circuito de ∼p ∨ q ∨ ∼r">

**d)** Hay un bloque en paralelo y, después, p en serie con todo el bloque.

$`[(p \land q) \lor [({\sim}p \land {\sim}q) \lor q]]`$ $`{}\land p`$

$`\equiv`$ $`[(p \land q) \lor [({\sim}p \lor q) \land ({\sim}q \lor q)]]`$ $`{}\land p`$ · *distributiva*

$`\equiv`$ $`[(p \land q) \lor ({\sim}p \lor q)] \land p`$ · *negación e identidad*

$`\equiv`$ $`[{\sim}p \lor [q \lor (p \land q)]] \land p`$ · *conmutativa y asociativa*

$`\equiv`$ $`({\sim}p \lor q) \land p`$ · *absorción*

$`\equiv`$ $`({\sim}p \land p) \lor (q \land p)`$ · *distributiva*

$`\equiv`$ $`q \land p`$ · *negación e identidad*

$`\equiv`$ $`p \land q`$ · *conmutativa*

**Resultado:** $`p \land q.`$ El circuito equivalente es:

<img src="img/12-d-simple.png" alt="Circuito de p ∧ q">

</details>

---

## Implicaciones asociadas

### Ejercicio 1.13

Enunciá en lenguaje coloquial las implicaciones asociadas. ¿Cuáles son lógicamente equivalentes? Justificá.

**a)** Si Clara conoce la historia, entonces podrá responder correctamente.

**b)** Si Pablo es un artista famoso, entonces es rico.

**c)** Si sos universitario, tenés descuentos para viajar o para hacer un curso.

**d)** Si sos jubilado, tenés medicamentos y vacunas gratis.

**e)** Podrás ingresar a la universidad si estudiás.

<details>
<summary><b>Ver solución</b></summary>

A partir de la directa $`p \to q`$ se arman otras tres:

| Nombre | Forma |
|---|:-:|
| Recíproca | $`q \to p`$ |
| Inversa | $`{\sim}p \to {\sim}q`$ |
| Contrarrecíproca | $`{\sim}q \to {\sim}p`$ |

**a)**
- **Recíproca:** si Clara puede responder correctamente, entonces conoce la historia.
- **Inversa:** si Clara no conoce la historia, entonces no podrá responder correctamente.
- **Contrarrecíproca:** si Clara no puede responder correctamente, entonces no conoce la historia.

**b)**
- **Recíproca:** si Pablo es rico, entonces es un artista famoso.
- **Inversa:** si Pablo no es un artista famoso, entonces no es rico.
- **Contrarrecíproca:** si Pablo no es rico, entonces no es un artista famoso.

**c)** Tiene la forma $`p \to q \lor r.`$ Al negar el «o», por De Morgan, queda «ni… ni…».
- **Recíproca:** si tenés descuentos para viajar o para hacer un curso, sos universitario.
- **Inversa:** si no sos universitario, no tenés descuentos ni para viajar ni para hacer un curso.
- **Contrarrecíproca:** si no tenés descuentos ni para viajar ni para hacer un curso, no sos universitario.

**d)** Tiene la forma $`p \to q \land r.`$ Al negar el «y», por De Morgan, queda un «o».
- **Recíproca:** si tenés medicamentos y vacunas gratis, sos jubilado.
- **Inversa:** si no sos jubilado, no tenés medicamentos gratis o no tenés vacunas gratis.
- **Contrarrecíproca:** si no tenés medicamentos gratis o no tenés vacunas gratis, no sos jubilado.

**e)** La condición es «estudiás», aunque esté al final. La directa es: si estudiás, podrás ingresar a la universidad.
- **Recíproca:** si podés ingresar a la universidad, entonces estudiás.
- **Inversa:** si no estudiás, no podrás ingresar a la universidad.
- **Contrarrecíproca:** si no podés ingresar a la universidad, entonces no estudiás.

**¿Cuáles son equivalentes?** Comparamos las cuatro columnas en negrita:

| $`p`$ | $`q`$ | $`{\sim}q`$ | $`{\sim}p`$ | $`p \to q`$ | $`{\sim}q \to {\sim}p`$ | $`q \to p`$ | $`{\sim}p \to {\sim}q`$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| V | V | F | F | **V** | **V** | **V** | **V** |
| V | F | V | F | **F** | **F** | **V** | **V** |
| F | V | F | V | **V** | **V** | **F** | **F** |
| F | F | V | V | **V** | **V** | **V** | **V** |

**Respuesta:** la directa equivale a la contrarrecíproca, y la recíproca equivale a la inversa. La directa y la recíproca **no** son equivalentes.

</details>
