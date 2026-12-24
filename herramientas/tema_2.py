"""Tema 2: razonamientos deductivos (GTP1, segunda parte, ejercicios 1 a 4)."""
from logica import arbol, casos, clase, deduccion, planteo, se_deduce, tabla, valor
from paginas import ex, incisos, sec, tema

MP, MT, SH, SD, AD, SI, CO = ('Modus ponens', 'Modus tollens', 'Silogismo hipotético', 'Silogismo disyuntivo', 'Adición', 'Simplificación', 'Conjunción')
DM, IN = 'De Morgan', 'Involución'

tema(2, 'Razonamientos deductivos', 'Ejercicios 1 a 4 de la segunda parte de la guía GTP1 (segundo cuatrimestre de 2025).')

R = {MP: (['p>q', 'p'], 'q'), MT: (['p>q', '~q'], '~p'), SH: (['p>q', 'q>r'], 'p>r'), SD: (['p|q', '~p'], 'q'),
     AD: (['p'], 'p|q'), SI: (['p&q'], 'p'), CO: (['p', 'q'], 'p&q')}


def asociado(ps, c):
    """Condicional asociado: conjunción de las premisas → conclusión."""
    a = arbol(ps[0]) if len(ps) == 1 else ('&', *map(arbol, ps))
    return ('>', a, arbol(c))


sec('Lo que hay que saber', '''Un **razonamiento** tiene premisas y una conclusión. No es verdadero ni falso: es **válido** o **no válido**. Es válido cuando es imposible que todas las premisas sean verdaderas y la conclusión, falsa.

Se puede probar de dos maneras:

- **Con la tabla de verdad** del condicional asociado: todas las premisas unidas con ∧, y la conclusión después de la flecha. Si es una tautología, el razonamiento es válido.
- **Con reglas de inferencia:** se avanza desde las premisas hasta la conclusión, justificando cada paso.

| Regla | De | Se deduce |
|---|---|:-:|
''' + '\n'.join(f"| {n} | {' ; '.join('{%s}' % p for p in ps)} | {{{c}}} |" for n, (ps, c) in R.items()) + '''

En las pruebas también usamos las leyes lógicas del [Tema 1](../tema-1/README.md), como De Morgan e involución.

**Error típico:** de {p>q} y {q} **no** se deduce {p}. Que se cumpla el resultado no asegura que se haya cumplido esa condición.

Para mostrar que un razonamiento **no** es válido, las reglas no sirven: hace falta un **contraejemplo**, un caso con premisas verdaderas y conclusión falsa.''')

for ps, c in R.values(): assert clase(asociado(ps, c)) == 'tautología'
ex('2.1', 'Demostrá con tablas de verdad la validez de las reglas de inferencia.', '''Para cada regla armamos el condicional asociado. La última columna, en negrita, tiene que dar siempre V. En el celular, deslizá la tabla hacia el costado para verla entera.

''' + '\n\n'.join(f'**{n}**\n\n{tabla(asociado(ps, c))}' for n, (ps, c) in R.items()) + '''

En las siete tablas la última columna es toda V. Son tautologías: **las siete reglas son válidas.**''')

P = {
    'a': (['p&q', 'p&q>r', 'r>s'], 's', [('r', MP, (2, 1)), ('s', MP, (3, 4))], ''),
    'b': (['g|(h>y)', '~g&~y'], '~h', [('~g', SI, (2,)), ('h>y', SD, (1, 3)), ('~y', SI, (2,)), ('~h', MT, (4, 5))], ''),
    'c': (['m>~p', '~p>n', 'm'], '~~n', [('m>n', SH, (1, 2)), ('n', MP, (4, 3)), ('~~n', IN, (5,))], ''),
    'd': (['b&c', 'b>d'], 'b&d', [('b', SI, (1,)), ('d', MP, (2, 3)), ('b&d', CO, (3, 4))], ''),
    'e': (['(p>q)|s', '(p>q)>r', '~s&t', 'r|p>w'], 'w&t', [('~s', SI, (3,)), ('p>q', SD, (1, 5)), ('r', MP, (2, 6)), ('r|p', AD, (7,)), ('w', MP, (4, 8)), ('t', SI, (3,)), ('w&t', CO, (9, 10))],
          'La implicación {p>q} aparece entera en las dos primeras premisas, así que la tratamos como un bloque.'),
    'f': (['p&q', '~(~q)>r', 's>~r', '~s|w>t'], 'o|t', [('q', SI, (1,)), ('~~q', IN, (5,)), ('r', MP, (2, 6)), ('~~r', IN, (7,)), ('~s', MT, (3, 8)), ('~s|w', AD, (9,)), ('t', MP, (4, 10)), ('o|t', AD, (11,))],
          'La letra o no está en ninguna premisa: aparece recién al final, por adición.'),
    'g': (['p&q', 'r>~q', 'r|t', '~s>~t'], 's', [('q', SI, (1,)), ('~~q', IN, (5,)), ('~r', MT, (2, 6)), ('t', SD, (3, 7)), ('~~t', IN, (8,)), ('~~s', MT, (4, 9)), ('s', IN, (10,))], ''),
    'h': (['h&w', '~q>~p', '~(r|t)|s', '(p>q)>r'], 's&h', [('p>q', 'Contrarrecíproca', (2,)), ('r', MP, (4, 5)), ('r|t', AD, (6,)), ('~~(r|t)', IN, (7,)), ('s', SD, (3, 8)), ('h', SI, (1,)), ('s&h', CO, (9, 10))], ''),
    'i': (['q=s', 'p|t', '(t|w)>h', 'p>~(q>s)'], 't&h', [('(q>s)&(s>q)', 'Bicondicional', (1,)), ('q>s', SI, (5,)), ('~~(q>s)', IN, (6,)), ('~p', MT, (4, 7)), ('t', SD, (2, 8)), ('t|w', AD, (9,)), ('h', MP, (3, 10)), ('t&h', CO, (9, 11))], ''),
    'j': (['p>q', 'q>r', 's>~r', 'p'], '~s', [('p>r', SH, (1, 2)), ('r', MP, (5, 4)), ('~~r', IN, (6,)), ('~s', MT, (3, 7))], ''),
    'k': (['(~p|q)>r', 'r>s|t', '~s&~u', '~u>~t'], 'p', [('~s', SI, (3,)), ('~u', SI, (3,)), ('~t', MP, (4, 6)), ('~s&~t', CO, (5, 7)), ('~(s|t)', DM, (8,)), ('~r', MT, (2, 9)), ('~(~p|q)', MT, (1, 10)), ('~~p&~q', DM, (11,)), ('~~p', SI, (12,)), ('p', IN, (13,))], ''),
}
ex('2.2', 'Probá la validez de estos razonamientos. El signo ∴ se lee «por lo tanto» y marca la conclusión.\n\n' + '\n\n'.join(f'**{k})**\n\n{planteo(x[0], x[1])}' for k, x in P.items()),
   'Partimos de las premisas y agregamos renglones hasta llegar a la conclusión. Los números indican qué renglones usa cada paso. Hay más de un camino correcto.\n\n'
   + '\n\n'.join(f'**{k})** {x[3]}'.rstrip() + f'\n\n{deduccion(x[0], x[1], *x[2])}' for k, x in P.items())
   + '\n\nEn todos llegamos a la conclusión: **los once razonamientos son válidos.**')

ex('2.3', '''Pasá a símbolos y justificá con reglas de inferencia.

**a)** Si Rosa obtiene el puesto de supervisora y trabaja mucho, obtendrá un aumento. Si obtiene un aumento, comprará un auto nuevo. No compró un auto nuevo. Por lo tanto, no obtuvo el puesto o no trabajó mucho.

**b)** Si Claudio consiguió la bibliografía o alcanzó a leerla, se presentará al examen. No se presentó. Luego, no consiguió la bibliografía.

**c)** Si el participante pasa la primera prueba, gana un premio o pasa a la ronda final. Pasa la primera prueba y no gana un premio. Luego, pasa a la ronda final.

**d)** No es cierto que haya granizado y llovido torrencialmente. Granizó. Luego, no llovió torrencialmente.

**e)** Si voy al cine, no estudio. Estudio o limpio mi cuarto. No limpié mi cuarto. Por lo tanto, no voy al cine.''',
   '**a)** p: «obtiene el puesto»; q: «trabaja mucho»; r: «obtiene un aumento»; s: «compra un auto nuevo».\n\n'
   + deduccion(['p&q>r', 'r>s', '~s'], '~p|~q', ('~r', MT, (2, 3)), ('~(p&q)', MT, (1, 4)), ('~p|~q', DM, (5,)))
   + '\n\n**b)** p: «consiguió la bibliografía»; q: «alcanzó a leerla»; r: «se presenta al examen».\n\n'
   + deduccion(['p|q>r', '~r'], '~p', ('~(p|q)', MT, (1, 2)), ('~p&~q', DM, (3,)), ('~p', SI, (4,)))
   + '\n\n**c)** p: «pasa la primera prueba»; q: «gana un premio»; r: «pasa a la ronda final».\n\n'
   + deduccion(['p>q|r', 'p&~q'], 'r', ('p', SI, (2,)), ('q|r', MP, (1, 3)), ('~q', SI, (2,)), ('r', SD, (4, 5)))
   + '\n\n**d)** p: «granizó»; q: «llovió torrencialmente».\n\n'
   + deduccion(['~(p&q)', 'p'], '~q', ('~p|~q', DM, (1,)), ('~~p', IN, (2,)), ('~q', SD, (3, 4)))
   + '\n\n**e)** p: «voy al cine»; q: «estudio»; r: «limpio mi cuarto».\n\n'
   + deduccion(['p>~q', 'q|r', '~r'], '~p', ('q', SD, (2, 3)), ('~~q', IN, (4,)), ('~p', MT, (1, 5)))
   + '\n\n**Los cinco razonamientos son válidos.**')

N = {'a': (['p>q', 'q'], 'p', dict(p=False, q=True)), 'b': (['p>q', '~p'], 'q', dict(p=False, q=False)), 'c': (['p|q', 'p'], '~q', dict(p=True, q=True))}
for ps, c, v in N.values():
    assert all(valor(arbol(x), v) for x in ps) and not valor(arbol(c), v)
    assert [w for w in casos(*ps, c) if all(valor(arbol(x), w) for x in ps) and not valor(arbol(c), w)] == [v]
ex('2.4', 'Estos razonamientos **no** son válidos. Da un contraejemplo de cada uno: un caso con premisas verdaderas y conclusión falsa.\n\n'
   + '\n\n'.join(f'**{k})**\n\n{planteo(x[0], x[1])}' for k, x in N.items()), '''Primero buscamos los valores de p y q que dan premisas V y conclusión F. Después inventamos un ejemplo con esos valores.

**a)** La conclusión p tiene que ser F y la premisa q, V. Con eso {p>q} es V.

p: «10 es múltiplo de 4» (F); q: «10 es par» (V).

- Si 10 es múltiplo de 4, entonces 10 es par: **V**.
- 10 es par: **V**.
- Conclusión, 10 es múltiplo de 4: **F**.

**b)** La conclusión q tiene que ser F. La premisa {~p} es V, así que p es F. Con eso {p>q} es V.

p: «7 es múltiplo de 4» (F); q: «7 es par» (F).

- Si 7 es múltiplo de 4, entonces 7 es par: **V**.
- 7 no es múltiplo de 4: **V**.
- Conclusión, 7 es par: **F**.

**c)** La conclusión {~q} tiene que ser F, así que q es V. La premisa p también es V.

p: «6 es par» (V); q: «6 es múltiplo de 3» (V).

- 6 es par o 6 es múltiplo de 3: **V**.
- 6 es par: **V**.
- Conclusión, 6 no es múltiplo de 3: **F**.

Este último error viene de leer el «o» como excluyente: en {p|q} pueden cumplirse las dos.''')
