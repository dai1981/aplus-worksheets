## Duas perguntas, duas ferramentas
**Caso 1.** Um remédio é tomado de 6 em 6 horas, outro de 8 em 8. Foram tomados juntos agora. Quando será de novo?

**Caso 2.** Há 36 lápis e 48 borrachas para montar o maior número de kits iguais, sem sobrar nada. Quantos kits?

No primeiro, algo se **repete** e queremos a coincidência: **MMC**. No segundo, queremos **repartir** igualmente: **MDC**.

## MMC: o encontro dos múltiplos
- De 6: 6, 12, 18, **24**, 30…
- De 8: 8, 16, **24**, 32…

Daqui a 24 horas.

## MDC: o maior divisor comum
- De 36: 1, 2, 3, 4, 6, 9, **12**, 18, 36
- De 48: 1, 2, 3, 4, 6, 8, **12**, 16, 24, 48

12 kits, com 3 lápis e 4 borrachas cada.

## Com fatores primos
::: 36 e 48
? 36 = 2² × 3²
48 = 2⁴ × 3
MDC: só os comuns, com o **menor** expoente: 2² × 3 = 12
MMC: todos, com o **maior** expoente: 2⁴ × 3² = 144
= MDC 12 e MMC 144
:::

Por que o menor no MDC? Para caber nos dois números, não se pode usar mais fatores 2 do que o mais «pobre» possui. No MMC, é preciso ter o bastante para conter os dois.

## O dispositivo prático
Divida os dois números ao mesmo tempo por primos.

| 12 | 18 | dividir por |
| 6 | 9 | 2 |
| 3 | 9 | 2 |
| 1 | 3 | 3 |
| 1 | 1 | 3 |

MMC = 2 × 2 × 3 × 3 = 36. Os fatores que dividiram **os dois** de uma vez (o primeiro 2 e o primeiro 3) dão o MDC: 6.

## Um teste
MDC × MMC = produto dos dois números: 6 × 36 = 216 e 12 × 18 = 216. Vale para dois números, não para três.

## Escolher bem
| O problema fala de… | Use |
| voltar a coincidir, próxima vez juntos | MMC |
| menor quantidade que serve para os dois | MMC |
| maior tamanho de pedaço igual | MDC |
| maior número de grupos iguais | MDC |

Confira pelo tamanho: o MMC é **maior ou igual** aos números. O MDC é **menor ou igual**. Uma coincidência em 2 horas para remédios de 6 e 8 horas é impossível.

## Casos especiais
- 7 e 21: um é múltiplo do outro. MMC 21, MDC 7.
- 8 e 15: sem fatores comuns. MDC 1, MMC 120. São **primos entre si**, embora nenhum seja primo!

## Cigarras matemáticas
Algumas cigarras norte-americanas saem da terra só a cada 13 ou 17 anos, números primos. Suponham um predador com ciclo de 2, 3, 4, 5 ou 6 anos. De quantos em quantos anos ele encontraria uma cigarra de ciclo 12? E de ciclo 13? Montem a tabela dos MMC e proponham uma vantagem para o ciclo primo.
