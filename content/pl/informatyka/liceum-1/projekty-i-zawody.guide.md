## Aplikacja na studniówkę
Czworo licealistów robi aplikację z planem studniówki. Po tygodniu Zosia i Igor odkrywają, że oboje zaprogramowali logowanie, a nikt nie zrobił listy gości. Problemem nie był kod, tylko to, że nikt nie zapisał, kto co robi.
!pic pld-tablica pe,re | Karteczki wędrują w prawo. Od razu widać, co utknęło.

## Rozbij na kawałki, które da się skończyć
„Zrobić aplikację” to nie zadanie. „Ekran z listą gości, sortowaną po nazwisku” już tak. Dobre zadanie:
- ma jednego właściciela
- da się skończyć w kilka dni
- wiadomo, po czym poznać, że jest gotowe

::: Kiedy koniec?
? Projekt grafiki trwa 3 dni. Po nim ruszają równolegle: programowanie (8 dni) i pisanie tekstów (4 dni). Testy zaczynają się po obu i trwają 2 dni. Ile trwa całość i co się stanie, gdy teksty spóźnią się o 3 dni?
Równoległa część trwa tyle, ile dłuższe zadanie: 8.
3 + 8 + 2 = 13.
Teksty zajmą 7 dni, czyli wciąż mniej niż 8.
= 13 dni i nic się nie zmieni. Spóźnienie programowania przesunęłoby wszystko.
:::
Ciąg zadań bez zapasu nazywa się **ścieżką krytyczną**.

## Git, czyli koniec z plikiem „wersja_ostateczna_2”
| Słowo | Znaczy |
| commit | zapisany krok z opisem |
| branch | osobna odnoga do prób |
| merge | połączenie odnóg |
| pull | pobranie zmian innych |
!pic pld-git co,me | Główna linia i odnoga, która do niej wraca.
Konflikt pojawia się, gdy dwie osoby zmieniły tę samą linijkę. Git nie zgaduje, kto ma rację, tylko prosi człowieka.

## Kaskada czy krótkie cykle?
Most najpierw projektuje się w całości, potem buduje. Aplikację można pokazywać co dwa tygodnie i zmieniać zdanie. W krótkich cyklach pomyłka kosztuje dwa tygodnie, a nie rok.

## Kto pracuje w informatyce?
| Zawód | Pytanie na co dzień |
| tester | jak to zepsuć? |
| projektant UX | czy babcia to zrozumie? |
| administrator | czy wszystko działa? |
| analityk danych | co z tego wynika? |
| programista | jak to zbudować? |
Nie każdy z nich pisze kod cały dzień. Każdy za to pisze wiadomości, które ktoś musi zrozumieć.

## Retrospektywa
Po najbliższym projekcie grupowym, nawet z historii, odpowiedzcie wspólnie na trzy pytania: co zatrzymujemy, co zmieniamy, czego próbujemy następnym razem? Zapiszcie po jednej rzeczy.
