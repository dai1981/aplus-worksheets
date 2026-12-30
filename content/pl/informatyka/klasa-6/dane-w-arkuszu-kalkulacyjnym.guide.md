## Sklepik liczy się sam
Skarbniczka klasy 6a liczyła utarg na kartce. Gdy okazało się, że bułka kosztowała 3 zł, a nie 2,50 zł, zaczynała od nowa. W arkuszu poprawiłaby jedną komórkę, a reszta zmieniłaby się sama.
!pic pld-arkusz bar,act | Pasek formuły pokazuje, co naprawdę jest w komórce; sama komórka pokazuje wynik.

## Adres jak w grze w statki
Najpierw litera kolumny, potem numer wiersza: B4. Pisząc formułę, podawaj **adresy**, a nie przepisane liczby.

| Wpis | Co się stanie po zmianie ceny? |
| =3*4 | nic, zawsze 12 |
| =B2*C2 | wynik zmieni się sam |
| B2*C2 | widać tylko napis |

## Dwukropek i średnik
**A1:A4** to cały zakres: A1, A2, A3 i A4. **A1;A4** to tylko dwie komórki. Jeden mały znak zmienia wynik.

::: Dwie sumy
? W komórkach A1, A2, A3 i A4 są liczby 5, 1, 1 i 7. Co pokaże =SUMA(A1:A4), a co =SUMA(A1;A4)?
Zakres: 5 + 1 + 1 + 7 = 14.
Dwie komórki: 5 + 7 = 12.
= 14 oraz 12.
:::

## Pusta komórka a zero
Średnia liczona jest tylko z komórek, w których jest liczba. Jeśli w dniu bez pomiaru wpiszesz 0, arkusz uzna, że było zero stopni, i obniży średnią. Brak danych zostaw pusty.

## Jaki wykres wybrać?
!graph 5 20 pn:12 wt:18 śr:9 czw:15 pt:20 | Sprzedane bułki. Kolumny dobrze pokazują, który dzień był najlepszy.
- kolumnowy: porównanie rzeczy
- liniowy: zmiana w czasie, na przykład wzrost fasoli
- kołowy: części jednej całości, najlepiej nie więcej niż pięć

## Gdy zamiast wyniku są krzaczki
| Komunikat | Najczęstsza przyczyna |
| ##### | kolumna jest za wąska |
| #DZIEL/0! | dzielisz przez pustą komórkę |
| #NAZWA? | literówka w nazwie funkcji |
Kliknij komórkę i przeczytaj pasek formuły, zanim cokolwiek skasujesz.

## Kieszonkowe pod kontrolą
Przez tydzień zapisuj wydatki: dzień, na co, ile. Dodaj sumę, średnią i największy wydatek. Potem zmień jedną kwotę i sprawdź, które komórki zareagowały.
