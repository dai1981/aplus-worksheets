## Un’informazione cambia i conti
Lancio un dado coperto. P(6) = {1/6}. Ti dico: «È pari». Ora P(6) = {1/3}. Il dado non è cambiato: sei cambiato **tu**, sai di più. P(A | B) è la probabilità di A nel mondo ridotto a B.
## Attenti alla barra
P(pioggia | nuvole) e P(nuvole | pioggia) sono molto diverse: la seconda è quasi 1. Scambiarle si chiama, in tribunale, «fallacia dell’accusatore»: «Se fosse innocente, la coincidenza sarebbe rarissima» **non** è «vista la coincidenza, è rarissimo che sia innocente».
## L’albero fa il lavoro
Tre macchine producono il 50%, 30% e 20% dei pezzi, con difetti del 2%, 3% e 5%.
!cells macchina: quota difetti prodotto / M1: 0,50 0,02 0,010 / M2: 0,30 0,03 0,009 / M3: 0,20 0,05 0,010 / totale: _ _ 0,029* noidx | Probabilità totali: sommo i prodotti dei rami.
Bayes è un passo in più: quale quota di quel totale viene da M3? {0,010//0,029} ≈ 34%. M3 fa solo un quinto dei pezzi ma un terzo dei difettosi.
P(causa | effetto) = {ramo che mi interessa//somma di tutti i rami con quell’effetto}. Ricordala così, senza simboli.
## Le frequenze naturali
::: Un filtro antispam
? Il 40% delle e-mail è spam. Il filtro blocca il 95% dello spam e l’1% delle buone. Un’e-mail è bloccata: quanto è probabile che sia spam?
Su 1000: 400 spam (380 bloccate), 600 buone (6 bloccate)
380 : 386
= circa 98,4%
:::
Con numeri interi l’errore è quasi impossibile. Molti medici usano questo metodo per spiegare i test ai pazienti.
## Quanto pesa la probabilità iniziale
Stesso test, prevalenze diverse (sensibilità 99%, falsi positivi 5%).
| Malati ogni 1000 | P(malato, se positivo) |
| 1 | circa 2% |
| 10 | circa 17% |
| 100 | circa 69% |
| 500 | circa 95% |
Il test non è cambiato! Per questo uno screening su tutta la popolazione dà molti falsi allarmi, e un secondo test è necessario.
## Aggiornare più volte
Il secondo test positivo riparte dal 17%: {0,167 · 0,99//0,167 · 0,99 + 0,833 · 0,05} ≈ 80%. La conclusione di ieri è il punto di partenza di oggi: è il modo **bayesiano** di imparare dai dati. Funziona così anche il riconoscimento della voce.
## Indipendenza, con cautela
Si verifica con i numeri: P(A ∩ B) = P(A) · P(B). Non si «sente». E due eventi indipendenti a coppie possono non esserlo in tre: lancia due monete; «prima testa», «seconda testa», «uguali».
## La seconda estratta senza guardare
Urna con 5 rosse e 7 bianche: la probabilità che la **seconda** sia rossa, se non guardi la prima, è {5/12}, uguale alla prima. Le probabilità totali lo confermano: {5/12} · {4/11} + {7/12} · {5/11} = {55/132}. Chi pesca per ultimo non è svantaggiato.
## Il paradosso di Simpson
L’ospedale A guarisce più casi lievi di B, e anche più casi gravi. Eppure in totale B ha una percentuale migliore! Possibile, se A riceve molti più casi gravi. Prima di confrontare percentuali totali, guarda i gruppi.
## Prova: due monete
In un sacchetto c’è una moneta normale e una con due teste. Ne peschi una, la lanci: testa. Qual è la probabilità che sia quella truccata? E dopo tre teste di fila? Trova la formula per n teste.
