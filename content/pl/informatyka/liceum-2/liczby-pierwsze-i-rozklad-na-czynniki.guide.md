## Po co komu liczby pierwsze?
Pomnożyć dwie duże liczby pierwsze potrafi każdy telefon. Odgadnąć z samego iloczynu, które to były, przy kilkuset cyfrach nie potrafi dziś żaden zwykły komputer w rozsądnym czasie. Na tej nierówności opiera się RSA.

## Dlaczego wystarczy pierwiastek?
Dzielniki chodzą parami: dla 36 to 1 i 36, 2 i 18, 3 i 12, 4 i 9, 6 i 6. W każdej parze jeden jest nie większy niż 6. Jeśli do 6 nic nie znalazłeś, to po drugiej stronie też nic nie ma.
```py
def pierwsza(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

print(pierwsza(97), pierwsza(91), pierwsza(1))
---
True False False
```
Warunek d · d ≤ n jest lepszy niż pierwiastek: liczy się dokładnie, bez ułamków. Zamień ≤ na < i 49 zostanie uznane za pierwszą.

## Sito na dwudziestu pięciu
!cells 2* 3* 4 5* 6 7* 8 9 10 / 11* 12 13* 14 15 16 17* 18 19* / 20 21 22 23* 24 25 noidx | Zielone przetrwały. Po skreśleniu wielokrotności 2, 3 i 5 nie zostaje nic do roboty.
Skreślanie wielokrotności piątki zaczynasz od 25. Liczby 10, 15 i 20 zniknęły wcześniej przy dwójce i trójce. Sito jest najlepsze, gdy potrzebujesz **wszystkich** liczb pierwszych do n; do sprawdzenia jednej szkoda pamięci.

::: Pułapka podchwytliwych
? Czy 221 jest liczbą pierwszą?
15 · 15 = 225, więc sprawdzamy dzielniki do 14.
2, 3, 5, 7 i 11 nie dzielą.
13 · 17 = 221.
= Nie. Odpowiedź kryła się przy ostatnim dzielniku.
:::

## Rozkład
```py
def rozklad(n):
    wynik = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            wynik.append(d)
            n //= d
        d += 1
    if n > 1:
        wynik.append(n)
    return wynik

print(rozklad(360), rozklad(77))
---
[2, 2, 2, 3, 3, 5] [7, 11]
```
Ostatni warunek łapie duży czynnik, który pozostał. Bez niego z 77 wyszłaby sama siódemka. Nie trzeba też sprawdzać, czy d jest pierwsze: czwórka nic już nie znajdzie, bo dwójki zostały wydzielone.

## Ile dzielników?
360 = 2³ · 3² · 5¹. Do każdego dzielnika bierzesz od 0 do 3 dwójek, od 0 do 2 trójek i od 0 do 1 piątek: 4 · 3 · 2 = 24.

## Zagadki do sprawdzenia programem
Wypisz pary liczb pierwszych różniących się o 2, na przykład 11 i 13, mniejsze niż 200. Czy każdą parzystą liczbę od 4 do 100 da się zapisać jako sumę dwóch liczb pierwszych? Nikt dotąd nie udowodnił, że zawsze.
