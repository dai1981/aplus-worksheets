## Uma receita: cortar em triângulos
Quanto somam os ângulos de um hexágono? Escolha um vértice e trace as diagonais que saem dele. Formam-se **4** triângulos. 4 × 180° = 720°.

!poly 1,0;3,0;4,1.7;3,3.4;1,3.4;0,1.7=4_triângulos~1,0,4,1.7~1,0,3,3.4~1,0,1,3.4 | Três diagonais, quatro triângulos.

| Lados | Triângulos | Soma |
| 3 | 1 | 180° |
| 4 | 2 | 360° |
| 5 | 3 | 540° |
| 6 | 4 | 720° |
| n | n − 2 | (n − 2) · 180° |

Por que **menos 2**? Do vértice escolhido não saem triângulos para os dois lados que já tocam nele.

## Regulares: reparta igualmente
::: Ângulo interno do octógono regular
? (8 − 2) · 180 = 1.080
1.080 ÷ 8
= 135°
:::

## O passeio em volta
Caminhe sobre o contorno. Em cada vértice você vira um pouco: o **ângulo externo**. Ao voltar ao início, você deu uma volta completa. Os externos de qualquer polígono convexo somam **360°**, tenha ele 3 ou 300 lados.

No regular, cada um mede 360 ÷ n. E o interno é 180 menos isso. Para o octógono: 360 ÷ 8 = 45 e 180 − 45 = 135. Muito mais rápido!

## Voltar do ângulo ao número de lados
::: Um polígono regular tem ângulo interno de 150°
? Externo: 180 − 150 = 30
360 ÷ 30 = 12
= dodecágono
:::

::: Existe regular com interno de 100°?
? Externo: 80. 360 ÷ 80 = 4,5
= Não: o número de lados deve ser inteiro.
:::

## Pisos sem falhas
Em cada ponto, os ângulos precisam fechar 360°. Só três polígonos regulares ladrilham sozinhos: triângulo (6 × 60), quadrado (4 × 90), hexágono (3 × 120). O pentágono, com 108, deixa buraco. O octógono precisa de ajuda: dois octógonos e um quadrado, 135 + 135 + 90 = 360. Procure esse piso em cozinhas antigas.

## Construir um polígono regular
Trace uma circunferência. Para n lados, marque no centro ângulos de 360 ÷ n. Ligue os pontos.

Para o hexágono nem é preciso transferidor: a abertura do compasso igual ao raio cabe **exatamente** 6 vezes na circunferência.

Uma tartaruga virtual faz: repita n vezes, ande 50, vire 360 ÷ n. Escreva para o pentágono: vire 72°.

## Cada vez mais redondo
Calculem o ângulo interno dos regulares de 10, 20, 100 e 360 lados. De que número eles se aproximam? Ele é atingido? Desenhem com um programa ou no papel o de 24 lados e o comparem com a circunferência. Escrevam o que muda e o que não muda quando n cresce.
