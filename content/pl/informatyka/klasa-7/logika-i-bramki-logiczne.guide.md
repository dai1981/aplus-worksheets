## Kiedy wolno wejść na basen?
Regulamin: „Wstęp ma osoba w czepku **i** z biletem **lub** karnetem”. Czy wystarczy sam karnet, bez czepka? Po polsku można się spierać. W logice stawiamy nawias i spór się kończy: czepek AND (bilet OR karnet).

## Trzy bramki na dzień dobry
!gate AND OR NOT | AND wymaga obu, OR zadowala się jednym, NOT mówi na przekór.
Pamiętaj, że potoczne „albo” bywa inne niż OR. „Zupa albo sałatka w cenie” znaczy: jedno z dwóch. To **XOR**.

| A | B | AND | XOR |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

## Światło na schodach
Dwa przełączniki, na dole i na górze, sterują jedną lampą. Zmiana któregokolwiek zawsze zmienia światło. Jeśli oba są w tym samym położeniu, ciemno; w różnych, jasno. Elektryk zbudował XOR, choć mógł nie znać tej nazwy.

::: Tabela z trzema wejściami
? Ile wierszy ma tabela dla wyrażenia czepek AND (bilet OR karnet) i w ilu z nich wejście jest dozwolone?
Trzy wejścia dają 2 · 2 · 2 = 8 wierszy.
Czepek musi mieć 1, zostają 4 wiersze.
Z nich odpada ten, w którym nie ma ani biletu, ani karnetu.
= 8 wierszy, dozwolone 3.
:::

## Python i jego skróty
```py
wiek = 15
bilet = False
karnet = True
print(wiek >= 13 and (bilet or karnet))
print(not bilet)
print(13 <= wiek < 18)
---
True
True
True
```
Ostatnia linijka działa jak zapis z matematyki. Za to **wiek == 13 or 14** jest pułapką: Python czyta to jako „wiek równa się 13 albo po prostu 14”, a 14 zawsze uważa za prawdę. Trzeba napisać wiek == 13 or wiek == 14.

## Kolejność bez nawiasów
Najpierw liczy się not, potem and, na końcu or. Tak jak mnożenie przed dodawaniem. Nawias nic nie kosztuje, a oszczędza czytającemu zagadki.

## Zaprzeczenie z regulaminu
„Nieprawda, że mam zeszyt i długopis” nie znaczy, że nie masz obu. Wystarczy, że brakuje jednego. Dlatego NOT (A AND B) to samo co (NOT A) OR (NOT B).

## Z bramek kalkulator
!pic pld-polsumator x,u | XOR podaje cyfrę wyniku, AND przeniesienie.
Dodając 1 i 1 dwójkowo, zapisujesz 0 i przenosisz 1. Dokładnie to robi ten układ z dwóch bramek. Procesor ma ich miliony.

## Alarm w twoim pokoju
Zaprojektuj alarm: ma dzwonić, gdy jest włączony i ktoś otworzy drzwi lub okno. Zapisz wyrażenie, narysuj bramki i zrób tabelę dla trzech wejść.
