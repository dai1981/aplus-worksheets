## Øye, hjerne, hånd
!flow sensor ; program ; aktuator | Det samme mønsteret i en leke, en heis og en Mars-robot.
| Ting | Sensor | Aktuator |
| automatdør | bevegelse | motor |
| varmepumpe | temperatur | kompressor |
| elbil | avstand, lys | brems |
| vanningsanlegg | jordfuktighet | ventil |
!pic nod-vaerstasjon | Ved fjellovergangen måler stasjonen vind og sikt. Skiltet er aktuatoren.
## En termostat som ikke klaprer
Slår ovnen på *under* 20 og av *over* 20, vil den hoppe av og på hele tida når det er akkurat 20. Løsningen er to grenser:
```py
pa = False
for t in [21, 19.5, 18.9, 19.8, 20.7, 21.1, 20.2]:
    if t < 19:
        pa = True
    elif t > 21:
        pa = False
    print(t, "på" if pa else "av")
---
21 av
19.5 av
18.9 på
19.8 på
20.7 på
21.1 av
20.2 av
```
Avstanden mellom grensene heter **hysterese**. Legg merke til at 19,8 og 20,2 gir ulikt svar. Det avhenger av hva som skjedde før.
## Sensorer lyver litt
Hver måling har støy. Ta gjennomsnittet av fem, eller kast den som er helt vill. **Kalibrer**: Isvann skal gi 0 °C. Viser den 1,5, trekker du fra 1,5 i programmet.
## Styring eller regulering?
Et tidsur vanner kl. 6 uansett regn. Det er *styring*. En fuktmåler vanner når det er tørt. Det er *regulering*, for den bruker tilbakemelding.
## Hva om det svikter?
Mister roboten kontakten med avstandssensoren, bør den *stoppe*, ikke fortsette. Det heter å svikte trygt. Heisen låser seg når strømmen går, i stedet for å falle.
## Tingenes internett
Kameraer og høyttalere med standardpassord blir kapret og brukt i angrep. Bytt passord, og spør: Trenger brødristeren egentlig nett?
Norske bønder måler jord og melker med roboter, og oppdrettsanlegg overvåker laksen under vann.
## Bygg noe klassen trenger
Finn et problem: tørr plante, glemt vindu, bråkete rom. Skriv kravliste med tre målbare krav. Bygg med micro:bit eller liknende. La noen som *ikke* har laget den, prøve uten hjelp. Hva misforsto de? Endre, og test igjen.
