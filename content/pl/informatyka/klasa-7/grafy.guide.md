## Z Morskiego Oka na szlak
Turysta patrzy na mapę szlaków i pyta: czy muszę iść tą samą drogą z powrotem? Nie interesują go kolory skał ani kształt jezior. Potrzebuje tylko skrzyżowań i odcinków między nimi. To właśnie zostaje w grafie.
!pic pld-szlak wi,wa | Schroniska jako wierzchołki, szlaki jako krawędzie, minuty jako wagi.

## Co może być wierzchołkiem?
| Sytuacja | Wierzchołek | Krawędź |
| mapa kolejowa | stacja | tor |
| klasa | uczeń | znają się |
| plan sprzątania | czynność | musi być przed |
| turniej | drużyna | grały ze sobą |
W trzecim wierszu ważny jest kierunek, więc krawędzie to strzałki. Taki graf nazywamy skierowanym.

## Położenie na kartce nie ma znaczenia
Możesz przesunąć wierzchołki, a graf się nie zmieni, dopóki łączą się te same pary. Dwa rysunki porównuj, wypisując krawędzie, a nie na oko.
!net A=40,40 B=160,40 C=160,130 D=40,130 E=270,85 A-B B-C C-D A-D B-E C-E 320x170 | Krawędzie: A–B, B–C, C–D, A–D, B–E, C–E.

::: Suma stopni
? Jakie stopnie mają wierzchołki tego grafu i co wychodzi po ich dodaniu?
A: 2, B: 3, C: 3, D: 2, E: 2.
2 + 3 + 3 + 2 + 2 = 12.
Krawędzi jest 6, a każda ma dwa końce.
= Suma stopni to zawsze dwa razy liczba krawędzi.
:::
Dzięki temu w sekundę wykryjesz pomyłkę: suma nieparzysta jest niemożliwa.

## Rysowanie bez odrywania ołówka
Kopertę z trójkątnym daszkiem da się narysować jednym ruchem, ale trzeba dobrze zacząć. Reguła: spójny graf narysujesz jednym ruchem tylko wtedy, gdy najwyżej dwa wierzchołki mają nieparzysty stopień. Jeśli takie są, zacznij w jednym, a skończysz w drugim. W grafie z obrazka zaczynasz więc w B i kończysz w C.

## Fala na stawie
BFS działa jak kręgi po wrzuconym kamieniu: najpierw wszystko w odległości 1, potem 2, potem 3. Zapisuj odwiedzone wierzchołki w kolejce i wykreślaj z jej początku.

| Zdejmuję | Dopisuję | Kolejka |
| A | B, D | B, D |
| B | C, E | D, C, E |
| D | nic nowego | C, E |
| C | nic nowego | E |
Dlatego BFS znajduje drogę o najmniejszej liczbie krawędzi, choć niekoniecznie najkrótszą w minutach.

## Graf twojej drogi do szkoły
Zaznacz pięć skrzyżowań między domem a szkołą. Dopisz czas przejścia każdego odcinka. Znajdź najszybszą trasę i drugą najszybszą na wypadek remontu.
