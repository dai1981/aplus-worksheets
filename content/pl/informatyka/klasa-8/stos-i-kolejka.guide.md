## Stołówka uczy informatyki
Czyste tace leżą jedna na drugiej: bierzesz tę, którą odłożono ostatnio. Ludzie czekają w ogonku: obiad dostaje ten, kto przyszedł pierwszy. W jednym pomieszczeniu są więc obie struktury.
!pic pld-stolowka bo,on | Po lewej stos tac, po prawej kolejka uczniów.

## Dwa słowa do zapamiętania
| | Stos | Kolejka |
| Zasada | ostatni wychodzi pierwszy | pierwszy wychodzi pierwszy |
| Skrót | LIFO | FIFO |
| Dokładanie | na wierzch | na koniec |
| Zabieranie | z wierzchu | z początku |

## Dlaczego „Cofnij” to stos?
Wpisałeś tytuł, pogrubiłeś go i zmieniłeś kolor. Naciskasz Ctrl+Z. Znika kolor, czyli ostatnia czynność. Gdyby to była kolejka, zniknąłby najpierw tytuł i nie byłoby czego pogrubiać.

## W Pythonie wystarczy lista
```py
stos = []
stos.append("tytuł")
stos.append("pogrubienie")
stos.append("kolor")
print(stos.pop())
print(stos)

from collections import deque
kolejka = deque(["Ala", "Bartek", "Celina"])
print(kolejka.popleft())
---
kolor
['tytuł', 'pogrubienie']
Ala
```
Do kolejki użyj deque. Zabieranie z początku zwykłej listy zmusza wszystkie pozostałe elementy do przesunięcia się o jedno miejsce.

::: Czy nawiasy się zgadzają?
? Sprawdź zapis ( [ ) ] za pomocą stosu.
Nawias otwierający kładziesz na stos: najpierw (, potem [.
Przychodzi zamykający ), a na wierzchu leży [.
Nie pasują do siebie.
= Zapis jest błędny, choć liczba nawiasów się zgadza.
:::
Dokładnie w ten sposób edytor kodu podkreśla zgubiony nawias.

## Pusty stos to też sytuacja
Zdejmowanie z pustego stosu kończy się błędem. Przed pop sprawdzaj, czy coś jeszcze zostało: if stos: …

## Kolejka, w której ktoś ma pierwszeństwo
Na szpitalnym oddziale ratunkowym nie decyduje kolejność przyjścia, tylko stan pacjenta. To **kolejka priorytetowa**. System operacyjny robi podobnie: ruch myszy obsługuje przed kopiowaniem plików.

## Odwróć zdanie
Zapisz każdą literę słowa na osobnej karteczce i kładź je na stosie. Potem zdejmuj i czytaj. Co otrzymasz ze słowa KAJAK, a co ze słowa KOT? Dlaczego?
