## Den rige onkel
Fem lønninger i tusind kroner: 28, 30, 31, 33 og 300.
::: Hvad er typisk?
? Gennemsnit: 422 : 5 = 84,4
Median: tallet i midten er 31
= medianen beskriver de fire ansatte, gennemsnittet beskriver ingen
:::
En avis, der vil vise høje lønninger, vælger måske det ene tal. En anden vælger det andet. Begge har regnet *rigtigt*. Spørg altid, hvilket mål der er brugt.
## Beskriv med fire tal
| Mål | Spørgsmål |
| gennemsnit | hvis alt blev delt lige? |
| median | hvem står i midten? |
| typetal | hvad er mest almindeligt? |
| variationsbredde | hvor langt er der mellem yderpunkterne? |
Kun typetallet virker på ord som »blå« og »rød«.
## I Python
```py
tal = [7, 2, 9, 4, 5]
tal.sort()
print(tal)
print(tal[len(tal) // 2])
print(sum(tal) / len(tal))
---
[2, 4, 5, 7, 9]
5
5.4
```
Ved et *lige* antal er der to i midten. Tag gennemsnittet af dem.
## Diagrammer, der snyder
Begynder aksen ved 95, ser 96 og 98 ud som en kæmpe forskel. Et cirkeldiagram med ni farver kan ingen læse. Et 3D-diagram gør det forreste stykke større. Find et dårligt diagram i en reklame, og tegn det om.
## Bias bor i spørgsmålet
Spørger du kun dem i idrætshallen, hvor tit de dyrker sport, får du et højt tal. »Synes du ikke også, at …?« skubber folk. En maskine, der lærer af skæve data, bliver *selv* skæv. Skriv altid, hvem du spurgte, hvor mange og hvornår.
## Fordelt eller samlet?
To hold har begge gennemsnittet 6 mål. Det ene scorer 5, 6, 7, det andet 0, 2, 16. Spredningen fortæller, hvem du tør stole på i næste kamp. Skriv derfor altid *to* tal: et for midten og et for, hvor langt data ligger fra hinanden.
## Hent rigtige tal
Danmarks Statistik og DMI har åbne data. Find middeltemperaturen for din kommune i januar i ti år, og lav en kurve. Er der et mønster, eller er ti år for lidt?
