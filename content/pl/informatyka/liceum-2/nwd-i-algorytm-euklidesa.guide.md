## Kafelki bez cięcia
Podłoga ma 231 na 84 cm. Jaki największy kwadratowy kafelek pokryje ją bez docinania? Bok musi dzielić obie liczby, więc szukasz NWD. Euklides robił to dosłownie: odkładał największy kwadrat, a z resztą postępował tak samo.
!draw 340 150 ; r 20 20 84 84 S G 2 ; r 104 20 84 84 S G 2 ; r 188 20 63 63 O G 2 ; r 188 83 21 21 C G 2 ; r 209 83 21 21 C G 2 ; r 230 83 21 21 C G 2 ; t 62 66 "84" 15 ; t 146 66 "84" 15 ; t 219 56 "63" 15 ; t 285 98 "21" 15 | Dwa kwadraty 84, jeden 63, trzy po 21. Najmniejszy pasuje wszędzie.

::: Ta sama podłoga w liczbach
? Oblicz NWD(231, 84).
231 = 2 · 84 + 63.
84 = 1 · 63 + 21.
63 = 3 · 21 + 0.
= 21. Ilorazy 2, 1, 3 to liczby kwadratów na rysunku.
:::

## Dlaczego wolno wziąć resztę?
Jeśli d dzieli a i b, to dzieli też a − b, a więc każdą resztę. W drugą stronę tak samo. Pary (a, b) i (b, a mod b) mają zatem dokładnie te same wspólne dzielniki. Także największy.

## Odejmowanie kontra reszta
```py
def nwd_minus(a, b):
    kroki = 0
    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
        kroki += 1
    return a, kroki

def nwd_mod(a, b):
    kroki = 0
    while b != 0:
        a, b = b, a % b
        kroki += 1
    return a, kroki

print(nwd_minus(1000, 3), nwd_mod(1000, 3))
---
(1, 335) (1, 2)
```
Oba są poprawne. Pierwszy odejmuje trójkę setki razy, drugi zauważa to od razu. Pierwszy zapętli się też dla zera.

## Przypisanie parami
Zapis **a, b = b, a % b** liczy najpierw całą prawą stronę. Rozbity na dwie linijki, a = b i potem b = a % b, zawsze da zero, bo stare a już przepadło.

## Gdy a jest mniejsze
Nie trzeba niczego zamieniać. Dla (18, 48) pierwszy krok daje (48, 18), bo 18 mod 48 to 18. Algorytm sam ustawia się we właściwej kolejności.

## Kiedy spotkają się autobusy?
Linia 7 odjeżdża co 12 minut, linia 15 co 18 minut. Razem ruszyły o 6:00. Następny wspólny odjazd: NWW(12, 18) = 12 · 18 : 6 = 36 minut, więc o 6:36. W programie najpierw dziel, potem mnóż: a // nwd * b. W językach o stałym rozmiarze liczb unikniesz przepełnienia.

## Wersja rekurencyjna w jednej linijce
Napisz nwd(a, b), która zwraca a, gdy b jest zerem, a w przeciwnym razie woła samą siebie. Potem skróć nią ułamek 1071/462 i sprawdź wynik ręcznie.
