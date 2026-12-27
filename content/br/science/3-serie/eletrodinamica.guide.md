## O chuveiro nacional
Quase nenhum outro país esquenta banho assim: um fio enrolado, água passando e 5.500 W. Ele é barato, eficiente e, às 19 h, põe o sistema elétrico do país de joelhos. Entendê-lo é entender o capítulo.

## Três relações
- i = {Q//Δt}: ampère é coulomb por segundo.
- U = R · i
- P = U · i = R · i² = {U²//R}

::: Abrir o chuveiro
? Um chuveiro de 5.500 W em 220 V. Qual a corrente e a resistência?
i = 5.500 ÷ 220 = 25 A
R = 220 ÷ 25 = 8,8
= 25 A e 8,8 Ω. O disjuntor de 20 A cairia; usa-se 30 A ou 32 A, com fio de 4 ou 6 mm².
:::

## Inverno tem menos resistência
Em casa a tensão é **fixa**. Olhe P = {U²//R}: menor R, mais potência. A chave na posição inverno usa um pedaço **menor** do fio.

R = ρ · {L/A}: comprido, mais resistência; grosso, menos.

::: Resistor cortado ao meio
? Alguém corta a resistência de um chuveiro à metade e religa em 220 V. O que acontece?
R cai à metade; P dobra, 11.000 W; i dobra, 50 A.
= Fios superaquecem. É causa de incêndio.
:::

## Associar
| | Série | Paralelo |
| i | igual | soma |
| U | soma | igual |
| R equivalente | soma | menor que o menor |
| quem brilha mais | maior R | menor R |

::: Circuito misto
? Um resistor de 4 Ω está em série com dois de 12 Ω em paralelo. A bateria é de 20 V. Que corrente sai dela? Qual a tensão no paralelo?
Paralelo de iguais: 12 ÷ 2 = 6 Ω
Total: 4 + 6 = 10 Ω
i = 20 ÷ 10 = 2 A
U no paralelo: 6 × 2 = 12 V
= 2 A e 12 V.
:::

Roteiro: reduza de fora para dentro, ache i total, **volte** abrindo o circuito.

Lâmpadas de 60 W e 100 W (127 V) ligadas em **série**: a de 60 W brilha mais! Ela tem maior resistência.

## Bateria de verdade
U = ε − r · i. A resistência interna rouba tensão. Ao dar a partida, o farol enfraquece. Pilha velha tem ε quase normal no voltímetro e não acende nada: r cresceu.

!fn 0 6 0 14 1 2 12-1.5*x | Tensão nos terminais de uma bateria com ε = 12 V e r = 1,5 Ω conforme a corrente aumenta.

::: Curto
? Essa bateria em curto-circuito: qual a corrente?
i = 12 ÷ 1,5
= 8 A. É o maior valor possível para ela.
:::

## Medir sem queimar
!pic br-simbolos2 res,am,vm,di

**Amperímetro** em série, resistência quase zero. **Voltímetro** em paralelo, resistência enorme. Trocar os dois queima o primeiro.

O **LDR** acende os postes ao anoitecer. O LED só conduz em um sentido e precisa de resistor em série.

## Conta e segurança
Energia (kWh) = kW × h. Banho de 10 min: 5,5 × {1/6} ≈ 0,92 kWh.

O corpo molhado tem uns poucos milhares de ohms. Acima de 30 mA pelo coração, risco de fibrilação.

::: Por que o DR salva
? Pele molhada: 2.000 Ω, 127 V. Qual a corrente?
127 ÷ 2.000 ≈ 0,064 A
= 64 mA: pode matar. O **DR** desliga quando fogem 30 mA para a terra, em centésimos de segundo.
:::

O terceiro pino é o **terra**: oferece caminho fácil para a corrente que escapa. Não o arranque.

## Verificação
- «A corrente se gasta.» Entra igual, sai igual.
- «Fio grosso resiste mais.» Menos.
- Resistor não ôhmico: a curva não é reta. O filamento quente resiste mais que o frio.
- 2 lâmpadas em paralelo não brilham menos. A bateria ideal entrega o dobro.

## Curva de um resistor e de um LED
Fonte de 0 a 3 V, multímetro, resistor de 100 Ω em série. Faça i × U para o resistor e para o LED. Um dá reta, o outro fica quase no zero e dispara perto de 2 V. Calcule R em três pontos de cada um. Em qual deles faz sentido falar em «a» resistência?
