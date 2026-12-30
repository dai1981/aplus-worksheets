## Lista z numerami

Ciąg to lista, w której ważne jest miejsce. Numer n jest argumentem, wyraz a_n wartością. Wykres to osobne kropki, bez łączącej linii, bo nie istnieje wyraz numer 2,5.

!xy 7 1 1,1 2,3 3,5 4,7 | a_n = 2n − 1: cztery pierwsze wyrazy

## Dwa sposoby opisu

| Wzór ogólny | Wzór rekurencyjny |
| a_n = 3n + 2 | a_1 = 5, a_(n+1) = a_n + 3 |
| setny wyraz od razu | trzeba przejść wszystkie poprzednie |

Rekurencja mówi, jak zrobić krok. Tak działa saldo konta, populacja i pętla w programie.

## Czy ta liczba jest na liście

::: Czy 100 jest wyrazem ciągu a_n = n² − 2n + 20?
? Rozwiąż równanie i sprawdź numer.
n² − 2n − 80 = 0
n = 10 lub n = −8
= Tak, a_10 = 100
:::

Gdyby wyszło n = 7,3, odpowiedź brzmiałaby: nie. Numer musi być liczbą naturalną dodatnią.

## Ile jest wyrazów ujemnych

::: a_n = n² − 9n + 14
? Nierówność kwadratowa, potem same liczby naturalne.
(n − 2)(n − 7) < 0, więc 2 < n < 7
n = 3, 4, 5, 6
= cztery
:::

## Badanie monotoniczności

Policz różnicę a_(n+1) − a_n. Zastąp **każde** n przez n + 1, z nawiasem.

::: a_n = {2n//(n + 1)}
? Różnica dwóch kolejnych wyrazów.
{(2n + 2)//(n + 2)} − {2n//(n + 1)}
= {2//((n + 1)(n + 2))} > 0, ciąg jest rosnący
:::

Porównanie a_1 < a_2 < a_3 niczego nie dowodzi. Ciąg może zawrócić później: 10n − n² rośnie do n = 5, a potem maleje.

## Suma i wyrazy

Znając S_n, wyraz obliczysz jako S_n − S_(n−1). Dla S_n = n² + 3n mamy a_4 = 28 − 18 = 10. Pierwszy wyraz to po prostu S_1 = 4.

## Ciąg Fibonacciego

1, 1, 2, 3, 5, 8, 13… Każdy wyraz to suma dwóch poprzednich. Ilorazy kolejnych wyrazów zbliżają się do 1,618. Policz łuski szyszki po spiralach w obu kierunkach i porównaj z tymi liczbami.

## Dziesięć dni w liczbach

Zapisz przez dziesięć dni jakąś liczbę ze swojego życia: strony książki, kroki, minuty ćwiczeń. Czy potrafisz znaleźć wzór ogólny lub rekurencyjny, który choć w przybliżeniu ją opisuje? Przewidź dzień 11. i 30. Która prognoza jest wiarygodna?
