## Caccia al triangolo nascosto
La figura del problema di solito non è un triangolo rettangolo. Il tuo lavoro è **trovarne uno** con due lati conosciuti. Dove cercare?
| Figura | Linea da tracciare | Cateti |
| rettangolo | diagonale | b, h |
| isoscele | altezza | metà base, h |
| rombo | le due diagonali | metà D, metà d |
| trapezio | altezza dal vertice in alto | proiezione, h |
!draw 330 140 ; p #eaf4ee 20,120 120,120 70,30 ; p #b9d8f0 20,120 70,120 70,30 ; p #eaf4ee 170,75 235,25 300,75 235,125 ; p #b9d8f0 235,75 300,75 235,25 ; - 170,75 300,75 K 1.4 ; - 235,25 235,125 K 1.4 | In azzurro il triangolo rettangolo da usare.
## Metà, sempre metà?
Nell’isoscele l’altezza cade nel punto medio della base. Nel rombo le diagonali si tagliano a metà. Nel trapezio **isoscele** la proiezione è metà della differenza delle basi. Nel trapezio **rettangolo** è la differenza intera: da una parte sola c’è il lato obliquo.
## I due numeri famosi
Quadrato di lato l: diagonale² = 2 l², quindi d = l × √2, circa 1,414 × l.
Equilatero di lato l: altezza² = l² − ({l/2})², cioè tre quarti di l². Quindi h = l × √3 : 2, circa 0,866 × l.
Al contrario: se la diagonale è 20 cm, il lato è 20 : 1,414, circa 14,1 cm.
## Un problema in tre passi
::: Rombo: dal lato all’area
? Un rombo ha il perimetro di 100 cm e una diagonale di 30 cm. Calcola l’area.
Lato: 100 : 4 = 25. Metà diagonale: 15.
Altra metà: √(625 − 225) = √400 = 20, diagonale 40
30 × 40 : 2 = 600
= 600 cm²
:::
La trappola è fermarsi a 20 e calcolare 30 × 20 : 2.
## La distanza tra due punti
A(1; 2) e B(7; 10). Spostamenti: 6 in orizzontale, 8 in verticale. Distanza √(36 + 64) = 10. È Pitagora con il piano cartesiano come squadra.
!fn 0 10 0 12 2 2 .A,1,2 .B,7,10 .H,7,2 | AH = 6, HB = 8, AB = 10.
## Dentro lo spazio
La diagonale di una scatola 3 × 4 × 12: prima la diagonale del fondo, 5. Poi 5 e 12 sono i cateti di un nuovo triangolo: 13. Un ombrello da 13 cm ci sta, ma solo di traverso.
## Quanto lontano è l’orizzonte?
La vista tocca la Terra ad angolo retto con il raggio. Con occhi a 1,7 m sul mare, Pitagora dà circa 4,7 km. Da un faro alto 50 m, circa 25 km.
## Prova: la spirale
Parti da un triangolo con i cateti di 4 cm. Sull’ipotenusa costruisci un altro triangolo rettangolo con l’altro cateto di 4 cm. Continua. Le ipotenuse sono 4√2, 4√3, 4√4… Quale somiglia a una conchiglia?
