## Misurare ciò che non puoi raggiungere
Altezza di una montagna, distanza di una nave, larghezza di un fiume. Tre misure (un lato e due angoli, per esempio) bastano per conoscere tutto il triangolo: sono i criteri di congruenza che diventano **calcolo**.
## Triangolo rettangolo
«Opposto con seno, adiacente con coseno, moltiplicando l’ipotenusa.» E tra i cateti la tangente. Controllo rapido: l’angolo più grande ha di fronte il lato più grande.
!draw 320 170 ; p #eaf4ee 50,145 270,145 270,25 ; r 256 131 14 14 #fff ; t 92 138 "α" 16 O ; t 145 78 "i" 15 K ; t 160 163 "i · cos α" 14 B ; t 294 88 "opp." 13 R | Adiacente i · cos α, opposto i · sen α.
## Seni o coseno?
| Conosco | Teorema | Soluzioni |
| tre lati | coseno | una |
| due lati e l’angolo compreso | coseno | una |
| un lato e due angoli | seni | una |
| due lati e un angolo non compreso | seni | **0, 1 o 2** |
Se hai una coppia completa lato-angolo opposto, usa i seni. Altrimenti il coseno.
## Il caso ambiguo
a = 5, b = 8, A = 30°. sen B = {8 · 0,5//5} = 0,8. La calcolatrice dice 53,1°, ma anche 126,9° ha seno 0,8. Con A = 30° la somma resta sotto 180° in entrambi i casi: **due triangoli**. Con il coseno non succede, perché distingue gli angoli acuti dagli ottusi (segno meno). Se puoi scegliere, per un angolo usa il coseno.
## Perché funzionano
**Seni**: l’area si può scrivere {1/2}bc sen A = {1/2}ac sen B. Dividi per {1/2}c: b sen A = a sen B. Il rapporto comune è il diametro 2R della circonferenza circoscritta: è il **teorema della corda**.
**Coseno**: metti un vertice nell’origine, un lato sull’asse x e calcola la distanza. Con γ = 90° il coseno sparisce e resta Pitagora.
::: Tre lati
? Un triangolo ha lati 5, 7, 8. Quanto misura l’angolo opposto al lato 7?
25 + 64 − 80 cos γ = 49
cos γ = {40/80} = {1/2}
= 60°
:::
E l’area: {1/2} · 5 · 8 · {√3//2} = 10√3.
## Due osservazioni da un campanile inaccessibile
Da un punto l’angolo di elevazione è 30°, avvicinandosi di 40 m diventa 60°. h = d · √3 = (d + 40) · {√3//3}. Da qui 3d = d + 40, d = 20, h = 20√3 ≈ 34,6 m.
Trucco geometrico: il triangolo tra i due punti e la cima ha angoli 30°, 120°, 30°: è isoscele con lato 40. Poi h = 40 · sen 60°. Stesso risultato.
## Problemi con l’incognita angolo
«Tra tutti i triangoli inscritti in una semicirconferenza di diametro 2r, trova quello con…» Scegli x = un angolo, scrivi i lati con il teorema della corda, metti i limiti (0 < x < {π//2}). La grandezza diventa una funzione goniometrica: l’area, per esempio, è r² sen 2x. Il massimo si legge dal seno.
## Triangolazione
Nel Settecento e nell’Ottocento l’Europa fu misurata così: una sola base misurata con aste, poi migliaia di angoli tra campanili. Il GPS usa la stessa geometria con le distanze.
## Prova: l’altezza della scuola
Costruisci un clinometro con goniometro, filo e un peso. Misura l’angolo da due distanze diverse. Calcola l’altezza e confronta. Un errore di 1° quanto pesa sul risultato?
