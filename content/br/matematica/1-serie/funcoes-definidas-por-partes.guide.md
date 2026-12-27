## A conta de água não é uma reta
Até 10 m³, um valor fixo. De 10 a 20, um preço por metro cúbico. Acima de 20, outro, bem maior. A tarifa premia quem economiza. Uma única fórmula não descreve isso: é preciso **uma sentença para cada faixa**.

## Ler a chave
| Consumo x (m³) | Valor (R$) |
| 0 ≤ x ≤ 10 | 40 |
| 10 < x ≤ 20 | 40 + 6(x − 10) |
| x > 20 | 100 + 11(x − 20) |

Primeiro localize x. Só então calcule.

::: Consumo de 26 m³
? 26 > 20: terceira linha
100 + 11 × 6
= R$ 166
:::

Por que (x − 20)? Porque só os metros cúbicos **acima** de 20 pagam 11. Quem faz 11 × 26 cobra caro por água que já foi paga.

## O gráfico
!fn 0 30 0 220 5 40 40@0:10 40+6*(x-10)@10:20 100+11*(x-20)@20:30 | Três pedaços. Eles se encontram: 40 e 100 aparecem dos dois lados.

Verifique as **emendas**: em x = 20, a segunda sentença dá 40 + 60 = 100 e a terceira começa em 100. A função não dá salto: é contínua. Isso é justo: um litro a mais não pode dobrar a conta.

## Com saltos
Estacionamento: até 1 h, R$ 10; até 2 h, R$ 15; até 3 h, R$ 20. O gráfico é uma **escada**. No fim de cada degrau, bola cheia (o valor vale) e, no início do próximo, bola vazia. Com 1 h e 1 min você paga 15.

## Imposto de renda sem mito
«Não quero aumento, senão mudo de faixa e ganho menos.» Falso! A alíquota maior incide só sobre a parte que **passa** do limite.

::: Tabela inventada: até 2.000, isento; de 2.000 a 4.000, 10%; acima, 20%
? Renda 5.000
Do meio: 2.000 × 0,1 = 200
Do topo: 1.000 × 0,2 = 200
= R$ 400, ou 8% da renda
:::

8% é a alíquota **efetiva**, sempre menor que a da última faixa.

## Módulo: duas sentenças disfarçadas
|x| é x, se x ≥ 0, e −x, se x < 0. O gráfico tem um bico em zero. Assim, |x − 3| = 5 se separa em dois casos: x = 8 ou x = −2.

|x − 3| é a **distância** de x até 3. A resposta «números a 5 de distância do 3» sai sem conta.

## Construir a partir do texto
> Táxi: bandeirada de R$ 6. Até 10 km, R$ 3 por km. ==Daí em diante, R$ 2,50.==

x ≤ 10: 6 + 3x. x > 10: 36 + 2,50(x − 10). O 36 vem da primeira sentença em x = 10.

## Conta de verdade
Tragam uma conta de água ou de luz de casa, com os dados pessoais cobertos. Descubram as faixas e escrevam a função. Testem com três consumos. Comparem duas cidades. Depois desenhem uma tarifa que dê 20% de economia a quem gasta até 8 m³ sem reduzir a receita total da empresa. O que precisa mudar nas outras faixas?
