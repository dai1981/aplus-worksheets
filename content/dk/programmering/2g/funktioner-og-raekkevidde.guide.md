## Fire rum
Python leder efter et navn i en fast rækkefølge: **l**okalt, **o**mgivende, **g**lobalt og til sidst de indbyggede. Den første, den finder, vinder.
```py
x = 5
def f():
    x = 9
    return x

print(f(), x)
---
9 5
```
Der findes to forskellige x. Tildelingen laver et nyt *lokalt*, som forsvinder, når f er færdig.
## Den mystiske fejl
```py norun
total = 0
def tilføj(n):
    total = total + n
```
Det giver UnboundLocalError. Fordi der *tildeles* til total et sted i funktionen, er navnet lokalt i hele funktionen, og så har det ingen værdi endnu. Løsningen er sjældent `global`. Send værdien ind, og returnér den nye.
## Kan ændres, og kan ikke
```py
def føj(l): l.append(4)
def læg(n): n = n + 4

a, b = [1], 1
føj(a); læg(b)
print(a, b)
---
[1, 4] 1
```
Listen blev ændret *udefra set*, tallet blev ikke. Funktionen fik en henvisning til selve listen. Det er en **bivirkning**, og den skal fremgå af navnet eller undgås.
| Ren funktion | Funktion med bivirkning |
| samme input giver samme output | kan afhænge af alt muligt |
| let at teste | kræver opsætning |
## Standardværdien, der husker
`def f(x, l=[])` laver listen *én* gang. Kalder du f tre gange, ligger der tre ting i den. Skriv `l=None`, og lav listen inde i funktionen.
## Levetid
Et lokalt navn fødes ved kaldet og dør ved return. Kalder du funktionen ti gange, fødes og dør det ti gange. Skal noget *huskes* mellem kaldene, hører det hjemme i en liste, du sender med, eller i et objekt. Tegn en kasse for hvert kald, og streg den over, når funktionen er færdig. Tegningen forklarer næsten alle fejl med rækkevidde.
## Lav god dokumentation
Første linje i funktionen kan være en tekst i tre anførselstegn. Skriv, hvad den får, hvad den giver, og hvad der sker ved forkert input. Kan du ikke skrive det kort, gør funktionen for meget.
