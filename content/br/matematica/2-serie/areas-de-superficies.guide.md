## Quanta tinta para uma fachada?
Uma fachada tem triângulo em cima, retângulo embaixo, duas janelas e uma porta em arco. Nenhuma fórmula pronta. Mas há duas estratégias que resolvem quase tudo: **decompor e somar** ou **completar e subtrair**.

::: Fachada
? Retângulo 8 × 5 = 40. Triângulo de base 8 e altura 2: 8.
Janelas: 2 × (1,5 × 1) = 3.
Porta: 1 × 2 mais semicírculo de raio 0,5: 2 + 0,39.
48 − 3 − 2,39
= 42,6 m²
:::

Com rendimento de 10 m² por litro e duas demãos: 8,5 litros. Compre uma lata de 10.

## Caixa de ferramentas
| Dados | Fórmula |
| base e altura | b · h ÷ 2 |
| dois lados e ângulo | {1/2} · a · b · sen C |
| três lados | Heron |
| lado do equilátero | {L²√3//4} |

## Heron: sem altura
p é a **metade** do perímetro.

::: Lote de 13, 14 e 15 m
? p = 21
√(21 · 8 · 7 · 6) = √7.056
= 84 m²
:::

Usar o perímetro inteiro é o engano campeão. Qualquer terreno de quatro lados pode ser medido com 5 trenadas: os lados e uma diagonal formam dois Herons.

## Círculo e companhia
Setor de ângulo α: fração {α//360} de πr². Segmento circular (a fatia sem o bico): setor menos triângulo.

::: Raio 6, ângulo de 60°
? Setor: 36π ÷ 6 = 6π ≈ 18,85
Triângulo equilátero de lado 6: 9√3 ≈ 15,59
= segmento ≈ 3,26
:::

## Figuras irregulares
**Quadrículas**: conte inteiros e some metade dos cortados.

**Trapézios**: fatie o lago em faixas de mesma largura d e some trapézios. Com faixas mais finas, o erro cai. Essa ideia, levada ao limite, é o cálculo integral.

**Por coordenadas** (fórmula do cadarço): vértices em ordem; some x₁y₂ − x₂y₁ para cada lado; metade do módulo.

::: Triângulo (0, 0), (6, 0), (2, 5)
? 0 + (30 − 0) + 0 = 30
30 ÷ 2
= 15
:::

É o que o GPS do agrônomo faz quando ele caminha em volta do talhão.

## Unidades do campo
1 hectare = 10.000 m². Alqueire varia: o paulista tem 24.200 m²; o mineiro, 48.400. Antes de comprar terra, pergunte **qual**.

## Mancha de óleo por satélite
Procurem uma imagem de satélite com escala de um lago, represa ou desmatamento. Estimem a área por três métodos: quadrículas, polígono com fórmula do cadarço e sorteio (Monte Carlo: sorteiem 100 pontos em um retângulo que contém a figura e contem quantos caem dentro). Comparem os três e discutam qual serve melhor para acompanhar mudanças mês a mês.
