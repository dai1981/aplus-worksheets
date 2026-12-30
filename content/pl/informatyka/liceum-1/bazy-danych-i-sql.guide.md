## Biblioteka szkolna bez bałaganu
Bibliotekarka prowadzi listę w zeszycie: „Nowak, Lalka, wtorek”. Który Nowak? Które wydanie? Czy już oddał? Baza danych zmusza do zadania tych pytań wcześniej, bo każda kolumna ma nazwę i typ, a każdy wiersz własny numer.

## Tabela, na której będziemy pracować
| id | imie | klasa | punkty |
| 1 | Ania | 1a | 92 |
| 2 | Bruno | 1b | 75 |
| 3 | Celina | 1a | 81 |
| 4 | Dawid | 1c | 75 |
Kolumna id jest kluczem głównym. Imię się do tego nie nadaje, bo w szkole może być pięć Ań. Punkty też nie: Bruno i Dawid mają tyle samo.

## Zapytanie czyta się inaczej, niż się pisze
Piszesz SELECT na początku, ale baza myśli w innej kolejności.
!flow FROM: skąd? ; WHERE: które? ; SELECT: co pokazać? ; ORDER BY: jak ułożyć? | Kolejność pracy bazy.
```sql
SELECT imie, punkty
FROM Uczen
WHERE punkty >= 75 AND klasa <> '1c'
ORDER BY punkty DESC;
```
Najpierw odpada Dawid (klasa 1c), potem zostają trzy osoby ułożone od 92 do 75. DESC to malejąco; bez niego dostaniesz kolejność rosnącą.

::: Przewidź wynik
? Co zwróci zapytanie SELECT COUNT(*) FROM Uczen WHERE klasa = ’1a’ OR punkty = 75?
Klasa 1a: Ania i Celina.
75 punktów: Bruno i Dawid.
Nikt nie spełnia obu warunków naraz, więc nic się nie dubluje.
= 4
:::

## LIKE i cudzysłowy
- **imie LIKE ’A%’** znajdzie imiona na literę A; znak procentu to dowolny ciąg.
- **klasa = ’1a’** wymaga apostrofów, bo to tekst.
- **punkty = 75** ich nie potrzebuje, bo to liczba.

## Puste pole to nie zero
Uczeń nieobecny na sprawdzianie ma w kolumnie punkty wartość NULL, czyli „nie wiadomo”. Warunek punkty = NULL nigdy nie zadziała. Pisze się punkty IS NULL. Średnia AVG takie pola pomija, co zwykle jest słuszne.

## Zmiana, której nie da się cofnąć
```sql
UPDATE Uczen SET punkty = 80 WHERE id = 2;
```
Bez WHERE każdy uczeń w szkole dostałby 80 punktów. Zanim uruchomisz UPDATE albo DELETE, wykonaj SELECT z tym samym warunkiem i zobacz, kogo dotyczy.

## Baza twojej kolekcji
Zaprojektuj tabelę płyt, gier lub roślin: pięć kolumn, typy i klucz. Zapisz na kartce trzy pytania po polsku i przetłumacz je na SQL.
