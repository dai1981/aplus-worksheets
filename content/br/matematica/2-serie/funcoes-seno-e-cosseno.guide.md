## A maré em São Luís
No Maranhão, a maré pode variar mais de 6 metros em pouco mais de seis horas. Sobe, desce, sobe de novo, com regularidade. Fenômenos que se repetem pedem funções que se repetem: **seno** e **cosseno**.

## Da roda ao gráfico
Imagine o ponto girando no ciclo. Anote só a sua **altura** a cada instante e abra a circunferência ao longo do eixo: aparece a onda.

!fn 0 4*pi -1.5 1.5 pi/2 0.5 sin(x) cos(x) | Verde: seno. Laranja: cosseno, a mesma onda um quarto de volta adiantada.

- Período: 2π. Imagem: de −1 a 1.
- sen 0 = 0; cos 0 = 1. É como distingui-las.

## Quatro botões
f(x) = a + b · sen (cx + d)

| Botão | O que faz |
| a | sobe ou desce tudo: a linha média |
| b (sem sinal) | amplitude: metade da distância entre crista e vale |
| c | comprime: período 2π ÷ c |
| d | desliza para os lados |

::: f(x) = 3 + 2 · sen (4x)
? Linha média 3, amplitude 2: de 1 a 5.
Período: 2π ÷ 4
= imagem [1, 5], período {π//2}
:::

Cuidado: c maior deixa o período **menor**. A onda se repete mais depressa.

## Do gráfico à fórmula
1. Máximo e mínimo: a é a média; b é metade da diferença.
2. Distância entre duas cristas: período p. Então c = 2π ÷ p.
3. Começa no máximo? Use cosseno. Começa na linha média, subindo? Seno.

::: Maré: máxima de 6,4 m às 6 h, mínima de 0,4 m às 12 h
? a = 3,4 e b = 3
Meio período: 6 h. Período: 12 h. c = {2π//12} = {π//6}
Máximo às 6 h: cosseno deslocado
= h(t) = 3,4 + 3 · cos [{π//6}(t − 6)]
:::

De um máximo ao mínimo seguinte há **meio** período. Muita gente usa 6 h como período inteiro.

## Usar o modelo
Um barco precisa de 4,9 m: 3 · cos(…) = 1,5, cosseno {1/2}: ângulo {π//3}, ou 2 h antes e depois das 6 h. Pode entrar das 4 h às 8 h.

## Onde mais aparece
Tensão da tomada, 60 ciclos por segundo. Som: a nota lá, 440 por segundo. Duração do dia ao longo do ano. Pressão nas artérias. Nem tudo que se repete é senoide: o batimento cardíaco no eletrocardiograma é periódico, mas cheio de pontas.

## Horas de luz
Procurem o horário do nascer e do pôr do sol na sua cidade no dia 21 de cada mês. Calculem a duração do dia e marquem os 12 pontos. Ajustem uma função com período de 12 meses. Comparem com uma cidade do Sul e uma perto do equador: que botão muda mais? O que aconteceria em Macapá?
