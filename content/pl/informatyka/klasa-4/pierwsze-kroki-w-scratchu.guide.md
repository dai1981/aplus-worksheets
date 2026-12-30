## Kot, który przeszedł przez scenę
Otwórz Scratcha i spójrz na trzy miejsca: po lewej leżą bloki, pośrodku układasz skrypt, a po prawej jest scena z kotem. Samo leżenie bloku na środku jeszcze nic nie robi. Trzeba dać znak startu.
!pic pld-scena | Scena z osiami x i y. Punkt (0, 0) leży na środku.

## Najkrótszy działający program
```blocks
kiedy kliknięto zieloną flagę
przesuń o 50 kroków
powiedz Cześć!
| Trzy bloki zaczepione jeden pod drugim. Szczelina oznacza, że skrypt jest przerwany.
```
Bloki łączą się same, gdy zbliżysz jeden do drugiego. Jeśli kot nic nie mówi, przeciągnij skrypt: może ostatni blok został osobno.

## x w bok, y w górę
| Chcę, żeby duszek | Blok |
| przesunął się w prawo | zmień x o 10 |
| przesunął się w lewo | zmień x o −10 |
| podskoczył | zmień y o 10 |
| wrócił na środek | idź do x: 0 y: 0 |

::: Gdzie jest kot?
? Kot stoi w punkcie x = 20, y = 0. Skrypt: zmień x o −30, zmień y o 15. Gdzie skończy?
x: od 20 odejmujemy 30, zostaje −10.
y: 0 i 15 to 15.
= W punkcie x = −10, y = 15, czyli trochę na lewo i nad środkiem.
:::

## Zbyt szybko, żeby zobaczyć
Duszek przeskakuje z miejsca na miejsce, a miał biec? Komputer wykonał wszystko w ułamku sekundy. Dodaj czekanie i rób mniejsze kroki.
```blocks
kiedy kliknięto zieloną flagę
powtórz 10 razy
  przesuń o 10 kroków
  następny kostium
  zaczekaj 0.1 sekundy
| Zmiana kostiumu w pętli sprawia, że kot przebiera łapami.
```
Ułamek w Scratchu wpisuje się z kropką: 0.1, a nie z przecinkiem.

## Kwadrat z czterech ruchów
Po każdym boku duszek musi skręcić o kąt prosty. Cztery takie skręty to pełny obrót, więc na końcu patrzy tak samo jak na początku. To dobry sprawdzian, czy figura się domknęła.

## Kiedy coś nie działa
1. Czy na górze jest żółty blok startu?
2. Czy skrypt należy do właściwego duszka? Każdy ma własny.
3. Czy duszek nie wyszedł poza scenę? Pomoże blok „idź do x: 0 y: 0”.

## Zadanie na kwadrans
Zrób scenkę, w której dwa duszki rozmawiają. Drugi powinien zaczekać, aż pierwszy skończy mówić. Ile sekund musi trwać czekanie?
