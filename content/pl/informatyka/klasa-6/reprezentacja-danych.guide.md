## Osiem włączników w korytarzu
W korytarzu jest osiem włączników. Każdy ma tylko dwa stany, ale razem dają mnóstwo układów. Komputer w środku ma miliardy takich włączników i nic więcej. Reszta to umowa, co który układ znaczy.
!bits 01001011 | Nad każdym bitem jest jego wartość. Dodajesz tylko te, przy których stoi 1.

## Dlaczego się podwaja?
Jeden włącznik daje 2 układy. Drugi podwaja je do 4, trzeci do 8. Każdy nowy bit podwaja liczbę możliwości.

| Bity | Układów | Wystarczy na |
| 1 | 2 | tak lub nie |
| 3 | 8 | dni tygodnia |
| 5 | 32 | polski alfabet |
| 8 | 256 | jeden kolor składowy |
Alfabet polski ma 32 litery, więc 5 bitów pasuje idealnie, ale tylko dla małych liter.

::: Zamień 22 na bity
? Które wartości miejsc trzeba dodać, żeby dostać 22?
Największa mieszcząca się to 16, zostaje 6.
Ósemka się nie mieści, więc 0.
Potem 4, zostaje 2, i 2, zostaje 0.
= 16 + 4 + 2, czyli 10110.
:::
Szybki sprawdzian: liczba nieparzysta musi kończyć się jedynką, parzysta zerem.

## Ten sam bajt, trzy znaczenia
Układ 01000001 jako liczba to 65, jako znak ASCII litera A, a jako jasność piksela ciemna szarość. Bity niczego same nie znaczą. Dlatego plik z rozszerzeniem .jpg otwarty w edytorze tekstu wygląda jak krzaki.

## Obrazek w zerach i jedynkach
!pixel 0110110 1111111 1111111 0111110 0011100 0001000 | 1 to kolorowy kwadracik, 0 to biały. Siedem kolumn i sześć wierszy zajmuje 42 bity.
Kolorowy piksel potrzebuje trzech liczb: ile czerwieni, zieleni i błękitu, każda od 0 do 255. Czerwień i zieleń razem dają żółty. Trzy razy 255 to biel, bo miesza się światło, a nie farba.

## Polskie znaki
ASCII powstało dla angielskiego i nie zna ą ani ł. Dziś używa się Unicode, w którym zapisie UTF-8 litera **a** zajmuje jeden bajt, a **ą** dwa. Stąd czasem dziwne znaczki w starych plikach: ktoś odczytał bity według innej umowy.

## Tajna wiadomość
Niech A = 1, B = 2 i tak dalej. Zapisz swoje inicjały pięcioma bitami na literę. Podaj je koledze lampką: długi błysk to 1, krótki to 0.
