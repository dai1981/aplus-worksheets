## Zacznij od Ω

Najpierw opisz jeden wynik doświadczenia, potem policz wszystkie. Dla dwóch kostek wynik to para (a; b), więc |Ω| = 36. Wyniki muszą być jednakowo prawdopodobne. „Suma oczek” jako wynik się nie nadaje, bo suma 7 zdarza się częściej niż 2.

## Tabela dla dwóch kostek

::: Iloczyn oczek jest nieparzysty
? Obie liczby muszą być nieparzyste.
3 · 3 = 9
{9/36}
= {1/4}
:::

| Zdarzenie | Pary | P |
| suma co najmniej 10 | 6 | {1/6} |
| różne liczby oczek | 30 | {5/6} |
| pierwsza większa | 15 | {5/12} |

Trzeci wiersz bez wypisywania: 30 par o różnych oczkach dzieli się po połowie.

## Zdarzenie przeciwne

„Co najmniej jeden” to sygnał. Trzy rzuty kostką, co najmniej jedna szóstka: 1 − ({5/6})³ = 1 − {125/216} = {91/216}, około 42%. Nie {3/6}, choć tak podpowiada intuicja.

## Drzewo ze zmieniającymi się szansami

::: W urnie 4 białe i 6 czarnych. Losujemy dwie bez zwracania. Szansa na różne kolory?
? Dwie gałęzie: BC i CB.
{4/10} · {6/9} = {24/90}
{6/10} · {4/9} = {24/90}
razem {48/90}
= {8/15}
:::

!tree start(biała_4/10(biała_3/9,czarna_6/9),czarna_6/10(biała_4/9,czarna_5/9)) | Drugie losowanie zależy od pierwszego.

Wzdłuż gałęzi mnożysz, gałęzie dodajesz. Suma wszystkich czterech musi dać 1.

## Suma zdarzeń

Z liczb od 1 do 100 losujemy jedną. Podzielnych przez 4 jest 25, przez 6 jest 16, przez obie (czyli przez 12) 8. P = {(25 + 16 − 8)//100} = 0,33. Bez odejmowania ósemki policzysz niektóre dwa razy.

## Wartość oczekiwana

::: Los kosztuje 5 zł. Szansa 1 na 100 daje 200 zł, 1 na 20 daje 20 zł.
? Średnia wygrana na los.
200 · 0,01 + 20 · 0,05 = 3
3 − 5 = −2
= średnio tracisz 2 zł na losie
:::

Dodatnia nagroda główna nie czyni gry opłacalną.

## Test, który się myli

Chorobę ma 1 osoba na 1000. Test wykrywa każdą chorą, ale daje fałszywy alarm u 1% zdrowych. Na 1000 osób wynik dodatni dostanie 1 chora i około 10 zdrowych. Dodatni wynik oznacza więc chorobę tylko w około 9% przypadków. Dlatego lekarz zleca kolejne badania.

## Trzy drzwi

Zagrajcie 60 razy w grę: jeden kubek z trzech kryje monetę, wybieracie, prowadzący odsłania pusty z pozostałych. Połowę gier zostajecie, w połowie zmieniacie wybór. Porównajcie wyniki, a potem narysujcie drzewo i obliczcie obie szanse. Które wyjaśnienie najlepiej przekonało sceptyków?
