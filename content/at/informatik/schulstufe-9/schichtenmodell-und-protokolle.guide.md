## Brief im Kuvert im Postsack
!steps Netzzugang: Kabel, WLAN ; Internet: IP ; Transport: TCP, UDP ; Anwendung: HTTP, DNS | Von unten nach oben: Jede Schicht benützt nur die direkt unter ihr.
Beim Senden packt jede Schicht einen eigenen **Kopf** davor, beim Empfangen wird er wieder abgenommen. Der Webserver muss nicht wissen, ob du am Kabel oder im Railjet hängst.

| Schicht | Adresse | Frage |
| Anwendung | URL | Was? |
| Transport | Port | Welches Programm? |
| Internet | IP | Welcher Rechner? |
| Netzzugang | MAC | Welche Karte hier im Raum? |

## Händeschütteln
!flow SYN ; SYN-ACK ; ACK ; Daten | „Hörst du mich?“ – „Ja, du mich auch?“ – „Ja.“
TCP nummeriert, bestätigt und schickt nach. UDP ruft einfach los. Beim Videotelefonat ist ein kleiner Aussetzer besser als eine Sekunde Pause, darum **UDP**. Bei der Überweisung wäre das ein Unglück.

::: TCP oder UDP?
? E-Mail, Onlinespiel, Webseite, DNS-Anfrage
Muss jedes Byte ankommen oder zählt das Tempo?
= TCP, UDP, TCP, meist UDP
:::

## Teilnetze
/24 heißt: Die ersten 24 Bit sind das Netz, 8 Bit bleiben für Geräte.
::: Wie viele Geräte?
? 10.4.7.0/26
32 − 26 = 6 Bit
2 hoch 6 ergibt 64
= 62 Geräte, denn die erste Adresse ist das Netz, die letzte der Rundruf
:::
Liegen 10.4.7.60 und 10.4.7.70 im selben Netz? Nein, die Grenze ist nach der **63**.

## Eine Webseite von Hand
```text
GET /zug HTTP/1.1
Host: beispiel.at

HTTP/1.1 200 OK
Content-Type: text/html
```
| Code | heißt |
| 200 | alles gut |
| 301 | umgezogen |
| 403 | verboten |
| 404 | gibt es nicht |
| 500 | Server hat einen Fehler |

## Fehlersuche von unten nach oben
Leuchtet das Lämpchen? Habe ich eine IP? Antwortet der Router? Antwortet 1.1.1.1? Geht der **Name**? Die erste Stufe, die scheitert, zeigt die Schicht.

## Firewall und VPN
Die Firewall schaut auf Adresse und Port und lässt durch oder nicht. Ein VPN steckt ganze Pakete verschlüsselt in andere Pakete. Es macht dich gegenüber dem Kaffeehaus-WLAN unsichtbar, aber der VPN-Anbieter sieht dafür **alles**.

## Mitschauen
Öffne im Browser die Entwicklerwerkzeuge (F12), Reiter Netzwerk, und lad die Seite einer Zeitung. Wie viele Anfragen gehen hinaus? Wie viele an **fremde** Domains? Welche davon brauchst du, um den Artikel zu lesen?
