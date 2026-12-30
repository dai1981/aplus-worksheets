## Dwa stosy sprawdzianów
Nauczycielka ma dwa stosy prac, każdy już ułożony alfabetycznie. Żeby zrobić z nich jeden, patrzy tylko na dwie wierzchnie kartki i zdejmuje wcześniejszą. Nie musi zaglądać głębiej. Na tym prostym ruchu stoi całe sortowanie przez scalanie.
```py
def scal(a, b):
    wynik = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            wynik.append(a[i])
            i += 1
        else:
            wynik.append(b[j])
            j += 1
    return wynik + a[i:] + b[j:]

def sortuj(t):
    if len(t) < 2:
        return t
    s = len(t) // 2
    return scal(sortuj(t[:s]), sortuj(t[s:]))

print(sortuj([8, 3, 5, 1, 9, 2]))
---
[1, 2, 3, 5, 8, 9]
```
Ostatnia linijka funkcji scal dokleja ogon: jeden ze stosów skończy się pierwszy.

## Skąd się bierze n log n?
!pic pld-scalanie de,re | Na każdym poziomie pracuje się na wszystkich elementach, a poziomów jest niewiele.
Dla 8 elementów są 3 poziomy scalania po najwyżej 8 ruchów. Dla 1024 poziomów jest 10. Bąbelkowe zrobi przy 1024 elementach ponad pół miliona porównań, scalanie około dziesięciu tysięcy.

## Szybkie: porządek od środka
Wybierz jedną osobę z grupy i poproś: niżsi na lewo, wyżsi na prawo. Ona stoi już na swoim miejscu na zawsze. Obie grupy zrobią u siebie to samo.

::: Jeden podział
? Lista [6, 2, 9, 4, 7], pivot to 6. Co będzie po pierwszym podziale?
Mniejsze od 6: 2 i 4.
Większe: 9 i 7.
= [2, 4] 6 [9, 7]. Szóstka trafiła na trzecie miejsce i tam zostanie.
:::

## Zły wybór i kolejka jednoosobowa
Gdy pivotem jest zawsze pierwszy element, a lista jest już posortowana, po jednej stronie nie ma nikogo. Zamiast dzielić na pół, odcinasz po jednej osobie i wychodzi O(n²). Losowy pivot lub element środkowy bardzo to utrudnia.

## Które wybrać?
| | Scalanie | Szybkie |
| Zwykle | n log n | n log n |
| Najgorzej | n log n | n² |
| Dodatkowa pamięć | tyle co dane | mała |
| Stabilne | tak | zwykle nie |
**Stabilne** znaczy, że równe elementy nie zamieniają się miejscami. Posortuj uczniów po nazwisku, a potem stabilnie po klasie, i w każdej klasie zostanie porządek alfabetyczny. Funkcja sorted w Pythonie jest stabilna.

## Dziel i zwyciężaj
Ta sama myśl działa poza sortowaniem: podziel, rozwiąż mniejsze, połącz. Wymyśl, jak w ten sposób znaleźć największą liczbę na liście. Ile porównań wykonasz dla ośmiu elementów? Czy to mniej niż zwykła pętla?
