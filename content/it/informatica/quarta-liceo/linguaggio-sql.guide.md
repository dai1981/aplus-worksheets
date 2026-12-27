## Dire che cosa, non come

In Python spieghi **come** cercare: un ciclo, un confronto, una lista. In SQL dici **che cosa** vuoi e il DBMS sceglie la strada. Useremo una piccola tabella di rifugi alpini.

| RIFUGIO: nome | valle | quota | posti |
| Aquila | Fassa | 2300 | 60 |
| Cima | Fassa | 2750 | 35 |
| Delfi | Aosta | 1900 | 80 |
| Erica | Aosta | 2500 | 40 |
| Fonte | Aosta | 2100 | 25 |

## Filtrare e ordinare

```sql
SELECT nome, quota
FROM RIFUGIO
WHERE valle = 'Aosta' AND posti >= 40
ORDER BY quota DESC;
```

Risultato: Erica 2500, Delfi 1900. Fonte è esclusa dai posti, Aquila e Cima dalla valle.

Per i testi, `LIKE ’A%’` trova ciò che inizia per A; `%` sta per «qualsiasi cosa». Per i campi vuoti si scrive `IS NULL`, mai `= NULL`: un valore sconosciuto non è uguale a niente.

## L’ordine in cui si scrive e quello in cui si esegue

!steps FROM ; WHERE ; GROUP BY ; HAVING ; SELECT ; ORDER BY | L’ordine reale di esecuzione.

Questo elenco spiega molti errori. WHERE lavora **prima** dei gruppi: non può sapere quanti rifugi ha una valle. Per quello c’è HAVING, che viene dopo.

## Riassumere per gruppi

```sql
SELECT valle, COUNT(*) AS rifugi, SUM(posti) AS letti
FROM RIFUGIO
WHERE quota > 2000
GROUP BY valle
HAVING COUNT(*) >= 2;
```

Seguiamolo a mano.

1. WHERE toglie Delfi, che sta a 1900.
2. Fassa resta con Aquila e Cima; Aosta con Erica e Fonte.
3. Letti: 60 + 35 = 95 e 40 + 25 = 65.
4. HAVING: entrambe le valli hanno 2 rifugi, restano tutte e due.

Regola: nel SELECT di una query con GROUP BY possono stare solo i campi del raggruppamento e le funzioni di aggregazione. Chiedere anche `nome` non ha senso: quale dei due?

## JOIN: ricucire le tabelle

Una seconda tabella contiene le prenotazioni: PRENOTA (id, rifugio, notti).

| PRENOTA: id | rifugio | notti |
| 1 | Cima | 2 |
| 2 | Erica | 1 |
| 3 | Cima | 3 |

```sql
SELECT R.nome, SUM(P.notti) AS totale
FROM RIFUGIO R JOIN PRENOTA P ON R.nome = P.rifugio
GROUP BY R.nome;
```

Risultato: Cima 5, Erica 1. Aquila, Delfi e Fonte non compaiono, perché il JOIN tiene solo le righe con un compagno. Per vederle, con un totale vuoto, serve `LEFT JOIN`.

Se dimentichi la condizione ON, si accoppiano tutte le righe con tutte: 5 × 3 = 15 righe, quasi tutte assurde. Un risultato troppo lungo è il sintomo.

::: Una domanda dentro un’altra
? Come si trovano i rifugi più alti della media?
Prima serve la media: SELECT AVG(quota) FROM RIFUGIO. Vale 2310.
Poi si confronta ogni quota con quel numero.
= SELECT nome FROM RIFUGIO WHERE quota > (SELECT AVG(quota) FROM RIFUGIO); → Cima, Erica
:::

## Modificare con prudenza

```sql
UPDATE RIFUGIO SET posti = posti + 10 WHERE nome = 'Cima';
DELETE FROM RIFUGIO WHERE quota < 2000;
```

Abitudine salvavita: prima esegui un SELECT con **lo stesso WHERE** e guarda quali righe tocchi. Solo dopo cambi SELECT in DELETE.

## Il pericolo delle virgolette

Se un sito incolla ciò che scrivi direttamente nella query, un malintenzionato può scrivere pezzi di SQL al posto del proprio nome. Si chiama **SQL injection**. Chi programma usa le query con parametri, in cui il testo dell’utente resta sempre e solo testo.

## Il detective del museo

Crea su carta due tabelle: VISITATORE (id, nome, eta) e INGRESSO (id_visitatore, giorno, sala), con otto righe in tutto. Inventa cinque domande, per esempio «chi è entrato in almeno due sale venerdì?». Scambiale con un compagno: lui scrive le query, tu calcoli i risultati a mano. Se differiscono, chi ha ragione?
