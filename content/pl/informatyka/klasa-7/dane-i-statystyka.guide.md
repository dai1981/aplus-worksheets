## „Średnio każdy ma 90 złotych”
Pięć osób policzyło kieszonkowe: 40, 50, 50, 60 i 250 zł. Średnia to 90 zł, a jednak cztery z pięciu osób mają mniej. Nikt nie skłamał, tylko wybrano miarę, która źle opisuje tę grupę.

| Miara | Wynik | Co mówi |
| średnia | 90 | po równym podziale |
| mediana | 50 | osoba ze środka |
| dominanta | 50 | najczęstsza kwota |
| rozstęp | 210 | jak bardzo się różnią |

## Mediana, gdy liczb jest parzyście
::: Sześć pomiarów
? Temperatury o świcie: 3, −1, 4, 0, 2, 6. Ile wynosi mediana?
Rosnąco: −1, 0, 2, 3, 4, 6.
W środku stoją dwie liczby: 2 i 3.
Bierzemy ich średnią: (2 + 3) : 2 = 2,5.
= 2,5 stopnia
:::

## Dane trzeba najpierw umyć
W ankiecie o wzroście ktoś wpisał 1,62, ktoś 162 cm, a ktoś 16,2. Zanim cokolwiek policzysz, sprawdź:
- czy wszystkie wartości mają tę samą jednostkę
- czy nie ma wartości niemożliwych
- czy puste pole znaczy „brak”, a nie zero
- czy ktoś nie odpowiedział dwa razy
Popraw kopię danych, a oryginał zostaw nietknięty.

## Znak dolara przybija komórkę
W A1 stoi kurs euro, a w kolumnie B ceny. Formuła =B2*$A$1 skopiowana niżej da =B3*$A$1. Bez dolarów byłoby =B3*A2 i arkusz mnożyłby przez pustą komórkę. W wielu programach dolary wstawia klawisz F4.

## Wykres, który straszy
!graph 1 5 2025:3 2026:4 | Oś zaczyna się od zera: widać wzrost z 3 do 4.
Gdyby oś zaczynała się od 2,9, drugi słupek wyglądałby na jedenaście razy wyższy. Zanim uwierzysz w wykres, spójrz na najniższą liczbę na osi, na jednostkę i na lata, które ktoś pominął.

## Związek to jeszcze nie przyczyna
Latem rośnie sprzedaż lodów i liczba ukąszeń komarów. Lody nie przyciągają komarów. Obie rzeczy powoduje ciepło. Gdy dwie wielkości rosną razem, szukaj trzeciej.

## Python policzy to samo
```py
import statistics
kwoty = [40, 50, 50, 60, 250]
print(statistics.mean(kwoty))
print(statistics.median(kwoty))
---
90
50
```

## Badanie klasowe
Zapytaj piętnaście osób, ile minut jadą do szkoły. Podaj średnią, medianę i rozstęp. Potem dopisz jedną osobę, która dojeżdża 120 minut. Która miara zmieniła się najbardziej?
