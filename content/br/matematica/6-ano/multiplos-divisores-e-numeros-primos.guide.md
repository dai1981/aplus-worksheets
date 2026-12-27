## Arrumar 42 cadeiras
Em fileiras iguais, 42 cadeiras podem ficar 1 × 42, 2 × 21, 3 × 14 ou 6 × 7. E 43? Só 1 × 43. O que o 43 tem de especial?

Os números que dividem 42 sem resto são seus **divisores**: 1, 2, 3, 6, 7, 14, 21 e 42. Aparecem em pares que multiplicados dão 42. E 42 é **múltiplo** de cada um deles.

Divisor e múltiplo são a mesma relação vista de dois lados: 6 é divisor de 42; 42 é múltiplo de 6.

## Critérios: olhar em vez de dividir
| Por | Olhe | 2.376 serve? |
| 2 | último algarismo par | sim, 6 |
| 3 | soma dos algarismos na tabuada do 3 | 18, sim |
| 4 | dois últimos formam múltiplo de 4 | 76, sim |
| 5 | termina em 0 ou 5 | não |
| 6 | por 2 e por 3 | sim |
| 9 | soma na tabuada do 9 | 18, sim |
| 10 | termina em 0 | não |

## Por que a soma dos algarismos funciona?
100 = 99 + 1 e 10 = 9 + 1. Então 376 = 3 × 99 + 7 × 9 + (3 + 7 + 6). As duas primeiras partes sempre dividem por 3 e por 9. O que decide é o que sobrou: a soma dos algarismos. Não é mágica!

## Primos
Um **primo** tem exatamente dois divisores: 1 e ele mesmo.

- 2, 3, 5, 7, 11, 13, 17, 19, 23, 29… são primos.
- O 1 **não** é: tem só um divisor.
- O 2 é o único primo par.
- Os que têm mais de dois divisores são **compostos**.

::: 91 é primo?
? Não termina em par, nem em 5. Soma 10: não é por 3.
Por 7: 7 × 13 = 91.
= Não é primo.
:::

Até onde testar? Até o primo cujo quadrado passa do número. Para 97: 7² = 49 e 11² = 121. Basta testar 2, 3, 5 e 7. Nenhum divide: 97 é primo.

## O crivo de Eratóstenes
Escreva de 2 a 50. Circule o 2 e risque seus múltiplos. Circule o próximo livre, o 3, e risque os múltiplos. Depois 5 e 7. O que sobrar é primo: 15 números.

## Decompor em primos
!tree 60(6(2,3),10(2,5)) | 60 = 2 × 3 × 2 × 5 = 2² × 3 × 5.

Comece por outra dupla, como 4 × 15, e chegará aos mesmos primos. Todo composto tem uma única receita.

## Investigação de Goldbach
Em 1742 Christian Goldbach desconfiou que todo par maior que 2 é soma de dois primos: 10 = 3 + 7, 28 = 5 + 23. Até hoje ninguém provou nem achou exceção. Testem todos os pares de 4 a 50. Qual tem mais maneiras?
