## Quello che dice davvero
Il teorema parla di **quadrati**, non di lati. Su ogni lato di un triangolo rettangolo costruisci un quadrato: i due piccoli, insieme, coprono esattamente il grande.
!draw 260 175 ; r 58 68 42 42 #f7e2ae ; r 100 110 56 56 #cfe6d8 ; p #b9d8f0 100,68 156,110 198,54 142,12 ; p #fff 100,68 100,110 156,110 ; t 79 95 "9" 17 K ; t 128 144 "16" 17 K ; t 149 67 "25" 17 K | 9 quadretti e 16 quadretti fanno 25.
## Una prova con le forbici
Prendi un quadrato di lato a + b. Metti quattro copie del triangolo negli angoli: resta un buco quadrato di lato i. Ora sposta i triangoli a due a due: restano due buchi quadrati, di lato a e di lato b. Il contenitore è lo stesso, i triangoli pure. Quindi i² = a² + b².
!draw 340 160 ; r 15 15 130 130 #fff ; p #b9d8f0 15,15 65,15 15,95 ; p #b9d8f0 65,15 145,15 145,65 ; p #b9d8f0 145,65 145,145 95,145 ; p #b9d8f0 95,145 15,145 15,95 ; t 80 86 "i²" 17 R ; r 190 15 130 130 #fff ; p #b9d8f0 190,15 240,15 240,95 ; p #b9d8f0 190,15 190,95 240,95 ; p #b9d8f0 240,95 320,95 320,145 ; p #b9d8f0 240,95 240,145 320,145 ; t 280 62 "b²" 17 R ; t 215 126 "a²" 17 R | Stesso quadrato grande, stessi quattro triangoli.
## Prima di calcolare: chi è l’ipotenusa?
È il lato di fronte all’angolo retto, il più lungo. Se lo cerchi, **sommi** i quadrati. Se ce l’hai, **sottrai**.
| Cerco | Dati | Conto |
| ipotenusa | 9 e 12 | √(81 + 144) = √225 = 15 |
| cateto | ipotenusa 17, cateto 8 | √(289 − 64) = √225 = 15 |
Controllo: l’ipotenusa è più lunga di ogni cateto, ma più corta della loro somma. 15 sta tra 12 e 21. Bene.
## Le terne e i loro multipli
3-4-5, 5-12-13, 8-15-17, 7-24-25, 20-21-29. Moltiplicando per lo stesso numero la terna resta valida: 30-40-50. Riconoscerle fa risparmiare radici.
Con 12 nodi equidistanti su una corda e il triangolo 3-4-5 si ottiene un angolo retto senza squadra: un trucco usato dai muratori ancora oggi.
## Al contrario
Se a² + b² = c², allora il triangolo **è** rettangolo. 20, 21, 29: 400 + 441 = 841 = 29². Sì. E se la somma è maggiore di c²? L’angolo è acuto. Se è minore, ottuso.
::: La scala
? Una scala lunga 6,5 m è appoggiata al muro, con il piede a 2,5 m dalla parete. A che altezza arriva?
La scala è l’ipotenusa.
6,5² − 2,5² = 42,25 − 6,25 = 36
√36
= 6 m
:::
## Radici che non finiscono
Cateti 1 e 1: ipotenusa √2, circa 1,414. I pitagorici scoprirono, si dice con sgomento, che nessuna frazione è uguale a questo numero.
## Prova: altre figure sui lati
Invece dei quadrati disegna tre semicerchi sui lati del triangolo 6-8-10. Calcola le aree. La relazione vale ancora? Perché?
