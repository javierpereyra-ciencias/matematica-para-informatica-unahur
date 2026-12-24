"""Tema 1: lógica proposicional (GTP1, ejercicios 1 a 13)."""
from logica import arbol, cadena, casos, clase, equivalentes, tabla, valor
from paginas import ex, incisos, red, sec, tema


def vale(f, **v):
    """Valor de verdad con esos datos; None si la información no alcanza."""
    r = {valor(arbol(f), c) for c in casos(f) if all(c.get(k, x) == x for k, x in v.items())}
    return r.pop() if len(r) == 1 else None


tema(1, 'Lógica proposicional', 'Ejercicios 1 a 13 de la guía GTP1 (segundo cuatrimestre de 2025).')

sec('Lo que hay que saber', '''Una **proposición** es una oración que afirma algo y es verdadera (V) o falsa (F), pero no las dos cosas. Las preguntas, las órdenes y las exclamaciones no son proposiciones.

| Conectivo | Se lee | Cuándo es verdadera |
|:-:|---|---|
| {~p} | no p | cuando p es falsa |
| {p&q} | p y q | solo si las dos son verdaderas |
| {p|q} | p o q | si al menos una es verdadera |
| {p^q} | o bien p, o bien q | si exactamente una es verdadera |
| {p>q} | si p, entonces q | siempre, salvo que p sea V y q sea F |
| {p=q} | p si y solo si q | si las dos tienen el mismo valor |

La negación se escribe con ∼, como en la guía; en otros textos aparece como ¬. La implicación va con →, que en la guía es ⇒. Significan lo mismo.

**Orden:** primero ∼, después ∧ y ∨, después →, y al final ↔.

**Tautología:** da siempre V. **Contradicción o falacia:** da siempre F. **Contingencia:** a veces V y a veces F.

**Error típico:** creer que {p>q} es falsa cuando p es falsa. Si no se cumple la condición, no se rompió ninguna promesa: la implicación es verdadera.

**Leyes lógicas.** T es una proposición siempre verdadera y F, una siempre falsa.

| Ley | Con ∧ | Con ∨ |
|---|---|---|
| Idempotencia | {p&p} ≡ {p} | {p|p} ≡ {p} |
| Identidad | {p&T} ≡ {p} | {p|F} ≡ {p} |
| Dominación | {p&F} ≡ {F} | {p|T} ≡ {T} |
| Negación | {p&~p} ≡ {F} | {p|~p} ≡ {T} |
| Absorción | {p&(p|q)} ≡ {p} | {p|(p&q)} ≡ {p} |
| De Morgan | {~(p&q)} ≡ {~p|~q} | {~(p|q)} ≡ {~p&~q} |
| Distributiva | {p&(q|r)} ≡ {(p&q)|(p&r)} | {p|(q&r)} ≡ {(p|q)&(p|r)} |

Además: **involución**, {~~p} ≡ {p}; **condicional**, {p>q} ≡ {~p|q}; **bicondicional**, {p=q} ≡ {(p>q)&(q>p)}. También valen la conmutativa y la asociativa.''')

sec('Proposiciones')

ex('1.1', '''¿Cuáles de estas expresiones son proposiciones?

**a)** En 1996 Menem era presidente de la Argentina.

**b)** Y + 5 es un entero positivo.

**c)** ¡Qué lindo día!

**d)** 20 es múltiplo de 3.

**e)** ¿Cuál es tu nombre?

**f)** ¡No te vayas!

**g)** La capital de la provincia del Chaco es Posadas.

**h)** 5 es un número natural.''', '''La pregunta es siempre la misma: ¿se puede decir que es verdadera o falsa?

**a)** **Es proposición**, verdadera.

**b)** **No es proposición.** Depende de cuánto vale Y, que no está dicho.

**c)** **No es proposición:** es una exclamación.

**d)** **Es proposición**, falsa: 20 dividido 3 tiene resto 2.

**e)** **No es proposición:** es una pregunta.

**f)** **No es proposición:** es un pedido.

**g)** **Es proposición**, falsa: la capital del Chaco es Resistencia.

**h)** **Es proposición**, verdadera.

**Respuesta:** son proposiciones a, d, g y h. Una proposición falsa también es una proposición.''')

ex('1.2', '''Sean p: «termino el trabajo temprano», q: «jugaré al tenis con amigos», r: «el día está soleado», s: «hay mucha humedad». Pasá al lenguaje coloquial:

''' + incisos({'a': '{p>q}', 'b': '{r&~s=q}', 'c': '{~(p&q)}', 'd': '{~p&~q}', 'e': '{r|(p&q)}'}), '''**a)** Si termino el trabajo temprano, entonces jugaré al tenis con amigos.

**b)** El día está soleado y no hay mucha humedad si y solo si jugaré al tenis con amigos.

**c)** No es cierto que termine el trabajo temprano y juegue al tenis con amigos.

**d)** No termino el trabajo temprano y no jugaré al tenis con amigos.

**e)** El día está soleado, o termino el trabajo temprano y jugaré al tenis con amigos.

**Ojo con c y d:** no dicen lo mismo. En c alcanza con que falle una de las dos cosas; en d fallan las dos.''')
assert not equivalentes('~(p&q)', '~p&~q')

ex('1.3', '''Escribí en símbolos:

**a)** Si Juan practica todos los días estacionar, podrá rendir bien el examen de manejo.

**b)** Arreglo mi computadora o pago mi alquiler.

**c)** La música y el arte nos llenan el espíritu.

**d)** O bien voy a tu casa o bien voy al teatro.

**e)** Voy a tu casa o al teatro.

**f)** Paula puede transitar si usa el cinturón de seguridad.

**g)** Un número es impar si y solo si no es múltiplo de dos.

**h)** Sarmiento no fue presidente argentino.

**i)** La tecnología, la biología y la antropología son campos de investigación.''', '''En cada inciso elegimos las letras de nuevo.

**a)** p: «Juan practica todos los días estacionar»; q: «Juan podrá rendir bien el examen». **Queda** {p>q}.

**b)** p: «arreglo mi computadora»; q: «pago mi alquiler». **Queda** {p|q}.

**c)** p: «la música nos llena el espíritu»; q: «el arte nos llena el espíritu». **Queda** {p&q}.

**d)** p: «voy a tu casa»; q: «voy al teatro». «O bien… o bien…» excluye que pasen las dos cosas. **Queda** {p^q}.

**e)** Con las mismas letras, ese «o» no excluye que haga las dos cosas. **Queda** {p|q}.

**f)** p: «Paula usa el cinturón»; q: «Paula puede transitar». La condición es lo que viene después del «si», aunque esté escrita al final. **Queda** {p>q}.

**g)** p: «el número es impar»; q: «el número es múltiplo de dos». **Queda** {p=~q}.

**h)** p: «Sarmiento fue presidente argentino». **Queda** {~p}. (Es falsa, porque Sarmiento sí fue presidente.)

**i)** p, q y r: «la tecnología / la biología / la antropología es un campo de investigación». **Queda** {p&q&r}.''')

sec('Operaciones lógicas y tablas de verdad')

d = dict(p=False, q=True, r=True, s=False)
assert [vale(f, **d) for f in ('p&~q>r|s', 'p&(~q>r|s)', '~(p|q)=p&r', '(q|r)&~s')] == [True, False, True, True]
ex('1.4', 'Sabiendo que p es F, q es V, r es V y s es F, hallá el valor de verdad de:\n\n' + incisos(
    {'a': '{p&~q>r|s}', 'b': '{p&(~q>r|s)}', 'c': '{~(p|q)=p&r}', 'd': '{(q|r)&~s}'}), '''Reemplazamos cada letra por su valor y resolvemos de adentro hacia afuera.

**a)** {p&~q} es F ∧ F = F. Con el antecedente falso, la implicación es verdadera. **V**

**b)** Es una conjunción y su primera parte, p, es F. **F**

**c)** {p|q} es V, entonces {~(p|q)} es F. Y {p&r} es F ∧ V = F. Los dos lados son iguales. **V**

**d)** {q|r} es V y {~s} es V. **V**

**Para comparar:** a y b tienen los mismos símbolos. Los paréntesis cambian el resultado.''')

assert [vale('q|~q=r', r=True), vale('~p>(t|q)&s', p=False), vale('~p>(t|q)&s', p=True), vale('((t&s)|~p)>q|t', q=True),
        vale('(p>q)>r', r=True), vale('(p|q)=(~p&~q)', q=True)] == [True, None, True, True, True, False]
ex('1.5', '¿Alcanza la información para conocer el valor de verdad?\n\n' + incisos(
    {'a': '{q|~q=r}, con r verdadera', 'b': '{~p>(t|q)&s}, con p falsa', 'c': '{~p>(t|q)&s}, con p verdadera',
     'd': '{((t&s)|~p)>q|t}, con q verdadera', 'e': '{(p>q)>r}, con r verdadera', 'f': '{(p|q)=(~p&~q)}, con q verdadera'}), '''**a)** {q|~q} siempre es V, y r también. V ↔ V. **Alcanza: es V.**

**b)** {~p} es V, así que todo depende de {(t|q)&s}. Si t, q y s son V, da V; si s es F, da F. **No alcanza.**

**c)** {~p} es F. Con antecedente falso, la implicación es verdadera. **Alcanza: es V.**

**d)** Como q es V, {q|t} es V. Con consecuente verdadero, la implicación es verdadera. **Alcanza: es V.**

**e)** El consecuente r es V. **Alcanza: es V.**

**f)** {p|q} es V porque q es V. {~q} es F, entonces {~p&~q} es F. V ↔ F. **Alcanza: es F.**''')

f6 = '(q>((~p|r)&~s))&(~s>(~r&q))'
assert [c for c in casos(f6) if c['q'] and valor(arbol(f6), c)] == [dict(p=False, q=True, r=False, s=False)]
ex('1.6', 'Sabiendo que q es verdadera, hallá todos los valores de p, r y s que hacen verdadera a:\n\n{' + f6 + '}', '''Es una conjunción: las dos partes tienen que ser verdaderas.

**Primera parte.** Como q es V, tiene que ser V {(~p|r)&~s}. Entonces {~s} es V, o sea **s es F**, y además {~p|r} es V.

**Segunda parte.** Como {~s} es V, tiene que ser V {~r&q}. Entonces **r es F**.

**Volvemos a la primera.** {~p|r} es V con r falsa, así que {~p} es V: **p es F**.

**Respuesta:** hay una sola asignación: p, r y s son las tres falsas.''')

assert [vale(f, p=True, q=False) for f in ('p|q', '~p&q', 'p&q')] == [True, False, False]
ex('1.7', 'Sabiendo que {p>q} es falsa, hallá el valor de verdad de:\n\n' + incisos({'a': '{p|q}', 'b': '{~p&q}', 'c': '{p&q}'}),
   '''Una implicación es falsa en un solo caso: antecedente V y consecuente F. Entonces p es V y q es F.

**a)** V ∨ F = **V**

**b)** F ∧ F = **F**

**c)** V ∧ F = **F**''')

assert [c for c in casos('((p&q)&r)>(s|t)') if not valor(arbol('((p&q)&r)>(s|t)'), c)] == [dict(p=True, q=True, r=True, s=False, t=False)]
assert sorted((c['s'], c['t']) for c in casos('(p&(q&r))>(s&~t)') if not valor(arbol('(p&(q&r))>(s&~t)'), c) and c['p'] and c['q'] and c['r']) == [(False, False), (False, True), (True, True)]
assert sum(not valor(arbol('(p&(q&r))>(s&~t)'), c) for c in casos('(p&(q&r))>(s&~t)')) == 3
ex('1.8', 'Hallá todos los valores de las proposiciones simples que hacen **falsas** a:\n\n' + incisos({'a': '{((p&q)&r)>(s|t)}', 'b': '{(p&(q&r))>(s&~t)}'}),
   '''Para que una implicación sea falsa, el antecedente tiene que ser V y el consecuente F.

**a)** El antecedente es una conjunción: p, q y r son V. El consecuente {s|t} es F solo si s y t son F.

**Respuesta:** p, q y r verdaderas; s y t falsas. Es el único caso.

**b)** Otra vez p, q y r son V. El consecuente {s&~t} es V solo con s V y t F, así que es F en los otros tres casos.

**Respuesta:** p, q y r verdaderas, con:

| s | t |
|:-:|:-:|
| V | V |
| F | V |
| F | F |''')

t9 = {'a': 'p=~p', 'b': '((p>q)&~q)>~p', 'c': '((p|q)&r)>p&~q', 'd': 'p&q>p|q', 'i': '~(p|~p)', 'j': 'p>p&q', 'k': '((p>q)&(q>r))>(p>r)'}
notas = {'a': 'Una proposición y su negación nunca tienen el mismo valor.', 'b': 'Es la regla llamada *modus tollens*, que se usa en el Tema 2.',
         'c': 'Por ejemplo, da F cuando las tres son V.', 'd': '', 'i': 'Niega algo que es siempre verdadero.', 'j': 'Da F cuando p es V y q es F.',
         'k': 'Es la regla llamada *silogismo hipotético*.'}
assert [clase(f) for f in t9.values()] == ['contradicción (falacia)', 'tautología', 'contingencia', 'tautología', 'contradicción (falacia)', 'contingencia', 'tautología']
assert vale(t9['c'], p=True, q=True, r=True) is False and vale(t9['j'], p=True, q=False) is False
ex('1.9', 'Hacé la tabla de verdad y decidí si es tautología, falacia o contingencia. (Los incisos llevan las letras de la guía.)\n\n' + incisos({k: '{%s}' % f for k, f in t9.items()}),
   'Miramos la última columna, en negrita: todas V es tautología, todas F es falacia, y mezcladas es contingencia. En el celular, deslizá la tabla hacia el costado para verla entera.\n\n'
   + '\n\n'.join(f'**{k})**\n\n{tabla(f)}\n\n**Es una {clase(f)}.** {notas[k]}'.rstrip() for k, f in t9.items()))

sec('Leyes lógicas, simplificaciones y circuitos', '''En un circuito, cada letra es un interruptor: cerrado (V) deja pasar la corriente y abierto (F) no. Dos interruptores **en serie**, uno detrás del otro, son {p&q}. Dos **en paralelo**, uno en cada rama, son {p|q}.''')

e10 = {'a': ('p>q', '~(p&~q)'), 'b': ('p|(q&r)', '(p|q)&(p|r)'), 'c': ('(p&q)&r', 'p&(q&r)'), 'd': ('~(p|q)', '~p&~q'), 'l': ('p=q', '(p>q)&(q>p)')}
assert all(equivalentes(*x) for x in e10.values())
ex('1.10', 'Demostrá estas equivalencias. (Los incisos llevan las letras de la guía.)\n\n' + incisos({k: '{%s} ≡ {%s}' % x for k, x in e10.items()}),
   'Dos proposiciones son equivalentes si sus tablas dan lo mismo en todas las filas. Comparamos las dos columnas en negrita.\n\n'
   + '\n\n'.join(f'**{k})**\n\n{tabla(*x)}' + ('\n\nTambién sale con leyes:\n\n' + cadena('p>q', ('~p|q', 'condicional'), ('~p|~~q', 'involución'), ('~(p&~q)', 'De Morgan')) if k == 'a' else '') for k, x in e10.items())
   + '\n\nEn los cinco casos las dos columnas son iguales: **las equivalencias quedan demostradas.** La b es una de las distributivas; la c, la asociativa; la d, una de De Morgan, y la l, la del bicondicional.')

s11 = {
    'a': ('~(~p|~q)', [('~~p&~~q', 'De Morgan'), ('p&q', 'involución')]),
    'b': ('~(p|q)|(~p&q)', [('(~p&~q)|(~p&q)', 'De Morgan'), ('~p&(~q|q)', 'distributiva, sacando factor común ∼p'), ('~p&T', 'negación'), ('~p', 'identidad')]),
    'c': ('(p&~q)|(~p&q)|(~p&~q)', [('(p&~q)|(~p&(q|~q))', 'distributiva'), ('(p&~q)|~p', 'negación e identidad'),
          ('(p|~p)&(~q|~p)', 'distributiva'), ('~q|~p', 'negación e identidad'), ('~p|~q', 'conmutativa')]),
    'd': ('((~p>q)&r)|(q&r)|~(~p|~r)', [('((p|q)&r)|(q&r)|(p&r)', 'condicional, De Morgan e involución'), ('((p|q)|q|p)&r', 'distributiva'), ('(p|q)&r', 'asociativa, conmutativa e idempotencia')]),
    'e': ('((s&q)|(t&q))&((s|t)>q)', [('((s|t)&q)&((s|t)>q)', 'distributiva'), ('((s|t)&q)&(~(s|t)|q)', 'condicional'),
          ('(s|t)&(q&(~(s|t)|q))', 'asociativa'), ('(s|t)&q', 'absorción')]),
    'm': ('(p=q)&(~p|q)&~(p&~q)', [('(p=q)&(~p|q)&(~p|q)', 'De Morgan e involución'), ('(p=q)&(~p|q)', 'idempotencia'),
          ('((p>q)&(q>p))&(~p|q)', 'bicondicional'), ('((~p|q)&(~q|p))&(~p|q)', 'condicional'), ('(~p|q)&(~q|p)', 'conmutativa, asociativa e idempotencia')]),
}
cierre = {'a': 'Dos interruptores en serie.', 'b': 'Un solo interruptor, que está cerrado cuando p es F.', 'c': 'Dos interruptores en paralelo.', 'd': '', 'e': '',
          'm': 'Es lo mismo que {p=q}: la expresión original se reduce a su primera parte.'}
ex('1.11', 'Simplificá con leyes lógicas, indicá qué ley usás en cada paso y dibujá el circuito. (Los incisos llevan las letras de la guía.)\n\n' + incisos({k: '{%s}' % x[0] for k, x in s11.items()}),
   'Cada circuito corresponde a la expresión ya simplificada.\n\n'
   + '\n\n'.join(f'**{k})** {cadena(x[0], *x[1])}\n\n**Resultado:** {{{x[1][-1][0]}}}. {cierre[k]}'.rstrip() + f'\n\n{red(x[1][-1][0], "11-" + k)}' for k, x in s11.items()))

c12 = {
    'a': ('(p&~q)|((p|r)&q)', 'Arriba hay p y ∼q en serie. Abajo, p y r en paralelo, y todo eso en serie con q.',
          [('(p&~q)|(p&q)|(r&q)', 'distributiva'), ('(p&(~q|q))|(r&q)', 'distributiva, sacando factor común p'), ('p|(r&q)', 'negación e identidad'), ('p|(q&r)', 'conmutativa')]),
    'b': ('(p&q)|(p&~q)|(~p&~q)', 'Son tres ramas en paralelo, cada una con dos interruptores en serie.',
          [('(p&(q|~q))|(~p&~q)', 'distributiva'), ('p|(~p&~q)', 'negación e identidad'), ('(p|~p)&(p|~q)', 'distributiva'), ('p|~q', 'negación e identidad')]),
    'c': ('(~p&r)|(q&r)|~r', 'Son tres ramas en paralelo; la última tiene un solo interruptor.',
          [('((~p|q)&r)|~r', 'distributiva'), ('((~p|q)|~r)&(r|~r)', 'distributiva'), ('(~p|q)|~r', 'negación e identidad'), ('~p|q|~r', 'asociativa')]),
    'd': ('((p&q)|((~p&~q)|q))&p', 'Hay un bloque en paralelo y, después, p en serie con todo el bloque.',
          [('((p&q)|((~p|q)&(~q|q)))&p', 'distributiva'), ('((p&q)|(~p|q))&p', 'negación e identidad'), ('(~p|(q|(p&q)))&p', 'conmutativa y asociativa'), ('(~p|q)&p', 'absorción'),
           ('(~p&p)|(q&p)', 'distributiva'), ('q&p', 'negación e identidad'), ('p&q', 'conmutativa')]),
}
ex('1.12', '¿Qué proposición representa cada circuito? Después, simplificala.\n\n' + '\n\n'.join(f'**{k})**\n\n{red(x[0], "12-" + k)}' for k, x in c12.items()),
   '\n\n'.join(f'**{k})** {x[1]}\n\n{cadena(x[0], *x[2])}\n\n**Resultado:** {{{x[2][-1][0]}}}. El circuito equivalente es:\n\n{red(x[2][-1][0], "12-" + k + "-simple")}' for k, x in c12.items()))

sec('Implicaciones asociadas')

assert equivalentes('p>q', '~q>~p') and equivalentes('q>p', '~p>~q') and not equivalentes('p>q', 'q>p')
ex('1.13', '''Enunciá en lenguaje coloquial las implicaciones asociadas. ¿Cuáles son lógicamente equivalentes? Justificá.

**a)** Si Clara conoce la historia, entonces podrá responder correctamente.

**b)** Si Pablo es un artista famoso, entonces es rico.

**c)** Si sos universitario, tenés descuentos para viajar o para hacer un curso.

**d)** Si sos jubilado, tenés medicamentos y vacunas gratis.

**e)** Podrás ingresar a la universidad si estudiás.''', '''A partir de la directa {p>q} se arman otras tres:

| Nombre | Forma |
|---|:-:|
| Recíproca | {q>p} |
| Inversa | {~p>~q} |
| Contrarrecíproca | {~q>~p} |

**a)**
- **Recíproca:** si Clara puede responder correctamente, entonces conoce la historia.
- **Inversa:** si Clara no conoce la historia, entonces no podrá responder correctamente.
- **Contrarrecíproca:** si Clara no puede responder correctamente, entonces no conoce la historia.

**b)**
- **Recíproca:** si Pablo es rico, entonces es un artista famoso.
- **Inversa:** si Pablo no es un artista famoso, entonces no es rico.
- **Contrarrecíproca:** si Pablo no es rico, entonces no es un artista famoso.

**c)** Tiene la forma {p>q|r}. Al negar el «o», por De Morgan, queda «ni… ni…».
- **Recíproca:** si tenés descuentos para viajar o para hacer un curso, sos universitario.
- **Inversa:** si no sos universitario, no tenés descuentos ni para viajar ni para hacer un curso.
- **Contrarrecíproca:** si no tenés descuentos ni para viajar ni para hacer un curso, no sos universitario.

**d)** Tiene la forma {p>q&r}. Al negar el «y», por De Morgan, queda un «o».
- **Recíproca:** si tenés medicamentos y vacunas gratis, sos jubilado.
- **Inversa:** si no sos jubilado, no tenés medicamentos gratis o no tenés vacunas gratis.
- **Contrarrecíproca:** si no tenés medicamentos gratis o no tenés vacunas gratis, no sos jubilado.

**e)** La condición es «estudiás», aunque esté al final. La directa es: si estudiás, podrás ingresar a la universidad.
- **Recíproca:** si podés ingresar a la universidad, entonces estudiás.
- **Inversa:** si no estudiás, no podrás ingresar a la universidad.
- **Contrarrecíproca:** si no podés ingresar a la universidad, entonces no estudiás.

**¿Cuáles son equivalentes?** Comparamos las cuatro columnas en negrita:

''' + tabla('p>q', '~q>~p', 'q>p', '~p>~q') + '''

**Respuesta:** la directa equivale a la contrarrecíproca, y la recíproca equivale a la inversa. La directa y la recíproca **no** son equivalentes.''')
