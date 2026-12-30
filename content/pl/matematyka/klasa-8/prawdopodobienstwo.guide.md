## Szansa zapisana liczbą

„Może się uda” to za mało. Prawdopodobieństwo mówi, jaką częścią wszystkich równych możliwości są te dobre. Od 0 (niemożliwe) do 1 (pewne).

::: W worku są 3 czerwone, 5 niebieskich i 4 zielone kule. Jaka szansa na niebieską?
? Najpierw policz wszystkie.
3 + 5 + 4 = 12
= {5/12}
:::

Kolory są trzy, ale szansa nie wynosi {1/3}. Kolory nie są jednakowo liczne, kule są.

## Co się nie stanie

Szansa, że kula **nie** jest niebieska, to 1 − {5/12} = {7/12}. Czasem łatwiej policzyć przeciwieństwo.

## Dwie kostki w tabeli

Pierwsza kostka ma 6 wyników i druga 6. Razem 6 · 6 = 36 par.

| Suma | Pary | Szansa |
| 2 | 1 | {1/36} |
| 7 | 6 | {6/36} = {1/6} |
| 11 | 2 | {2/36} = {1/18} |

Pary (5, 6) i (6, 5) liczymy osobno, bo kostki są różne, nawet gdy wyglądają tak samo.

## Drzewko i mnożenie możliwości

!tree start(orzeł(orzeł,reszka),reszka(orzeł,reszka)) | Dwa rzuty monetą: cztery równe drogi

Przy trzech rzutach dróg jest 2 · 2 · 2 = 8. Kod z czterech cyfr ma 10^4 = 10 000 możliwości. Jeśli cyfry nie mogą się powtarzać: 10 · 9 · 8 · 7 = 5040.

## Ze zwracaniem czy bez

::: Z 5 losów 2 wygrywają. Ciągniesz dwa po kolei. Jaka szansa na dwie wygrane?
? Po pierwszej wygranej zostają 4 losy i 1 wygrywający.
{2/5} · {1/4} = {2/20}
= {1/10}
:::

Gdyby pierwszy los wrócił do pudełka, szansa wynosiłaby {2/5} · {2/5} = {4/25}.

## Moneta nie ma pamięci

Pięć orłów z rzędu nie sprawia, że reszka „musi” wypaść. W szóstym rzucie szansa nadal wynosi {1/2}. Dopiero w bardzo wielu rzutach część orłów zbliża się do połowy.

## Uczciwa gra?

Rzucacie dwiema kostkami. Ty dostajesz punkt za sumę 6, 7 lub 8, kolega za każdą inną. Twoje pary: 5 + 6 + 5 = 16, jego 20. Trzy sumy przeciw ośmiu, a gra jest prawie wyrównana.

## Setka rzutów

Rzućcie pinezką 100 razy i zapiszcie, ile razy upadła ostrzem w górę. Tu nie da się policzyć szansy z góry, bo wyniki nie są jednakowo możliwe. Połączcie wyniki całej klasy. Jak zmienia się część „ostrzem w górę” po 10, 50, 100 i 500 rzutach?
