## Mesas do refeitório
Uma mesa tem 6 lugares. Encostando mesas em fila, duas formam 10 lugares, três formam 14. Quantos lugares em 25 mesas?

| Mesas (n) | 1 | 2 | 3 | 4 |
| Lugares | 6 | 10 | 14 | 18 |

Há dois modos de descrever.

**Recursivo**: o primeiro é 6; cada um é o anterior mais 4. Para chegar ao 25º, é preciso passar por todos.

**Termo geral**: uma fórmula que recebe a posição n e devolve o termo.

## Encontrar a fórmula
A diferença é 4: a fórmula começa com 4n. Compare: 4, 8, 12, 16… Cada termo tem 2 a mais. Então aₙ = 4n + 2.

::: Conferir e usar
? n = 1: 4 + 2 = 6. Certo.
n = 25: 100 + 2
= 102 lugares
:::

O desenho explica: cada mesa contribui com 4 lugares nos lados; as pontas acrescentam 2.

## A armadilha
«Aumenta 4 em 4, então a fórmula é n + 4.» Para n = 1 daria 5. A diferença **multiplica** a posição.

## Sequências decrescentes
50, 47, 44, 41… Diferença −3. aₙ = −3n + 53. O 17º termo: −51 + 53 = 2. O 18º será −1. Quando a sequência conta objetos, ela acaba antes.

## Está na sequência?
::: 200 é termo de 4n + 2?
? 4n + 2 = 200
4n = 198, n = 49,5
= Não: a posição deve ser natural.
:::

## Nem toda sequência soma sempre o mesmo
- 1, 4, 9, 16, 25: aₙ = n². As diferenças crescem: 3, 5, 7, 9.
- 2, 4, 8, 16: aₙ = 2ⁿ. Dobra.
- 1, 1, 2, 3, 5, 8, 13: **Fibonacci**. Cada termo é a soma dos dois anteriores.
- 3, 1, 4, 1, 5, 9: algarismos de π. Não há regra simples de termo a termo.

!cells 1 3 6 10 15 21 noidx | Números triangulares: some 2, depois 3, depois 4…

## Duas fórmulas, a mesma sequência
Um aluno escreveu 6 + 4(n − 1) para as mesas. Outro, 4n + 2. Desenvolva: 6 + 4n − 4 = 4n + 2. São expressões **equivalentes**: duas maneiras de contar o mesmo desenho.

## Poucos termos enganam
1, 2, 4, 8, 16… e o próximo? Ligue pontos em um círculo e conte as regiões: 1, 2, 4, 8, 16, **31**! Um padrão observado precisa de justificativa.

## Mosaico português
Criem com quadradinhos um padrão que cresça como calçada portuguesa: figura 1, 2 e 3. Contem peças claras e escuras separadamente. Escrevam o termo geral de cada cor e do total. Verifiquem se a soma das duas fórmulas dá a terceira. Quantas peças escuras teria a figura 50?
