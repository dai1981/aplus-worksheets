## Che cosa corre nel filo?
Quando premi l’interruttore la luce si accende subito. Gli elettroni però avanzano a meno di un **millimetro al secondo**. Come è possibile? Pensa a un tubo già pieno d’acqua: apri il rubinetto e ne esce subito, non quella che è partita ora dall’acquedotto. È il campo elettrico a propagarsi quasi alla velocità della luce.

I = Q : t. Il verso **convenzionale** va da + a −, opposto agli elettroni: colpa di una scelta di Franklin, prima che si conoscessero.

## Due leggi di Ohm
1. V = R · I
2. R = ρ · L : S

::: Il cavo della prolunga
? Una prolunga di rame (ρ = 1,7 · 10⁻⁸ Ω·m) è lunga 20 m, sezione 1,0 mm². Quanta potenza dissipa con 10 A? (Il percorso è andata e ritorno.)
L totale 40 m, S = 1,0 · 10⁻⁶ m²
R = 1,7 · 10⁻⁸ · 40 : 10⁻⁶ = 0,68 Ω
P = R · I² = 0,68 · 100 = 68
= 68 W. Se la prolunga è arrotolata il calore non esce: può fondere. Srotolala sempre.
:::

La resistività dei metalli **cresce** con la temperatura; quella dei semiconduttori diminuisce; nei superconduttori, sotto una temperatura critica, crolla a zero.

## Kirchhoff: due idee semplici
- **Nodi**: tanta corrente entra, tanta ne esce (la carica si conserva).
- **Maglie**: facendo un giro completo la somma delle differenze di potenziale è zero (l’energia si conserva).

Da qui si ricavano le regole:

**Serie**: stessa I, V = R₁ · I + R₂ · I, quindi R = R₁ + R₂.
**Parallelo**: stessa V, I = V : R₁ + V : R₂, quindi 1/R = 1/R₁ + 1/R₂. ∎

::: Un circuito misto
? Generatore 12 V. R₁ = 2 Ω in serie con il parallelo di 6 Ω e 3 Ω. Trova le correnti.
Parallelo: 6 · 3 : (6 + 3) = 2 Ω
Totale: 2 + 2 = 4 Ω, I = 12 : 4 = 3 A
Tensione sul parallelo: 3 · 2 = 6 V
Nei rami: 6 : 6 = 1 A e 6 : 3 = 2 A
= 3 A in tutto, che si dividono in 1 A e 2 A. Verifica: 1 + 2 = 3.
:::

## Generatore reale
Una pila ha resistenza interna r. ΔV = f.e.m. − r · I. Ecco perché, avviando l’auto, le luci calano: il motorino assorbe 200 A e bastano 0,01 Ω per perdere 2 V.

!fn 0 10 0 2 1 0.5 1.5-0.1*x | Tensione ai capi di una pila da 1,5 V (in verticale) e corrente erogata (in orizzontale). La pendenza è la resistenza interna.

La massima potenza utile si ha quando R esterna = r.

## Potenza
P = V · I = R · I² = V² : R. Quale usare? Dipende da che cosa è **costante**. A tensione fissa (casa), resistenza minore vuol dire potenza maggiore: l’asciugacapelli ha R più bassa della lampadina. In serie (stessa I), scalda di più la R **maggiore**.

Le linee elettriche lavorano a 380 000 V: a parità di potenza la corrente è piccola e le perdite R · I² pure.

## Carica di un condensatore
In un circuito RC la tensione cresce verso il valore finale: V(t) = V₀ · (1 − e^(−t : τ)), con τ = R · C.

!graph 20 100 1τ:63 2τ:86 3τ:95 4τ:98 5τ:99 | Percentuale di carica dopo 1, 2, 3… costanti di tempo.

## Misurare senza disturbare
**Amperometro** in serie, resistenza piccolissima. **Voltmetro** in parallelo, resistenza grandissima. Se scambi l’amperometro e lo metti in parallelo, fai un cortocircuito.

## Falsi ragionamenti
- «Aggiungo una lampadina in parallelo e la pila fa meno fatica.» La resistenza totale scende e la corrente cresce.
- «La corrente sceglie la via con meno resistenza.» Le percorre tutte, in proporzione inversa.
- Sommare le resistenze senza ridisegnare il circuito: prima individua i **nodi**.

## Lab
Misura V e I per una lampadina a incandescenza da 6 V, da 0 a 6 V. Il grafico è una retta? No: spiega la curva con la temperatura del filamento. Ripeti con un resistore e con un LED.
