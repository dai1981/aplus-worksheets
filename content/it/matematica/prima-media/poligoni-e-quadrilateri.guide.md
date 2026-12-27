## Contare le diagonali senza disegnarle tutte
Da un vertice dell’esagono non parti verso te stesso né verso i due vicini: restano 6 − 3 = 3 diagonali. Per 6 vertici farebbero 18, ma ogni diagonale ha due estremi e l’hai contata due volte: 9.
La formula n × (n − 3) : 2 è solo questo racconto.
!pic it_esagono | Lati, diagonali, angoli interni ed esterni.
## Affettare in triangoli
Dallo stesso vertice le diagonali tagliano il poligono in n − 2 triangoli. Ognuno porta 180°.
| Poligono | Triangoli | Somma interni | Angolo se regolare |
| quadrilatero | 2 | 360° | 90° |
| pentagono | 3 | 540° | 108° |
| esagono | 4 | 720° | 120° |
| ottagono | 6 | 1080° | 135° |
## Gli esterni fanno sempre un giro
Cammina lungo il bordo di un poligono convesso. A ogni vertice giri di un angolo esterno. Quando torni alla partenza hai fatto un giro completo: 360°, con qualsiasi numero di lati.
Così l’angolo esterno di un poligono regolare è 360 : n, e quello interno 180° meno quello. Per il decagono: 36° e 144°. Una strada più veloce!
## Le api hanno ragione
Quali poligoni regolari coprono un pavimento senza buchi? Intorno a un punto gli angoli devono fare 360°. Triangoli (6 × 60), quadrati (4 × 90), esagoni (3 × 120). I pentagoni no: 108 non divide 360.
## La famiglia dei quadrilateri
!tree quadrilateri(trapezi,parallelogrammi(rettangoli,rombi)) | I quadrati stanno in tutti e due gli ultimi rami.
Ogni proprietà del «genitore» vale per i «figli». Le diagonali di un parallelogramma si tagliano a metà: allora succede anche nel rettangolo, nel rombo e nel quadrato.
## Angoli del parallelogramma
Gli opposti sono congruenti, i vicini supplementari (coniugati interni!). Quindi un angolo li decide tutti: 70° → 110°, 70°, 110°.
::: Quale poligono?
? La somma degli angoli interni è 1620°. Quanti lati ha? Quante diagonali?
1620 : 180 = 9 triangoli
n = 9 + 2 = 11
11 × 8 : 2 = 44
= 11 lati, 44 diagonali
:::
## Regolare vuol dire due cose
Lati uguali **e** angoli uguali. Il rombo ha solo la prima, il rettangolo solo la seconda.
## Prova: strette di mano
In 8 persone ognuna stringe la mano a tutte le altre. Quante strette? Disegna un ottagono: lati e diagonali insieme danno la risposta. Perché?
