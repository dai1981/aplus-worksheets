## Medir a sorte
No ano passado você dizia «mais provável» e «menos provável». Agora vamos dar **números** às chances.

Num dado comum há 6 resultados igualmente prováveis: 1, 2, 3, 4, 5, 6. Essa lista completa é o **espaço amostral**.

Chance de sair par: 2, 4, 6 são 3 casos em 6. Escrevemos {3/6} = {1/2}.

!flow casos favoráveis ; ÷ casos possíveis ; probabilidade | Vale quando todos os casos têm a mesma chance.

## De 0 a 1
!line 0 1 0.1 0 0.5 1 | Zero: não acontece nunca. Um: acontece sempre.

Se a sua conta deu 1,5 ou {8/6}, há um erro. Os favoráveis nunca passam dos possíveis.

## Calcular
::: Um saco com 5 azuis, 3 verdes e 2 brancas
? Total: 5 + 3 + 2 = 10
Azul: {5/10} = {1/2}
Verde: {3/10}
Não branca: {8/10} = {4/5}
= {1/2}, {3/10} e {4/5}
:::

O erro frequente: escrever {5/5}, comparando azuis com as **outras**. Embaixo vai o total, incluindo as azuis.

## Quando os casos não são iguais
Uma roleta tem metade vermelha, um quarto azul e um quarto amarelo. São 3 cores, mas a chance do vermelho não é {1/3}. Divida em partes iguais: vermelho ocupa 2 quartos. A chance é {1/2}.

## Dois dados
Liste com uma tabela 6 por 6: são **36** resultados. Soma 7 aparece em 6 deles. Soma 2, em 1 só.

| Soma | Quantos jeitos | Chance |
| 2 | 1 | {1/36} |
| 7 | 6 | {6/36} = {1/6} |
| 11 | 2 | {2/36} |

Para 11 há dois jeitos, 5 e 6 ou 6 e 5, porque os dados são diferentes.

## Previsão não é promessa
Em 600 lançamentos, o 4 deve sair **perto de** 100 vezes. Em 6 lançamentos, pode não sair nenhuma. Quanto mais lançamentos, mais a frequência se aproxima de {1/6}.

## Três maneiras de escrever
{1/4} = 0,25 = 25%. «Chance de 25% de chuva» é a mesma coisa que 1 em cada 4 dias parecidos.

## Fábrica de jogos justos
Criem um jogo para dois com um dado de 6 faces e uma moeda. Listem os 12 resultados possíveis. Distribuam-nos entre os jogadores de modo que o jogo seja justo, mas **pareça** injusto. Testem com alguém 24 vezes e registrem. Os resultados deram perto de metade para cada um?
