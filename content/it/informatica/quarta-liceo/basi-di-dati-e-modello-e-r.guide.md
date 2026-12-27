## Che cosa non va in questo foglio?

Una scuola di musica annota così le lezioni.

| Allievo e telefono | Corso | Insegnante e telefono |
| Dora, 333 111 | violino | Ferri, 340 777 |
| Dora, 333 111 | canto | Galli, 340 888 |
| Elio, 333 222 | violino | Ferri, 340 777 |

Se Ferri cambia numero, bisogna correggere due righe; se ne dimentichi una, quale telefono è giusto? Se Elio si ritira e cancelli la sua riga, va tutto bene; se si ritirano tutti gli allievi di Galli, sparisce anche Galli. E un insegnante appena assunto, senza allievi, non si può scrivere. Sono le **anomalie** di modifica, cancellazione e inserimento.

La cura: ogni fatto si scrive **una volta sola**.

## Dal racconto allo schema

«Gli allievi si iscrivono ai corsi. Ogni corso è tenuto da un solo insegnante. Di ogni iscrizione si conosce la data.»

- Nomi importanti: Allievo, Corso, Insegnante → **entità**.
- Verbi che collegano: si iscrive, tiene → **associazioni**.
- Dettagli: nome, telefono, data → **attributi**.

La data non descrive l’allievo né il corso: descrive l’**iscrizione**. È un attributo dell’associazione.

## La cardinalità si trova con due domande

1. Un insegnante quanti corsi può tenere? Molti.
2. Un corso da quanti insegnanti è tenuto? Uno.

Dunque è uno a molti. Per le iscrizioni entrambe le risposte sono «molti»: è un’associazione molti a molti. L’errore tipico è fare **una domanda sola**.

## Molti a molti: serve una tabella in più

Non si può mettere una lista di corsi in una cella dell’allievo. Si crea una tabella ponte.

- INSEGNANTE (**id_ins**, nome, telefono)
- CORSO (**id_corso**, titolo, id_ins)
- ALLIEVO (**id_all**, nome, telefono)
- ISCRIZIONE (**id_all, id_corso**, data)

In ISCRIZIONE la chiave primaria è fatta da due campi insieme: Dora può comparire più volte, violino più volte, ma la coppia Dora–violino una sola.

!net ALLIEVO=60,50 ISCRIZIONE=190,50 CORSO=310,50 INSEGNANTE=310,140 ALLIEVO-ISCRIZIONE ISCRIZIONE-CORSO CORSO-INSEGNANTE 380x190 | Quattro tabelle al posto di una.

## Scegliere una buona chiave primaria

| Candidata | Problema |
| nome e cognome | esistono gli omonimi |
| telefono | può cambiare |
| codice fiscale | unico, ma è un dato personale e non tutti lo hanno |
| numero assegnato | nessuno: non dice niente e non cambia mai |

Una chiave deve essere **unica, sempre presente e stabile**.

## L’integrità referenziale

Se in CORSO c’è `id_ins = 9`, in INSEGNANTE deve esistere un 9. Il DBMS lo controlla e rifiuta le righe «orfane». Per questo l’ordine conta: prima inserisci l’insegnante, poi il suo corso; per cancellare si va al contrario.

::: Uno a uno, serve?
? Ogni allievo può noleggiare al massimo uno strumento e ogni strumento va a un allievo solo. Dove metto il collegamento?
Molti allievi portano lo strumento da casa: in ALLIEVO il campo resterebbe spesso vuoto.
Ogni strumento noleggiato ha invece di sicuro un allievo.
= Nella tabella STRUMENTO, con id_all unico
:::

## Perché non basta un foglio elettronico?

Il DBMS fa lavorare molte persone insieme senza che si sovrascrivano, dà permessi diversi a ciascuno e usa le **transazioni**: un bonifico toglie da un conto e aggiunge all’altro, oppure non fa niente. Mai solo metà.

## Il database del condominio

Progetta la base di dati di una biblioteca di condominio: famiglie, libri, prestiti con data di uscita e di rientro. Attenzione: lo stesso libro può essere prestato alla stessa famiglia due volte in anni diversi. La chiave (famiglia, libro) funziona ancora? Disegna lo schema E-R, scrivi le tabelle e inventa tre righe per ognuna. Poi chiedi a un compagno di porre una domanda a cui il tuo schema non sa rispondere.
