## Dlaczego 5 i 5 to 55?
Program zapytał o liczbę biletów dla rodziny i dla znajomych. Wpisano 5 i 5, a na ekranie pojawiło się 55. Komputer się nie pomylił: dostał dwa napisy i skleił je jak naklejki.
```py
# input: 5
# input: 5
a = input()
b = input()
print(a + b)
print(int(a) + int(b))
---
55
10
```

## Cztery typy na legitymacji
| Informacja | Typ | Przykład |
| imię | str | "Hania" |
| rok urodzenia | int | 2015 |
| średnia ocen | float | 4.75 |
| zniżka ważna? | bool | True |
Kod pocztowy 00-950 i numer telefonu to **str**, choć widać cyfry. Nikt ich nie dodaje, a zero na początku musi zostać.

## Kropka, nie przecinek
W zeszycie piszesz 4,75. Python rozumie przecinek jako oddzielenie dwóch rzeczy, dlatego w programie pisz 4.75. To samo dotyczy użytkownika: float("4,75") zakończy się błędem.

## Dzielenie na trzy sposoby
```py
print(17 / 5)
print(17 // 5)
print(17 % 5)
---
3.4
3
2
```
Pierwszy znak daje dokładny wynik, drugi mówi, ile pełnych piątek się zmieści, trzeci pokazuje resztę.

::: Minuty na godziny
? Film trwa 135 minut. Jak za pomocą // i % podać godziny i minuty?
135 // 60 daje 2, bo 2 · 60 = 120.
135 % 60 daje 15, bo tyle zostaje.
= 2 godziny i 15 minut.
:::

## Zmienna zapomina
Po linijce x = 8, a potem x = x + 1, w pudełku jest 9 i nie ma śladu po ósemce. Czytaj znak = od prawej: najpierw policz, potem włóż.

| Linijka | x | y |
| x = 4 | 4 | |
| y = x | 4 | 4 |
| x = 10 | 10 | 4 |
Zmienna y dostała kopię wartości, a nie sznurek do x. Dlatego nadal ma 4.

## Tekst też się mnoży
Mnożenie "ha" przez 3 daje hahaha. Za to "7" + 1 zatrzyma program, bo Python nie zgaduje, czy chcesz dodawać, czy sklejać. Zdecyduj: int("7") + 1 albo "7" + str(1).

## Kalkulator wycieczki
Napisz program, który pyta o liczbę uczniów i liczbę miejsc w busie. Ma podać, ile busów będzie pełnych i ilu uczniów zostanie. Sprawdź go dla 45 uczniów i busów na 8 osób.
