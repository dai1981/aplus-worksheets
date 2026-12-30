## Zgadnij liczbę od 1 do 1000
Kolega myśli o liczbie, a ty pytasz „większa czy mniejsza?”. Pytając po kolei o 1, 2, 3, możesz potrzebować prawie tysiąca pytań. Zaczynając od 500, wystarczy dziesięć. Sztuczka działa tylko dlatego, że liczby są ułożone.
!steps 1 ; 2 ; 4 ; 8 ; 16 | Czytaj od prawej: po każdym pytaniu zostaje połowa.

## Od 16 do miliona
| Elementów | Liniowo | Binarnie |
| 16 | 16 | 5 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |
Tysiąc razy więcej danych to dla metody binarnej tylko dziesięć pytań więcej.
```py
def szukaj(t, x):
    lewy, prawy = 0, len(t) - 1
    while lewy <= prawy:
        srodek = (lewy + prawy) // 2
        if t[srodek] == x:
            return srodek
        if t[srodek] < x:
            lewy = srodek + 1
        else:
            prawy = srodek - 1
    return -1

print(szukaj([3, 8, 12, 20, 31, 44], 31))
---
4
```

## Trzy sposoby na karty w dłoni
Większość ludzi układa karty **przez wstawianie**: bierze następną i wsuwa we właściwe miejsce. Szukając najmniejszej na całym stole, używasz **wybierania**. **Bąbelkowe** porównuje tylko sąsiadów.
!cells Start: 5 2 4 1 / Po_1: 2 4 1 5* / Po_2: 2 1 4* 5* / Po_3: 1 2* 4* 5* noidx | Sortowanie bąbelkowe: zielona część na końcu jest już gotowa.

::: Ile porównań?
? Sortujemy bąbelkowo 6 liczb i za każdym przejściem pomijamy gotowy koniec. Ile porównań wykonamy?
Pierwsze przejście: 5, potem 4, 3, 2 i 1.
5 + 4 + 3 + 2 + 1 = 15.
= 15, czyli 6 · 5 : 2.
:::

## Można przestać wcześniej
Jeśli podczas całego przejścia nie było ani jednej zamiany, lista jest gotowa. Dla danych prawie uporządkowanych taka poprawka skraca pracę do jednego lub dwóch przejść.

## Sortować czy nie?
Szukasz raz? Przejrzyj listę po kolei, bo samo sortowanie trwałoby dłużej. Szukasz tysiąc razy w tym samym spisie? Posortuj raz i korzystaj z połowienia. Uwaga: komputer sortuje teksty według kodów znaków, dlatego „Łódź” może wylądować za „Zamościem”.

## Zawody z talią
Ułóż dziesięć kart trzema metodami i licz porównania. Potem powtórz z talią prawie ułożoną. Która metoda zyskała najwięcej?
