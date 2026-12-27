## La porta blindata della banca

Il caveau si apre se il direttore gira la chiave **e** il cassiere gira la sua. Il campanello suona se preme qualcuno alla porta davanti **oppure** a quella dietro. La luce del frigorifero è accesa se la porta **non** è chiusa. AND, OR e NOT esistevano già prima dei computer.

!gate AND OR NOT

## Tabelle di verità senza dimenticare righe

Le righe si scrivono contando in binario: 00, 01, 10, 11. Con tre ingressi si va da 000 a 111, otto righe.

| A B | A AND B | A OR B | A XOR B |
| 0 0 | 0 | 0 | 0 |
| 0 1 | 0 | 1 | 1 |
| 1 0 | 0 | 1 | 1 |
| 1 1 | 1 | 1 | 0 |

La colonna XOR è l’interruttore delle scale: ogni volta che ne tocchi uno, la luce cambia stato.

## «O» in italiano è ambiguo

«Primo piatto o pizza» al menu fisso vuol dire uno solo: XOR. «Sconto a studenti o disoccupati» vale anche per chi è entrambe le cose: OR. Quando scrivi un programma devi decidere quale dei due intendi.

## La precedenza

Prima NOT, poi AND, infine OR. Nell’algebra di Boole si scrive A·B per AND, A + B per OR: la precedenza è quella che conosci.

```py
piove = True
ombrello = False
auto = True
print(not piove or ombrello and auto)
print((not piove or ombrello) and auto)
print(piove and (ombrello or auto))
---
False
False
True
```

Nel dubbio, metti le parentesi: costano un secondo ed evitano un errore.

## De Morgan con le cartoline

«Non è vero che ho comprato pane **e** latte». Che cosa sappiamo? Che manca **almeno uno** dei due, non che mancano entrambi.

- NOT (A AND B) = (NOT A) OR (NOT B)
- NOT (A OR B) = (NOT A) AND (NOT B)

Il NOT entra nella parentesi, si attacca a ogni lettera e **rovescia l’operatore**.

::: Semplificare una condizione
? Riscrivi senza not: not (eta < 14 or altezza < 140)
Il not entra e or diventa and.
Il contrario di eta < 14 è eta >= 14, non eta > 14.
Il contrario di altezza < 140 è altezza >= 140.
= eta >= 14 and altezza >= 140
:::

## Leggi che accorciano i circuiti

| Legge | Esempio |
| assorbimento | A OR (A AND B) = A |
| complemento | A OR (NOT A) = 1 |
| distributiva | A AND (B OR C) = (A AND B) OR (A AND C) |

L’assorbimento si capisce a parole: «vengo se è sabato, oppure se è sabato e c’è il sole». Il sole è inutile. Meno porte vuol dire un circuito più piccolo, più economico e più fresco.

## Sommare con le porte

Somma due bit. Il risultato ha una cifra e un riporto.

| A B | riporto | somma |
| 0 0 | 0 | 0 |
| 0 1 | 0 | 1 |
| 1 0 | 0 | 1 |
| 1 1 | 1 | 0 |

Guarda le colonne: il riporto è A AND B, la somma è A XOR B. Con due porte hai costruito un **semisommatore**. Mettendone in fila tanti, con qualche porta in più per i riporti, nasce l’ALU.

## Una porta per tutte

Con la sola porta NAND, cioè un AND seguito da un NOT, si costruiscono tutte le altre. Per esempio, collegando lo stesso segnale ai due ingressi si ottiene NOT. Per i fabbricanti è comodo: si ripete sempre lo stesso pezzo.

## Il citofono intelligente

Progetta la regola di apertura di un cancello: si apre se c’è un codice giusto, oppure se qualcuno preme dall’interno; di notte però serve anche che la telecamera funzioni. Scegli tre o quattro lettere, scrivi l’espressione, poi la tabella completa. Sottolinea le righe in cui il cancello si apre e leggile a voce alta: hanno tutte senso? Se una ti sorprende, hai trovato un difetto **prima** di costruirlo.
