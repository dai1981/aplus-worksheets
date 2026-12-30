## Program, który działał na lekcji
Szukasz powtórzeń na liście 100 nazwisk, porównując każde z każdym. Wynik pojawia się od razu. Ten sam program dostaje listę mieszkańców miasta, 100 000 osób, i nie kończy do wieczora. Kod się nie zmienił. Zmieniło się n.

## Policz porównania
| n | każdy z każdym | co przybywa |
| 100 | 4950 | ułamek sekundy |
| 1000 | 499 500 | wciąż chwila |
| 100 000 | około 5 miliardów | długa przerwa |
Dziesięć razy więcej danych to sto razy więcej pracy. Dlatego mówimy O(n²), pomijając połówki: interesuje nas kształt wzrostu, a nie dokładna liczba.

## Trzy krzywe na jednym rysunku
!fn 0 8 0 16 2 4 x*x x log(x)/log(2)@1:8 | Od góry: n², n i log₂ n. Im dalej w prawo, tym większa przepaść.

## Jak czytać złożoność z kodu?
- jedna pętla po danych: O(n)
- pętla w pętli, obie po danych: O(n²)
- dwie pętle jedna **po** drugiej: nadal O(n)
- za każdym krokiem zostaje połowa: O(log n)
- brak pętli: O(1)
```py
def operacje(n):
    ile = 0
    for i in range(n):
        for j in range(i + 1, n):
            ile += 1
    return ile

print(operacje(10), operacje(20), operacje(40))
---
45 190 780
```
Przy podwojeniu n wynik rośnie mniej więcej czterokrotnie: 45, 190, 780.

::: Prognoza czasu
? Program O(n²) przetwarza 2000 rekordów w 3 s. Ile zajmie mu 10 000 rekordów?
Danych jest 5 razy więcej.
Czas rośnie 5 · 5 = 25 razy.
25 · 3 = 75.
= Około 75 sekund.
:::

## Lepszy pomysł bije lepszy komputer
Najpierw posortuj nazwiska. Powtórzenia staną obok siebie i wystarczy jedno przejście. Albo wrzucaj nazwiska do zbioru i pytaj, czy już tam są. Dziesięciokrotnie szybszy procesor pozwoli algorytmowi O(n²) obsłużyć tylko około trzy razy więcej danych w tym samym czasie.

## Pamięć też kosztuje
Zbiór nazwisk przyspiesza pracę, ale zajmuje miejsce. Często płacimy pamięcią za czas. Która strona jest droższa, zależy od urządzenia: zegarek ma mało jednej i drugiej.

## Kiedy nie warto się przejmować?
Gdy danych jest zawsze dwadzieścia, prostszy kod wygrywa. Optymalizuj to, co zmierzyłeś, a nie to, co wydaje się wolne.

## Zmierz sam
Uruchom funkcję z trzema wartościami n i zmierz czas modułem time. Podziel kolejne wyniki. Czy iloraz pasuje do n, czy do n²?
