## Licznik, który przekręcił się do tyłu
Wyobraź sobie licznik kilometrów z trzema kółkami. Stoi na 000, a ty cofasz o jeden. Pojawia się 999. Umówmy się, że 999 znaczy −1, a 998 znaczy −2. Dodaj 5 i 998, a otrzymasz 1003, z czego zostaje 003. I rzeczywiście: 5 − 2 = 3. Komputer robi to samo, tylko dwójkowo.

## Wagi z jednym minusem
| Bit | 7 | 6–1 | 0 |
| Waga | −128 | 64, 32, …, 2 | 1 |
Jeśli najstarszy bit to 1, liczba jest ujemna, bo pozostałe wagi dają razem tylko 127. Stąd zakres od −128 do 127: zero zabiera jedno miejsce po stronie nieujemnych.

::: Zapisz −20 na ośmiu bitach
? Jak wygląda −20 w kodzie U2?
20 to 00010100.
Zamieniamy zera i jedynki: 11101011.
Dodajemy 1: 11101100.
Sprawdzenie: −128 + 64 + 32 + 8 + 4 = −20.
= 11101100
:::
Szybszy sposób: od prawej przepisz wszystko do pierwszej jedynki włącznie, a resztę odwróć.

## Dlaczego właśnie tak?
Ponieważ odejmowania w ogóle nie trzeba budować. Procesor ma sumator i negację, a a − b liczy jako a + (−b). Jest też tylko jedno zero. W pomyśle „pierwszy bit to znak” byłyby dwa: plus zero i minus zero.

## Dodawanie pod kreską
| Przeniesienia | 1 1 1 |
| 27 | 0001 1011 |
| 14 | 0000 1110 |
| Suma 41 | 0010 1001 |
Kolumna 1 + 1 + 1 daje 1 i przeniesienie 1. To ta sama zasada co w zeszycie, tylko „pełna dziesiątka” zaczyna się od dwóch.

## Przepełnienie ma prosty objaw
```py
def na_u2(x):
    x = x % 256
    if x > 127:
        x = x - 256
    return x

print(na_u2(100 + 50))
print(na_u2(-100 - 50))
print(na_u2(100 - 50))
---
-106
106
50
```
Dodałeś dwie dodatnie, a wyszła ujemna? Zabrakło bitów. Przy różnych znakach przepełnienie nie grozi. Python sam wydłuża liczby, lecz w C++ czy Javie typ ma stały rozmiar.

## A ułamki?
Liczba 0,1 ma w układzie dwójkowym nieskończone rozwinięcie, tak jak 1/3 w dziesiętnym. Dlatego w Pythonie **0.1 + 0.2 == 0.3** daje False. Kwoty przechowuj w groszach jako liczby całkowite.

## Kartka z wahadłem
Wypisz wszystkie szesnaście liczb czterobitowych w U2, od −8 do 7, na obwodzie koła. Idąc o jeden w prawo, dodajesz 1. Gdzie jest miejsce, w którym koło „skacze”?
