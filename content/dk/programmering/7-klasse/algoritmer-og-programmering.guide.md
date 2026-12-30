## De tre klodser
| Klods | Python | I hverdagen |
| sekvens | linje for linje | tag sko på, gå ud |
| selektion | if / elif / else | hvis det regner, tag jakke |
| iteration | for / while | gå, indtil du er fremme |
Alle spil og apps i verden er bygget af de tre.
## Læs med blyant
```py
sum = 0
for i in range(1, 5):
    sum = sum + i
print(sum)
---
10
```
| i | sum |
| 1 | 1 |
| 2 | 3 |
| 3 | 6 |
| 4 | 10 |
Lav *altid* tabellen, før du gætter. 5 kommer ikke med, for range stopper før.
## Rækkefølgen i if betyder noget
```py
temp = 24
if temp > 10:
    print("tag en trøje på")
elif temp > 20:
    print("shorts!")
---
tag en trøje på
```
24 er over 20, men Python nåede aldrig dertil. Den *første* sande betingelse vinder. Sæt derfor den strengeste først.
## for eller while?
Ved du, hvor mange gange? Så `for`. Venter du på, at noget sker? Så `while`. Glemmer du at ændre variablen i en while, kører den for evigt. Stop den med Ctrl + C.
## To tegn, to betydninger
`=` lægger noget i en kasse. `==` spørger, om to ting er ens. Sig det højt: »bliver« og »er lig med«.
## Når det går galt
Python peger på en linje, men fejlen kan stå lige *før*. De tre mest almindelige: glemt kolon, forkert indryk og en parentes, der aldrig bliver lukket. Læs den sidste linje i fejlbeskeden først, for den fortæller typen. En fejl er ikke et nederlag. Selv professionelle får dem hver dag.
## Byg videre
Lav et program, der skriver 7-tabellen. Ændr det, så brugeren vælger tabellen med `input()`. Ændr det igen, så det springer lige tal over. **Brug, ret, lav selv** er en god vej: Begynd med kode, der virker, og ændr én ting ad gangen.
