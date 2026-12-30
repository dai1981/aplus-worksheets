## Trzej matematycy z Poznania
W grudniu 1932 roku Marian Rejewski odtworzył matematycznie wewnętrzne połączenia niemieckiej Enigmy. Z Jerzym Różyckim i Henrykiem Zygalskim odczytywał potem depesze, a w lipcu 1939 roku Polacy przekazali swoją wiedzę Francuzom i Brytyjczykom.
!pic pld-enigma wi,la | Wirniki zmieniają szyfr po każdej literze.
Wniosek jest aktualny do dziś: szyfr upada nie tylko od siły, lecz także od powtarzalnych zachowań ludzi, którzy go używają.

## Cezar przegrywa w minutę
Alfabet łaciński ma 26 liter, więc kluczy jest zaledwie 25. Wystarczy wypróbować wszystkie.
```py
tekst = "ZDZHO"
for k in range(1, 5):
    wynik = ""
    for z in tekst:
        wynik += chr((ord(z) - 65 - k) % 26 + 65)
    print(k, wynik)
---
1 YCYGN
2 XBXFM
3 WAWEL
4 VZVDK
```
Reszta z dzielenia przez 26 sprawia, że przed A pojawia się Z.

## Podstawienie też nie jest bezpieczne
Można każdej literze przypisać inną, dowolną. Kluczy jest wtedy astronomicznie dużo, a jednak szyfr pęka. Litery w języku mają swoje częstości: w polskim tekście najczęściej pojawiają się a, i, e oraz o. Najczęstszy znak szyfrogramu prawdopodobnie ukrywa jedną z nich.

## Jeden klucz czy dwa?
| | Symetryczne | Asymetryczne |
| Klucze | jeden wspólny | para |
| Szybkość | duża | mała |
| Kłopot | jak go przekazać? | czyj to klucz? |
| Przykład | AES | RSA |
Przeglądarka łączy oba: powolnym sposobem uzgadnia wspólny klucz, a potem szybko szyfruje nim całą stronę.

::: Kto może przeczytać?
? Marta wysyła wiadomość zaszyfrowaną kluczem publicznym Leona. Kto ją odczyta?
Klucz publiczny zna każdy, ale służy tu tylko do zamykania.
Do otwarcia potrzebny jest klucz prywatny.
= Tylko Leon. Nawet Marta już jej nie odszyfruje.
:::

## Podpis odwraca role
Leon podpisuje dokument swoim kluczem prywatnym, a każdy sprawdza podpis kluczem publicznym. Jeśli po podpisaniu ktoś zmieni choćby przecinek, kontrola się nie powiedzie. Szyfrowanie chroni tajemnicę, podpis chroni prawdziwość.

## Skrót, czyli odcisk palca pliku
Funkcja skrótu zamienia dowolny plik na krótki ciąg znaków. W drugą stronę się nie da. Serwis przechowuje skrót hasła zamiast hasła. Jeśli strona potrafi przysłać ci twoje stare hasło e-mailem, robi coś źle.

## Szyfr na wycieczkę
Ustal z przyjacielem hasło, na przykład TATRY. Każda litera wyznacza przesunięcie kolejnej litery wiadomości. To szyfr Vigenère’a. Dlaczego liczenie najczęstszych liter już tak łatwo nie pomoże?
