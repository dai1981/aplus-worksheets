## Baner na dzień otwarty
Drukarnia prosi o baner 2 na 1 metr. Masz logo szkoły ze strony internetowej, 300 pikseli szerokości. Na ekranie jest śliczne, na płocie zobaczysz klocki wielkości paznokcia. Gdyby logo było w SVG, nikt by nie zauważył powiększenia.
!pic pld-wektor ve,bp | Raster powiększa kwadraty, wektor rysuje kształt od nowa.

## Rozdzielczość to gęstość
Do oglądania z bliska drukuje się zwykle w 300 punktach na cal, a na baner oglądany z ulicy wystarczy znacznie mniej.

::: Czy zdjęcie wystarczy na plakat?
? Zdjęcie ma 3000 na 2000 pikseli. Jaki największy wydruk zrobisz przy 300 dpi? Cal to 2,54 cm.
3000 : 300 = 10 cali, czyli 25,4 cm.
2000 : 300 to około 6,7 cala, czyli mniej więcej 17 cm.
= Około 25 na 17 cm, trochę mniej niż kartka A4.
:::

## Głębia kolorów
| Bity | Kolorów | Gdzie |
| 1 | 2 | kod QR |
| 8 | 256 | GIF |
| 24 | około 16,8 mln | zdjęcia |
| 32 | jak wyżej + przezroczystość | PNG |

## Światło i farba
Ekran świeci: czerwony, zielony i niebieski dodane razem dają biel. To RGB. Druk pochłania światło: cyjan, magenta i żółty razem ciemnieją, a czerń dokłada osobna farba. To CMYK. Jaskrawa zieleń z monitora na papierze zawsze będzie spokojniejsza.
!draw 340 150 ; r 0 0 340 150 #222222 #222222 1 ; o 60 60 38 #e53935 ; o 170 60 38 #43a047 ; o 280 60 38 #1e88e5 ; t 60 128 "R" 18 #ffffff ; t 170 128 "G" 18 #ffffff ; t 280 128 "B" 18 #ffffff | Trzy światła piksela. Świecą wszystkie: biel. Żadne: czerń.

## Który format?
- zdjęcie z wycieczki: JPG
- zrzut ekranu z tekstem: PNG, bo JPG rozmyje litery
- logo i schemat: SVG
- krótka animacja: GIF albo film MP4
Plik roboczy z warstwami trzymaj osobno. Spłaszczonego obrazu nie rozbierzesz z powrotem.

## Dźwięk w liczbach
Minuta nagrania stereo w jakości CD: 44 100 próbek · 16 bitów · 2 kanały · 60 s. To 84 672 000 bitów, około 10,6 MB. MP3 zmniejsza to mniej więcej dziesięciokrotnie, odrzucając dźwięki, które ucho i tak by przeoczyło.

## Film to też oszczędzanie
Kolejne klatki wywiadu różnią się głównie ustami. Kodek zapisuje co pewien czas całą klatkę, a pomiędzy nimi tylko zmiany. Konfetti jest dla niego koszmarem, bo zmienia się wszystko naraz.

## Trzy zapisy jednego pliku
Zapisz to samo zdjęcie jako PNG, JPG z jakością 90 i JPG z jakością 20. Porównaj rozmiary, a potem powiększ krawędź dachu na tle nieba. Od jakiej jakości zaczynasz widzieć brudne plamki?
