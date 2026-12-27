## Due crescite che governano il mondo
Metti da parte 5 € in più ogni mese: crescita **aritmetica**. Un video viene inoltrato da ognuno a 3 amici: crescita **geometrica**. All’inizio si somigliano. Poi la seconda scappa.
!fn 0 7 0 70 1 10 4+4*x 2^x | Verde: aggiungo sempre 4. Arancio: raddoppio sempre.
## Tre modi di dare una successione
- Per elencazione: 3; 7; 11; 15… (ambigua: chi dice che continua così?)
- Con il termine generale: aₙ = 4n − 1. Vai subito al centesimo.
- Per **ricorrenza**: a₁ = 3, aₙ₊₁ = aₙ + 4. Per il centesimo servono 99 passi, ma è così che ragiona un programma.
## Il piccolo Gauss
Si racconta che da bambino Gauss sommò i numeri da 1 a 100 in un attimo. 1 + 100, 2 + 99, 3 + 98… cinquanta coppie da 101: 5050.
!cells 1 2 3 … 98 99 100 / 100 99 98 … 3 2 1 / 101* 101* 101* …* 101* 101* 101* noidx | La somma scritta due volte: 100 colonne da 101, poi si divide per 2.
Funziona con ogni progressione aritmetica, perché spostandosi di un passo un termine guadagna d e l’altro la perde.
## La somma geometrica: il trucco della sottrazione
S = 1 + 3 + 9 + 27 + 81. Moltiplica per 3: 3S = 3 + 9 + 27 + 81 + 243. Sottrai: 2S = 243 − 1, S = 121. Tutto si cancella tranne gli estremi. In generale S(q − 1) = a₁(qⁿ − 1).
## Come riconoscerle
| Test | Se è costante |
| aₙ₊₁ − aₙ | aritmetica |
| {aₙ₊₁//aₙ} | geometrica |
| nessuno dei due | altro: quadrati, Fibonacci… |
Il termine di mezzo: nell’aritmetica è la **media aritmetica** dei vicini, nella geometrica la **media geometrica** (a parte il segno).
::: Dati due termini lontani
? In una progressione geometrica a₂ = 6 e a₅ = 162. Trova a₁ e q.
Da 2 a 5 ci sono 3 passi: q³ = 162 : 6 = 27
q = 3
a₁ = 6 : 3
= a₁ = 2, q = 3
:::
Conta i **passi**, non i termini.
## Percentuali ripetute
+5% ogni anno: q = 1,05. −20%: q = 0,8. Dopo 10 anni al 5%: 1,05¹⁰ ≈ 1,63, cioè +63% e non +50%. L’interesse composto è una progressione geometrica.
## Dimostrare per tutti gli n: l’induzione
Voglio provare che 1 + 3 + 5 + … + (2n − 1) = n².
1. Vale per n = 1: 1 = 1.
2. **Se** vale per n, aggiungo il dispari successivo: n² + (2n + 1) = (n + 1)². Allora vale per n + 1.
Come le tessere del domino: cade la prima, ognuna fa cadere la seguente.
## La scacchiera
Un chicco sulla prima casella, due sulla seconda, quattro sulla terza… Sull’ultima 2⁶³, in tutto 2⁶⁴ − 1: più di 18 miliardi di miliardi di chicchi.
## Prova: il foglio piegato
Un foglio è spesso 0,1 mm. Quante pieghe teoriche servono per superare la distanza dalla Luna, circa 384 000 km? Stima prima, poi usa 2¹⁰ ≈ 1000.
