## Uma nuvem com direção
Horas de estudo e nota de 8 colegas. Nenhum ponto prevê o outro com exatidão, mas, olhando de longe, a nuvem **sobe**. O diagrama de dispersão procura tendências onde não há lei.

!xy 10 1 A,1,3 B,2,4 C,3,4 D,4,6 E,5,5 F,6,7 G,7,8 H,8,8 | Horas por semana e nota. Correlação positiva e forte.

| Nuvem | Correlação |
| sobe, estreita | positiva forte |
| sobe, larga | positiva fraca |
| desce | negativa |
| sem direção | perto de zero |
| em U | existe relação, mas não é linear |

O último caso é traiçoeiro: a medida usual dá zero e, no entanto, há uma relação clara.

## O coeficiente r
Vai de −1 a 1. Perto de 1 ou −1: pontos quase alinhados. Perto de 0: sem tendência **linear**. O sinal diz a direção; o módulo, a força. r não é a inclinação: uma reta quase horizontal pode ter r = 0,99.

## A melhor reta
Muitas retas passam pelo meio da nuvem. A de **mínimos quadrados** torna mínima a soma dos quadrados das distâncias verticais. A planilha calcula; você interpreta. Ela sempre passa pelo ponto das médias.

::: Médias: x = 4,5 horas, y = 5,625. Inclinação ≈ 0,75
? 5,625 = 0,75 · 4,5 + b
b = 2,25
= y = 0,75x + 2,25
:::

**Leia em voz alta**: «cada hora a mais está associada, em média, a 0,75 ponto a mais». E 2,25? A nota prevista para zero horas, com a ressalva de que ninguém ali estudou zero.

## Prever com limites
Para 5,5 h: 0,75 · 5,5 + 2,25 ≈ 6,4. Razoável, está dentro dos dados. Para 20 h: 17,25, em uma prova que vale 10. **Extrapolar** quebra o modelo.

## Resíduos
Real menos previsto. O colega E (5 h, nota 5): previsto 6; resíduo −1. Ele não «falhou»: há sono, base anterior, sorte. A reta descreve o grupo.

## Correlação não é causa
Quatro explicações para uma correlação:

1. A causa B.
2. B causa A (mais policiais onde há mais crimes).
3. C causa os dois (o tamanho do pé e a leitura: a **idade**).
4. Coincidência: compare mil séries e muitas subirão juntas.

Para afirmar causa, é preciso experimento ou uma investigação cuidadosa que descarte 2, 3 e 4.

## Um ponto pode mandar
Tire um único ponto distante e a reta pode girar inteira. Em 1973, o estatístico Anscombe construiu quatro conjuntos com mesma média, mesma variância, mesmo r e mesma reta, e desenhos completamente diferentes. Moral: **olhe o gráfico** antes do número.

## Pés, braços e alturas
Meçam altura, envergadura, comprimento do pé e, por curiosidade, o último algarismo do telefone de 20 pessoas. Façam três dispersões com a altura. Calculem r e a reta na planilha. Escondam um colega dos dados e tentem prever sua altura pela envergadura. Quão boa foi a previsão? O que o telefone ensinou?
