## Un insieme deve saper dire sì o no
«I ragazzi simpatici della classe» non è un insieme per la matematica: ognuno farebbe una lista diversa. «I ragazzi della classe nati a marzo» invece sì. Il criterio deve dare la stessa risposta a tutti.
## Tre modi per descrivere lo stesso insieme
| Modo | Esempio |
| elencazione | A = &#123;1; 2; 3; 4; 6; 12&#125; |
| proprietà caratteristica | A = &#123;x tale che x è divisore di 12&#125; |
| diagramma di Eulero-Venn | un’area chiusa con gli elementi dentro |
Nell’elenco l’ordine non conta e nessun elemento si ripete: l’insieme delle lettere di MAMMA è &#123;M; A&#125;, due elementi.
## Elemento o sottoinsieme?
È la confusione più comune. 3 è **un elemento**: 3 ∈ A. &#123;3&#125; è **un insieme** con un solo elemento: &#123;3&#125; ⊂ A. Come un libro e una scatola che contiene quel libro.
L’insieme vuoto ∅ è sottoinsieme di tutti: non ha elementi che possano smentirlo.
## Le operazioni sul disegno
Lettura: 12 fanno calcio, 16 nuoto, 10 tutti e due.
!draw 330 150 ; r 6 6 318 138 #fffdf6 ; o 130 75 58 #b9d8f0 ; o 200 75 58 #f7d98a ; p #cfe6d8 165.0,28.8 171.7,34.7 177.4,41.5 181.9,49.2 185.3,57.4 187.3,66.1 188.0,75.0 187.3,83.9 185.3,92.6 181.9,100.8 177.4,108.5 171.7,115.3 165.0,121.2 158.3,115.3 152.6,108.5 148.1,100.8 144.7,92.6 142.7,83.9 142.0,75.0 142.7,66.1 144.7,57.4 148.1,49.2 152.6,41.5 158.3,34.7 ; t 98 80 "2" 17 K ; t 165 80 "10" 17 K ; t 232 80 "6" 17 K ; t 296 132 "2" 17 K ; t 62 26 "calcio" 13 B ; t 270 26 "nuoto" 13 O | Si riempie partendo dal centro.
Prima il 10 al centro. Poi 12 − 10 = 2 solo calcio e 16 − 10 = 6 solo nuoto. Se la classe è di 20, fuori restano 20 − 18 = 2.
Chi scrive 12 e 16 direttamente nei cerchi conta due volte i dieci in comune.
## Perché si toglie l’intersezione
Sommando 12 + 16 = 28 hai contato i 10 una volta con il calcio e una con il nuoto. Devi toglierli una volta: 28 − 10 = 18. È la formula n(A) + n(B) − n(A ∩ B).
## «O» ed «e»
Nella lingua di tutti i giorni «vuoi tè o caffè?» fa scegliere. In matematica «A o B» comprende anche chi sta in tutti e due: è l’**unione**. «A e B» chiede tutte e due le cose: è l’**intersezione**.
::: Numeri e insiemi
? A = divisori di 18, B = divisori di 24. Scrivi A ∩ B e A − B.
A: 1, 2, 3, 6, 9, 18
B: 1, 2, 3, 4, 6, 8, 12, 24
In comune: 1, 2, 3, 6. In A ma non in B: 9, 18.
= il più grande dell’intersezione, 6, è il MCD
:::
## Quanti sottoinsiemi?
Con 1 elemento sono 2 (∅ e tutto), con 2 sono 4, con 3 sono 8. Per ogni elemento decidi «dentro o fuori»: due scelte ogni volta. Con 5 elementi: 2⁵ = 32.
## Prova: tre cerchi
Chiedi a 15 persone se ascoltano rock, rap, musica classica. Disegna tre cerchi che si incrociano. Quante zone si formano? Da quale conviene cominciare?
