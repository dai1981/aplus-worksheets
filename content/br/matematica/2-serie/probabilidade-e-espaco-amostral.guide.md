## Ou acontece, ou não: 50%?
«Ou ganho na loteria ou não ganho, então a chance é metade.» Dois resultados, sim. Mas **não** igualmente prováveis. Toda a teoria começa por essa ressalva.

P(A) = casos favoráveis ÷ casos possíveis só vale em espaço **equiprovável**.

## Construir o espaço certo
Duas moedas. «0, 1 ou 2 caras» são três resultados, com chances {1/4}, {1/2}, {1/4}. Já KK, KC, CK, CC são quatro equiprováveis. Prefira sempre a lista mais **detalhada**.

::: Soma 9 em dois dados
? (3,6), (6,3), (4,5), (5,4): 4 em 36
= {1/9}
:::

## Quando os pesos são diferentes
Dado viciado: o 6 sai com o dobro da chance das outras faces. Seja x a chance de cada outra: 5x + 2x = 1, x = {1/7}. P(6) = {2/7}, e P(par) = {1/7} + {1/7} + {2/7} = {4/7}.

## União: não conte duas vezes
| Evento | Fórmula |
| não A | 1 − P(A) |
| A ou B | P(A) + P(B) − P(A e B) |
| exclusivos | P(A) + P(B) |

::: Baralho de 52: rei ou copas
? 4 reis + 13 copas − 1 rei de copas = 16
= {16/52} = {4/13}
:::

Se a soma passar de 1, você esqueceu a interseção.

## Combinações na probabilidade
::: Em 10 lâmpadas, 3 queimadas. Tiro 2 ao acaso: ambas boas?
? Possíveis: C(10, 2) = 45
Favoráveis: C(7, 2) = 21
= {21/45} = {7/15}
:::

Se usar ordem em cima, use embaixo: 7 · 6 ÷ (10 · 9) dá o mesmo. Misturar é que não pode.

## O truque do complementar
::: Pelo menos dois aniversários no mesmo mês, entre 5 pessoas
? Todos diferentes: 12 · 11 · 10 · 9 · 8 ÷ 12⁵ ≈ 0,38
= perto de 62%
:::

## Probabilidade geométrica
Um ônibus passa a cada 20 minutos e você chega ao acaso. Chance de esperar menos de 5: {5/20} = 25%. O espaço é um **intervalo**, e contamos comprimentos. Em alvos, contamos áreas: em um alvo de raio 30, a chance de cair no círculo de raio 10 é {1/9}, não {1/3}.

## Três sentidos da palavra
- **Clássica**: por simetria (dado).
- **Frequentista**: por repetição (defeitos em uma fábrica).
- **Subjetiva**: grau de confiança (este time vence).

Só as duas primeiras podem ser conferidas com contas ou dados.

## Sem memória
Saiu vermelho cinco vezes. O preto está «atrasado»? Não. A roleta não sabe o que aconteceu. A frequência se equilibra em milhares de rodadas por **diluição**, e não por compensação.

## π na chuva
Desenhem um quadrado de 20 cm com um círculo inscrito. Joguem grãos de arroz ao acaso e contem quantos caem no quadrado e quantos no círculo. A razão se aproxima de {π//4}. Estimem π com 50, 200 e 500 grãos. O erro diminui como? Façam o mesmo com 100 mil sorteios em uma planilha.
