## Bramka w metrze
Bramka ma dwa stany: zamknięta i otwarta. Bilet zmienia pierwszy w drugi. Przejście człowieka zmienia drugi w pierwszy. Pchanie zamkniętej nic nie daje. To pełny opis urządzenia i zarazem automat skończony.
| Stan | bilet | przejście |
| zamknięta | otwarta | zamknięta |
| otwarta | otwarta | zamknięta |
Tabela odpowiada na każde pytanie. Jeśli jakieś pole jest puste, projekt jest niedokończony.

## Czytanie słowa
Automat ma stany P i N. Zaczyna w P. Symbol 1 przełącza stan, a symbol 0 niczego nie zmienia. Akceptuje w P. Co on właściwie sprawdza?

::: Słowo 10110
? Czy automat je akceptuje?
Start: P.
1 → N, 0 → N, 1 → P, 1 → N, 0 → N.
Koniec w N, a akceptuje tylko P.
= Nie. Automat przyjmuje słowa z parzystą liczbą jedynek, a tu są trzy.
:::
Słowo puste kończy się od razu w P, więc jest akceptowane. Zero to też liczba parzysta.

## Automat w dziesięciu linijkach
```py
przejscia = {("P", "1"): "N", ("P", "0"): "P",
             ("N", "1"): "P", ("N", "0"): "N"}

def akceptuje(slowo):
    stan = "P"
    for znak in slowo:
        stan = przejscia[(stan, znak)]
    return stan == "P"

print(akceptuje("10110"), akceptuje("1001"))
---
False True
```

## Czego automat nie umie?
Ma tylko skończoną liczbę stanów, czyli skończoną pamięć. Nie sprawdzi, czy nawiasów otwierających jest tyle samo co zamykających, jeśli może ich być dowolnie wiele. Do tego potrzeba stosu. Świetnie natomiast sprawdza wzory: kod pocztowy 00-000, numer rejestracyjny, format daty.

## De Morgan w ochronie zabytków
Napis: „Zakaz wstępu z psem lub z lodami”. Wpuszczą tego, kto **nie** ma psa **i nie** ma lodów. Zaprzeczenie weszło do środka i zamieniło „lub” na „i”.
| p | q | NOT (p OR q) | (NOT p) AND (NOT q) |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 |
Dwie ostatnie kolumny są identyczne, więc prawo udowodniliśmy: innych przypadków nie ma.

## Implikacja, czyli obietnica
„Jeśli zdasz, dostaniesz rower”. Obietnica zostaje złamana tylko w jednym przypadku: zdałeś, a roweru nie ma. Kiedy nie zdałeś, nikt nie skłamał.

## Zaprojektuj automat do kawy
Przyjmuje monety 1 zł i 2 zł, kawa kosztuje 3 zł. Jakie stany są potrzebne? Co zrobić, gdy przy 2 zł ktoś wrzuci jeszcze 2 zł?
