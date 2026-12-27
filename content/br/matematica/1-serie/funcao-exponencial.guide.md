## Vinte minutos na pia
Em boas condições, certas bactérias dobram a cada 20 minutos. De 100, em uma hora são 800; em 8 horas, 100 · 2²⁴ ≈ **1,7 bilhão**. A comida deixada fora da geladeira parece igual por horas e, de repente, não está mais.

f(t) = 100 · 2^(3t), com t em horas. A variável foi parar no **expoente**.

## Não troque os papéis
| x | x² | 2ˣ |
| 2 | 4 | 4 |
| 5 | 25 | 32 |
| 10 | 100 | 1.024 |
| 20 | 400 | 1.048.576 |

x² é quadrática, 2ˣ é exponencial. A segunda vence qualquer polinômio, cedo ou tarde.

## O gráfico
!fn -4 4 0 8 1 1 2^x 0.5^x | Verde: 2ˣ, cresce. Laranja: (½)ˣ, decresce. Uma é o espelho da outra.

- Passa por (0, 1), ou por (0, a) se f(x) = a · bˣ.
- b > 1: crescente. 0 < b < 1: decrescente.
- Nunca é zero nem negativa: aproxima-se do eixo x, a **assíntota**.

2⁻³ não é −8: é {1/8}. À esquerda do zero, a curva fica rente ao eixo, por cima.

## Reconhecer em uma tabela
Diferenças iguais: afim. **Quocientes** iguais: exponencial. 6, 9, 13,5, 20,25: cada um é o anterior vezes 1,5. Logo f(x) = 6 · 1,5ˣ.

## Crescer i% por período
Multiplicar por (1 + i). População de 50 mil, + 2% ao ano: 50.000 · 1,02ᵗ. Remédio que perde 30% por hora: D₀ · 0,7ᵗ. Depois de 2 horas não restam 40%, mas 49%.

## Meia-vida
::: Carbono-14: meia-vida de cerca de 5.730 anos
? Um osso tem {1/8} do carbono inicial.
{1/8} = ({1/2})³: três meias-vidas
= cerca de 17.190 anos
:::

Em geral, m(t) = m₀ · ({1/2})^(t/h), em que h é a meia-vida.

## Equações: iguale as bases
::: 9^(x − 1) = 27
? 3^(2x − 2) = 3³
2x − 2 = 3
= x = 2,5
:::

::: 4ˣ − 6 · 2ˣ + 8 = 0
? Chame y = 2ˣ: y² − 6y + 8 = 0
y = 2 ou y = 4
= x = 1 ou x = 2
:::

E 2ˣ = 10? As bases não combinam. Está entre 3 e 4. O valor exato pede **logaritmos**, a próxima unidade.

## Inequações
2ˣ > 8 dá x > 3. Mas (½)ˣ > 8 dá x < −3: com base menor que 1, a desigualdade **vira**. O gráfico decrescente mostra por quê.

## Epidemia com dados
Regra: cada «infectado» lança dois dados por rodada; com soma 7 ou mais, contamina uma pessoa nova. Joguem 8 rodadas em uma turma de 30 e registrem o total. Ajustem uma exponencial às primeiras rodadas. Quando a curva para de seguir o modelo, e por quê? Repitam permitindo que metade esteja «vacinada». Comparem os gráficos.
