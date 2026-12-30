## Równe stopnie

Każdy stopień schodów ma tę samą wysokość. Ciąg arytmetyczny rośnie tak samo: co krok dodaje r. Do dziesiątego stopnia robisz z pierwszego dziewięć kroków, stąd a_10 = a_1 + 9r.

## Z dwóch wyrazów cały ciąg

::: a_4 = 11, a_9 = 31
? Między nimi jest pięć kroków.
31 − 11 = 20
r = 20 : 5 = 4
a_1 = 11 − 3 · 4 = −1
= a_n = −1 + 4(n − 1) = 4n − 5
:::

Nie potrzebujesz układu równań, choć i on prowadzi do celu. Ogólnie a_n = a_m + (n − m)r.

## Sztuczka małego Gaussa

Zapisz sumę 1 + 2 + … + 100 od początku i od końca. Każda para daje 101, par jest 100, a sumę policzyłeś podwójnie: 100 · 101 : 2 = 5050. Wzór S_n = {(a_1 + a_n)n//2} to ta sama myśl.

!draw 320 150 ; r 30 100 40 30 #2f7fc4 #fff 2 ; r 70 70 40 60 #2f7fc4 #fff 2 ; r 110 40 40 90 #2f7fc4 #fff 2 ; r 150 10 40 120 #2f7fc4 #fff 2 ; r 30 10 40 90 #fdeccb #fff 2 ; r 70 10 40 60 #fdeccb #fff 2 ; r 110 10 40 30 #fdeccb #fff 2 ; t 250 60 "4 słupki" 16 ; t 250 86 "i 4 odwrócone" 16 | Dwie jednakowe schodkowe figury tworzą prostokąt.

## Ile ich jest

::: Suma wszystkich liczb dwucyfrowych podzielnych przez 7
? Pierwsza 14, ostatnia 98, r = 7.
98 = 14 + (n − 1) · 7, więc n = 13
(14 + 98) · 13 : 2 = 728
= 728
:::

Kto policzy (98 − 14) : 7 = 12, zgubi jeden wyraz. Liczba wyrazów jest o jeden większa niż liczba kroków.

## Środkowy wyraz

W ciągu a, b, c środkowy jest średnią skrajnych. Liczby x, 2x + 1, 5x − 2 tworzą ciąg arytmetyczny, gdy 2(2x + 1) = x + 5x − 2, czyli x = 2: 2, 5, 8.

## Suma jako funkcja kwadratowa

S_n rośnie, dopóki wyrazy są dodatnie. Dla ciągu 20, 17, 14… wyrazy przestają być dodatnie po siódmym (2), więc największa suma to S_7 = 77.

## Raty malejące

Pożyczka 6000 zł spłacana w 12 równych częściach kapitału po 500 zł, z odsetkami 1% miesięcznie od reszty. Odsetki: 60, 55, 50, …, 5 zł. To ciąg arytmetyczny o sumie (60 + 5) · 12 : 2 = 390 zł.

## Sala koncertowa

Zaplanuj widownię: pierwszy rząd ma 18 miejsc, każdy następny o tyle samo więcej, a razem ma być od 600 do 700 miejsc. Znajdź co najmniej trzy układy (liczba rzędów i różnica). Który wydaje się najwygodniejszy? Uwzględnij przejścia i miejsca dla wózków.
