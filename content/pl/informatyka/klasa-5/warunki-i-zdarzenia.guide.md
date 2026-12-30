## Bramka na lodowisku
Automat przy lodowisku sprawdza opaskę. Ważna? Wpuszcza. Nieważna? Piszczy. Nie robi obu rzeczy naraz i nigdy nie stoi bez decyzji. Tak samo działa blok „jeżeli … to … w przeciwnym razie”.
!tree Opaska_ważna?(otwórz,zapiszcz) yn | Jedno pytanie, dwie drogi.

## Znaki, które się mylą
Znak > lub < to dziób głodnego ptaka: otwiera się w stronę większej liczby. Kłopot sprawia dopiero równość.

| Warunek | wzrost 119 | wzrost 120 | wzrost 121 |
| wzrost > 120 | nie | nie | tak |
| wzrost < 120 | tak | nie | nie |
| wzrost = 120 | nie | tak | nie |
Na karuzeli napisano „od 120 cm”. W Scratchu nie ma jednego znaku „większe lub równe”, dlatego sprawdzaj wzrost > 119 albo połącz dwa warunki blokiem **lub**.

## Skrypt kasjera
```blocks
kiedy kliknięto zieloną flagę
zapytaj Ile masz lat? i czekaj
jeżeli odpowiedź < 13 to
  powiedz Bilet dziecięcy
w przeciwnym razie
  powiedz Bilet zwykły
| Przeczytaj go dla 12, 13 i 14 lat. Granica zawsze jest najciekawsza.
```

::: Trzy progi
? Gra daje medal: powyżej 50 punktów złoty, powyżej 20 srebrny, inaczej brązowy. Jaki medal dostanie gracz, który ma 50 punktów?
50 nie jest większe od 50, więc nie złoty.
50 jest większe od 20.
= Srebrny.
:::

## Kto uruchamia skrypt?
Zdarzenie to iskra. Bez niej skrypt czeka.
- flaga: początek gry
- klawisz: ruch gracza
- kliknięcie duszka: przycisk
- komunikat: jeden duszek woła drugiego
Jeden duszek może mieć kilka skryptów z różnymi zdarzeniami i wszystkie będą działały obok siebie.

## Warunek sprawdzony tylko raz
Częsta usterka w grach: „jeżeli dotyka krawędzi, to powiedz Au!” nie działa. Program sprawdził warunek w pierwszej chwili, gdy duszek był na środku, i skończył pracę. Trzeba pytać bez przerwy.
```blocks
kiedy kliknięto zieloną flagę
zawsze
  jeżeli dotyka krawędzi to
    powiedz Au!
| Pętla „zawsze” zadaje pytanie od nowa wiele razy na sekundę.
```

## Zbuduj quiz
Ułóż trzy pytania o swoim mieście. Za każdą dobrą odpowiedź duszek ma się cieszyć, a za złą podać właściwą. Sprawdź, co się dzieje, gdy ktoś wpisze odpowiedź małą literą.
