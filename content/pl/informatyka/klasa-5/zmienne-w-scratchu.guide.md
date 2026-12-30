## Tablica wyników na boisku
Na szkolnym meczu ktoś przewraca kartki z cyframi. Tablica pamięta tylko aktualny wynik, a nie to, jak do niego doszło. Zmienna działa tak samo: nowa liczba zastępuje starą.
!draw 320 120 ; r 30 40 110 66 O K 2 ; t 85 30 "punkty" 15 ; t 85 82 "7" 26 ; r 180 40 110 66 G K 2 ; t 235 30 "życia" 15 ; t 235 82 "3" 26 | Każde pudełko ma nazwę i jedną wartość w środku.

## Ustaw czy zmień?
| Blok | Gdy w pudełku było 7 | Potem jest |
| ustaw punkty na 3 | wyrzuć 7, włóż 3 | 3 |
| zmień punkty o 3 | dołóż 3 | 10 |
| zmień punkty o −3 | zabierz 3 | 4 |
Zapamiętaj pytanie: **na ile?** to „ustaw”, **o ile?** to „zmień”.

## Drugi gracz zaczyna z cudzym wynikiem
Zmienna nie zeruje się sama po zatrzymaniu gry. Zuza zdobyła 40 punktów, oddała komputer bratu i on od razu miał 40. Pierwsze bloki każdej gry powinny więc przygotować wszystkie pudełka.
```blocks
kiedy kliknięto zieloną flagę
ustaw punkty na 0
ustaw życia na 3
powtórz 4 razy
  zmień punkty o 5
zmień życia o -1
| Porządek na początku, gra dopiero potem.
```

::: Prześledź skrypt
? Jakie wartości mają punkty i życia po wykonaniu tego skryptu?
Punkty zaczynają od 0 i cztery razy rosną o 5.
Życia zaczynają od 3 i raz maleją o 1.
= Punkty: 20, życia: 2.
:::

## Ślad na kartce
Gdy program robi coś innego, niż chcesz, narysuj tabelkę i po każdym okrążeniu zapisz wartość.

| Okrążenie | punkty |
| start | 0 |
| 1 | 5 |
| 2 | 10 |
| 3 | 15 |
| 4 | 20 |

## Nazwa, która coś mówi
Pudełko **a** po tygodniu nic ci nie powie. Pudełko **czas** lub **najlepszyWynik** zrozumie też kolega. W Scratchu zmienna może należeć do wszystkich duszków albo tylko do jednego; licznik całej gry zrób wspólny.

## Zamiana dwóch pudełek
W kubku A jest sok, w kubku B mleko. Jak je zamienić? Potrzebujesz trzeciego kubka. Ze zmiennymi jest identycznie: najpierw odłóż wartość A na bok, potem przepisz B do A, a na końcu odłożoną wartość do B.

## Licznik kliknięć
Zrób duszka, który po każdym kliknięciu powiększa zmienną o 1, a po dziesiątym mówi „Wystarczy!”. Potem dodaj odliczanie czasu od 30 do 0.
