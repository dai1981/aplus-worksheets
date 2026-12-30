## Kanapka dla kosmity
Wyobraź sobie kosmitę, który robi dokładnie to, co powiesz. Mówisz: „posmaruj chleb masłem”. Kosmita bierze cały bochenek i pociera nim o kostkę masła. Polecenie było niejasne. Komputer zachowuje się tak samo jak on.
!flow odkrój kromkę ; weź nóż ; nabierz masła ; rozsmaruj | Teraz każdy krok mówi, co i czym zrobić.

## Dobry krok, zły krok
| Niejasno | Jasno |
| dodaj trochę soli | dodaj jedną szczyptę soli |
| idź kawałek | zrób pięć kroków |
| gotuj, aż będzie dobre | gotuj 8 minut |

## Czy kolejność zawsze ma znaczenie?
Skarpetki muszą być przed butami. Ale czapkę możesz włożyć przed szalikiem albo po nim, bo wynik będzie ten sam. Przy każdym algorytmie zapytaj: co się zepsuje, gdy zamienię te dwa kroki?

## Idź na miejscu robota
Najwięcej pomyłek bierze się stąd, że patrzymy na kartkę z góry, a robot patrzy przed siebie. Połóż na planszy gumkę z narysowaną strzałką i obracaj ją palcem.
!robot 5 4 1,4,U F2 TR F3 TL F1 | Naprzód 2, w prawo, naprzód 3, w lewo, naprzód 1.

::: Krok po kroku
? Robot stoi w (0, 0) i patrzy na północ. Dostaje: naprzód, naprzód, w prawo, naprzód. Gdzie skończy?
Dwa razy naprzód na północ: (0, 2).
Obrót: patrzy na wschód, miejsce bez zmian.
Naprzód na wschód: (1, 2).
= Stoi w (1, 2) i patrzy na wschód.
:::

## Cztery obroty i nic
Jeśli powiesz robotowi cztery razy „w prawo”, wróci do punktu wyjścia i będzie patrzył tak jak na początku. Trzy razy „w prawo” to to samo co raz „w lewo”. Sprawdź to na sobie, stojąc pośrodku pokoju.

## Pytania w algorytmie
Czasem następny krok zależy od odpowiedzi.
!tree Czy_pada?(parasol,Czy_jest_zimno?(czapka,sama_bluza)) yn | Co wziąć, wychodząc do szkoły?
Obie strony każdego pytania muszą dokądś prowadzić. Inaczej wykonawca stanie i nie będzie wiedział, co dalej.

## Kosmita w twojej kuchni
Zapisz instrukcję robienia herbaty. Niech ktoś z rodziny wykona ją dosłownie, bez domyślania się. Dopisz każdy krok, którego zabrakło. Uwaga na wrzątek: ten krok wykonuje dorosły.
