## Regeln, damit man sich versteht

Du rufst bei jemandem an. Es klingelt, die andere Person sagt „Hallo?“, du nennst deinen Namen, erst dann redet ihr. Niemand hat das aufgeschrieben, trotzdem halten sich alle daran. Computer brauchen solche Absprachen auch, nur viel genauer. Eine solche Vereinbarung heißt **Protokoll**.

| Protokoll | Aufgabe |
| HTTPS | Webseiten verschlüsselt laden |
| SMTP | E-Mails verschicken |
| IMAP | E-Mails auf dem Server lesen |
| DNS | Namen in IP-Adressen übersetzen |
| TCP | Pakete vollständig und geordnet liefern |

## Der Aufbau eines kleinen Netzes

!net I=182,26,Internet R=182,86,!Router S=182,146,!Switch A=52,206,PC B=182,206,Drucker C=312,206,Server T=316,86,Tablet I-R R-S S-A S-B S-C R~T 364x232 | Durchgezogen ist Kabel, gestrichelt ist WLAN.

Der **Switch** verbindet Geräte im selben Haus und schickt Daten gezielt an das richtige Kabel. Der **Router** steht an der Grenze zwischen zwei Netzen. Zu Hause steckt beides meist in einem einzigen Kasten, dazu noch der Sender für das WLAN. Deshalb werden die Begriffe so oft durcheinandergebracht.

## Fragen und Antworten: Client und Server

Client heißt wörtlich Kunde. Er bestellt etwas, der Server liefert. Ein Gerät kann beides sein. Dein Laptop ist Client, wenn du ein Video ansiehst. Gibst du darauf einen Ordner für deine Geschwister frei, wird er für sie zum Server. Es kommt auf die **Rolle** an und nicht auf die Bauart.

## Zwei Adressen für ein Gerät

- Die **MAC-Adresse** bekommt die Netzwerkkarte in der Fabrik. Sie gleicht einer Fahrgestellnummer.
- Die **IP-Adresse** vergibt das Netz. Sie gleicht einer Hausanschrift: Ziehst du um, bekommst du eine neue.

Zu Hause sehen IP-Adressen oft so aus: 192.168.178.23. Jede der vier Zahlen liegt zwischen 0 und 255, denn dahinter stecken je 8 Bit. Weil diese Adressen weltweit knapp geworden sind, gibt es zusätzlich IPv6 mit viel längeren Nummern.

::: Kann das stimmen?
? Welche ist keine gültige IPv4-Adresse: 10.0.0.7, 172.16.300.4 oder 192.168.2.1?
Jede Zahl muss zwischen 0 und 255 liegen.
300 ist zu groß.
= 172.16.300.4
:::

## Eine Leitung, viele Gespräche

Würde ein Download die Leitung ganz belegen, müssten alle anderen warten. Darum zerlegt man Daten in Pakete. Sie teilen sich die Leitung wie Autos eine Straße: dein Video, die E-Mail deines Vaters und das Update der Spielkonsole im Wechsel. Geht ein Paket verloren, wird nur dieses eine Stück wiederholt.

## Fehlersuche in fünf Schritten

1. Haben andere Geräte Internet? Wenn nicht, liegt es am Router oder am Anbieter.
2. Leuchtet die Lampe am Kabel? Ist das WLAN eingeschaltet?
3. Lassen sich andere Webseiten öffnen? Dann streikt nur diese eine.
4. Gerät neu verbinden.
5. Router kurz vom Strom trennen. Vorher alle fragen, die gerade online sind.

## Was man leicht glaubt

- „Ein Server ist ein riesiger Spezialrechner.“ Auch ein Einplatinencomputer in der Größe einer Scheckkarte kann einer sein. <!--wrong-->
- „Alle Pakete nehmen denselben Weg.“ Sie können verschieden reisen und vertauscht ankommen. <!--wrong-->
- „Mehr Balken beim WLAN heißt schnelleres Internet.“ Die Balken zeigen nur, wie gut der Funk zum Router ist. <!--wrong-->

## Spielt es nach

Schreibt einen Satz auf acht nummerierte Zettel. Drei Mitschülerinnen sind Router und geben die Zettel an beliebige Nachbarn weiter. Einer „verliert“ heimlich ein Stück. Schafft es der Empfänger, den Satz zu lesen und das fehlende Teil anzufordern?
