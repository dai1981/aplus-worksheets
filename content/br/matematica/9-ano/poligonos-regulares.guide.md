## Um algoritmo para qualquer n
Desenhar um polígono regular de 9 lados parece difícil. Com um algoritmo, é tão fácil quanto um quadrado.

1. Trace a circunferência com o raio desejado.
2. Calcule 360 ÷ n.
3. Marque o primeiro ponto.
4. Gire esse ângulo a partir do centro e marque o próximo.
5. Repita até voltar ao começo. Ligue os pontos.

Para n = 9: 40° por vez.

!geo -O=0,0 -A=3,0 -B=1.5,2.6 -C=-1.5,2.6 -D=-3,0 -E=-1.5,-2.6 -F=1.5,-2.6 (O:3 AB BC CD DE EF FA ~OA ~OB <AOB:60° | n = 6: ângulo central de 60°.

## Quatro medidas, uma divisão
| Medida | Fórmula | n = 9 |
| ângulo central | 360 ÷ n | 40° |
| ângulo externo | 360 ÷ n | 40° |
| ângulo interno | 180 − externo | 140° |
| soma dos internos | (n − 2) · 180 | 1.260° |

Confira: 9 × 140 = 1.260.

Central e externo têm o mesmo valor, por razões diferentes: um gira em torno do centro, o outro é a virada em cada esquina.

## Fluxograma da tartaruga
!chart Início ; Leia_n ; Ande_50_e_vire_360÷n ; ?Já_fez_n_lados? => Pare => Repita_o_passo | O mesmo programa desenha qualquer polígono regular.

Troque «vire 360 ÷ n» por «vire o ângulo interno» e o desenho sai errado. Para o triângulo, virar 60° em vez de 120° dá meio hexágono.

## Problemas ao contrário
::: Interno de 162°
? Externo: 18. 360 ÷ 18
= 20 lados
:::

::: O interno é o quádruplo do externo
? x + 4x = 180, x = 36
360 ÷ 36
= decágono
:::

## Com Pitágoras
O hexágono regular de lado L é feito de 6 triângulos equiláteros. O **apótema**, distância do centro a um lado, é {L√3//2}. Área = perímetro × apótema ÷ 2.

::: Hexágono de lado 4
? Apótema: 2√3 ≈ 3,46
Área: 24 × 3,46 ÷ 2
= perto de 41,6
:::

## O que régua e compasso não fazem
Com eles se constroem polígonos de 3, 4, 5, 6, 8, 10, 12, 15, 16 lados. O de **7** e o de 9 são impossíveis de construir exatamente! Aos 18 anos, em 1796, Gauss descobriu que o de 17 é possível. Com transferidor, todos saem, mas aproximados.

## Mandala
Criem uma mandala a partir de um polígono regular de 8 ou 12 lados. Escrevam o algoritmo completo: raio, ângulos, que pontos ligar e com que cor. Outra dupla deve reproduzi-la só com o texto. Liguem depois os vértices de dois em dois, de três em três, de cinco em cinco: em que casos a estrela fecha em um traço só? Procurem a regra com o MDC.
