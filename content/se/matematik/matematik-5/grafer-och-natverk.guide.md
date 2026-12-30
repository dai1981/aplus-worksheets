## Prickar och streck
En graf består av **noder** och **kanter**. Bara kopplingarna räknas, inte läget. Tunnelbanekartan är en graf: avstånden är fel men förbindelserna rätt.

!pic se_natverk [kan,hog] | Öar är noder och båtlinjer är kanter. B, D och E har tre kanter var.

Nodens **grad** är antalet kanter som möts där.
## Handskakningslemmat
Summan av alla grader är dubbla antalet kanter, eftersom varje kant har två ändar. Följd: antalet noder med **udda** grad är jämnt. Kan nio personer på en fest skaka hand med precis tre andra var? 9 · 3 = 27 är udda. Omöjligt.
## Broarna i Königsberg
1736 visade Leonhard Euler att ingen kunde gå över stadens sju broar en gång var. Varje gång du passerar en nod använder du två kanter.
|Noder med udda grad|Eulerväg|
|0|ja, och du kommer tillbaka till starten|
|2|ja, börja i den ena och sluta i den andra|
|fler|nej|

I Königsberg var alla fyra udda.
## Hamilton är svårare
En Hamiltonväg besöker varje **nod** en gång. Ingen enkel regel är känd. Det är skillnaden mellan plogbilen (alla gator) och brevbäraren med paket (alla adresser).
::: Träd
? Tolv datorer ska kopplas ihop med så få kablar som möjligt så att alla når varandra. Hur många behövs?
Ett sammanhängande nät utan cykler är ett träd
n noder ger n − 1 kanter
= 11 kablar
:::
## Billigaste nätet
Kruskals metod: sortera kanterna efter kostnad. Ta den billigaste varje gång, utom om den sluter en cykel. Sluta efter n − 1 kanter. Girigt, och ändå bevisat optimalt.
## Kortaste vägen
Dijkstras algoritm sätter 0 på starten och ∞ på resten. Gå alltid till den **obesökta** nod som har minst värde och uppdatera grannarna. Navigatorn i bilen använder förfinade varianter.
## Färglägg kartan
Rita Sveriges grannlän som noder i din del av landet, med en kant mellan dem som gränsar. Hur få färger räcker om grannar ska ha olika? Fyrfärgssatsen säger att fyra alltid räcker på en plan karta. Klarar du dig med tre?
