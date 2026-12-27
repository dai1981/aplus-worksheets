## Que curva está por trás dos números?
Você tem dados e quer prever. Antes da fórmula, a pergunta: **como** cresce? Somando sempre o mesmo, somando cada vez mais ou multiplicando sempre pelo mesmo?

| x | A | B | C |
| 0 | 5 | 5 | 5 |
| 1 | 8 | 8 | 7,5 |
| 2 | 11 | 13 | 11,25 |
| 3 | 14 | 20 | 16,9 |

- **A**: diferenças 3, 3, 3. Afim: 3x + 5.
- **B**: diferenças 3, 5, 7; as segundas, 2, 2. Quadrática: x² + 2x + 5.
- **C**: quocientes 1,5. Exponencial: 5 · 1,5ˣ.

O teste só vale se x avança em passos **iguais**.

!fn 0 6 0 50 1 10 3*x+5 x^2+2*x+5 5*1.5^x | Partem do mesmo ponto. No fim, a exponencial (azul) ultrapassa as outras.

## O ciclo da modelagem
!cycle problema_real ; hipóteses ; modelo ; resultado ; conferir_com_a_realidade | Se a conferência falha, mude as hipóteses.

A matemática pode estar certa e o modelo, errado.

## Achar os parâmetros
**Afim**: dois pontos bastam. a = Δy ÷ Δx.

**Quadrática**: em B, metade da segunda diferença é a = 1; c é o valor em 0; b sai de um ponto.

**Exponencial**: valor inicial e razão.

::: População: 20 mil em 2000 e 28,8 mil em 2020, exponencial
? q²⁰ = 1,44; q¹⁰ = 1,2
Em 2030: 28,8 · 1,2
= 34,56 mil
:::

Escolher t = 0 em 2000 evita números gigantes no expoente.

## Outras formas
- **Logística**: cresce como exponencial, depois satura. Celulares por habitante, epidemias, plantas em um vaso.
- **Senoidal**: o que vai e volta. Vendas de sorvete, marés.
- **Por partes**: tarifas e impostos.

## Interpolar e extrapolar
Prever **entre** dados conhecidos costuma ser seguro. Prever muito além é arriscado. Pelo modelo afim, um bebê que cresce 2 cm por mês terá 2 metros e meio aos 9 anos. Ou o recorde dos 100 m rasos chegará a zero segundos.

## Medir o erro
Resíduo = valor real − valor previsto. Some os quadrados e compare modelos. Se os resíduos formam um **padrão** (todos positivos no meio, negativos nas pontas), a curva escolhida é do tipo errado, mesmo que o erro seja pequeno.

## Reta escondida
Se y = a · bˣ, então log y = log a + x · log b: uma **reta**. Fazer o gráfico do logaritmo e procurar alinhamento é o teste preferido dos cientistas.

## Café que esfria
Meçam a temperatura de uma bebida quente a cada 2 minutos por meia hora. Testem os modelos afim, quadrático e exponencial. Dica: usem a **diferença** para a temperatura da sala. Qual tem menores resíduos? O que cada um prevê para daqui a 3 horas? Eliminem os que dão respostas absurdas e expliquem o critério.
