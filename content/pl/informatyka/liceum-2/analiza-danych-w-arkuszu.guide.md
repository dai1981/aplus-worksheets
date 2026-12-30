## Kawiarenka zadaje pytania
Uczniowska kawiarenka zapisuje każdą sprzedaż: data, produkt, liczba, cena. Po miesiącu jest 900 wierszy. Nikt tego nie przeczyta. Zacznij nie od wykresu, lecz od pytania: „Co sprzedaje się w piątki?”.

## Jeden wiersz, jedno zdarzenie
| data | produkt | liczba | cena |
| 2.03 | drożdżówka | 2 | 4,50 |
| 2.03 | herbata | 1 | 3,00 |
| 3.03 | drożdżówka | 1 | 4,50 |
Bez scalonych komórek, bez pustych wierszy, bez „razem” w środku. Dopiero z takiej tabeli tabela przestawna zrobi, co zechcesz.

## Formuły z warunkiem
- =LICZ.JEŻELI(B2:B4;"herbata") liczy wiersze, wynik 1
- =SUMA.JEŻELI(B2:B4;"drożdżówka";C2:C4) sumuje sztuki, wynik 3
- =JEŻELI(C2>1;"dużo";"mało") wybiera napis
W polskim arkuszu argumenty dzieli średnik, bo przecinek jest zajęty przez ułamki.

::: Adres w dwóch kierunkach
? W kolumnie A od A2 są ceny, a w wierszu 1 od B1 rabaty. Formuła w B2 ma mnożyć cenę przez rabat i dać się skopiować w prawo i w dół. Gdzie postawić dolary?
Cena jest zawsze w kolumnie A, ale w różnych wierszach: $A2.
Rabat jest zawsze w wierszu 1, ale w różnych kolumnach: B$1.
= Mnożysz $A2 przez B$1.
:::
Dolar stoi przed tym, co ma się nie ruszać.

## Tabela przestawna bez strachu
Przeciągasz pole „produkt” do wierszy, „dzień tygodnia” do kolumn, a „liczba” do wartości. Po trzech ruchach masz odpowiedź na pytanie z początku. Zmieniłeś dane? Odśwież, bo sama się nie przeliczy.

## Dobierz wykres do pytania
| Pytanie | Wykres |
| jak zmieniało się w czasie? | liniowy |
| co jest większe? | kolumnowy |
| jaka część całości? | kołowy, do 5 kawałków |
| czy jedno zależy od drugiego? | punktowy |
!graph 20 100 pn:45 wt:50 śr:48 czw:60 pt:95 | Drożdżówki w tygodniu. Piątek widać bez liczenia.

## Wartość, która nie pasuje
W kolumnie „liczba” stoi 200. Literówka czy zamówienie na wycieczkę? Nie usuwaj z automatu. Sprawdź u źródła, a w opisie napisz, co zrobiłeś.

## Zdanie zamiast wykresu
Weź dane pogodowe ze swojej okolicy z jednego miesiąca. Zrób jeden wykres i napisz pod nim jedno zdanie wniosku z liczbą. Poproś kogoś, żeby zakrył zdanie i sam odczytał wniosek z wykresu.
