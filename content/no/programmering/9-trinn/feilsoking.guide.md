## Den første «bugen»
I 1947 fant operatører av en stor datamaskin i USA en møll klemt fast i et relé og limte den inn i loggboka. Ordet bug er eldre, men historien ble hengende. I dag er feilene sjelden levende.
## Tre slag feil
| Type | Når oppdages den | Eksempel |
| syntaksfeil | før start | mangler kolon |
| kjøretidsfeil | underveis | delt på null |
| logisk feil | kanskje aldri | regnet ut feil snitt |
Den siste er verst, for datamaskinen er helt fornøyd.
## Les meldingen nedenfra
Siste linje sier *hva*, linja over sier *hvor*. `NameError: name ’poneg’ is not defined` betyr nesten alltid skrivefeil. Selve feilen kan ligge på linja *før*, særlig ved glemt parentes.
| Melding | Se etter |
| IndentationError | innrykk |
| TypeError | tekst pluss tall |
| IndexError | én for langt i lista |
| KeyError | nøkkelen finnes ikke |
## Finn feilen
```py
karakterer = [4, 5, 3, 6]
total = 0
for k in karakterer:
    total = total + k
snitt = total / 5
print(snitt)
---
3.6
```
Det er fire karakterer, ikke fem. Riktig svar er 4,5. Skriv `len(karakterer)`, så virker det for alle lister.
## Metoden
!flow gjenta_feilen ; gjør_den_mindre ; gjett_årsak ; endre_én_ting | Så tester du på nytt. Naturvitenskap, bare med kode.
Sett inn `print` før og etter det mistenkelige stedet. Forklar koden høyt til en gummiand. Å sette ord på det avslører hva du *trodde* den gjorde.
## Test på kanten
Skal programmet gi rabatt *under* 18, så prøv 17, 18 og 19. Prøv 0, negative tall, tomt svar og æøå. De fleste feil bor på grensene.
## Feil koster
I 1999 mistet NASA en Mars-sonde fordi ett program regnet i pund og et annet i newton. Hvert av dem virket. Ingen testet dem *sammen*.
## Sabotasje
Skriv et program på ti linjer. Legg inn tre feil: én av hver type. Bytt med en annen gruppe, og ta tida. Før logg: hva dere så, hva dere trodde, hva dere endret. Hvilken feil tok lengst tid, og hvilken test ville funnet den med en gang?
