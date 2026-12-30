## Kwadraty na bokach

Narysuj trójkąt prostokątny 3, 4, 5 i dorysuj kwadrat na każdym boku. Mają 9, 16 i 25 kratek. Dwa mniejsze razem to dokładnie największy.

!pyth 3 4 | 9 + 16 = 25

Twierdzenie mówi, że tak jest w **każdym** trójkącie prostokątnym. W żadnym innym nie.

## Znajdź najpierw c

Przeciwprostokątna leży naprzeciw kąta prostego. Zaznacz ją kolorem, zanim zapiszesz wzór. Od tego zależy, czy będziesz dodawać, czy odejmować.

| Szukam | Rachunek |
| najdłuższego boku | c² = a² + b² |
| boku przy kącie prostym | b² = c² − a² |

::: Drabina 6,5 m stoi 2,5 m od ściany. Jak wysoko sięga?
? Drabina to najdłuższy bok.
6,5² = 42,25
2,5² = 6,25
42,25 − 6,25 = 36
= 6 m
:::

## Dowód z czterech trójkątów

W kwadracie o boku a + b ułóż w rogach cztery jednakowe trójkąty. W środku zostaje kwadrat c². Przesuń trójkąty parami: teraz zostają kwadraty a² i b². Duży kwadrat i trójkąty są te same, więc pusta część też musi być równa. Stąd a² + b² = c².

## Gdy pierwiastek nie wychodzi

Boki 4 i 6: c² = 52, c = √52 = 2√13, czyli około 7,2. Na egzaminie zostaw postać dokładną, chyba że zadanie prosi o przybliżenie.

## Trójkąt ukryty w innej figurze

::: Trójkąt równoramienny: podstawa 10 cm, ramiona 13 cm. Pole?
? Wysokość dzieli podstawę na pół.
13² − 5² = 169 − 25 = 144
h = 12
10 · 12 : 2 = 60
= 60 cm²
:::

W rombie, trapezie i prostokącie szukaj tego samego: dorysuj wysokość lub przekątną.

## Sprawdzian kąta prostego

Twierdzenie działa też w drugą stronę. Boki 7, 24, 25: 49 + 576 = 625 = 25², więc kąt jest prosty. Boki 5, 6, 8: 25 + 36 = 61, a 8² = 64. Trójkąt nie jest prostokątny, a ponieważ 64 > 61, największy kąt jest rozwarty.

## Sznur murarza

Zawiąż na sznurku 13 węzłów w równych odstępach. Rozłóż go w trójkąt o bokach 3, 4 i 5 odcinków. Sprawdź nim, czy rogi klasy, boiska i ławki są proste. Tam, gdzie nie pasuje, zmierz trzeci bok i oblicz, jaki powinien być. Które kąty są najmniej dokładne?
