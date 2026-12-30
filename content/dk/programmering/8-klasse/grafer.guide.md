## Broerne, der begyndte det hele
I Königsberg spurgte man i 1700-tallet: Kan man gå over alle syv broer præcis én gang? Euler tegnede byen som prikker og streger og svarede nej. Tricket er at tælle graden. En tur over alle kanter kræver, at *ingen eller to* noder har ulige grad.
!net A=60,30 B=60,120 C=180,75 D=290,75 A-B A-C B-C C-D 350x150 | Grader: A 2, B 2, C 3, D 1. To ulige, så turen findes. Den begynder i D eller C.
Prøv med blyant uden at løfte. Tegn så et hus med kryds i, og tæl graderne først.
## BFS er ringe i vandet
Kast en sten ved A. Først rammes naboerne, så naboernes naboer. Sådan finder et kort den rute med *færrest skift*.
| Ring | Noder |
| 0 | A |
| 1 | B, C |
| 2 | D |
## Når vejen har vægt
::: Fra Odense til Aarhus
? Direkte 145 km. Over Vejle 75 + 75 km
75 + 75 = 150
145 < 150
= direkte er kortest, men med få kilometer
:::
BFS tæller kanter, ikke kilometer. Med vægte bruger man **Dijkstra**, der altid går videre fra den node, som er billigst at nå.
## Hvem er i midten?
Tegn klassens gruppearbejder som en graf: en kant for hver, der har arbejdet sammen. Hvem er bindeled mellem to grupper? Lad være med at tegne *venskaber*. Det kan såre, og det er et godt eksempel på, at data om mennesker kræver omtanke.
## Træ eller netværk?
Et slægtstræ har ingen ringe: Der er kun *én* vej mellem to personer. S-togsnettet har ringe, og det er praktisk, for så kan du komme frem, når et spor er spærret. Fjern én kant ad gangen i din tegning, og se, om alt stadig hænger sammen. En kant, der ikke må mangle, hedder en **bro**. Kan du finde den i figuren øverst? Det er C–D.
## Skriv grafen i Python
```py
veje = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
print(len(veje["A"]))
---
2
```
Graden af A er altså længden af listen.
