## Czytaj cyfry jak kasjer
Ktoś dyktuje ci liczbę: trzy… pięć… osiem. Po pierwszej cyfrze myślisz 3. Po drugiej nie dodajesz 5, tylko robisz z trójki trzydziestkę i dopiero dodajesz: 35. Potem 358. Schemat Hornera znasz więc od przedszkola.

## Jedna pętla, dowolna podstawa
```py
def wartosc(napis, p):
    cyfry = "0123456789ABCDEF"
    w = 0
    for z in napis:
        w = w * p + cyfry.index(z)
    return w

print(wartosc("1011", 2), wartosc("2F", 16), wartosc("47", 8))
---
11 47 39
```
Nie musisz znać długości napisu ani liczyć potęg.

## W drugą stronę: resztki od dołu
::: Zapisz 45 w systemie trójkowym
? Dziel i notuj reszty.
45 : 3 = 15 r. 0
15 : 3 = 5 r. 0
5 : 3 = 1 r. 2
1 : 3 = 0 r. 1
= 1200, bo reszty czytamy od ostatniej. Sprawdzenie: 27 + 2 · 9 = 45.
:::
Pierwsza reszta mówi o jednościach, dlatego trafia na koniec.

## Szesnastkowy, czyli skrót dwójkowego
Cztery bity to dokładnie jedna cyfra szesnastkowa. Dziel od prawej i zamieniaj czwórkami.
| Czwórka bitów | Cyfra |
| 1001 | 9 |
| 1010 | A |
| 1100 | C |
| 1111 | F |
Kolor #C8102E w arkuszu stylów to trzy bajty: C8 czerwieni, 10 zieleni i 2E niebieskiego. Dla ósemkowego grupuj po trzy.

## Oszczędność na wielomianach
Wielomian 2x³ − 5x² + 4x − 7 dla x = 3. Zapisz go tak: ((2x − 5)x + 4)x − 7.
| Współczynnik | Rachunek | w |
| 2 | start | 2 |
| −5 | 2 · 3 − 5 | 1 |
| 4 | 1 · 3 + 4 | 7 |
| −7 | 7 · 3 − 7 | 14 |
Trzy mnożenia zamiast sześciu. Gdy brakuje jakiejś potęgi, wpisz współczynnik 0; pominięcie go przesuwa całą resztę.

## Rozpoznaj niemożliwe
- 1021 nie jest liczbą dwójkową, bo ma dwójkę.
- 78 nie jest liczbą ósemkową, bo ósemki tam nie ma.
- 101 istnieje w każdym systemie, ale za każdym razem znaczy co innego: 5 w dwójkowym, 10 w trójkowym, 257 w szesnastkowym.

## Liczenie na palcach do tysiąca
Każdy palec to bit: zgięty 0, wyprostowany 1. Dwie dłonie dają 1024 liczby. Pokaż w ten sposób swój rok urodzenia z ostatnich dwóch cyfr i poproś kogoś, żeby odczytał go schematem Hornera.
