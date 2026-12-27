## Un palazzo con un solo indirizzo

La posta arriva al palazzo; il portiere legge il numero dell’interno. L’indirizzo IP è il palazzo, la **porta** è l’interno. Sullo stesso server possono abitare un sito web, la posta e un archivio di file.

| Porta | Servizio |
| 22 | SSH, accesso remoto cifrato |
| 25 | SMTP, invio della posta |
| 53 | DNS |
| 80 e 443 | HTTP e HTTPS |
| 993 | IMAP cifrato, lettura della posta |

## Arrivare in una rete nuova

Accendi il portatile in una biblioteca. Non hai nessun indirizzo e non conosci nessuno. Il DHCP risolve in quattro battute.

1. **Discover**: «c’è qualcuno che assegna indirizzi?», gridato a tutti.
2. **Offer**: «ti propongo questo».
3. **Request**: «accetto», ancora a tutti, così gli altri server lo sanno.
4. **Ack**: «è tuo per otto ore».

Insieme all’indirizzo arrivano la maschera, il gateway e il server DNS. Il tempo limitato, il **lease**, permette di riutilizzare gli indirizzi di chi se ne va.

Se vedi un indirizzo che inizia con 169.254, il computer se l’è dato da solo: il DHCP non ha risposto.

## NAT: il centralino

In casa dieci dispositivi hanno indirizzi privati, ma il gestore ne dà uno solo pubblico. Il router tiene una tabella.

| Dentro | Fuori |
| 192.168.1.10, porta 51000 | porta 40001 |
| 192.168.1.23, porta 51000 | porta 40002 |

Le risposte per la porta 40002 tornano al secondo dispositivo. Anche se i due hanno usato la stessa porta interna, fuori si distinguono. Dall’esterno, invece, nessuno può iniziare una conversazione: nella tabella non c’è una riga. Per offrire un servizio da casa bisogna aggiungerla a mano (port forwarding).

## Il viaggio di una e-mail

!flow mittente ; server_del_mittente ; server_del_destinatario ; destinatario | SMTP spinge, IMAP ritira.

SMTP consegna da server a server. Il DNS indica con un record **MX** quale server riceve la posta di un dominio. Con IMAP i messaggi restano sul server e li vedi uguali da telefono e computer; con POP3 di solito si scaricano su un solo dispositivo.

## Cloud: tre livelli di comodità

Pensa alla pizza. Comprarla surgelata, farsela portare o mangiarla al ristorante: cambia quanto lavoro resta a te.

| Modello | Il fornitore dà | Tu gestisci |
| IaaS | macchine virtuali e rete | sistema, programmi, dati |
| PaaS | anche l’ambiente per i programmi | programma e dati |
| SaaS | l’applicazione pronta | solo i tuoi dati |

Una casella di posta via web è SaaS. In tutti e tre i casi la responsabilità dei **dati** resta anche tua. E «nuvola» è una metafora: sono edifici pieni di computer, con consumi, guasti e leggi del Paese in cui si trovano.

## VPN e firewall

Il **firewall** confronta ogni pacchetto con un elenco di regole, dall’alto verso il basso, e applica la prima che corrisponde. L’ultima regola dovrebbe dire: vieta tutto il resto.

La **VPN** scava un tunnel cifrato fino a un server di fiducia: da lì in poi sembri collegato da quella rete. Non rende invisibili: chi gestisce la VPN vede ciò che prima vedeva il gestore.

::: Diagnosi
? In ufficio http://10.0.0.5 si apre, http://intranet no. Un altro PC le apre tutte e due. Che cosa controlli?
Il server risponde: rete e servizio funzionano.
Manca solo la traduzione del nome, e solo su quel PC.
= Il server DNS impostato su quel computer
:::

## Radiografia di casa

Chiedi il permesso a chi gestisce la rete di casa. Trova sul tuo dispositivo indirizzo IP, maschera, gateway e DNS. Disegna la mappa dei dispositivi collegati: quanti ne avevi dimenticati, tra televisore e stampante? Per ognuno scrivi se è client, server o entrambi e quale servizio usa. Cancella gli indirizzi dal disegno prima di mostrarlo ad altri.
