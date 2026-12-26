## Warum dein Drucker im Nachbarnetz unsichtbar ist

Laptop 192.168.10.20/24, Drucker 192.168.11.5/24. Beide hängen am selben Switch, trotzdem findet der Laptop den Drucker nicht. Er vergleicht nämlich zuerst die **Netzanteile**: 192.168.10 gegen 192.168.11. Verschieden, also schickt er das Paket an den Router. Gibt es dort keinen passenden Weg, war’s das.

Diese eine Entscheidung trifft jedes Gerät vor jedem Paket: direkt zustellen oder dem Router geben?

## Mit der Maske rechnen

Eine IPv4-Adresse hat 32 Bit. Das Präfix sagt, wie viele davon das Netz bezeichnen. In der Subnetzmaske stehen an diesen Stellen Einsen.

| Präfix | letzte Zahl der Maske | Hosts |
| /24 | 0 | 254 |
| /25 | 128 | 126 |
| /26 | 192 | 62 |
| /27 | 224 | 30 |
| /28 | 240 | 14 |

::: In welchem Netz liegt 172.20.5.77/27?
? Bestimme Netzadresse, Broadcast und den nutzbaren Bereich.
32 − 27 = 5 Hostbits, also springen die Netze in 32er-Schritten: 0, 32, 64, 96 …
77 liegt zwischen 64 und 96.
Netzadresse 172.20.5.64, Broadcast eins vor dem nächsten Netz: 172.20.5.95.
= Hosts von 172.20.5.65 bis 172.20.5.94, das sind 30
:::

Die **Sprungweite** erspart dir das Umrechnen in Binärzahlen. Als Probe kannst du trotzdem Bit für Bit UND rechnen: 77 ist 01001101, die Maske 11100000, das Ergebnis 01000000, also 64.

## Teilen eines Netzes

Eine Firma hat 10.0.8.0/24 und will vier gleich große Abteilungsnetze. Zwei zusätzliche Netzbits ergeben 2² = 4 Teilnetze: /26 mit den Netzadressen .0, .64, .128, .192. Jedes geliehene Bit verdoppelt die Zahl der Netze und halbiert ungefähr die Zahl der Hosts.

## Das Gespräch zwischen DHCP und Neuankömmling

Ein Gerät schaltet sich ein und hat noch keine Adresse. Es ruft in die Runde:

1. Discover: „Gibt es hier einen DHCP-Server?“
2. Offer: „Du könntest 192.168.10.42 haben.“
3. Request: „Die nehme ich.“
4. Acknowledge: „Gut, für 24 Stunden. Der Router ist .1, DNS ebenfalls.“

Vergeben wird also nicht nur die Adresse, sondern alles, was man zum Mitreden braucht.

## Zuverlässig über unzuverlässige Wege

IP verspricht nichts. Pakete dürfen verloren gehen, doppelt oder vertauscht ankommen. TCP macht daraus einen lückenlosen Strom mit drei Mitteln: **Sequenznummern**, **Bestätigungen** und **Zeitüberwachung**. Außerdem passt es das Tempo an. Gehen Pakete verloren, deutet TCP das als Stau und sendet langsamer.

UDP lässt das alles weg. Das moderne HTTP/3 baut sogar auf UDP auf und regelt die Zuverlässigkeit selbst, um schneller zu starten.

## NAT: ein Anschluss, viele Geräte

Private Adressen wie 10.x oder 192.168.x werden im Internet nicht weitergeleitet. Der Router ersetzt beim Hinausgehen die Absenderadresse durch seine eigene und merkt sich in einer Tabelle anhand des Ports, wer gefragt hat. Kommt die Antwort, übersetzt er zurück. Mit IPv6 wäre das unnötig, denn dort gibt es 2¹²⁸ Adressen.

## Fehler eingrenzen, Schicht für Schicht

- `ping` auf die eigene Router-Adresse: Funktioniert das lokale Netz?
- `ping` auf eine IP-Adresse im Internet: Stimmt das Routing?
- `ping` auf einen Namen: Arbeitet DNS?
- Browser: Läuft die Anwendung?

Der erste Schritt, der scheitert, zeigt dir die Schicht.

## Zum Abhaken

- „Ein /30-Netz hat 4 Hosts.“ Es hat 4 Adressen, davon 2 für Hosts. <!--wrong-->
- „Router arbeiten mit MAC-Adressen quer durchs Internet.“ Die MAC-Adresse gilt nur bis zum nächsten Router. <!--wrong-->
- „Größeres Präfix, größeres Netz.“ Umgekehrt. <!--wrong-->
