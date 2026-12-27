## A corda dos doze nós
Conta-se que os agrimensores egípcios usavam uma corda com 12 espaços iguais. Esticada em lados 3, 4 e 5, ela forma um canto **reto**. Pedreiros brasileiros fazem o mesmo com 60, 80 e 100 cm: é «bater o esquadro».

O motivo: 3² + 4² = 9 + 16 = 25 = 5².

## O enunciado, com áreas
!pyth 3 4 | Os quadrados construídos sobre os catetos preenchem juntos o quadrado da hipotenusa.

a² = b² + c², onde a **hipotenusa** a é o lado em frente ao ângulo reto. Localize-a antes de escrever qualquer coisa.

## Uma prova por recorte
Um quadrado grande de lado b + c contém 4 triângulos iguais e um quadrado inclinado de lado a.

- Área total: (b + c)² = b² + 2bc + c².
- Pelos pedaços: 4 · {bc//2} + a² = 2bc + a².

Iguale e corte 2bc: **a² = b² + c²**.

## Hipotenusa ou cateto?
::: Catetos 5 e 12
? 25 + 144 = 169
= 13
:::

::: Hipotenusa 17, cateto 8
? 289 − 64 = 225
= 15
:::

Para um cateto, **subtraia**. Quem soma encontra um cateto maior que a hipotenusa: absurdo.

E nunca pule os quadrados: 5 + 12 = 17 não é 13.

## Ternos que economizam
| Terno | Múltiplos |
| 3, 4, 5 | 6, 8, 10; 9, 12, 15 |
| 5, 12, 13 | 10, 24, 26 |
| 8, 15, 17 | 16, 30, 34 |

## Diagonal e altura
- Diagonal do quadrado de lado L: L√2.
- Altura do triângulo equilátero de lado L: {L√3//2}.

As duas saem de uma linha de Pitágoras. Deduza em vez de decorar.

## A recíproca
Lados 7, 24, 25: 49 + 576 = 625. É retângulo. Lados 5, 6, 8: 61 < 64. O ângulo é maior que 90°: obtusângulo. Se a soma passasse do quadrado maior, seria acutângulo.

## No espaço
::: Uma vara de 1,3 m cabe em uma caixa de 40 × 30 × 120 cm?
? Diagonal da base: √(1.600 + 900) = 50
Diagonal da caixa: √(2.500 + 14.400) = √16.900 = 130
= cabe exatamente, na diagonal!
:::

## Rampa acessível
A norma brasileira de acessibilidade limita a inclinação das rampas a 8,33%, ou 1 de altura para 12 de comprimento horizontal, na maioria dos casos. Meçam um degrau ou uma escada da escola. Calculem o comprimento horizontal da rampa necessária e, com Pitágoras, o comprimento da superfície. Ela caberia no espaço disponível? Desenhem uma solução com patamar e retorno.
