## Eine Postkarte mit vier Umschlägen
!cells Anwendung: Daten* / Transport: TCP! Daten* / Internet: IP~ TCP! Daten* / Netzzugang: MAC IP~ TCP! Daten* noidx | Jede Schicht verpackt, was sie von oben bekommt.

| Schicht | Frage | Adresse |
| Anwendung | Was wird gesagt? | URL |
| Transport | Welches Programm? | Port |
| Internet | Welcher Rechner? | IP |
| Netzzugang | Welches Gerät nebenan? | MAC |

Unterwegs öffnet ein Router nur bis zur **Internetschicht**. Die MAC-Adresse wechselt bei jedem Sprung, die IP-Adresse des Ziels bleibt.

## TCP oder UDP?
TCP schüttelt zuerst dreimal die Hand: SYN, SYN-ACK, ACK. Es nummeriert, bestätigt, wiederholt. UDP schickt einfach los.

| Anwendung | besser |
| E-Banking | TCP |
| Videoanruf | UDP |
| Dateidownload | TCP |
| DNS-Anfrage | meist UDP |

Beim Videoanruf nützt ein verspätetes Bild nichts mehr. Lieber ein kurzes Ruckeln als drei Sekunden Rückstand.

::: Handschlag kostet Zeit
? Ein Server in Sydney hat 300 ms Ping. TCP-Verbindung: 1 Umlauf, TLS 1.3: 1, Anfrage und Antwort: 1. Wann erscheint das erste Byte?
3 · 300 = 900
= nach fast einer Sekunde, egal wie viele Mbit/s das Abo hat
:::

Deshalb stellen grosse Anbieter Server in Zürich und Genf auf.

## Subnetze rechnen
::: Informatikzimmer
? 172.16.4.0/26. Wie viele Geräte passen hinein, und was ist die Broadcast-Adresse?
32 − 26 = 6 Hostbits, 2⁶ = 64 Adressen
minus Netz- und Broadcast-Adresse: 62
letzte Adresse: 172.16.4.63
= 62 Geräte, Broadcast .63
:::

```py
import ipaddress
n = ipaddress.ip_network("172.16.4.0/26")
print(n.netmask, n.num_addresses - 2, n.broadcast_address)
print(ipaddress.ip_address("172.16.4.70") in n)
---
255.255.255.192 62 172.16.4.63
False
```

## Ports und Firewall
80 HTTP, 443 HTTPS, 53 DNS, 22 SSH, 25 SMTP. Eine Firewall lässt nur bestimmte Kombinationen durch. Ein offener Port ist wie eine unverschlossene Tür: nicht schlimm, solange dahinter niemand unvorsichtig ist.

## Swiss Internet Exchange
Damit ein Mail von Bern nach Thun nicht über Frankfurt reist, treffen sich Netze an Austauschpunkten wie **SwissIX** in Zürich. Netze sagen einander mit dem Protokoll BGP, welche Adressen sie erreichen. Es beruht weitgehend auf Vertrauen. 2019 leitete eine Fehlkonfiguration bei einem Schweizer Rechenzentrum für zwei Stunden europäischen Mobilfunkverkehr über China um. An der ETH entwickelt man mit **SCION** eine Alternative, bei der die Absender den Weg bestimmen. Die Schweizer Banken nutzen sie bereits.

## Mitschneiden mit Wireshark
Zeichnet im **eigenen** Netz den Aufruf einer Webseite auf. Filtert nach dns, dann nach tcp.flags.syn == 1. Findet die drei Pakete des Handschlags und notiert Ports und Sequenznummern. Was könnt ihr bei HTTPS lesen, was nicht? Fremden Verkehr mitzuschneiden, ist strafbar.
