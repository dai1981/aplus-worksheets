## Przepis z miejscem na liczbę
W zeszycie kucharskim nie ma osobnych stron „naleśniki dla 3” i „naleśniki dla 5”. Jest jeden przepis i dopisek: pomnóż przez liczbę osób. Funkcja to taki przepis, a liczba osób to jej **parametr**.
```py
def maka(osoby):
    return 60 * osoby

print(maka(3))
print(maka(5))
---
180
300
```
!pic pld-funkcja par,ret | Od nazwy, przez parametry, do zwracanego wyniku.

## return daje, print pokazuje
Wyobraź sobie kasjera. Jeden mówi głośno „12 złotych”, drugi kładzie ci resztę na dłoni. Tylko z tą drugą możesz iść dalej.
```py
def glosno(x):
    print(x * 2)

def do_reki(x):
    return x * 2

a = glosno(4)
b = do_reki(4)
print(a, b)
---
8
None 8
```
Funkcja bez return oddaje None. Próba policzenia a + 1 zatrzymałaby program.

## Po return już nic się nie dzieje
Return kończy funkcję natychmiast, nawet w środku pętli. Bywa to wygodne: szukając pierwszej parzystej liczby, nie trzeba sprawdzać reszty listy.

::: Funkcja w funkcji
? Funkcja g(x) zwraca x − 3, a funkcja h(x) zwraca 4 · x. Ile to h(g(10)), a ile g(h(10))?
Zaczynamy od środka: g(10) = 7, więc h(7) = 28.
Druga: h(10) = 40, więc g(40) = 37.
= 28 oraz 37. Kolejność ma znaczenie.
:::

## Co dzieje się w środku, zostaje w środku
```py
cena = 100
def rabat(cena):
    cena = cena * 0.5
    return cena

print(rabat(80))
print(cena)
---
40.0
100
```
Zmienna cena wewnątrz funkcji to inna kartka niż cena na zewnątrz, choć ma tę samą nazwę.

## Gotowe narzędzia
| Moduł | Przykład | Wynik |
| math | math.sqrt(49) | 7.0 |
| random | random.randint(1, 6) | od 1 do 6 |
| statistics | statistics.mean([2, 4]) | 3 |
Własnego pliku nie nazywaj **random.py**: Python zaimportuje twój plik zamiast prawdziwego modułu.

## Kiedy wydzielić funkcję?
- wklejasz ten sam fragment trzeci raz
- fragment da się nazwać jednym czasownikiem
- chcesz go sprawdzić osobno
Nazwa **policz_rabat** mówi więcej niż **f2**.

## Zbuduj kantor
Napisz funkcję zlote(euro, kurs), która zwraca kwotę w złotych, i drugą, odwrotną. Sprawdź, czy po przeliczeniu w obie strony wracasz do tej samej liczby.
