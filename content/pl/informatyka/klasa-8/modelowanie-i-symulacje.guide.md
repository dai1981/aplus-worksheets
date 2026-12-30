## Ile kas otworzyć w sobotę?
Kierowniczka sklepu mogłaby co sobotę próbować inaczej i patrzeć, jak klienci się denerwują. Może też wpisać do komputera, jak często przychodzą ludzie i ile trwa obsługa, i rozegrać sto sobót w minutę. Nikt przy tym nie stoi w ogonku.

## Co zostawić w modelu?
| Element | W modelu kolejki |
| czas między klientami | tak |
| czas obsługi | tak |
| kolor koszyka | nie |
| klient wychodzi zdenerwowany | zależy od pytania |
!pic pld-symulacja pa,re | Od założeń, przez kroki, do porównania z rzeczywistością.
Model jest dobry nie wtedy, gdy zawiera wszystko, lecz gdy odpowiada na twoje pytanie.

## Dziesięć rzutów to za mało
```py
import random
random.seed(3)
for proby in (10, 100, 10000):
    orly = 0
    for i in range(proby):
        orly = orly + random.randint(0, 1)
    print(proby, abs(orly / proby - 0.5) < 0.02)
---
10 False
100 False
10000 True
```
Program pyta, czy częstość różni się od połowy o mniej niż dwie setne. Udaje się dopiero przy tysiącach prób. Seria pięciu orłów z rzędu nic nie znaczy: moneta nie pamięta, co było wcześniej.

::: Dwie kostki w grze
? W 360 rzutach dwiema kostkami siódemka wypadła 66 razy. Teoria mówi: 6 z 36 wyników daje siedem. Czy kostki są podejrzane?
Oczekujemy 360 · 6 : 36 = 60 siódemek.
Różnica to 6 na 360 rzutów.
= Nie, taka odchyłka jest zwyczajna.
:::

## Krok po kroku w czasie
Królików jest 20 i co miesiąc przybywa połowa. Następny stan liczysz z poprzedniego: 20, 30, 45. Po roku model pokaże ponad 2500 królików. W prawdziwym lesie zabraknie trawy i pojawi się lis. Model działa poprawnie, tylko założenie „zawsze połowa” przestało być prawdziwe.

## Losowość z komputera
Komputer nie rzuca kostką, tylko oblicza kolejne liczby ze wzoru. Podając **random.seed(3)**, za każdym razem otrzymasz ten sam ciąg. Przydaje się to do sprawdzania programu, ale haseł tak nie losuj.

## Prognoza to też symulacja
Meteorolodzy uruchamiają model wielokrotnie z odrobinę innym początkiem. „70% szans na deszcz” znaczy, że padało mniej więcej w siedmiu z dziesięciu takich przebiegów.

## Symulacja szkolnej szatni
Zmierz przez pięć minut, co ile sekund ktoś podchodzi do szatni i jak długo odbiera kurtkę. Zasymuluj to kostką na kartce. Czy druga osoba do pomocy skróci kolejkę o połowę?
