## Gissa talet
Tänk på ett tal mellan 1 och 100. Får jag bara veta ”högre” eller ”lägre” klarar jag det på högst sju gissningar. Hemligheten är att alltid gissa mitt i det som är kvar.

| Gissning | Högst så många kvar efteråt |
| 1 | 50 |
| 2 | 25 |
| 3 | 12 |
| 4 | 6 |
| 5 | 3 |
| 6 | 1 |
Den sjunde gissningen är alltså säker.

## Så skrivs det
```py
def sok(t, x):
    lag, hog = 0, len(t) - 1
    while lag <= hog:
        mitt = (lag + hog) // 2
        if t[mitt] == x:
            return mitt
        if t[mitt] < x:
            lag = mitt + 1
        else:
            hog = mitt - 1
    return -1

print(sok([3, 8, 12, 19, 27, 31, 44], 31))
print(sok([3, 8, 12, 19, 27, 31, 44], 10))
---
5
-1
```
Skriver du lag = mitt utan + 1 kan loopen fastna för alltid när två element är kvar.

## Fyra sätt att sortera en korthand
| Metod | Som om du … | Värsta fall |
| bubbel | byter grannar tills allt är lugnt | n² |
| urval | letar upp det minsta om och om igen | n² |
| insättning | tar upp ett kort i taget på handen | n² |
| sammanslagning | delar i högar och väver ihop dem | n · log n |
Insättning är vad de flesta gör med riktiga kort. Den är dessutom mycket snabb när korten nästan redan ligger rätt.

## Följ en bubbla
!cells Start: 5 2 9 1 noidx / Varv_1: 2 5 1 9* noidx / Varv_2: 2 1 5* 9* noidx / Varv_3: 1 2* 5* 9* noidx | De gröna står säkert på rätt plats.

::: Räkna jämförelser
? Hur många jämförelser gör bubbelsortering med 5 element om den kör alla varv?
4 + 3 + 2 + 1 = 10
= Tio. Med 50 element blir det 1 225.
:::

## Lönar det sig att sortera först?
Ska du söka en enda gång i en rörig lista är linjär sökning bäst. Ska du söka tusen gånger betalar sig sorteringen snabbt. Kontakterna i mobilen är sorterade av just det skälet.

## Tävla mot varandra
Blanda tio lappar med tal. En person sorterar med urval och en med insättning, och en tredje räknar jämförelser och flyttningar. Vem vinner? Upprepa med lappar som nästan är sorterade.
