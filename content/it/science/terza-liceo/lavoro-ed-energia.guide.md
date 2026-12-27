## La bilia sulle montagne russe
A Mirabilandia il vagone viene trascinato una volta sola in cima. Poi basta. Nessun motore, eppure fa discese, curve, giri della morte. Che cosa «porta con sé» dalla cima? Una quantità che si trasforma ma, attrito a parte, non cambia: l’**energia meccanica**.

## Lavoro: conta l’angolo
L = F · s · cos α

| Angolo | Lavoro | Esempio |
| 0° | positivo, massimo | spingo nel verso del moto |
| 90° | **zero** | peso di una valigia portata in piano |
| 180° | negativo | attrito |

Se la forza varia, il lavoro è l’**area** sotto il grafico F-s. Per la molla, F = k · x è una retta: il triangolo ha area ½ · x · k · x, cioè ½ · k · x².

!draw 330 160 ; p Y 50,130 250,130 250,30 ; > 50,130 50,12 K ; > 50,130 308,130 K ; - 50,130 250,30 R 3 ; t 200 104 "½ k x²" 16 ; t 28 34 "k x" 14 ; t 250 150 "x" 15 ; t 30 14 "F" 14 | Il lavoro fatto sulla molla è l’area del triangolo.

## Dimostrazione del teorema dell’energia cinetica
Una forza costante F agisce su una massa m per un tratto s.
1. L = F · s = m · a · s
2. Dalla cinematica v² − v₀² = 2 · a · s, quindi a · s = (v² − v₀²) : 2
3. L = ½ · m · v² − ½ · m · v₀²

Il lavoro della risultante è la **variazione di energia cinetica**. Vale anche per forze variabili. ∎

## Conservative o no
Il peso fa lo stesso lavoro qualunque strada tu scelga: conta solo il dislivello. Per forze così si può definire un’**energia potenziale**: U = m · g · h per il peso, ½ · k · x² per la molla. L’attrito no: più strada, più energia dissipata.

Se agiscono solo forze conservative: Ec + U = costante.

::: Il giro della morte
? Da che altezza minima deve partire il vagone per percorrere un anello di raggio 6 m senza staccarsi?
In cima all’anello, al limite, il peso basta da solo a curvare: m · g = m · v² : r, quindi v² = g · r.
Conservazione: m · g · h = m · g · 2r + ½ · m · g · r
Divido per m · g: h = 2r + r : 2 = 2,5 · r
2,5 · 6 = 15
= 15 m, qualunque sia la massa. In pratica si parte da più in alto, per via dell’attrito.
:::

## Con l’attrito
Energia iniziale = energia finale + energia dissipata. L’energia dissipata è F(attrito) · s.

::: La slitta
? Una slitta di 40 kg scende da un dislivello di 5 m e arriva in fondo a 8 m/s. Quanta energia ha perso?
U iniziale = 40 · 9,8 · 5 = 1960 J
Ec finale = ½ · 40 · 64 = 1280 J
1960 − 1280 = 680
= 680 J, diventati calore in neve e pattini.
:::

## Potenza
P = L : t, ma anche P = F · v. Un ciclista di alto livello regge 400 W per un’ora; in una salita al 10 %, con un peso totale di 750 N, deve vincere circa 75 N, quindi v = 400 : 75, poco più di 5 m/s.

## Trappole d’esame
- Scordare il coseno, o usare il seno quando l’angolo è dato con l’orizzontale.
- Scegliere livelli zero diversi in due punti dello stesso problema.
- Scrivere «l’energia è una forza». Una si misura in J, l’altra in N.
- Raddoppiare v pensando che Ec raddoppi: diventa quattro volte tanto.

## Dalla teoria alla strada
Calcola l’energia cinetica di un’auto di 1200 kg a 50, 100 e 130 km/h. Da quale altezza dovrebbe cadere per averne altrettanta? Usa i tre risultati per scrivere un cartello stradale convincente.
