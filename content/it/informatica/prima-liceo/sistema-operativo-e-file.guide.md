## Il direttore che non si vede

Premi Stampa e la stampante parte. Ma il programma di scrittura non sa come parlare con la tua stampante: lo chiede al **sistema operativo**, che lo chiede al **driver**, un programma scritto apposta per quel modello.

!flow programma ; sistema_operativo ; driver ; stampante | Ognuno parla solo con il vicino.

Così chi scrive un programma non deve conoscere tutte le stampanti del mondo.

## Quattro mestieri in uno

| Mestiere | Domanda a cui risponde |
| gestire i processi | chi usa la CPU adesso? |
| gestire la memoria | dove metto questo programma nella RAM? |
| gestire i file | in quale blocco del disco sta la foto? |
| gestire gli utenti | questa persona può aprire questa cartella? |

## Come fanno dieci programmi a girare insieme?

Un core esegue una sola istruzione alla volta. Il sistema operativo dà a ogni processo pochi millesimi di secondo, poi passa al successivo. Il giro è così veloce che la musica non si interrompe mentre scrivi.

Un processo può essere **in esecuzione**, **pronto** (aspetta solo la CPU) oppure **in attesa** (aspetta un dato dal disco o un tasto). Quando un programma «non risponde», spesso sta aspettando qualcosa che non arriva.

## Percorsi: assoluti e relativi

Guarda questo albero di cartelle.

!tree scuola(fisica(moto.pdf,forze.pdf),arte(giotto.jpg))

- Percorso **assoluto**: parte dalla radice. `/home/luca/scuola/fisica/moto.pdf`
- Percorso **relativo**: parte da dove sei. Se sei in `arte`, scrivi `../fisica/moto.pdf`.

I due punti `..` vogliono dire «sali di una cartella». È come dare indicazioni: «via Roma 12, Lecce» funziona sempre; «torna all’angolo e gira a destra» funziona solo da qui.

::: Trova la strada
? Sei nella cartella fisica. Scrivi il percorso relativo di giotto.jpg.
Salgo da fisica a scuola: ..
Scendo in arte: ../arte
Aggiungo il nome del file.
= ../arte/giotto.jpg
:::

## Che cosa dice davvero l’estensione

L’estensione è un’etichetta, non il contenuto. Se scrivi «sale» sul barattolo dello zucchero, dentro resta zucchero. Per lo stesso motivo cambiare .png in .jpg non converte niente.

Attenzione anche alla sicurezza: alcuni sistemi nascondono le estensioni note. Il file `foto.jpg.exe` può apparire come `foto.jpg`, ma è un programma. Attiva la visualizzazione delle estensioni.

## Licenze: gratis non vuol dire libero

| Licenza | Codice visibile | Posso modificarlo |
| software libero | sì | sì, e ridistribuirlo |
| freeware | di solito no | no |
| proprietario | no | no |
| shareware | no | no, e dopo la prova si paga |

«Libero» parla di **libertà**, non di prezzo. LibreOffice è libero e anche gratuito; un browser può essere gratuito senza essere libero.

## Dove sono finiti i miei gigabyte?

Una chiavetta da 64 GB appare come circa 59,6. Nessuno ha rubato niente: chi la vende conta 1 GB come un miliardo di byte, mentre alcuni sistemi dividono per 1024 tre volte di seguito. Le unità con 1024 si chiamano, a rigore, KiB, MiB e GiB.

## Riordina una cartella vera

Scegli la cartella Download. Disegna su carta l’albero che vorresti: al massimo tre livelli e nomi chiari. Una buona regola per i nomi è `2026-02-14_relazione-pendolo.odt`: con la data scritta così, l’ordine alfabetico è anche l’ordine nel tempo. Poi sposta i file e scrivi il percorso assoluto di tre di loro.
