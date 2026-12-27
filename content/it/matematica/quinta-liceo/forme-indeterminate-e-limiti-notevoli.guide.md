## Una diagnosi prima della cura
Sostituisci **sempre** il valore, prima di tutto. Solo se esce una forma indeterminata servono i trucchi. Applicare un limite notevole a lim {sen x//x} per x → **+∞** è un errore frequente: lì il limite è 0, non 1.
| Sintomo | Cura |
| {0/0} con polinomi | scomponi e semplifica |
| {0/0} o ∞ − ∞ con radici | razionalizza |
| {∞//∞} | raccogli il termine dominante |
| goniometriche in 0 | limiti notevoli |
| 1^∞ | riportati a e |
## Perché {sen x//x} tende a 1
Nel cerchio di raggio 1 l’arco x sta tra due segmenti: sen x < x < tg x. Dividi per sen x: 1 < {x//sen x} < {1//cos x}. Quando x → 0 anche l’ultimo va a 1: chiuso in mezzo dai due carabinieri. Funziona solo con x in **radianti**.
Significato: per angoli piccoli sen x ≈ x. In fisica è così che si ottiene il periodo del pendolo.
!fn -7 7 -0.5 1.5 1 0.5 sin(x)/x@-7:-0.01 sin(x)/x@0.01:7 | Vicino a 0 la curva sale a 1, lontano si smorza.
## Il segreto: far comparire lo stesso argomento
{sen 3x//5x} = {sen 3x//3x} · {3/5} → {3/5}. Il pezzo dentro il seno e quello sotto devono essere **identici**. Lo stesso per {e^(2x) − 1//2x} → 1.
::: Una catena
? lim per x → 0 di {1 − cos 4x//x · sen 2x}
Sopra: 1 − cos 4x ≈ {(4x)²//2} = 8x²
Sotto: x · sen 2x ≈ 2x²
= 4
:::
Gli **equivalenti** (sen x ~ x, 1 − cos x ~ {x²//2}, eˣ − 1 ~ x, ln(1 + x) ~ x) si possono usare nei prodotti e nei quozienti, **mai** nelle somme: x − sen x non è 0.
## Il numero e e le potenze strane
(1 + {3/x})ˣ → e³. (1 − {2/x})^(3x) → e⁻⁶: moltiplica il numero nella frazione per il coefficiente dell’esponente.
Schema generale per f^g: scrivi e^(g · ln f) e calcola il limite dell’esponente.
## Gerarchia degli infiniti
ln x, poi √x, x, x², poi 2ˣ, eˣ, poi (per le successioni) n!, nⁿ. Ognuno schiaccia quelli prima. {x¹⁰⁰//eˣ} → 0, anche se per x = 100 sembra il contrario: ci vuole pazienza.
In 0⁺ vale l’altra faccia: x ln x → 0. La potenza batte il logaritmo anche lì.
## Razionalizzare
√(x² + 6x) − x per x → +∞: moltiplica e dividi per la somma. {6x//√(x² + 6x) + x} → {6/2} = 3. Attenzione quando x → −∞: √x² = |x| = −x. È il punto in cui si perdono più segni.
## Controllo numerico
Prima di consegnare, prova x = 0,01. Per la catena sopra ottieni circa 3,9997. Se il calcolo dice 8, hai sbagliato, e lo scopri in quindici secondi.
## Prova: limite su misura
Costruisci tre limiti della forma {0/0} che valgano 0, 7 e ∞. Poi uno della forma 1^∞ che valga √e.
