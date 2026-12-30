## Dlaczego nie jedna wielka tabela?
Liga szkolna trzyma w jednym arkuszu: zawodnik, klasa, wychowawca, telefon wychowawcy. Pani Lis zmienia numer i trzeba poprawić 28 wierszy. W 27 się udało. Teraz baza sama sobie przeczy. Rozwiązanie: zapisz każdy fakt raz.

## Dwie tabele i most
!pic pld-tabele pk,fk | Klucz obcy w jednej tabeli wskazuje klucz główny w drugiej.
| Klasa: id | nazwa | wychowawca |
| 1 | 3a | Lis |
| 2 | 3b | Wrona |
| 3 | 3c | Sowa |

| Uczen: id | imie | klasa_id |
| 10 | Ania | 1 |
| 11 | Bruno | 2 |
| 12 | Celina | 1 |

## JOIN dobiera pary
```sql
SELECT Uczen.imie, Klasa.wychowawca
FROM Uczen
JOIN Klasa ON Uczen.klasa_id = Klasa.id;
```
Wynik: Ania – Lis, Bruno – Wrona, Celina – Lis. Klasa 3c znika, bo nie ma w niej nikogo. Jeśli ma zostać z pustym polem, zacznij od tabeli Klasa i użyj LEFT JOIN.

::: Zapomniane ON
? Ile wierszy da połączenie 3 uczniów z 3 klasami bez żadnego warunku?
Każdy uczeń spotka się z każdą klasą.
3 · 3 = 9.
= 9 wierszy, z czego 6 to bzdury. Przy tysiącach rekordów taki błąd potrafi zawiesić bazę.
:::

## Grupowanie jak sortowanie prania
GROUP BY rozkłada wiersze na kupki, a funkcja patrzy na każdą osobno.
```sql
SELECT Klasa.nazwa, COUNT(*) AS ilu
FROM Uczen
JOIN Klasa ON Uczen.klasa_id = Klasa.id
GROUP BY Klasa.nazwa
HAVING COUNT(*) > 1;
```
Zostanie jeden wiersz: 3a, 2.

## WHERE czy HAVING?
| | WHERE | HAVING |
| Kiedy działa | przed grupowaniem | po nim |
| Patrzy na | pojedynczy wiersz | całą kupkę |
| Przykład | punkty > 50 | COUNT(*) > 1 |
W SELECT obok funkcji umieszczaj tylko te kolumny, które są w GROUP BY. Inaczej baza nie wie, czyje imię pokazać dla całej klasy.

## Wiele do wielu
Uczeń chodzi na kilka kółek, a na kółko chodzi wielu uczniów. Nie wpiszesz tego w jedną kolumnę. Potrzebna jest trzecia tabela, Zapis, z parą: uczen_id, kolko_id. Zapytanie ma wtedy dwa JOIN-y.

## Baza dopilnuje porządku
Gdy klasa_id jest kluczem obcym, baza nie pozwoli wpisać ucznia do klasy 99 ani usunąć klasy, w której ktoś jest. To pomoc, a nie złośliwość.

## Zaprojektuj wypożyczalnię kajaków
Jakie tabele są potrzebne, żeby zapisać klientów, kajaki i wypożyczenia? Narysuj klucze. Potem napisz zapytanie: który kajak wypożyczano najczęściej?
