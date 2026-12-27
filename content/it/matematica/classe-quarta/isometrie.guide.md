## Tre movimenti che non deformano
Una figurina sul tavolo può scivolare, girare o essere voltata. In tutti e tre i casi resta identica: stessi lati, stessi angoli. I matematici li chiamano **isometrie**, cioè «stessa misura».
| Movimento | Gesto | Dove lo vedo |
| traslazione | scivola dritto | un cassetto, un ascensore |
| rotazione | gira intorno a un punto | le lancette, la giostra |
| simmetria | si ribalta | lo specchio, la pagina che si volta |
## Gli indirizzi del piano
Il piano cartesiano ha due strade: x orizzontale, y verticale. Partono dall’**origine** (0; 0). Per arrivare al punto A(3; 5) fai 3 passi a destra e poi 5 in su.
!draw 300 190 ; r 30 10 240 150 #fffdf6 ; - 30,160 270,160 K 3 ; - 30,160 30,10 K 3 ; - 120,160 120,35 O 2 ; - 30,35 120,35 O 2 ; o 120 35 6 R ; o 180 85 6 B ; t 158 32 "A(3; 5)" 13 R ; t 220 82 "B(5; 3)" 13 B ; t 120 178 "3" 13 K ; t 180 178 "5" 13 K ; t 16 40 "5" 13 K ; t 16 90 "3" 13 K | (3; 5) e (5; 3) sono due posti diversi.
Un modo per non scambiarli: prima si cammina nel corridoio, poi si sale con l’ascensore.
## Traslare con i numeri
Triangolo con vertici (1; 1), (3; 1), (1; 4). Traslazione: 4 a destra, 2 in su. Aggiungi 4 a tutte le x e 2 a tutte le y: (5; 3), (7; 3), (5; 6). Se un solo vertice fa un passo diverso, la figura si deforma.
## Specchiare
!cells _ a* b* b! a! _ / c* d* e* e! d! c! noidx | Asse in mezzo: chi è vicino resta vicino.
Conta i quadretti fino all’asse e ripetili dall’altra parte. Un punto **sull’**asse resta dov’è.
## Ruotare
Servono tre informazioni: il centro, di quanto e in che verso. Mezzo giro (180°) capovolge la figura. Con 4 quarti di giro torni all’inizio.
Come riconoscere rotazione e simmetria? Guarda il verso. La lettera F ruotata è ancora una F storta. Allo specchio diventa una F al contrario, che nessuna rotazione raddrizza.
::: Il punto specchiato
? L’asse è la linea verticale che passa per x = 5. Dove finisce il punto P(3; 2)?
P dista 2 quadretti dall’asse.
Dall’altra parte: 5 + 2 = 7. L’altezza non cambia.
= (7; 2)
:::
## Nell’arte italiana
I pavimenti di molte chiese e i mosaici di Ravenna ripetono piccoli motivi con traslazioni e rotazioni. Trova il motivo più piccolo e segui il movimento che lo ripete.
## Per chi legge con il bambino
Un foglio di carta da lucido è lo strumento migliore: si ricalca la figura e poi la si fa scivolare, girare o ribaltare davvero.
## Prova: inventa una greca
Disegna un motivo in un quadrato 4 × 4. Ripetilo sei volte: prima traslando, poi ribaltandolo ogni volta. Quale fregio ti piace di più?
