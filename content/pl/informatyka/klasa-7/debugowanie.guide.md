## Ćma w przekaźniku
W 1947 roku w komputerze Mark II znaleziono ćmę uwięzioną w przekaźniku i wklejono ją do dziennika. Słowo „bug”, po angielsku robak, było używane już wcześniej, ale ten zapis przeszedł do historii. Dziś szukanie usterek nazywamy debugowaniem.

## Trzy rodzaje kłopotów
| Rodzaj | Kiedy widać | Przykład |
| składnia | przed startem | brak dwukropka |
| wykonanie | w trakcie | dzielenie przez 0 |
| logika | wcale | + zamiast − |
Trzeci jest najgroźniejszy, bo komputer jest zadowolony. Tylko ty wiesz, że wynik miał być inny.

## Czytaj komunikat od dołu
Ostatnia linijka mówi, co się stało, a wyżej jest numer wiersza.

| Komunikat | Najczęściej znaczy |
| NameError | literówka w nazwie |
| TypeError | napis zamiast liczby |
| IndexError | za daleko na liście |
| ValueError | int("abc") |
Jeśli wskazany wiersz wygląda dobrze, sprawdź poprzedni. Brakujący nawias zwykle zauważa dopiero następna linijka.

## Średnia, która kłamie
```py n
oceny = [5, 4, 6]
suma = 0
for o in oceny:
    suma = o
print(suma / len(oceny))
---
2.0
```
Średnia piątki, czwórki i szóstki nie może wynosić 2. Prześledźmy:

| Okrążenie | o | suma |
| 1 | 5 | 5 |
| 2 | 4 | 4 |
| 3 | 6 | 6 |
Suma się podmienia, zamiast rosnąć. W wierszu 4 powinno być suma = suma + o i wtedy wyjdzie 5.0.

## Połowienie programu
Długi program sprawdzaj jak pękniętą rurę. Wypisz wartość w połowie. Dobra? Usterka jest niżej. Zła? Wyżej. Potem znowu w połowie pozostałej części.
!flow powtórz błąd ; zgadnij przyczynę ; zmień jedną rzecz ; sprawdź | Jedna zmiana naraz.

::: Jakie dane testowe?
? Program ma mówić, czy ktoś jest pełnoletni. Jakie trzy liczby sprawdzić przede wszystkim?
Najwięcej błędów kryje się przy granicy.
Granica to 18 lat.
= 17, 18 i 19. Warto dodać jeszcze 0 i −5, żeby zobaczyć, co zrobi z bzdurą.
:::

## Gumowa kaczka
Programiści stawiają na biurku kaczkę i tłumaczą jej kod linijka po linijce. Zwykle w pół zdania sami słyszą, co jest nie tak. Zadziała też młodsze rodzeństwo.

## Pojedynek na usterki
Weź swój działający program i zepsuj go w jednym miejscu, tak żeby nie było komunikatu o błędzie. Daj koledze. Zmierz, w ile minut go naprawi.
