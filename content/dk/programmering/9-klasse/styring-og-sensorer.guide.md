## Sans, tænk, gør
!cycle mål ; sammenlign ; handl ; vent | Sløjfen kører, så længe strømmen er på.
Et drivhus: Fugtmåleren viser 31 %, grænsen er 40 %, pumpen kører i 5 sekunder. Så måles der igen. Uden målingen *bagefter* ville planterne drukne. Det hedder **feedback**.
## Hvorfor to grænser?
Slår varmen til ved 20 grader og fra ved 20 grader, klikker den hele tiden. Brug 19 til at tænde og 21 til at slukke. Mellemrummet hedder **hysterese**, og det redder både relæet og nerverne.
```py
varme = False
for t in [20, 19, 18, 20, 21, 20]:
    if t <= 19: varme = True
    if t >= 21: varme = False
    print(t, "på" if varme else "fra")
---
20 fra
19 på
18 på
20 på
21 fra
20 fra
```
20 grader betyder altså *to forskellige ting*, alt efter hvor du kom fra.
## Analog og digital
En knap er 0 eller 1. En lyssensor på micro:bit giver et tal fra 0 til 255. Mål først i en skuffe og i vinduet, og læg så din grænse midt imellem. Gæt aldrig en tærskel.
## Danske eksempler
Vindmøllen drejer sig efter vindfløjen og stopper ved storm. Rensningsanlægget styrer luften efter ammonium. Metroen i København kører uden fører.
## Ting på nettet
Et babykamera med koden »1234« kan ses af fremmede. Skift koden, opdatér, og sæt den slags på et *gæstenet*. Spørg også: Skal en brødrister virkelig have Wi-Fi?
## Støj
Sensorer hopper. Tag fem målinger, og brug den midterste, så én skør værdi ikke starter alarmen.
## Byg
En døralarm: magnetkontakt som input, summer som output. Hvad skal der ske, når batteriet er næsten tomt? Et godt design fejler *sikkert*.
