## Hva skal gå fort?
Du kan ikke få alt. Hver struktur gjør noe lynraskt og noe annet tregt.
| | Sette inn forrest | Slå opp nr. k | Finne en verdi | Finne minste |
| liste | n | 1 | n | n |
| lenket liste | 1 | n | n | n |
| hashtabell | 1 |  | 1 | n |
| balansert søketre | log n |  | log n | log n |
| haug | log n |  | n | 1 |
!pic nod-postkasser | Hashtabell: Regn ut plassen direkte. Får to samme kasse, må den ene finne en annen.
## Lenket liste
```py
class Node:
    def __init__(self, verdi, neste=None):
        self.verdi, self.neste = verdi, neste
tog = Node("lok", Node("vogn 1", Node("vogn 2")))
tog.neste = Node("kafé", tog.neste)
n = tog
while n:
    print(n.verdi, end=" → " if n.neste else "\n")
    n = n.neste
---
lok → kafé → vogn 1 → vogn 2
```
Bare *én* peker ble endret. I en vanlig liste måtte alle bak flyttes.
Rekkefølgen er viktig: Settes `tog.neste` før den nye noden vet hvor resten er, mister du halve toget.
## Søketre og balanse
Høyden bestemmer alt. Balansert med en million noder: 20. Ubalansert: en million. Røde-svarte trær roterer for å holde høyden nede.
Høyde telles noen steder i noder og andre steder i kanter. Les definisjonen i oppgaven.
## Hendelseskø i simulering
```py
import heapq
ko = []
for t, h in [(7, "avgang"), (2, "ankomst"), (5, "sjekk")]:
    heapq.heappush(ko, (t, h))
while ko:
    print(*heapq.heappop(ko))
---
2 ankomst
5 sjekk
7 avgang
```
I en **hendelsesstyrt** simulering hopper tida til neste hendelse i stedet for å gå i faste steg. Perfekt for køer på fergekaia, der det skjer lite mellom anløpene.
## Usynlige strukturer
Kallstabelen, søppeltømmeren, databaseindeksen og versjonene i Git (en graf!) er alle datastrukturer noen har valgt for deg.
## Fergekø
Simuler et fergeleie: tilfeldige ankomster, ferge hver halvtime, plass til 80 biler. Bruk kø til bilene og haug til hendelsene. Finn gjennomsnittlig ventetid, og kjør tusen ganger for å få spredningen. Er det best med større ferge eller tettere avganger? Sammenlikn med virkelige tall fra Statens vegvesen.
