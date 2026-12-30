## Od Enter do obrazka
Wpisujesz adres strony swojego miasta. W ciągu mrugnięcia oka przeglądarka pyta o adres IP, umawia się z serwerem, dostaje plik HTML, czyta go i prosi o kolejne rzeczy: style, zdjęcia, mapę. Jedna strona to często kilkadziesiąt osobnych próśb.
!pic pld-podroz dn,ca | Droga zapytania od telefonu do serwera za morzem.

## Czytanie adresu
!pic pld-adreswww | Protokół, domena i ścieżka.
Domenę czytaj od prawej: najpierw .pl, potem nazwa, na końcu ewentualne poddomeny. Dlatego **poczta.miasto.pl** należy do miasta, a **miasto.pl.poczta.example** do kogoś zupełnie innego.

## Trzy języki jednej strony
| Język | Odpowiada za | W teatrze |
| HTML | treść i jej budowę | scenariusz |
| CSS | wygląd | kostiumy i światło |
| JavaScript | reakcje na kliknięcia | aktorzy |
```html
<h1>Kino Plenerowe</h1>
<p>Seans o <b>21:30</b>.</p>
<a href="bilety.html">Kup bilet</a>
```
Prawie każdy znacznik ma parę: otwierający i zamykający z ukośnikiem. Zapomnij o zamknięciu pogrubienia, a pogrubi się reszta strony.

## Kody, które mówi serwer
| Kod | Znaczenie |
| 200 | proszę bardzo |
| 301 | strona się przeprowadziła |
| 404 | nie ma takiej podstrony |
| 500 | u mnie coś się zepsuło |
Przy 404 sprawdź literówkę w adresie. Przy 500 możesz tylko poczekać: usterka jest po tamtej stronie.

::: Ile waży strona?
? Strona ma 0,1 MB tekstu i 12 zdjęć po 0,4 MB. Łącze ma 40 Mb/s. Ile potrwa pobranie, jeśli nic nie przeszkadza?
12 · 0,4 = 4,8 MB, razem z tekstem 4,9 MB.
4,9 · 8 = 39,2 Mb.
39,2 : 40 = 0,98.
= Niecałą sekundę. Prawie wszystko to zdjęcia.
:::

## Dlaczego druga wizyta jest szybsza?
Przeglądarka odkłada pobrane obrazy do **pamięci podręcznej**. Gdy strona wygląda na starą mimo zmian, odśwież ją z klawiszami Ctrl+F5.

## Ciasteczka
Serwer nie pamięta, kto pytał przed chwilą. Dlatego daje przeglądarce karteczkę z numerem, a ona pokazuje ją przy następnej prośbie. Dzięki temu koszyk nie jest pusty. Inne ciasteczka śledzą cię dla reklam i na te możesz się nie zgodzić.

## Zajrzyj pod spód
Otwórz dowolną stronę i naciśnij Ctrl+U. Znajdź znacznik title, pierwszy nagłówek i jeden odnośnik. Potem zapisz własną stronę z trzech linijek i otwórz ją w przeglądarce.
