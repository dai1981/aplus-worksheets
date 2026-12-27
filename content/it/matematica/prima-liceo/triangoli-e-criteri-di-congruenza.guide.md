## La geometria come gioco con regole
Euclide partì da pochi assiomi e dimostrò tutto il resto. Al liceo la figura non è una prova: serve per **pensare**. «Si vede che sono uguali» non vale. Vale solo ciò che segue da ipotesi, assiomi e teoremi già dimostrati.
## Come si scrive una dimostrazione
1. Disegna una figura **generica** (non isoscele, se il testo non lo dice).
2. Scrivi le **ipotesi**: che cosa so.
3. Scrivi la **tesi**: che cosa voglio.
4. Cerca due triangoli che contengano gli elementi della tesi.
5. Per ogni passaggio scrivi il **perché**.
!steps ipotesi ; triangoli da confrontare ; criterio ; tesi | Lo scheletro di quasi tutte le dimostrazioni di quest’anno.
## Un esempio completo
Teorema: nel triangolo isoscele gli angoli alla base sono congruenti.
!draw 300 150 ; p #eaf4ee 60,130 240,130 150,20 ; - 150,20 150,130 O 3 ; t 150 14 "C" 14 K ; t 46 138 "A" 14 K ; t 254 138 "B" 14 K ; t 162 124 "D" 14 O ; - 100,72 112,81 K 2 ; - 188,81 200,72 K 2 | CD è la bisettrice dell'angolo in C.
Ipotesi: AC ≅ BC. Tesi: angolo A ≅ angolo B.
Traccio la bisettrice CD. Considero ACD e BCD:
- AC ≅ BC per ipotesi;
- gli angoli in C sono congruenti perché CD è bisettrice;
- CD è in comune.
Per il primo criterio i triangoli sono congruenti, quindi anche gli angoli A e B. In regalo: AD ≅ DB e gli angoli in D sono retti. La bisettrice è anche mediana e altezza!
## Tre criteri, e due falsi amici
| Conosco | Vale? |
| due lati e l’angolo **compreso** | sì (primo) |
| un lato e due angoli | sì (secondo) |
| tre lati | sì (terzo) |
| tre angoli | no: solo simili |
| due lati e un angolo non compreso | no: due triangoli possibili |
## In un triangolo congruente tutto corrisponde
L’ordine delle lettere conta: ABC ≅ DEF vuol dire A con D, B con E, C con F. Allora AC corrisponde a DF. Scriverle a caso porta a conclusioni false.
## Disuguaglianze
Al lato maggiore si oppone l’angolo maggiore. Con lati a e b il terzo sta tra |a − b| e a + b. Se i lati sono 8 e 13: 5 < c < 21. L’estremo è escluso: con 21 il triangolo si schiaccia su un segmento.
::: Isoscele con due misure
? Un triangolo isoscele ha due lati di 4 cm e 9 cm. Quanto misura il perimetro?
Il terzo è 4 o 9.
4, 4, 9: 4 + 4 < 9, impossibile
9, 9, 4: va bene
= 22 cm
:::
## Ipotesi e tesi non si scambiano
«Se è isoscele, ha due angoli uguali» e «se ha due angoli uguali, è isoscele» sono due teoremi diversi: ognuno chiede la sua dimostrazione. Qui sono veri tutti e due, ma non è sempre così.
## Prova: il pentagono di stuzzicadenti
Costruisci un quadrilatero e un pentagono con cannucce e filo. Si deformano. Quante cannucce diagonali servono per bloccarli? E per un esagono? Quale criterio spiega tutto?
