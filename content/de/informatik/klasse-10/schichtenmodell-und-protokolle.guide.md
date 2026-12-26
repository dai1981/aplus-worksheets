## Zwei Professoren und ihre Dolmetscher

Eine Forscherin in Leipzig und ein Forscher in Kyoto wollen sich austauschen, sprechen aber keine gemeinsame Sprache. Sie redet Deutsch mit ihrer Dolmetscherin, diese schreibt Englisch, eine Sekretärin faxt das Blatt. In Kyoto läuft alles rückwärts. Die Forscher merken davon nichts, und ob gefaxt oder gemailt wird, ist ihnen egal.

So arbeitet das Internet. Jede Schicht spricht scheinbar direkt mit der gleichen Schicht auf der anderen Seite. In Wirklichkeit reicht sie alles nach unten weiter. Der große Vorteil: Man kann **eine Schicht austauschen**, ohne die anderen anzufassen. Deine Webseite funktioniert über WLAN genauso wie über Glasfaser.

## Vier Schichten, vier Adressen

| Schicht | Kennzeichen |
| Anwendung | Name wie www.zoo.example |
| Transport | Portnummer, etwa 443 |
| Internet | IP-Adresse |
| Netzzugang | MAC-Adresse |

Vergleich mit einem Paket: Die IP-Adresse ist Straße und Hausnummer, der Port der Name an der Klingel. Im selben Haus können mehrere wohnen, so wie auf einem Rechner Browser, Mailprogramm und Spiel gleichzeitig laufen.

## Einpacken und Auspacken

Beim Senden steckt jede Schicht die Daten in einen eigenen Umschlag.

!cells Anwendung: Daten* / Transport: TCP! Daten* / Internet: IP~ TCP! Daten* noidx | Jede Schicht stellt ihre Angaben davor. Beim Empfänger werden sie in umgekehrter Reihenfolge entfernt.

Ein Router schaut nur bis zum IP-Umschlag. Was darin steckt, geht ihn nichts an. Der Inhalt bleibt bei https auch für ihn verschlüsselt.

## TCP: der gründliche Bote

Vor der Übertragung begrüßt man sich in drei Schritten:

1. „Können wir reden?“ (SYN)
2. „Ja, hörst du mich auch?“ (SYN-ACK)
3. „Ja, los geht’s.“ (ACK)

Danach bekommt jedes Stück eine Nummer, und der Empfänger bestätigt. Bleibt eine Bestätigung aus, wird noch einmal geschickt.

## UDP: der schnelle Bote

Er wirft die Briefe ein und fragt nicht nach. Für einen Videoanruf ist das genau richtig.

::: TCP oder UDP?
? Entscheide: Programm herunterladen, Online-Rennspiel, E-Mail, Telefonat.
Fehlt beim Programm ein Byte, startet es nicht: TCP. E-Mails müssen vollständig sein: TCP.
Beim Rennspiel und beim Telefonat ist eine alte Information wertlos, Nachliefern würde nur stören: UDP.
= Download und E-Mail TCP, Spiel und Telefonat UDP
:::

## Was beim Klick wirklich passiert

1. DNS fragt nach der IP-Adresse zum Namen.
2. TCP baut eine Verbindung zu Port 443 auf.
3. Browser und Server handeln die Verschlüsselung aus.
4. HTTP bittet: GET /tiger.html.
5. IP bringt die Pakete über viele Router ans Ziel.
6. Ethernet oder WLAN überbrückt jeweils nur ein einziges Teilstück.

Die IP-Adresse des Ziels bleibt auf der ganzen Reise gleich. Die MAC-Adresse wechselt bei jedem Teilstück, denn sie gilt nur im lokalen Netz.

## Und was ist mit den sieben Schichten?

In manchen Büchern steht das OSI-Modell mit sieben Schichten. Es ist ausführlicher und teilt die Anwendung in drei Teile und den Netzzugang in zwei. In der Praxis hat sich TCP/IP mit vier durchgesetzt. Achte in einer Aufgabe darauf, welches gemeint ist.

## Verdrehtes

- „DNS überträgt die Webseite.“ Es liefert nur die Nummer zum Namen. <!--wrong-->
- „UDP ist schlechter als TCP.“ Es ist für andere Aufgaben gemacht. <!--wrong-->
- „Der Port ist die Buchse am Gerät.“ Hier ist eine Nummer gemeint, die ein Programm kennzeichnet. <!--wrong-->
