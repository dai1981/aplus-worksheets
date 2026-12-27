## Stessa area senza misurare
Per Euclide le aree non sono numeri: due figure sono **equivalenti** se si possono scomporre negli stessi pezzi. Un parallelogramma e un rettangolo con stessa base e altezza lo sono, perché basta spostare un triangolo. Un triangolo è metà di un parallelogramma.
Conseguenza: se sposti il vertice di un triangolo lungo una parallela alla base, l’area non cambia. È la chiave delle dimostrazioni di questo capitolo.
## Una figura, tre teoremi
!draw 340 176 ; p #eaf4ee 30,150 310,150 131,22 ; - 131,22 131,150 R 3 ; r 131 138 12 12 #fff ; t 18 156 "A" 14 K ; t 322 156 "B" 14 K ; t 131 16 "C" 14 K ; t 131 168 "H" 14 K ; t 80 144 "AH" 13 B ; t 224 144 "HB" 13 O ; t 145 92 "h" 14 R | Angolo retto in C. L'altezza CH divide l'ipotenusa nelle due proiezioni.
| Teorema | Relazione | Tradotto |
| primo di Euclide | AC² = AB · AH | cateto² = ipotenusa · **sua** proiezione |
| secondo di Euclide | CH² = AH · HB | altezza² = prodotto delle proiezioni |
| Pitagora | AC² + BC² = AB² | somma dei due primi |
## Pitagora in una riga
Applica il primo teorema ai due cateti e somma: AC² + BC² = AB · AH + AB · HB = AB · (AH + HB) = AB · AB. Fatto. Non è solo elegante: ti fa capire che Pitagora contiene informazioni **su come** si divide il quadrato grande.
## Perché sono veri: la similitudine
L’altezza crea due triangoli simili tra loro e all’intero, perché hanno gli stessi angoli. Dalle proporzioni AB : AC = AC : AH nasce il primo, da AH : CH = CH : HB il secondo. Se dimentichi una formula, riscrivi la proporzione.
Cateto e altezza sono **medi proporzionali**.
## Quale usare?
- Conosco due lati: Pitagora.
- Compaiono una proiezione e l’ipotenusa: primo di Euclide.
- Compaiono solo l’altezza e le proiezioni: secondo.
- Cerco l’altezza e ho i cateti: area. {15 · 20//25} = 12.
::: Con l’incognita
? In un triangolo rettangolo l’altezza sull’ipotenusa è 6 cm e una proiezione supera l’altra di 5 cm. Trova l’ipotenusa.
x(x + 5) = 36
x² + 5x − 36 = 0: x = 4 (−9 non accettabile)
Proiezioni 4 e 9
= 13 cm
:::
Algebra e geometria nello stesso problema: è il tipo di esercizio che troverai più spesso.
## Triangoli da squadra
45°-45°-90°: ipotenusa = cateto · √2. 30°-60°-90°: il cateto opposto a 30° è metà ipotenusa, l’altro è metà ipotenusa · √3. Nascono dal quadrato e dal triangolo equilatero tagliati a metà.
## L’inverso
Se a² + b² = c² il triangolo è rettangolo. Dimostrazione: costruisci un triangolo rettangolo con cateti a, b; la sua ipotenusa è c; per il terzo criterio è congruente al tuo. È un teorema **diverso** da quello diretto.
## Quadrare un rettangolo
Vuoi un quadrato equivalente a un rettangolo 4 × 9? Metti in fila 4 e 9, disegna la semicirconferenza sul segmento 13 e alza la perpendicolare nel punto di contatto: è lunga 6. Il secondo teorema, con riga e compasso.
## Prova: medie a confronto
Per due numeri positivi a e b, disegna la semicirconferenza di diametro a + b. L’altezza è √(ab), il raggio è {a + b//2}. Quale è sempre maggiore? Quando sono uguali?
