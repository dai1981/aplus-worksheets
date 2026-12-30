## Matrioszka
Otwierasz drewnianą lalkę, a w niej jest taka sama, tylko mniejsza. I znowu. Kończysz, gdy trafisz na lalkę, której nie da się otworzyć. Każda rekurencja ma te dwa elementy: mniejszą wersję tego samego i najmniejszą lalkę.

## Dwa pytania przed napisaniem funkcji
1. Dla jakich danych odpowiedź znam od razu?
2. Jak z gotowej odpowiedzi dla mniejszych danych zrobić odpowiedź dla większych?
```py
def suma(t):
    if t == []:
        return 0
    return t[0] + suma(t[1:])

print(suma([4, 1, 7]))
---
12
```
Suma pustej listy to 0: tyle wiem bez liczenia. Suma dłuższej to pierwszy element plus suma reszty.

## Droga w dół i droga w górę
!pic pld-wywolania da,pe | Wywołania układają się w stos. Górne kończy się pierwsze.
Najpierw funkcja tylko schodzi i odkłada niedokończone działania. Dopiero od przypadku bazowego zaczyna się liczenie.

| Schodzę | Wracam |
| silnia(4) czeka na silnię(3) | 4 · 6 = 24 |
| silnia(3) czeka na silnię(2) | 3 · 2 = 6 |
| silnia(2) czeka na silnię(1) | 2 · 1 = 2 |
| silnia(1) | 1 |

::: Co wypisze odliczanie?
? Funkcja wypisz(n) kończy się dla n = 0. W przeciwnym razie najpierw woła wypisz(n − 1), a dopiero potem drukuje n. Co zobaczysz po wypisz(3)?
Drukowanie jest po wywołaniu, więc trójka czeka.
Najpierw doczeka się jedynka.
= 1, 2, 3. Gdyby print stał przed wywołaniem, byłoby 3, 2, 1.
:::

## Kiedy się nie kończy
Funkcja n · silnia(n − 1) bez warunku zejdzie przez 0 do −1, −2 i dalej. Python po około tysiącu poziomów przerywa z komunikatem RecursionError. To samo zdarzy się, gdy warunek jest, ale dla liczby ujemnej nigdy go nie trafisz.

## Fibonacci liczy to samo sto razy
```py
ile = 0
def f(n):
    global ile
    ile = ile + 1
    if n <= 2:
        return 1
    return f(n - 1) + f(n - 2)

print(f(20), ile)
---
6765 13529
```
Dwudziesty wyraz wymagał ponad trzynastu tysięcy wywołań, bo te same wartości liczono wielokrotnie. Zwykła pętla potrzebuje osiemnastu kroków. Rekurencja bywa piękna, lecz nie zawsze szybka.

## Gdzie naprawdę pasuje?
Tam, gdzie dane same mają taką budowę: foldery w folderach, drzewo genealogiczne, labirynt, płatek śniegu.

## Rekurencja z kartki
Narysuj trójkąt, połącz środki boków i powtórz to samo w trzech narożnych trójkątach. Ile trójkątów narożnych będzie po trzecim kroku? Znajdź regułę.
