## Automat, który nie widzi
Drzwi w galerii otwierają się, gdy podejdziesz. Nie wiedzą, kim jesteś ani czy chcesz wejść. Czujnik podaje jedną informację: coś się ruszyło. Reszta to kilka linijek programu.
!cycle zmierz ; porównaj ; zadziałaj ; zaczekaj | Pętla sterowania. Obraca się wiele razy na sekundę.

## Zmysły i mięśnie
| Człowiek | Robot |
| oko | czujnik światła, kamera |
| ucho | mikrofon |
| skóra | przycisk, termometr |
| mięsień | silnik, serwo |
| krzyk | brzęczyk |
Pierwsze cztery wiersze dzieli granica: do skóry włącznie są wejścia, od mięśnia zaczynają się wyjścia.

## Lampka, która miga jak szalona
Program: zapal, gdy jasność spadnie poniżej 100, zgaś, gdy jest co najmniej 100. O zmierzchu odczyty wahają się: 99, 101, 98, 102. Lampka mruga. Pomagają dwa progi.
```py
swieci = False
for jasnosc in [130, 95, 104, 98, 112, 125]:
    if jasnosc < 100:
        swieci = True
    elif jasnosc > 120:
        swieci = False
    print(jasnosc, swieci)
---
130 False
95 True
104 True
98 True
112 True
125 False
```
Między 100 a 120 nic się nie zmienia i światło jest spokojne.

::: Ile obrotów koła?
? Koło robota ma obwód 20 cm. Ma przejechać 1,5 m, a jeden obrót trwa pół sekundy. Jak długo włączyć silnik?
1,5 m to 150 cm.
150 : 20 = 7,5 obrotu.
7,5 · 0,5 = 3,75.
= 3,75 sekundy
:::
W praktyce wyjdzie trochę inaczej, bo koła się ślizgają, a bateria słabnie. Dlatego dobry robot mierzy drogę, zamiast ufać zegarkowi.

## Płytka micro:bit w pigułce
!pic pld-microbit led,pin | Ekran z 25 diod, dwa przyciski, złącza i czujniki ukryte w środku.
Ma termometr, czujnik światła, kompas i przyspieszeniomierz. Programujesz ją blokami albo w Pythonie, najpierw w symulatorze, a dopiero potem na prawdziwej płytce.

## Gdy robot się myli
- Sprawdź sam czujnik: wypisz jego odczyty.
- Sprawdź sam silnik: włącz go bez warunków.
- Dopiero potem połącz obie części.
Jeśli czujnik odległości pokazuje bzdury przy firance, to nie wina programu: miękki materiał słabo odbija ultradźwięki.

## Kto odpowiada?
Robot koszący trawnik nocą może zranić jeża. Konstruktor może dodać czujnik, a właściciel włączać go tylko w dzień. Przy każdej maszynie pytaj nie tylko „czy działa?”, ale też „komu może zaszkodzić?”.

## Projekt: podlewaczka
Zaprojektuj urządzenie, które podlewa bazylię podczas wakacji. Wypisz czujniki, elementy wykonawcze i dwa progi. Co się stanie, gdy skończy się woda w zbiorniku?
