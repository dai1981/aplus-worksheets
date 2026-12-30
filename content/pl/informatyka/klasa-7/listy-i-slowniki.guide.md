## Lista zakupów i książka telefoniczna
Na liście zakupów ważna jest kolejność alejek. W kontaktach nikt nie pamięta, że babcia jest siedemnasta; szukasz jej po imieniu. Python ma na to dwa różne pojemniki.

| | Lista | Słownik |
| Nawiasy | [ ] | &#123; &#125; |
| Szukasz po | numerze miejsca | kluczu |
| Dobra do | pomiarów po kolei | ceny do nazwy |

## Skąd to zero?
Indeks nie mówi „który z kolei”, tylko „ile kroków od początku”. Do pierwszego elementu nie robisz ani jednego kroku.
!cells Hel Jastarnia* Puck Reda Rumia | Pod polami stoją indeksy. Jastarnia jest druga, ale ma numer 1.
```py
przystanki = ["Hel", "Jastarnia", "Puck", "Reda", "Rumia"]
print(przystanki[0], przystanki[-1])
print(przystanki[1:3])
print(len(przystanki))
---
Hel Rumia
['Jastarnia', 'Puck']
5
```
Lista ma pięć elementów, ale przystanki[5] kończy się błędem IndexError. Ostatni numer to zawsze len − 1.

## Wycinek mierzy płoty, nie słupki
Zapis [1:3] tnie przed elementem 1 i przed elementem 3. Dostajesz 3 − 1 = 2 elementy.

## Co zmienia listę, a co nie?
```py
a = [7, 3, 5]
b = sorted(a)
print(a, b)
a.sort()
a.append(9)
print(a)
---
[7, 3, 5] [3, 5, 7]
[3, 5, 7, 9]
```
sorted zwraca nową, a sort przestawia tę samą. Dlatego wynik = a.sort() daje None: metoda zrobiła swoje i nic nie oddała.

## Dwie nazwy, jedna lista
```py
x = [1, 2]
y = x
y.append(3)
print(x)
---
[1, 2, 3]
```
Napis y = x nie robi kopii, tylko przykleja drugą etykietę do tego samego pudełka. Prawdziwą kopię tworzy y = x[:].

::: Głosy na patrona
? Słownik głosów na starcie jest pusty. Lista głosów: Skłodowska, Kopernik, Skłodowska. Jak go wypełnić?
Dla każdego nazwiska zwiększasz licznik o 1.
Gdy klucza jeszcze nie ma, zaczynasz od 0.
= Na końcu: Skłodowska 2, Kopernik 1.
:::
```py
glosy = ["Skłodowska", "Kopernik", "Skłodowska"]
wynik = {}
for g in glosy:
    wynik[g] = wynik.get(g, 0) + 1
print(wynik)
---
{'Skłodowska': 2, 'Kopernik': 1}
```

## Minisłownik gwary
Zrób słownik z pięcioma słowami, których używa twoja babcia, i ich znaczeniem. Program ma pytać o słowo, a gdy go nie zna, poprosić o dopisanie.
