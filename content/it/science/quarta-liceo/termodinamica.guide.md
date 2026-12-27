## La pompa del dottor Watt
Le prime macchine a vapore servivano a togliere acqua dalle miniere inglesi. Bruciavano montagne di carbone. **Watt** le migliorò, ma la domanda restava: esiste un limite, o basta essere più bravi? Un ingegnere di ventotto anni, **Sadi Carnot**, rispose nel 1824: il limite esiste, e non dipende dalla macchina. Dipende solo dalle **temperature**.

## Primo principio: la contabilità
ΔU = Q − L

Convenzione: Q > 0 se il gas assorbe, L > 0 se il gas si espande. Per un gas perfetto U dipende **solo** da T.

| Trasformazione | Che cosa è zero | Il primo principio diventa |
| isocora | L | ΔU = Q |
| isoterma | ΔU | Q = L |
| adiabatica | Q | ΔU = −L |
| isobara | niente | ΔU = Q − p · ΔV |

::: Bomboletta fredda
? Spruzzi a lungo una bomboletta: diventa gelida. Perché?
Il gas si espande in fretta: non fa in tempo a ricevere calore, Q è quasi 0.
ΔU = −L, con L positivo.
= U diminuisce, quindi scende T. All’inverso, nel motore diesel l’aria compressa di colpo si scalda oltre 500 °C e incendia il gasolio senza candela.
:::

## Il lavoro è un’area
!draw 330 180 ; f Y "M70,40L250,40L250,130L70,130Z" ; > 40,160 40,14 K ; > 40,160 316,160 K ; > 70,40 250,40 R ; > 250,40 250,130 B ; > 250,130 70,130 G ; > 70,130 70,40 P ; t 160 90 "L del ciclo" 16 ; t 60 34 "A" 14 ; t 262 34 "B" 14 ; t 264 138 "C" 14 ; t 58 142 "D" 14 ; t 24 20 "p" 14 ; t 312 176 "V" 14 | Un ciclo nel piano p-V: il lavoro netto è l’area racchiusa. In senso orario è un motore, in senso antiorario un frigorifero.

::: Conti su un ciclo
? Nel rettangolo: p_A = 3 · 10⁵ Pa, p_D = 1 · 10⁵ Pa, V da 2 L a 6 L. Quanto lavoro per ciclo? Se il gas assorbe 2800 J, qual è il rendimento?
Base: 4 L = 0,004 m³. Altezza: 2 · 10⁵ Pa.
L = 0,004 · 200 000 = 800 J
η = 800 : 2800
= 800 J, circa 29 %.
:::

## Secondo principio
**Kelvin**: nessun ciclo può avere come unico risultato trasformare in lavoro calore preso da **una sola** sorgente.
**Clausius**: il calore non passa spontaneamente dal freddo al caldo.

Sembrano due leggi, sono la stessa. Se potessi violare la prima, con quel lavoro farei girare un frigorifero e violerei la seconda.

Rendimento di Carnot: η = 1 − T₂ : T₁ (in kelvin). Una centrale con vapore a 820 K e mare a 290 K non può superare 1 − 290 : 820, circa 65 %. Quelle reali arrivano a 40-60.

## Entropia, senza misteri
ΔS = Q : T (reversibile, a T costante).

::: Il ghiaccio si scioglie nel tè
? 1000 J passano da un corpo a 350 K a uno a 280 K. Come cambia l’entropia totale?
Corpo caldo: −1000 : 350, circa −2,86 J/K
Corpo freddo: +1000 : 280, circa +3,57 J/K
= Aumenta di circa 0,71 J/K. Il passaggio inverso la farebbe diminuire: non accade.
:::

Boltzmann: S = kB · ln W, dove W conta in quanti **modi** microscopici si può realizzare lo stato. Un mazzo ordinato si ottiene in un modo solo, uno mescolato in un numero con 67 cifre. Il disordine vince perché è **più probabile**, non per una forza misteriosa.

## Frigoriferi e pompe di calore
COP = calore spostato : lavoro speso. Una pompa di calore con COP 4 per 1 kWh elettrico porta in casa 4 kWh: non viola nulla, tre li prende dall’aria fredda di fuori. È il motivo per cui conviene più di una stufa elettrica.

## Obiezioni comuni
- «Lascio aperto il frigo per rinfrescare la cucina.» La scaldi: il motore cede fuori più di quanto toglie dentro.
- «La vita viola il secondo principio.» No: la Terra non è isolata, riceve luce e irraggia calore. L’entropia **totale** cresce.
- «Adiabatica = isoterma.» La prima non scambia calore; la seconda sì, eccome.

## Tema breve
«Potete non vincere mai, potete solo pareggiare, e solo allo zero assoluto; allo zero assoluto non ci si arriva.» Commenta la battuta collegando ogni parte a un principio della termodinamica.
