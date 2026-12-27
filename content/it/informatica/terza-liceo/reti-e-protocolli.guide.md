## Una lettera dentro quattro buste

Scrivi un messaggio. Lo metti in una busta con il numero dell’appartamento, quella in una busta con l’indirizzo del palazzo, quella in una con il nome del corriere di oggi. A destinazione si aprono in ordine inverso. In rete si chiama **incapsulamento**.

| Livello | Che cosa aggiunge | Domanda |
| applicazione | il messaggio, per esempio HTTP | che cosa dico? |
| trasporto | le porte | a quale programma? |
| rete | gli indirizzi IP | a quale computer? |
| collegamento | gli indirizzi MAC | a quale vicino, adesso? |

La busta del corriere cambia a ogni tappa: l’indirizzo MAC riguarda solo il tratto in corso. L’indirizzo IP resta quello del destinatario fino alla fine.

## Switch e router

!net PC1=50,40 PC2=50,130 Switch=160,85 Router=270,85 Internet=360,85 PC1-Switch PC2-Switch Switch-Router Router-Internet 420x170 | Lo switch unisce la LAN, il router la collega fuori.

Come decide un computer se deve passare dal router? Confronta la parte di rete del suo indirizzo con quella del destinatario. Se è uguale consegna direttamente, altrimenti manda tutto al router, che nelle impostazioni si chiama **gateway**.

## Leggere una maschera

Con /24 i primi tre numeri sono la rete. Ma la maschera può cadere anche a metà di un numero.

::: Sono vicini di casa?
? I computer 192.168.10.70 e 192.168.10.140 hanno maschera /26. Sono nella stessa rete?
/26 lascia 32 − 26 = 6 bit agli host: blocchi da 64 indirizzi.
I blocchi partono da 0, 64, 128, 192.
70 sta nel blocco da 64 a 127; 140 nel blocco da 128 a 191.
= No: per parlarsi hanno bisogno del router
:::

In ogni blocco il primo indirizzo è il nome della rete e l’ultimo il broadcast. Con /26 restano dunque 62 host.

## TCP o UDP?

TCP è una raccomandata: numera i pezzi, aspetta le ricevute, rispedisce ciò che manca. UDP è un volantino: parte e basta.

| Situazione | Protocollo | Motivo |
| scaricare un programma | TCP | un byte sbagliato lo rovina |
| videochiamata | UDP | un pezzo in ritardo non serve più |
| domanda al DNS | UDP | breve; se non arriva, si rifà |

Prima di inviare dati, TCP si presenta con tre messaggi: SYN, SYN-ACK, ACK. «Mi senti?» «Ti sento, e tu?» «Anch’io.»

## Perché spezzare in pacchetti?

Con un file intero, una sola interferenza costringerebbe a ricominciare tutto. Con i pacchetti si rispedisce solo quello perduto. Inoltre molte conversazioni condividono lo stesso cavo, e se una strada si interrompe i pacchetti ne prendono un’altra.

## Bit al secondo e byte

Le velocità si danno in **bit**, i file in **byte**. Prima di dividere, moltiplica per 8.

::: Quanto aspetto?
? Un video da 450 MB su una linea da 60 Mbit/s: quanto tempo serve, come minimo?
450 MB sono 450 × 8 = 3600 Mbit.
3600 : 60 = 60
= 60 secondi; nella realtà un po’ di più, perché anche le buste occupano spazio
:::

Attento a non confondere due misure. La **banda** è quanto è largo il tubo, la **latenza** è quanto ci mette la prima goccia ad arrivare. Per un film conta la prima, per un gioco in linea la seconda.

## Guasto: da dove comincio?

Sali un livello alla volta. Il cavo è collegato? Ho un indirizzo IP? Raggiungo il router? Raggiungo un indirizzo esterno? I nomi vengono tradotti? Il primo «no» indica il livello malato. Cambiare impostazioni a caso, invece, aggiunge guasti nuovi.

## Pacchetti umani

In classe scrivete una frase di dodici parole su sei foglietti, due parole ciascuno, con numero d’ordine, mittente e destinatario. Fateli passare di banco in banco per strade diverse. L’insegnante ne fa sparire uno. Il destinatario riordina, scopre quale manca e lo richiede. Poi rifate tutto senza numeri: che cosa non funziona più?
