## Una parola che viene da un nome

«Algoritmo» viene da al-Khwarizmi, un matematico che scriveva a Baghdad nel IX secolo. Le operazioni in colonna che hai imparato alla primaria sono algoritmi: chi li segue arriva al risultato anche senza capire perché funzionano. È proprio ciò che serve a una macchina.

## Quattro qualità da controllare

- **Finito**: prima o poi termina.
- **Non ambiguo**: ogni passo ha un solo significato.
- **Eseguibile**: chi lo segue sa fare ogni singolo passo.
- **Generale**: risolve tutti i casi, non solo un esempio.

«Cuoci la pasta finché è pronta» fallisce la seconda. «Conta tutti i numeri pari» fallisce la prima.

## Tre mattoni e nient’altro

Con sequenza, selezione e iterazione si può scrivere qualunque algoritmo. Ecco uno sconto: chi spende almeno 50 € paga il 10% in meno.

!chart Inizio ; /leggi_spesa ; ?spesa_≥_50 => sconto_10% => prezzo_pieno ; /scrivi_totale ; Fine | Il rombo ha due uscite che poi si riuniscono.

Prova con tre valori: 49, 50 e 51. È sul **confine** che si nascondono gli errori: ≥ e > si comportano in modo diverso solo a 50.

## La tabella di traccia

Un algoritmo si collauda a mano. Questo somma i numeri pari fino a n.

1. leggi n
2. s = 0, i = 2
3. finché i ≤ n: s = s + i, poi i = i + 2
4. scrivi s

Per n = 7:

| i | i ≤ 7? | s dopo |
| 2 | sì | 2 |
| 4 | sì | 6 |
| 6 | sì | 12 |
| 8 | no | 12 |

Risultato: 12. Il ciclo si è fermato alla quarta domanda, dopo tre giri. Contare i giri e contare le domande sono due cose diverse: la domanda in più è quella che chiude.

::: Che cosa succede se…
? Nello stesso algoritmo qualcuno scambia le due istruzioni del ciclo: prima i = i + 2, poi s = s + i. Quanto stampa per n = 7?
Primo giro: i = 4, s = 4.
Secondo giro: i = 6, s = 10.
Terzo giro: i = 8, s = 18.
= 18: l’ordine delle istruzioni conta
:::

## Dal problema all’algoritmo

Problema: dato un anno, dire se è bisestile. Prima si chiarisce la regola **con le parole**: divisibile per 4, ma se finisce con due zeri deve essere divisibile per 400.

| Anno | Divisibile per 4 | Secolare | Bisestile |
| 2024 | sì | no | sì |
| 1900 | sì | sì, 400 no | no |
| 2000 | sì | sì, 400 sì | sì |
| 2026 | no | no | no |

Scrivere questi quattro casi **prima** dell’algoritmo è già metà del lavoro: serviranno anche per collaudarlo.

## Tre trappole dei cicli

- **Ciclo infinito**: nessuna istruzione cambia la condizione.
- **Un giro in più o in meno**: ≤ al posto di <.
- **Partenza sbagliata**: una somma parte da 0, un prodotto da 1.

## Pseudocodice o diagramma?

Il diagramma mostra bene le strade, ma con venti blocchi diventa una ragnatela. Lo pseudocodice è compatto e somiglia già a un programma. Usa il disegno per ragionare, le parole per i problemi più lunghi.

## Il robot fratello

Scrivi le istruzioni per preparare un panino. Un compagno le esegue **alla lettera**, senza indovinare niente. Se scrivi «metti il burro sul pane», potrebbe appoggiarci sopra il panetto intero. Correggi finché il panino riesce. Poi trasforma la versione finale in un diagramma con almeno un rombo.
