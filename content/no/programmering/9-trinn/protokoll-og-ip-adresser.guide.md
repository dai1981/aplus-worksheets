## En telefonsamtale har også protokoll
Du sier «hallo», den andre svarer, dere snakker etter tur, og dere avslutter. Bryter noen mønsteret, blir det kaos. Datamaskiner er verre: De tåler ingen avvik.
| Protokoll | Oppgave | Hverdagsbilde |
| IP | adresse og ruting | gateadressen |
| TCP | alt fram, i rekkefølge | rekommandert brev |
| UDP | raskt, uten kvittering | rope over gata |
| DNS | navn til adresse | telefonkatalogen |
| HTTPS | nettside, kryptert | lukket konvolutt |
| SMTP | sende e-post | postkassa |
Videosamtaler bruker UDP. Et tapt bilde er bedre enn å vente på det.
## Når du skriver en adresse
!flow du_skriver_navnet ; DNS_svarer_med_IP ; TCP_hilser ; HTTPS_henter_siden | Alt på en brøkdel av et sekund.
Slutter DNS å virke, ser det ut som «hele internett er nede», selv om linja er i orden.
Domener som slutter på .no, styres av Norid i Trondheim. For å eie ett må du ha norsk adresse og være registrert.
## Les IP-adressen
Fire tall fra 0 til 255, for hvert er én byte. 192.168.300.4 kan ikke finnes.
::: Samme nettverk?
? Nettmasken er /24. Er 192.168.5.37 og 192.168.6.12 i samme nettverk?
De tre første tallene må være like
192.168.5 og 192.168.6 er ulike
= Nei. Trafikken må gjennom ruteren
:::
Et /24-nett har 256 adresser. To er opptatt til nettet selv og til kringkasting, så 254 er til enheter.
Adresser som begynner på 192.168 eller 10, er *private*. Millioner av hjem bruker de samme. Utad deler dere én.
## HTTPS sier ikke alt
Hengelåsen betyr at ingen kan lese underveis. Den betyr *ikke* at nettbutikken er ærlig. Svindlere har også hengelås. Les selve navnet i adressen.
## Finn veien
Åpne kommandolinja og skriv `ping vg.no` og `tracert udir.no` (`traceroute` på Mac). Hvor mange hopp er det? Hvilket ledd tar lengst tid? Prøv en server i Australia. Lyset i fiberen går 200 000 km i sekundet: Regn ut kortest mulig tid, og sammenlikn.
