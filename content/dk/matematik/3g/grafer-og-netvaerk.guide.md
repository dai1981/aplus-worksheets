## En anden slags graf
Her er en **graf** ikke en kurve, men *knuder* forbundet af *kanter*. Metroens kort er en graf. Det er supplerende stof, og det passer godt sammen med informatik eller samfundsfag.
## Königsbergs syv broer
Kan man gå en tur over alle syv broer netop én gang? Euler svarede *nej* i 1736 og opfandt samtidig grafteorien. Hver gang du kommer ind i en bydel, skal du også ud igen. Derfor skal hver knude have et *lige* antal kanter, bortset fra start og slut.
| Antal knuder med ulige grad | Mulighed |
| 0 | Eulerkreds, slut hvor du startede |
| 2 | Eulervej, fra den ene ulige til den anden |
| flere | umuligt |
!geo A=0,3 B=3,3 C=3,0 D=0,0 E=1.5,4.5 AB BC CD DA AC BD AE BE | Julemandens hus: C og D har grad 3, resten er lige. Begynd i C eller D, så kan det tegnes i ét træk.
## Håndtrykssætningen
Summen af alle grader er to gange antallet af kanter. **Bevis:** Hver kant har to ender. ∎ Derfor er der *altid* et lige antal knuder med ulige grad. Ved enhver fest har et lige antal gæster givet et ulige antal håndtryk.
::: Alle møder alle
? 12 hold, hver kamp én gang
Hver knude har grad 11
12 · 11 : 2
= 66 kampe
:::
## Træer
Et **træ** er sammenhængende uden kredse. Med n knuder har det n − 1 kanter. Skal ti landsbyer forbindes med fibernet, er ni strækninger nok. Den billigste løsning findes ved at tage den korteste kant først, medmindre den lukker en kreds.
## Korteste vej
A–B 6, B–D 9, A–C 6, C–D 7, A–D 16. Via B er der 15 km, via C 13 km, direkte 16 km. Den direkte vej er *ikke* den korteste. GPS’en bruger Dijkstras algoritme: Besøg altid den nærmeste knude, du ikke er færdig med.
## Vægte
Sætter man tal på kanterne, fx kilometer eller kroner, får man en *vægtet* graf. Så kan den samme tegning svare på nye spørgsmål.
## Fire farver
Ethvert landkort kan farves med fire farver, så ingen naboer har samme. Det blev først bevist i 1976 og med computer. Prøv med Danmarks kommuner på Fyn. Kan du nøjes med tre?
