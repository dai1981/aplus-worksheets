## Dal locale al globale
La derivata parla di **un punto**. Questi teoremi trasformano informazioni puntuali in informazioni su un intervallo intero. Sono il ponte che permette di dire «f′ > 0, quindi f cresce».
## Rolle, Lagrange, Cauchy: una famiglia
!fn 0 5 0 8 1 1 -x^2+5*x+1 x+1 x+5 .A,0,1 .B,4,5 .C,2,7 | In C la tangente (blu) è parallela alla corda AB (arancio): c = 2.
**Rolle**: parti e arrivi alla stessa quota, quindi da qualche parte sei in piano. **Lagrange**: Rolle visto da un tavolo inclinato. **Cauchy**: lo stesso con due funzioni, e da qui esce De l’Hôpital.
Tradotto: hai percorso 150 km in un’ora? In almeno un istante andavi esattamente a 150 km/h. I sistemi che misurano la velocità media in autostrada si appoggiano a questo teorema.
## Le ipotesi non sono decorazioni
| Funzione | Intervallo | Che cosa manca |
| valore assoluto di x | [−1; 1] | non derivabile in 0 |
| {1//x²} | [−1; 1] | non continua in 0 |
| x³ | [0; 1] | f(0) ≠ f(1): niente Rolle |
Nei primi due casi f(−1) = f(1), ma nessun punto ha derivata nulla. All’esame bisogna **scrivere** la verifica delle ipotesi: continua nell’intervallo chiuso, derivabile in quello aperto.
::: Verificare e trovare c
? f(x) = x³ − 3x in [0; 2]. Applica Lagrange.
Polinomio: ipotesi verificate
{f(2) − f(0)//2} = {2 − 0//2} = 1
3c² − 3 = 1, c² = {4/3}
= c = {2√3//3} (l’opposto è fuori)
:::
## Conseguenze che usi ogni giorno
- f′ = 0 su un **intervallo** → f costante. Su un dominio spezzato no: {|x|//x} ha derivata 0 e due valori.
- Stessa derivata → differiscono per una costante: è il «+ c» degli integrali.
- f′ > 0 → crescente. Il contrario no: x³ cresce, ma in 0 ha derivata 0.
## Contare le soluzioni
eˣ + x = 0. Teorema degli zeri tra −1 e 0: almeno una. f′ = eˣ + 1 > 0: crescente, quindi al massimo una. Esattamente **una**. Questo ragionamento in due tempi compare spesso nei quesiti d’esame.
## De l’Hôpital con giudizio
1. È davvero {0/0} o {∞//∞}?
2. Deriva sopra e sotto **separatamente**.
3. Semplifica prima di ripetere.
Trappola: lim {x + sen x//x} per x → +∞. Le derivate danno 1 + cos x, senza limite. Ma il limite di partenza esiste e vale 1! Il teorema non dice niente se il limite delle derivate non esiste.
x ln x in 0⁺: scrivi {ln x//{1/x}} → derivate → −x → 0. Se metti sotto il logaritmo, il calcolo peggiora: prova l’altra strada.
## Un regalo di Bernoulli
Il teorema porta il nome del marchese de L’Hôpital, che lo pubblicò nel 1696 nel primo manuale di calcolo. L’aveva imparato dal suo insegnante, Johann Bernoulli, che lui stipendiava.
## Prova: disuguaglianze con Lagrange
Usa il teorema per dimostrare che |sen a − sen b| ≤ |a − b| per ogni a e b. Suggerimento: quanto può valere al massimo |cos c|?
