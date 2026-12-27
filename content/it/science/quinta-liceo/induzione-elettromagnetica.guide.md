## Il magnete che cade piano
Lascia cadere un magnete al neodimio in un tubo di rame. Il rame non è magnetico, eppure il magnete scende come nel miele. Mentre cade cambia il flusso nel tubo, nascono correnti, le correnti creano un campo che **si oppone**. È Lenz al rallentatore, e lo stesso freno, senza contatto, ferma le montagne russe e i treni ad alta velocità.

## Flusso
Φ(B) = B · S · cos θ, in weber. θ è l’angolo tra B e la **normale** alla superficie.

Può cambiare in tre modi: varia B, varia S, varia θ. Per avere corrente serve che cambi **qualcosa**.

## Faraday-Neumann-Lenz
fem = −ΔΦ : Δt, e nel limite fem = −Φ′(t).

Il segno meno è la **conservazione dell’energia**. Se la corrente indotta aiutasse la variazione, il magnete accelererebbe da solo e avremmo energia gratis.

## Dimostrazione con la sbarretta
Una sbarretta lunga L scorre con velocità v su due binari, in un campo B perpendicolare.

!draw 330 165 ; r 60 40 130 80 L ; - 60,40 300,40 N 5 ; - 60,120 300,120 N 5 ; - 60,40 60,120 N 5 ; - 190,30 190,130 K 6 ; > 196,80 256,80 G ; o 90 60 2.5 M ; o 125 60 2.5 M ; o 160 60 2.5 M ; o 90 100 2.5 M ; o 125 100 2.5 M ; o 160 100 2.5 M ; o 225 60 2.5 M ; o 225 100 2.5 M ; o 265 60 2.5 M ; o 265 100 2.5 M ; t 264 85 "v" 16 G ; t 42 86 "L" 15 ; t 125 85 "S cresce" 13 ; t 165 156 "B uscente" 13 | In un tempo Δt l’area aumenta di L · v · Δt.

- ΔS = L · v · Δt, ΔΦ = B · L · v · Δt
- |fem| = B · L · v

Verifica con le forze: sulle cariche della sbarretta agisce q · v · B, il lavoro per portarle lungo L è q · v · B · L, e diviso q dà proprio B · L · v. Due strade, un risultato. ∎

::: Dove va l’energia?
? B = 0,50 T, L = 0,20 m, v = 3,0 m/s, resistenza del circuito 0,10 Ω. Quale forza serve per mantenere v costante?
fem = 0,50 · 0,20 · 3,0 = 0,30 V
I = 0,30 : 0,10 = 3,0 A
F = B · I · L = 0,50 · 3,0 · 0,20 = 0,30 N
Potenza meccanica: 0,30 · 3,0 = 0,90 W. Elettrica: 0,10 · 3,0² = 0,90 W.
= 0,30 N. Tutto il lavoro della mano diventa calore nella resistenza.
:::

## Con le derivate
::: Tipica da seconda prova
? Una spira di area 0,020 m² è perpendicolare a B(t) = 0,3 · t² (T, s). Resistenza 0,5 Ω. Corrente a t = 5 s?
Φ(t) = 0,006 · t²
Φ′(t) = 0,012 · t; a 5 s: 0,060 V
0,060 : 0,5 = 0,12
= 0,12 A, con verso tale da opporsi all’aumento di B.
:::

## Autoinduzione
Una bobina si oppone alla variazione della **propria** corrente: fem = −L · ΔI : Δt. L = μ₀ · N² · S : l per il solenoide. Chiudendo il circuito RL la corrente cresce piano: I(t) = (V : R) · (1 − e^(−R·t : L)). Aprendo di colpo scocca la scintilla: è la candela dell’auto. Energia: ½ · L · I².

## Alternatore e corrente alternata
Spira che ruota: Φ = B · S · cos ωt, fem = B · S · ω · sen ωt. In Italia f = 50 Hz.

!fn 0 0.04 -400 400 0.01 100 325*sin(314.16*x) | La tensione della presa di casa: un periodo dura due centesimi di secondo: massimo 325 V, valore efficace 230 V.

**Perché √2?** La potenza media dipende da sen², la cui media è ½. Quindi V²eff = V²max : 2.

## Trasformatore
V₂ : V₁ = N₂ : N₁; ideale: V₁ · I₁ = V₂ · I₂.

::: Perché l’alta tensione
? Si trasportano 10 MW su una linea da 5 Ω. Perdite a 20 kV e a 200 kV?
A 20 kV: I = 500 A, 5 · 500² = 1 250 000 W, il 12,5 %
A 200 kV: I = 50 A, 5 · 50² = 12 500 W
= Cento volte meno. Per questo vinse la corrente **alternata** di Tesla: si trasforma facilmente.
:::

## Sbagli tipici
- Usare l’angolo tra B e il **piano** della spira.
- «Flusso grande, fem grande.» Conta la variazione: con flusso massimo la fem dell’alternatore è zero.
- Dimenticare N.

## Discussione
Il piano cottura a induzione non scalda il vetro né una pentola di rame, ma scalda quella di ferro. Spiega con correnti parassite, resistenza e isteresi. Perché è più efficiente del gas?
