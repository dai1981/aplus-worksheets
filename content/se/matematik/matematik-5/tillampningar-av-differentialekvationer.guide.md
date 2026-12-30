## Från mening till ekvation
|I texten|Ekvation|
|förändras proportionellt mot mängden|y′ = ky|
|proportionellt mot skillnaden till T|y′ = −k(y − T)|
|tillförs a per tid och försvinner k av mängden|y′ = a − ky|
|växer men bromsas av taket M|y′ = ky(1 − {y/M})|

Översättningen är halva jobbet. Kontrollera tecknet: ska mängden öka eller minska just nu?
## Newtons avsvalningslag
Te på 90 °C i ett rum på 20 °C. Efter 10 minuter är det 60 °C. Skillnaden s = y − 20 uppfyller s′ = −ks, alltså y = 20 + 70e^(−kt).

40 = 70e^(−10k) ger k = {ln 1,75//10} ≈ 0,056. När är det 45 °C? 25 = 70e^(−0,056t), t ≈ 18,4 minuter.

!fn 0 60 0 100 10 20 20+70*exp(-0.056*x) 20+0*x .,10,60 | Temperaturen närmar sig rummets men når den aldrig i modellen.
::: Saltlösning
? En tank rymmer 200 liter vatten. In rinner 5 l/min med 30 g salt per liter, och lika mycket blandning rinner ut. Hur mycket salt finns efter lång tid?
y′ = 150 − {5/200}y
Jämvikt: y′ = 0
= y = 6 000 g
:::
Rimligt: hela tanken får till slut samma halt som inflödet, 30 g/l.
## Jämvikt utan att lösa
Sätt y′ = 0. Avgör sedan om lösningar i närheten dras dit (stabil) eller bort (instabil). För y′ = ky(1 − {y/M}) är y = 0 instabil och y = M stabil. Mycket information, helt utan integraler.
## Logistisk tillväxt
Först nästan exponentiell, sedan snabbast vid y = {M/2}, därefter avplaning. Kaniner på en ö, ett rykte i en skola och en ny app beter sig ungefär så. Lösningen är y = {M//1 + Ce^(−kt)}.
## Fall med luftmotstånd
mv′ = mg − cv. Farten växer mot gränsvärdet {mg/c}. Är motståndet i stället proportionellt mot v² blir gränsfarten √({mg/c}). Vilken modell passar en fallskärm, vilken passar en kula i sirap?
## Modellens ärlighet
Skriv alltid vilka antaganden du gjort: jämn omrörning, konstant rumstemperatur, inga rovdjur. Mät sedan avsvalningen i två muggar, en med lock. Bestäm k för båda. Vad säger skillnaden om locket, uttryckt i ett enda tal?
