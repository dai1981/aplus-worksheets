## Prikker og streker
En **graf** i denne betydningen har noder (hjørner) og kanter. Vegkart, vennskap, strømnett og molekyler blir den samme typen tegning. Hvor nodene står, spiller ingen rolle. Bare *forbindelsene* teller.
Temaet ligger utenfor R2, men brukes mye i informatikk og er fint fordypningsstoff.
## Håndtrykksregelen
Summen av gradene er to ganger antall kanter, for hver kant har to ender. Følge: Antall noder med *odde* grad er alltid et partall.
| Graf | Noder | Kanter |
| komplett Kₙ | n | {n(n − 1)//2} |
| tre | n | n − 1 |
| sykel | n | n |
## Kan du tegne uten å løfte blyanten?
!geo A=0,0 B=4,0 C=4,3 D=0,3 E=2,5 AB BC CD DA AC BD DE CE | Gradene er 3, 3, 4, 4 og 2.
**Eulers setning**: En sammenhengende graf har en Eulervei når den har null eller to noder med odde grad. Er det to, må du starte i den ene og ende i den andre. Huset over har A og B med grad 3. Begynn nede!
I Königsberg hadde alle fire bydelene odde grad. Derfor gikk det ikke å krysse hver av de sju broene nøyaktig én gang.
::: Brøytebilen
? Et veinett har noder med gradene 4, 2, 3, 4, 2 og 3. Hvor mange veistykker er det, og kan alle brøytes uten å kjøre samme vei to ganger?
Sum av gradene: 18, altså 9 kanter
Nøyaktig to odde
= Ja, men bilen må starte og slutte i de to kryssene med grad 3
:::
## Korteste vei: Dijkstra
1. Start har avstand 0, alle andre uendelig.
2. Velg den ubesøkte med minst avstand.
3. Oppdater naboene hvis veien om denne er kortere.
4. Gjenta.
En node som er valgt, er ferdig. Det krever at ingen kant er negativ.
## Billigste nett
Skal alle hytter ha strøm med minst mulig kabel, velger du stadig den korteste kanten som ikke lager en sykel. Resultatet er et **minimalt spenntre**.
## Fire farger
Alle kart kan fargelegges med fire farger slik at naboer er ulike. Beviset fra 1976 brukte datamaskin og skapte debatt.
## Kollektivkartet
Ta linjekartet for buss, trikk eller tog i ditt område. Lag grafen med reisetid på kantene. Finn korteste vei mellom to stopp med Dijkstra for hånd. Hvilken node ville skape mest trøbbel hvis den ble stengt? Foreslå *én* ny kant, og begrunn valget med tall.
