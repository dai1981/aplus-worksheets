## Kobyła ma mały bok
Przeczytaj to od tyłu. Zgadza się? Dla komputera nie: wielka litera i spacje psują wynik. Najpierw trzeba tekst przygotować.
```py
def palindrom(tekst):
    czysty = ""
    for z in tekst.lower():
        if z.isalpha():
            czysty += z
    return czysty == czysty[::-1]

print(palindrom("Kobyła ma mały bok"))
print("Kobyła ma mały bok" == "Kobyła ma mały bok"[::-1])
---
True
False
```

## Linijka z dwiema podziałkami
!cells K R A K Ó W | Indeksy pod spodem biegną od 0 do 5. Od końca liczysz −1, −2, −3.
| Zapis | Wynik | Czytaj |
| s[0] | K | pierwszy |
| s[-1] | W | ostatni |
| s[2:] | AKÓW | od trzeciego |
| s[:2] | KR | dwa pierwsze |
| s[::2] | KAÓ | co drugi |

## Napisu nie da się poprawić ołówkiem
Instrukcja s[0] = "B" kończy się błędem. Napisy są niezmienne; tworzysz nowy: "B" + s[1:]. Z tego samego powodu s.upper() nic nie zmienia w s, dopóki nie napiszesz s = s.upper().

::: Anagram czy nie?
? Czy „kot” i „tok” oraz „kotek” i „tokek” są anagramami? Sprawdź metodą sortowania.
kot → k, o, t. tok → k, o, t.
kotek → e, k, k, o, t. tokek → e, k, k, o, t.
= Tak w obu parach. Nie pytamy, czy słowo istnieje, tylko czy ma te same litery.
:::
Porównanie zbiorów liter by nie wystarczyło: „kra” i „karka” mają ten sam zbiór.

## Kody znaków i polskie litery
```py
print(ord("A"), chr(66))
print(ord("Ł") > ord("Z"))
print(sorted(["Łódź", "Zamość", "Lublin"]))
---
65 B
True
['Lublin', 'Zamość', 'Łódź']
```
W Unicode Ł ma numer większy niż Z, dlatego Łódź trafia na koniec. Do polskiego porządku trzeba specjalnych narzędzi.

## Rozetnij i sklej
**"5;7;9".split(";")** daje listę napisów, a nie liczb; każdy trzeba zamienić przez int. W drugą stronę **"-".join(["22", "10"])** skleja 22-10. Pliki z danymi czyta się prawie zawsze tą parą.

## Szukanie wzorca
Ile razy „ana” występuje w „banana”? Metoda count odpowie 1, bo nie liczy zachodzących na siebie. Sprawdzając każdą pozycję osobno, znajdziesz 2. Przed zliczaniem ustal, o co właściwie pytasz.

## Cenzor imion
Napisz program, który w zdaniu zamienia każde imię z listy na pierwszą literę z kropką. Co zrobi ze słowem „Majami”, gdy na liście jest „Maja”? Jak to naprawić?
