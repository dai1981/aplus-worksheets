## Arestas de luz
Um artista quer fazer lanternas com varetas: uma em forma de prisma de base pentagonal, outra em forma de pirâmide de base pentagonal. Quantas varetas e quantas ponteiras de encaixe comprar? Varetas são **arestas**. Ponteiras são **vértices**.

## Contar pela estrutura
No prisma pentagonal: 5 varetas embaixo, 5 em cima, 5 em pé. **15**. Ponteiras: 5 + 5 = **10**.

Na pirâmide: 5 na base e 5 que sobem. **10** varetas. Ponteiras: 5 + 1 = **6**.

| n lados na base | Vértices | Faces | Arestas |
| prisma | 2n | n + 2 | 3n |
| pirâmide | n + 1 | n + 1 | 2n |

## A relação de Euler
V + F = A + 2. Para o prisma pentagonal: 10 + 7 = 17 e 15 + 2 = 17.

::: Um poliedro tem 12 arestas e 8 vértices. Quantas faces?
? 8 + F = 12 + 2
F = 14 − 8
= 6 faces
:::

A relação vale para prismas, pirâmides e todos os poliedros sem buracos nem reentrâncias complicadas. Nunca vale para cilindro ou cone, que não são poliedros.

## Voltar do número para a figura
::: Uma pirâmide tem 14 arestas
? 2n = 14, n = 7
= base heptagonal, 8 vértices, 8 faces
:::

::: Um prisma pode ter 20 arestas?
? 3n = 20 não tem solução natural.
= Não. O total é sempre múltiplo de 3.
:::

## O que os distingue
Olhe as faces laterais. Retângulos: prisma reto. Triângulos que se encontram em um vértice: pirâmide. O tamanho e a posição não importam. Uma caixa fina de pizza é um prisma. Se um prisma triangular está deitado sobre um retângulo, a base continua sendo o triângulo.

!pic br_prisma | Deitado, mas com nome dado pelo triângulo.

## Planificar e reconhecer
| Peças no molde | Sólido |
| 2 hexágonos, 6 retângulos | prisma hexagonal |
| 1 hexágono, 6 triângulos | pirâmide hexagonal |
| 6 quadrados | cubo |
| 4 triângulos iguais | tetraedro |

O número de peças é o número de faces.

## Cortes
Corte um prisma triangular com um plano paralelo às bases: a seção é um triângulo **igual**. Faça o mesmo em uma pirâmide: a seção é parecida com a base, mas **menor**. É uma boa maneira de distinguir os dois por dentro.

## Quando n cresce
Imaginem um prisma de base com 100 lados. De longe, parece um cilindro. A pirâmide de 100 lados parece um cone. Calculem V, F e A dos dois e confiram Euler. Construam com papel um prisma de 12 lados e vejam se ele já rola na mesa.
