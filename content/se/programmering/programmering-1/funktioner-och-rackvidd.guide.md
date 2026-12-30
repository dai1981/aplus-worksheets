## Varför ändrades inte variabeln?
```py
antal = 0
def klick():
    antal = 1

klick()
print(antal)
---
0
```
Raden antal = 1 skapar en ny lokal variabel som dör när funktionen är klar. Den yttre påverkas inte. Det är en trygghet: du kan använda vilka namn du vill i en funktion utan att råka förstöra något annat.

## Insyn ut men inte in
!pic sed-rackvidd gl,pa,lo,re | Inifrån syns det globala. Utifrån syns bara det som returneras.
Letar Python efter ett namn börjar den i funktionen, fortsätter med omgivande funktioner, sedan hela filen och till sist de inbyggda namnen.

| Läge | Får jag läsa? | Får jag tilldela? |
| lokal variabel, inne i funktionen | ja | ja |
| global variabel, inne i funktionen | ja | bara med global |
| lokal variabel, utanför | nej | nej |

## Returnera i stället för global
```py
def klick(antal):
    return antal + 1

antal = 0
antal = klick(antal)
antal = klick(antal)
print(antal)
---
2
```
Nu ser man på anropet vad som används och vad som ändras. Funktionen går dessutom att testa för sig.

## Fällan med listor som standardvärde
```py
def lagg_till(namn, lista=[]):
    lista.append(namn)
    return lista

print(lagg_till("Alva"))
print(lagg_till("Bo"))
---
['Alva']
['Alva', 'Bo']
```
Standardvärdet skapas en enda gång, när def körs. Skriv lista=None och skapa en ny lista inne i funktionen.

::: Vad skrivs ut?
? x = 5, def f(x): x = x + 2 och return x. Vad ger print(f(x), x)?
Inne i f är x en egen kopia av talet 5 som blir 7.
Utanför är x orört.
= 7 5
:::

## Flera värden tillbaka
return minst, storst skickar tillbaka en tupel. Du packar upp den med lagst, hogst = granser(tal). Ordningen måste stämma.

## En bra funktion i tre punkter
- Namnet säger vad den gör.
- Den gör en sak och är sällan längre än en skärm.
- En docstring i första raden berättar vad som ska in och vad som kommer ut.

## Övning: moms åt båda hållen
Skriv två funktioner: en som lägger på 25 procent moms och en som räknar ut priset utan moms från priset med moms. Testa att den ena upphäver den andra. Varför räcker det inte att dra av 25 procent?
