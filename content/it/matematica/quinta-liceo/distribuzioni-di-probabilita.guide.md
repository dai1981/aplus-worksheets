## Dal singolo evento al quadro intero
Una **variabile aleatoria** assegna un numero a ogni esito. La sua distribuzione è la lista completa: valori e probabilità, somma 1. Da lì si legge tutto.
Il valore atteso non è il valore più probabile, e può perfino essere impossibile: un dado ha E(X) = 3,5. È la media a lungo termine.
## Quale modello?
!tree X_conta_o_misura?(conta(binomiale,Poisson),misura(normale)) | Binomiale: numero di prove fissato. Poisson: eventi rari in un tempo dato.
| Modello | Media | Varianza |
| binomiale (n; p) | np | np(1 − p) |
| Poisson (λ) | λ | λ |
| uniforme in [a; b] | {a + b//2} | {(b − a)²//12} |
| normale (μ; σ) | μ | σ² |
## Binomiale: tre ingredienti
P(X = k) = (quanti modi) · (successi) · (insuccessi). Dimenticare i modi è come contare una sola delle sequenze possibili.
::: Almeno due
? Un test ha 5 domande con 4 risposte. Rispondi a caso. Probabilità di almeno 2 giuste?
P(0) = 0,75⁵ ≈ 0,237
P(1) = 5 · 0,25 · 0,75⁴ ≈ 0,396
1 − 0,237 − 0,396
= circa 0,37
:::
Controlla le ipotesi: prove **indipendenti**, p costante. Estrarre senza rimettere non è binomiale (ma lo è quasi, se la popolazione è grande).
## Poisson: quando n è enorme e p minuscolo
Refusi in una pagina, chiamate in un’ora, decadimenti in un secondo. Basta la media λ. Con λ = 3 chiamate all’ora, P(nessuna) = e⁻³ ≈ 5%. Se cambi l’intervallo, cambia λ: in due ore 6.
## Variabili continue: l’area è la probabilità
Per un’altezza, P(X = 175 esatti) = 0. Ha senso solo un intervallo, e la probabilità è l’**area** sotto la densità f. Condizioni: f ≥ 0 e area totale 1. Media: ∫x f(x) dx. Ecco l’integrale al lavoro.
La densità può superare 1; la probabilità no.
## La campana
!fn -4 4 0 0.5 1 0.1 0.3989*e^(-x^2/2) .,1,0.242 .,-1,0.242 | Normale standard: tra −1 e 1 (i flessi) sta circa il 68%.
**Standardizzare**: z = {x − μ//σ} dice quante deviazioni standard sei lontano dalla media. Un 28 in un esame con media 24 e σ = 2 (z = 2) vale più di un 29 con media 26 e σ = 3 (z = 1).
Oltre 3σ: meno di 3 casi su 1000.
## Perché è ovunque
Somma tanti piccoli effetti indipendenti: qualunque sia la distribuzione di ciascuno, la somma si avvicina a una campana. È il **teorema centrale del limite**. Un dado è piatto, due dadi danno un triangolo, dieci dadi quasi una normale.
Ma non tutto è normale: i redditi hanno una coda lunga. Usare la campana lì porta a errori seri.
## Giochi e assicurazioni
Gioco equo: E = 0. Le lotterie hanno E negativo per chi gioca. Anche un’assicurazione ha E negativo per il cliente, ma compra **meno varianza**: evita il disastro. Il valore atteso da solo non decide tutto.
## Prova: la macchina di Galton
Lancia 10 monete e conta le teste. Ripeti 50 volte in classe e disegna l’istogramma. Sovrapponi la binomiale (10; 0,5) e la normale con μ = 5, σ ≈ 1,58. Quanto si somigliano?
