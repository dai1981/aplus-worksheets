## Il problema inverso
So la velocità in ogni istante: dove sono? So la derivata: qual era la funzione? Derivare è una procedura, integrare è un’**arte**: bisogna riconoscere. In compenso hai sempre la verifica: deriva il risultato.
!fn -3 3 -3 7 1 1 x^2 x^2+2 x^2-2 | Tutte hanno derivata 2x: in ogni x le tangenti sono parallele. Ecco il + c.
Una condizione, per esempio F(1) = 5, sceglie una sola curva.
## Rileggere la tabella delle derivate
| ∫ | Risultato | Occhio a |
| xⁿ | {xⁿ⁺¹//n + 1} | n ≠ −1 |
| {1/x} | ln di ∣x∣ | il valore assoluto |
| sen x | −cos x | il segno |
| {1//1 + x²} | arctg x | non è un logaritmo |
| {1//√(1 − x²)} | arcsen x | |
Prima di integrare **riscrivi**: {x³ + 1//x} = x² + {1/x}; √x = x^(1/2); (x + 1)² = x² + 2x + 1. Non esiste la «regola del prodotto» per gli integrali: ∫fg non è ∫f · ∫g.
## Sostituzione: la catena al contrario
Cerca una funzione **e** la sua derivata (a meno di una costante).
- ∫2x cos(x²) dx: t = x², risultato sen(x²) + c.
- ∫{x//x² + 4} dx: sopra manca un 2. Scrivo {1/2}∫{2x//x² + 4} dx = {1/2} ln(x² + 4) + c.
- ∫sen³x cos x dx = {sen⁴x//4} + c.
Puoi portare fuori una costante, mai una x.
## Per parti: scambiare i ruoli
Nasce dalla derivata del prodotto. Scegli come f ciò che derivando si **semplifica**: logaritmi e arcotangenti per primi, poi potenze di x.
::: Un logaritmo da solo
? ∫ln x dx
f = ln x, g′ = 1, quindi g = x
x ln x − ∫x · {1/x} dx
= x ln x − x + c
:::
Per ∫x² eˣ dx servono due giri. Per ∫eˣ sen x dx dopo due giri ricompare l’integrale di partenza: portalo a sinistra come un’incognita.
## Razionali fratte: tre casi dal Δ
∫{1//x² + bx + c} dx:
- Δ > 0: **fratti semplici**. {1//x² − 1} = {1/2}({1//x − 1} − {1//x + 1}).
- Δ = 0: una potenza, −{1//x − a}.
- Δ < 0: arcotangente, completando il quadrato.
Se il grado sopra non è minore di quello sotto, prima si divide.
## Integrali impossibili
∫e^(−x²) dx: nessuna formula con funzioni elementari può scriverlo. Non è questione di bravura, è **dimostrato**. Eppure è la curva a campana, la più usata della statistica. Si calcola con metodi numerici.
## La lista prima di arrendersi
1. Posso riscrivere e spezzare?
2. C’è una funzione con la sua derivata?
3. È un prodotto di tipo diverso? Per parti.
4. È una frazione? Guarda gradi e Δ.
5. **Deriva** il risultato: dieci secondi, zero dubbi.
## Prova: staffetta
A gruppi: il primo inventa una funzione e la deriva; passa solo la derivata al secondo, che la integra; il terzo confronta. Dopo tre giri, quale tipo di funzione ha messo più in difficoltà?
