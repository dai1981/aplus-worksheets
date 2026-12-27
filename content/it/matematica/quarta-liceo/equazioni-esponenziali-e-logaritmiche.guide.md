## La prima mossa: stessa base
Prima di prendere i logaritmi guarda i numeri. 8, 16, {1/4}, √2 sono tutte potenze di 2. Se riesci a scrivere a^(…) = a^(…), l’equazione si sgonfia: uguagli gli esponenti.
Puoi farlo perché la funzione esponenziale è **iniettiva**: esponenti diversi, valori diversi.
!tree equazione(stessa_base(uguaglio_gli_esponenti),una_potenza(logaritmo),più_potenze(t_=_aˣ)) | Tre situazioni, tre strade.
## Seconda strada: il logaritmo
3ˣ = 20. x = log₃ 20 = {ln 20//ln 3} ≈ 2,73. Con due basi diverse, 2^(x + 1) = 5ˣ: applica ln ai due membri, (x + 1) ln 2 = x ln 5, che è un’equazione lineare. x = {ln 2//ln 5 − ln 2}.
Ricorda: si può applicare il logaritmo a un prodotto, **non** a una somma. In 2ˣ + 3ˣ = 5 non serve.
## Terza strada: sostituzione
::: Con 9ˣ e 3ˣ
? 9ˣ − 4 · 3ˣ + 3 = 0
t = 3ˣ, t > 0; 9ˣ = t²
t² − 4t + 3 = 0: t = 1 ∨ t = 3
3ˣ = 1 ∨ 3ˣ = 3
= x = 0 ∨ x = 1
:::
Attenti a 3^(x + 2) = 9 · 3ˣ = 9t e 3⁻ˣ = {1//t}.
## Logaritmiche: le condizioni prima
log x + log(x − 3) = log 54. C.E.: x > 0 e x − 3 > 0, quindi x > 3. Poi x² − 3x − 54 = 0: 9 e −6. Si tiene 9.
Le condizioni si scrivono sull’equazione **di partenza**. Dopo aver unito i logaritmi, x(x − 3) > 0 accetterebbe anche −6: è la strada più breve per sbagliare.
## Disequazioni: la base decide il verso
| Base | aˣ > a^k | log_a x > log_a k |
| a > 1 | x > k | x > k |
| 0 < a < 1 | x < k | 0 < x < k |
Motivo: una funzione decrescente rovescia l’ordine. Lo zero nell’ultima casella viene dalla condizione di esistenza: non dimenticarlo.
log₃(x − 1) < 1: 0 < x − 1 < 3, quindi 1 < x < 4. Scritta così, la C.E. è già dentro.
## Quando l’algebra non basta: il grafico
eˣ = 3 − x non si risolve con passaggi. Disegna le due curve: un solo incontro, perché una cresce e l’altra cala. Tra 0 e 1. Con x = 0,8 ottieni 2,23 e 2,20: vicinissimo.
!fn -2 4 -1 6 1 1 e^x 3-x | Una sola soluzione, circa 0,79.
## Tempi
«In quanto tempo un capitale al 3% raddoppia?» 1,03ᵗ = 2, t = {ln 2//ln 1,03} ≈ 23,4 anni. La domanda «**quando?**» in un modello esponenziale porta sempre a un logaritmo.
## Prova: il farmaco
Un farmaco si riduce del 20% ogni ora. Dose 400 mg, efficace sopra 100 mg. Scrivi la disequazione. Dopo quante ore non basta più? Spiega in quale passaggio cambia il verso.
