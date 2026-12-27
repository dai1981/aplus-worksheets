## Chegue mais perto

Olhe uma foto na tela e dê muito zoom. Os olhos, a boca, as folhas… tudo vira quadradinhos. Cada um é um **pixel**. A imagem é uma matriz de pixels, e cada pixel tem **uma** cor só.

!pixel 0011100 0100010 1010101 1000001 1010101 0100010 0011100 | Sete por sete. De longe, um rosto; de perto, quadrados.

## Do desenho ao código

Com só duas cores, usamos 0 para branco e 1 para preto. A primeira linha do rosto é 0011100. Quem recebe os sete números desenha a mesma linha, mesmo do outro lado do mundo.

::: Quantos números mandar?
? Uma figura de 9 pixels de largura e 6 de altura, em preto e branco.
Um número por pixel.
9 × 6 = 54.
= 54 números
:::

## Três lampadinhas

Cada pixel da tela tem três luzes minúsculas: vermelha (**R**), verde (**G**) e azul (**B**). Cada uma vai de 0, apagada, a 255, no máximo.

!pic pixel_br im,px,r,v,b | Muito vermelho, bastante verde, pouco azul: amarelo.

| R, G, B | Cor |
| 255, 0, 0 | vermelho |
| 255, 255, 0 | amarelo |
| 255, 255, 255 | branco |
| 0, 0, 0 | preto |

## Luz não é tinta

Vermelho com verde, na tinta guache, dá um marrom feio. Na **luz**, dá amarelo! É que as luzes se somam e clareiam. As tintas tapam a luz e escurecem. Por isso a tela apagada é preta e o papel vazio é branco.

## Mais pixels, mais detalhes

Com poucos pixels, um sorriso vira três quadrados. Com muitos, aparece até o dente. Mas cada pixel a mais ocupa memória. Por isso a foto grande demora para enviar.

## Quem já fazia isso sem computador

O ponto-cruz, a renda filé e os trançados de palha de muitos povos indígenas são desenhos em malha. Cada ponto é um pixel de linha ou de palha!

## Mande um desenho por telefone

Desenhe em uma malha de 8 por 8, pintando casas inteiras. Sem mostrar, dite os códigos, linha por linha, para alguém em outro cômodo. Compare os dois desenhos. Houve erro? Combinem um jeito de conferir: por exemplo, dizer no fim de cada linha quantos «uns» ela tem.
