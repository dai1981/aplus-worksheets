## Un’indagine, non una lista di conti
Ogni passo produce un indizio da mettere **subito** sul disegno. Se un indizio nuovo contraddice i precedenti, c’è un errore: tornare indietro ora costa poco. Chi calcola tutto e disegna alla fine lo scopre troppo tardi.
!steps dominio ; simmetrie ; segno ; limiti ; f′ ; f″ | Dopo i primi quattro conosci già la forma della curva.
## Un caso completo
f(x) = {x² + 3//x − 1}
- **Dominio**: x ≠ 1. Nessuna simmetria.
- **Segno**: numeratore sempre positivo, quindi segno di x − 1. Nessuno zero. f(0) = −3.
- **Limiti**: x = 1 asintoto verticale. Divisione: x + 1 + {4//x − 1}, quindi obliquo y = x + 1.
- **f′** = {x² − 2x − 3//(x − 1)²}: zeri −1 e 3. Massimo (−1; −2), minimo (3; 6).
- **f″** = {8//(x − 1)³}: nessun flesso.
!fn -6 8 -10 12 1 2 (x^2+3)/(x-1)@-6:0.95 (x^2+3)/(x-1)@1.05:8 x+1 .,-1,-2 .,3,6 x=1 | Il massimo relativo (−2) è **più basso** del minimo relativo (6).
Stranezza? No: in mezzo c’è un asintoto. Relativo vuol dire «nei dintorni».
## Quattro famiglie, quattro attenzioni
| Famiglia | Che cosa aspettarsi |
| polinomi | niente asintoti; grado dispari, almeno uno zero |
| razionali | asintoti; la divisione chiarisce tutto |
| con eˣ | comportamento diverso ai due lati |
| con ln | dominio limitato; attenzione a 0⁺ |
## Funzioni con esponenziale e logaritmo
x e⁻ˣ: a sinistra crolla a −∞, a destra si schiaccia su 0. Massimo in 1, flesso in 2. È la forma del livello di un farmaco nel sangue.
{ln x//x}: verso 0⁺ va a −∞, zero in 1, massimo in x = e con valore {1/e}. Curiosità: il massimo in e spiega perché e^π > π^e.
## Dal grafico di f′ a quello di f
::: Leggere al contrario
? f′ è una parabola verso l’alto con zeri −1 e 3. Che cosa so di f?
f′ > 0 prima di −1 e dopo 3: f cresce
Tra −1 e 3 decresce
Vertice di f′ in x = 1: lì f″ cambia segno
= massimo in −1, minimo in 3, flesso in 1
:::
Estremi di f′ = flessi di f. Non sai però **a quale altezza** sta f: manca una costante.
## Parametri
«Trova a, b, c perché y = ax³ + bx² + c abbia un flesso in x = 1 e un estremo in (2; 0)…» Traduci ogni parola: f″(1) = 0, f′(2) = 0, f(2) = 0. «Estremo in (2; 0)» vale **due** condizioni. Alla fine verifica che sia davvero un estremo.
## Quante soluzioni ha f(x) = k?
Disegna f, poi una retta orizzontale che sale. Per f(x) = {x² + 3//x − 1}: due soluzioni se k < −2 o k > 6, una se k = −2 o 6, nessuna in mezzo. È la domanda preferita del secondo punto dei problemi d’esame.
## Prova: due ore, un problema
Scegli f(x) = (x² − 3)eˣ. Fai lo studio completo a cronometro, disegnando dopo ogni passo. Poi controlla con GeoGebra. In quale passo hai perso più tempo?
