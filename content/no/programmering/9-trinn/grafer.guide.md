## Punkter og streker, ikke mer
En graf forteller *hva som henger sammen*. Hvor punktene ligger på arket, spiller ingen rolle.
!net Oslo=60,130 Hamar=130,60 Trondheim=250,40 Bergen=60,40 Åndalsnes=250,130 Oslo-Hamar Hamar-Trondheim Oslo-Bergen Hamar-Åndalsnes 340x170 | Forenklet togkart. Hamar har grad 3.
## Regnestykket som alltid stemmer
Legg sammen alle gradene. Svaret er *dobbelt så mange* som kantene, for hver kant har to ender. I kartet over: 2 + 3 + 1 + 1 + 1 = 8, og det er fire kanter.
Derfor kan det aldri være et odde antall personer på en fest som har håndhilst på et odde antall andre.
## Kan du tegne huset uten å løfte blyanten?
Tell nodene med odde grad. Er det 0 eller 2, går det. Er det flere, går det ikke. Leonhard Euler løste det for broene i Königsberg i 1736, og grafteorien var født. En brøyterute er samme problem.
| Virkelighet | Noder | Kanter |
| venner i en app | personer | vennskap |
| kraftnett | trafostasjoner | ledninger |
| nettsider | sider | lenker (har retning) |
| fag på timeplanen | grupper | «kan ikke være samtidig» |
## Bredde først: ringer i vannet
!flow du ; vennene_dine ; vennenes_venner | Et rykte sprer seg i lag, akkurat som bredde-først-søk.
```py
venner = {"Ida": ["Jon", "Eli"], "Jon": ["Ida", "Ola"],
          "Eli": ["Ida"], "Ola": ["Jon"]}
lag = {"Ida": 0}
ko = ["Ida"]
while ko:
    n = ko.pop(0)
    for m in venner[n]:
        if m not in lag:
            lag[m] = lag[n] + 1
            ko.append(m)
print(lag)
---
{'Ida': 0, 'Jon': 1, 'Eli': 1, 'Ola': 2}
```
Uten testen `not in lag` ville programmet gått fram og tilbake i det uendelige.
## Vekter
Skriver du kjøretid på kantene, er den korteste veien ikke lenger den med færrest stopp. Navigasjonen bruker *Dijkstras algoritme* og velger hele tida den nærmeste uferdige noden.
## Kartlegg skolen
Lag en graf over rommene, med dører som kanter og skritt som vekter. Finn korteste vei fra kantina til gymsalen. Hvilken dør er en **bro**, slik at skolen deles i to hvis den stenges? Hva betyr det for brannøvelsen?
