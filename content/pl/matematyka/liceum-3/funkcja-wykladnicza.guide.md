## Kiedy zmiana jest razy, a nie plus

Bakterie dzielą się co 20 minut, więc ich liczba mnoży się przez 2. Funkcja liniowa dodaje tyle samo w każdym kroku, wykładnicza mnoży przez tyle samo.

!fn -3 4 -1 9 1 2 2**x 0.5**x .,0,1 | 2^x rośnie, (0,5)^x maleje, oba wykresy przechodzą przez (0; 1).

Zwróć uwagę: (0,5)^x = 2^(−x). Jeden wykres to lustrzane odbicie drugiego względem osi OY.

## Czego wykres nie robi

- Nie przecina osi OX. Wartości są dodatnie, choć mogą być dowolnie małe.
- Nie zawraca. Dla a > 1 stale rośnie, dla 0 < a < 1 stale maleje.
- Podstawa a = 1 daje stałą, dlatego ją wykluczamy.

## Równania: jedna podstawa

::: 9^(x − 1) = 27^x
? Zamień obie strony na potęgi trójki.
3^(2x − 2) = 3^(3x)
2x − 2 = 3x
= x = −2
:::

Jeśli podstaw nie da się ujednolicić, na przykład 2^x = 5, z pomocą przychodzi logarytm: x = log_2 5, około 2,32.

## Nierówności i kierunek

Dla podstawy większej od 1 znak zostaje, dla mniejszej się odwraca. ({1/2})^x > {1/8} oznacza x < 3, bo funkcja maleje.

## Okres połowicznego rozpadu

::: Lek ma okres półtrwania 6 godzin. Dawka 200 mg. Ile zostaje po dobie?
? Doba to cztery okresy.
200 · ({1/2})^4 = 200 : 16
= 12,5 mg
:::

Ogólnie m(t) = m_0 · ({1/2})^(t/T), gdzie T to okres połowicznego zaniku. To opis matematyczny; o dawkach zawsze decyduje lekarz i ulotka.

## Wyznaczanie wzoru z danych

Miasto miało 40 000 mieszkańców, po 2 latach 44 100. Mnożnik: a² = 1,1025, więc a = 1,05. Wzrost wynosi 5% rocznie, a nie 10,25% : 2.

## Przekształcenia

y = 2^(x − 1) + 3 to wykres 2^x przesunięty o [1; 3]. Asymptotą jest teraz y = 3, a zbiorem wartości (3; +∞).

## Dlaczego model kiedyś się psuje

Rzęsa wodna podwaja powierzchnię co dobę i pokrywa staw w 30 dni. Połowę stawu zajmowała 29. dnia, a 25. dnia niewiele ponad 3%. Potem kończy się miejsce i wzrost hamuje. Żaden wzrost wykładniczy nie trwa w przyrodzie bez końca.

## Stygnąca herbata

Mierz co 5 minut temperaturę herbaty i odejmuj temperaturę pokoju. Zapisz ilorazy kolejnych różnic. Jeśli są podobne, masz funkcję wykładniczą. Znajdź wzór i przewidź temperaturę po godzinie. Powtórz z kubkiem przykrytym talerzykiem i porównaj podstawy.
