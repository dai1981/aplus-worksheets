## Dividere o ritrovarsi
Due domande diverse portano a due strumenti diversi.
- «Voglio fare pacchi uguali, i più grandi possibile»: cerco un numero che **sta dentro** i dati. MCD.
- «Quando ricapiterà insieme?»: cerco un numero che **contiene** i dati. mcm.
Prima di calcolare, prevedi: il MCD non supera il più piccolo dei numeri, il mcm non è sotto il più grande.
## Il disegno dei fattori
24 = 2 × 2 × 2 × 3 e 36 = 2 × 2 × 3 × 3.
!draw 330 140 ; o 125 70 60 #b9d8f0 ; o 205 70 60 #f7d98a ; p #cfe6d8 165.0,25.3 170.9,31.3 175.8,38.1 179.8,45.5 182.7,53.4 184.4,61.6 185.0,70.0 184.4,78.4 182.7,86.6 179.8,94.5 175.8,101.9 170.9,108.7 165.0,114.7 159.1,108.7 154.2,101.9 150.2,94.5 147.3,86.6 145.6,78.4 145.0,70.0 145.6,61.6 147.3,53.4 150.2,45.5 154.2,38.1 159.1,31.3 ; t 92 76 "2" 18 K ; t 156 66 "2" 18 K ; t 176 66 "2" 18 K ; t 165 90 "3" 18 K ; t 238 76 "3" 18 K ; t 40 24 "24" 16 B ; t 288 24 "36" 16 O | Al centro i fattori comuni: 2 × 2 × 3 = 12. Tutti insieme: 72.
Il **MCD** è il prodotto del centro. Il **mcm** è il prodotto di tutto il disegno, contando il centro una volta sola. Le regole sugli esponenti dicono questo.
## Una relazione da ricordare
MCD × mcm = prodotto dei due numeri. 12 × 72 = 864 = 24 × 36. Serve per controllare, oppure per trovare il mcm in fretta: 24 × 36 : 12.
Vale per due numeri, non per tre.
## L’algoritmo di Euclide
Con numeri grandi scomporre è lungo. Euclide propone: dividi il grande per il piccolo e tieni il resto. Poi il piccolo per il resto. Avanti finché il resto è 0. L’ultimo divisore è il MCD.
::: MCD di 1071 e 462
? Usa le divisioni successive.
1071 : 462 dà resto 147
462 : 147 dà resto 21
147 : 21 dà resto 0
= 21
:::
## Primi tra loro
8 e 15 non sono primi, ma non hanno divisori comuni oltre 1: sono **primi tra loro**. Il loro mcm è il prodotto, 120.
Se uno è multiplo dell’altro, è tutto immediato: MCD(6, 18) = 6 e mcm(6, 18) = 18.
## Leggere il problema
| Parole | Strumento |
| tagliare in pezzi uguali, il più lunghi possibile | MCD |
| distribuire senza avanzi, il maggior numero di gruppi | MCD |
| ogni … giorni, di nuovo insieme | mcm |
| la torre più bassa con blocchi di altezze diverse | mcm |
::: Le tre campane
? Tre campane suonano ogni 6, 8 e 15 minuti. Alle 12:00 suonano insieme. Quando risuoneranno insieme?
6 = 2 × 3, 8 = 2³, 15 = 3 × 5
mcm = 2³ × 3 × 5 = 120 minuti
= alle 14:00
:::
## Prova: la piastrella perfetta
Una stanza misura 480 cm per 360 cm. Vuoi piastrelle quadrate intere, le più grandi possibile. Che lato? Quante ne servono? Con quali altri lati si potrebbe fare?
