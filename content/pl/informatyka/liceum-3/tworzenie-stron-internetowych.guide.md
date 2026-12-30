## Strona schroniska dla psów
Wolontariusze potrzebują strony: lista psów, zdjęcia, numer telefonu. Najgorzej zacząć od koloru tła. Najpierw kartka i pytanie: kto tu wejdzie i czego będzie szukał? Odpowiedź: rodzina z telefonem w ręku, która chce zobaczyć psa i zadzwonić.

## Najpierw treść
```html
<h1>Schronisko Azyl</h1>
<h2>Szukają domu</h2>
<ul>
  <li class="pies">Bruno, 3 lata</li>
  <li class="pies">Figa, 7 lat</li>
</ul>
<img src="figa.jpg" alt="Ruda suczka z oklapniętym uchem">
<a href="tel:+48000000000">Zadzwoń</a>
```
Nagłówki tworzą spis treści: h2 leży pod h1, niezależnie od rozmiaru liter. Atrybut **alt** przeczyta osobie niewidomej czytnik ekranu. Zobaczą go też ci, u których obraz się nie wczytał.

## Potem wygląd
```css
.pies { padding: 12px; }
#telefon { color: navy; }
h2 { margin-top: 24px; }
```
| Selektor | Trafia w |
| h2 | każdy taki znacznik |
| .pies | wszystkie z tą klasą |
| #telefon | jeden element |
Gdy reguły się kłócą, wygrywa bardziej szczegółowa, a przy remisie późniejsza.

## Pudełko w pudełku
!pic pld-pudelko ma,pa | Od środka: treść, padding, ramka, margines.

::: Ile miejsca zajmie?
? Element ma szerokość 200 px, padding 10 px, ramkę 2 px i margines 15 px z każdej strony. Ile szerokości zajmie na stronie?
Dodatki z jednej strony: 10 + 2 + 15 = 27.
Z dwóch stron: 54.
= 254 px. Z ustawieniem box-sizing: border-box padding i ramka mieszczą się w tych 200 i wychodzi 230 px.
:::

## Jedna strona, różne ekrany
Podawaj szerokości w procentach i ustaw obrazom **max-width: 100%**. Dla szerokich ekranów dodaj regułę @media. Sprawdzaj w przeglądarce klawiszem F12, w widoku telefonu, a na końcu na prawdziwym telefonie.

## Czytelność ma liczby
Jasnoszary tekst na białym tle wygląda modnie i męczy oczy. Zalecany kontrast zwykłego tekstu to co najmniej 4,5 : 1; internetowe kalkulatory policzą go z dwóch kolorów. Nie przekazuj też informacji samym kolorem: „zajęty” napisz słowem.

## Z dysku do świata
1. Plik startowy nazwij index.html.
2. Nazwy plików pisz małymi literami, bez spacji i polskich znaków.
3. Zmniejsz zdjęcia, zanim je wyślesz.
4. Wykup lub pożycz domenę i hosting i włącz HTTPS.
Obrazek działał u ciebie, a w sieci nie? Najczęściej Figa.JPG to dla serwera co innego niż figa.jpg.

## Test na babci
Poproś osobę, która nie zna twojej strony, żeby znalazła numer telefonu. Nie podpowiadaj. Zmierz czas i zapisz, gdzie się zawahała. To najtańsze badanie na świecie.
