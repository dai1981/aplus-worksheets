## Duas estradas que se separam
R$ 1.000 a 2% ao mês. No primeiro mês, dá no mesmo: 1.020. Depois de 5 anos, o simples chega a 2.200 e o composto, a cerca de **3.281**. A separação começa invisível e termina enorme.

!fn 0 60 0 4 10 1 1+0.02*x 1.02^x | Em milhares, por mês. Uma reta e uma exponencial.

| | Simples | Composto |
| juros sobre | o capital inicial | o saldo atual |
| fórmula | M = C(1 + it) | M = C(1 + i)ᵗ |
| sequência | PA | PG |
| onde aparece | multas, descontos curtos | quase todo o resto |

## Antes de usar a fórmula
1. Taxa em decimal: 2% = 0,02.
2. Taxa e tempo na **mesma** unidade.
3. O que se pede: juros ou montante?

::: R$ 3.000, simples, 1,5% ao mês, 1 ano e 4 meses
? t = 16
J = 3.000 · 0,015 · 16
= R$ 720; montante R$ 3.720
:::

## Encontrar cada letra
::: Capital
? Quero R$ 12.000 em 2 anos, a 0,9% ao mês, compostos.
C = 12.000 ÷ 1,009²⁴ ≈ 12.000 ÷ 1,24
= perto de R$ 9.678
:::

::: Taxa
? R$ 800 viraram R$ 968 em 2 meses.
(1 + i)² = 1,21
= 10% ao mês
:::

::: Tempo
? Dobrar a 1,2% ao mês: 1,012ᵗ = 2
t = log 2 ÷ log 1,012 ≈ 0,3010 ÷ 0,00518
= cerca de 58 meses
:::

O logaritmo da 1ª série volta para trabalhar.

## Taxas equivalentes
Mensal de 1% não é anual de 12%, mas de 1,01¹² − 1 ≈ 12,68%. O caminho inverso: anual de 12% equivale a 1,12^(1/12) − 1 ≈ 0,95% ao mês. No Brasil, contratos devem informar o **Custo Efetivo Total** (CET), que inclui tarifas e seguros. Compare por ele.

## Antes de 1 mês
Entre t = 0 e t = 1, a exponencial fica **abaixo** da reta. Em 15 dias, o simples rende um pouco mais. Curiosidade que já virou questão.

## Aplicar todo mês
Depósitos iguais de D por n meses a uma taxa i: a soma é uma PG.

M = D · {(1 + i)ⁿ − 1//i}

::: R$ 200 por mês, 0,8% ao mês, 10 anos
? 1,008¹²⁰ ≈ 2,60
200 · 1,60 ÷ 0,008
= perto de R$ 40.000, com R$ 24.000 depositados
:::

## Juros reais
Rendeu 11% com inflação de 5%: 1,11 ÷ 1,05 ≈ 1,057. Ganho real de 5,7%, e não 6%.

## Dívida ou reserva?
Uma pessoa tem R$ 2.000 guardados a 0,8% ao mês e deve R$ 2.000 no cartão a 13% ao mês. Simulem em planilha, por 12 meses, três decisões: manter as duas coisas, quitar a dívida, pagar metade. Façam o gráfico do patrimônio. Escrevam uma orientação clara, com números, que serviria a um parente.
