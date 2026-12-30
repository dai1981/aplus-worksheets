## Fire slags beviser
| Metode | Sådan |
| direkte | fra forudsætning til konklusion |
| kontraponeret | vis: ikke q ⇒ ikke p |
| modstrid | antag det modsatte, og find en umulighed |
| induktion | vis start og trin |
Direkte beviser og modstrid møder du overalt i kernestoffet. Induktion er supplerende stof og en god udfordring.
## Modstrid: √2 er irrational
Antag, at √2 = {a/b}, forkortet mest muligt. Så er a² = 2b², altså er a² lige, og så er a lige: a = 2k. 4k² = 2b² giver b² = 2k², og b er også lige. Men så kunne brøken forkortes med 2. Det strider mod antagelsen. ∎ Pythagoras’ elever skal have været så rystede, at de holdt det hemmeligt.
## Induktion er dominobrikker
Den første vælter. Hver brik vælter den næste. Altså vælter alle.
!flow gælder_for_1 ; p_giver_p_+_1 ; gælder_for_alle | Mangler den første brik, sker der ingenting. Er der et hul i rækken, stopper det.
::: Summen af de første n tal
? 1 + 2 + … + n = {n(n + 1)//2}
Start: n = 1 giver 1 på begge sider
Trin: antag det for p, og læg p + 1 til
{p(p + 1)//2} + (p + 1) = {(p + 1)(p + 2)//2}
= formlen med p + 1 i stedet for n ∎
:::
Det afgørende øjeblik er, hvor du *bruger antagelsen*. Sæt en streg under det.
## Et falsk bevis
»Alle heste har samme farve.« Start: Én hest har samme farve som sig selv. Trin: Af p + 1 heste har de første p samme farve, og de sidste p også, altså alle. Hvor er fejlen? I skridtet fra 1 til 2. De to grupper har *ingen* hest til fælles. Trinnet skal virke for *alle* p, også det mindste.
## Vælg metode
»For alle n« lugter af induktion. »Der findes ikke« lugter af modstrid. »Hvis n² er lige, er n lige« er lettest kontraponeret: Er n ulige, er n² ulige.
## Til den mundtlige prøve
Skriv sætningen helt op først. Sig, hvilken metode du bruger, og *hvorfor den passer*. Slut med at pege tilbage: »Dermed er sætningen bevist.« Forberedelsestiden er kort, så lav et kort med fem stikord til hvert spørgsmål. Fem, ikke tyve.
