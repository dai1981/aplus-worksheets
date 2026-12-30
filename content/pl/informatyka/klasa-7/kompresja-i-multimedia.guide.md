## Zdjęcie, które nie chciało się wysłać
Zdjęcie z telefonu ma 12 milionów pikseli. Gdyby każdy zajął 24 bity, plik miałby 36 MB. Na karcie zajmuje około 4 MB. Gdzie podziała się reszta? Część nigdy nie była potrzebna, a część oko i tak by przeoczyło.

::: Policz surowy rozmiar
? Obraz ma 200 na 150 pikseli i 24 bity na piksel. Ile to kilobajtów (1 kB = 1000 B)?
200 · 150 = 30 000 pikseli.
24 bity to 3 bajty.
30 000 · 3 = 90 000 bajtów.
= 90 kB
:::

## Dwie szkoły odchudzania
| | Bezstratna | Stratna |
| Pomysł | zapisz krócej | wyrzuć niezauważalne |
| Po otwarciu | co do bitu to samo | prawie to samo |
| Formaty | PNG, ZIP, FLAC | JPG, MP3, MP4 |
| Dla czego | tekst, program, logo | zdjęcie, film |
Umowy z bankiem nikt nie skompresuje stratnie: zamiast 1000 zł mogłoby się pojawić „prawie 1000 zł”.

## RLE na szaliku
Szalik w paski opiszesz krótko: 6 białych, 6 czerwonych. Swetra w drobną kratkę już nie.
!pixel 0000000 0111110 0111110 0000000 | Wiersze: 7B, 1B5C1B, 1B5C1B, 7B.
Zapis BABABA zamieniony na 1B1A1B1A1B1A jest dwa razy **dłuższy**. Kompresja opłaca się tylko tam, gdzie coś się powtarza.

## Program, który pakuje
```py
def rle(s):
    wynik = ""
    ile = 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            ile = ile + 1
        else:
            wynik = wynik + str(ile) + s[i - 1]
            ile = 1
    return wynik

print(rle("BBBBCC"))
print(rle("ABC"))
---
4B2C
1A1B1C
```

## Zdjęcie zdjęcia zdjęcia
Każdy ponowny zapis do JPG traci kolejną odrobinę. Mem przesyłany setny raz ma już plamy wokół liter. Oryginał trzymaj osobno i zawsze z niego rób mniejsze kopie.

## Dźwięk w schodkach
Mikrofon mierzy falę wiele razy na sekundę. 44 100 pomiarów na sekundę to jakość płyty CD. Im rzadziej mierzysz i im mniej poziomów zapisujesz, tym mniejszy plik i tym bardziej głos przypomina stary telefon.

## Punkty zamiast pikseli
!pic pld-wektor ve,bp | Powiększony raster pokazuje kwadraty, wektor pozostaje gładki.
Grafika wektorowa nie pamięta kwadracików, tylko przepis: „koło o środku tutaj i takim promieniu”. Świetna do logo, bezradna wobec fotografii lasu.

## Eksperyment z folderem
Weź plik tekstowy, zdjęcie JPG i rysunek PNG. Spakuj każdy do ZIP i porównaj rozmiary. Który prawie nie zmalał? Dlaczego?
