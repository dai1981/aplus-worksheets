## Una sonda persa per un’unità
Nel 1999 la sonda *Mars Climate Orbiter* si distrusse su Marte. Un gruppo aveva calcolato gli impulsi in libbre-forza per secondo, l’altro li leggeva come newton per secondo. Nessuna formula era sbagliata: mancava l’accordo sull’**unità**. In fisica un numero senza unità non è un risultato.

## Scrivere numeri enormi e minuscoli
In notazione scientifica a · 10ⁿ, con a almeno 1 e minore di 10.

::: Quanti granelli?
? Un capello è spesso 0,00007 m; la distanza Terra–Luna è 384 000 000 m. Scrivili in notazione scientifica.
0,00007: sposto la virgola di 5 posti a destra.
384 000 000: la sposto di 8 posti a sinistra.
= 7 · 10⁻⁵ m e 3,84 · 10⁸ m.
:::

L’**ordine di grandezza** è la potenza di 10 più vicina: 10⁻⁴ m per il capello (7 è più vicino a 10 che a 1), 10⁸ m per la Luna (3,84 sta più vicino a 1).

## Convertire senza errori
Moltiplica per una frazione che vale 1.
- 72 km/h = 72 · 1000 m : 3600 s = 20 m/s
- 2,7 g/cm³ = 2700 kg/m³
- 5 dm² = 0,05 m² (i quadrati si convertono **due** volte)

## L’errore c’è sempre
Cinque compagni misurano lo stesso banco: 70,2; 70,4; 70,3; 70,6; 70,5 cm.
- media: 352 : 5 = 70,4 cm
- semidispersione: (70,6 − 70,2) : 2 = 0,2 cm

Risultato: **(70,4 ± 0,2) cm**. Vuol dire: il valore sta, con ragionevole fiducia, tra 70,2 e 70,6.

!line 70 71 10 70.2 70.4 70.6 | L’intervallo di incertezza sulla retta: gli estremi e il valore medio.

Due misure sono **compatibili** se i loro intervalli hanno almeno un punto in comune.

## Quale misura è migliore?
L’errore assoluto da solo non basta.

| Misura | Errore assoluto | Errore relativo |
| banco 70,4 cm | 0,2 cm | circa 0,3 % |
| vite 8 mm | 0,5 mm | circa 6 % |

La misura del banco è molto più **precisa**, anche se il suo errore assoluto è maggiore.

## Come si propagano gli errori
| Operazione | Regola |
| somma o differenza | si sommano gli errori **assoluti** |
| prodotto o quoziente | si sommano gli errori **relativi** |

::: L’area di un foglio
? Lati (20,0 ± 0,1) cm e (30,0 ± 0,1) cm. Quanto vale l’area?
Valore: 20 · 30 = 600 cm².
Errori relativi: 0,1 : 20 = 0,005 e 0,1 : 30, circa 0,0033.
Somma: circa 0,0083. Errore assoluto: 600 · 0,0083, cioè circa 5 cm².
= (600 ± 5) cm².
:::

**Perché funziona?** Nel caso peggiore i lati sono 20,1 e 30,1. Moltiplicando pezzo per pezzo: 600 + 20 · 0,1 + 30 · 0,1 + 0,1 · 0,1. Il termine 0,01 è trascurabile; resta un aumento di circa 5 cm². Dividendo per 600 si ritrova la somma degli errori relativi.

## Cifre significative
Si contano tutte le cifre certe più la prima incerta. Gli zeri davanti non contano: 0,0205 ne ha tre. Se la calcolatrice mostra 4,2857142 e i dati hanno due cifre, scrivi 4,3.

## Errori che costano punti
- Scrivere 70,38 ± 0,2: la media va arrotondata alla stessa posizione dell’errore.
- Credere che ripetere le misure corregga un cronometro che va avanti: quello è un errore **sistematico**.
- Confondere *preciso* e *accurato*. Un gruppo di frecce vicine tra loro ma lontane dal centro è preciso, non accurato.

## Laboratorio
Misura con il calibro ventesimale il diametro di una moneta da 2 €, in cinque direzioni. Calcola media, errore, spessore, volume e densità. Confronta con quella dell’ottone (circa 8,4 g/cm³): i valori sono compatibili?
