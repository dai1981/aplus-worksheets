## Szlaczek z zeszytu babci
Dawniej pierwszoklasiści wypełniali całe strony tym samym wzorkiem. Pętla robi dokładnie to samo, tylko się nie męczy. Najpierw znajdź kawałek, który się powtarza. Potem policz, ile razy.
!cells góra bok dół bok góra bok dół bok noidx | Powtarza się czwórka: góra, bok, dół, bok. Dwa razy.

## Co wchodzi do środka, a co zostaje?
Blok w środku pętli działa przy każdym okrążeniu. Blok pod pętlą działa raz, na końcu. Jedno przesunięcie w edytorze zmienia cały program.
```blocks
kiedy kliknięto zieloną flagę
powtórz 3 razy
  zagraj dźwięk Miau
powiedz Koniec
| Trzy miauknięcia i jedno pożegnanie. Gdyby „powiedz” było w środku, kot żegnałby się trzy razy.
```

## Wielokąty bez zgadywania
Rysując zamkniętą figurę, duszek wykonuje w sumie jeden pełny obrót. Dzielisz więc 360 stopni przez liczbę boków.

| Figura | Powtórzeń | Obrót |
| trójkąt | 3 | 120° |
| kwadrat | 4 | 90° |
| ośmiokąt | 8 | 45° |
| prawie koło | 36 | 10° |
Kąt w środku trójkąta ma 60°, ale duszek skręca na zewnątrz, dlatego potrzebuje aż 120°.

::: Jaka to figura?
? Skrypt: powtórz 5 razy, przesuń o 40 kroków, obróć się o 144 stopnie. Czy to pięciokąt?
Pięciokąt wymagałby obrotu 360 : 5 = 72 stopni.
Tutaj obrót jest dwa razy większy, więc razem są dwa pełne obroty.
= Nie, powstaje pięcioramienna gwiazda.
:::

## Pętla w pętli
Zegar też ma pętle: w każdej godzinie mija 60 minut, a w każdej minucie 60 sekund. Wewnętrzna pętla kończy wszystkie okrążenia, zanim zewnętrzna zrobi następny krok.
```blocks
kiedy kliknięto zieloną flagę
powtórz 6 razy
  powtórz 4 razy
    przesuń o 50 kroków
    obróć się w prawo o 90 stopni
  obróć się w prawo o 60 stopni
| Sześć kwadratów obróconych jak płatki kwiatu. „Przesuń” wykona się 24 razy.
```

## „Zawsze” nie ma końca
Pod pętlą **zawsze** nie da się nic doczepić, bo program nigdy tam nie dojdzie. Używaj jej do rzeczy, które trwają całą grę: ruchu chmur albo sprawdzania klawiszy.

## Kwiat według twojego pomysłu
Zmień w ostatnim skrypcie dwie liczby: 6 na 12 i 60 na 30. Co się stanie, gdy zmienisz tylko jedną z nich? Zanim klikniesz flagę, narysuj swoje przypuszczenie.
