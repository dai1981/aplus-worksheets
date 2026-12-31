## Das Netz im Schulhaus
!net S=182,146,!Switch R=182,80,!Router I=182,20,Internet A=50,206,Laptop B=182,206,Drucker C=314,206,Server T=318,86,Tablet I-R R-S S-A S-B S-C R~T 364x232 | Durchgezogen: Kabel. Gestrichelt: WLAN.

| Gerät | Aufgabe |
| Switch | verbindet Geräte im gleichen Netz |
| Router | verbindet verschiedene Netze |
| Access Point | WLAN-Zugang |

WLAN und Internet sind **nicht** dasselbe. Du kannst vollen WLAN-Empfang haben und trotzdem kein Internet, wenn das Kabel nach draussen tot ist.

## Adressen
Eine IPv4-Adresse besteht aus vier Zahlen von 0 bis 255. 192.168.1.300 kann es nicht geben. Insgesamt sind es rund 4.3 Milliarden, zu wenig für alle Geräte. IPv6 mit 128 Bit löst das.

::: Gleiches Netz?
? Bei Maske 255.255.255.0 müssen die ersten drei Zahlen übereinstimmen. Welche zwei gehören zusammen: 10.3.7.12, 10.3.8.12, 10.3.7.200?
10.3.7 kommt zweimal vor.
= 10.3.7.12 und 10.3.7.200
:::

## Das Telefonbuch heisst DNS
Du tippst meteoschweiz.admin.ch, der Computer braucht eine Nummer. Das **DNS** schlägt nach. Um alle Adressen mit .ch kümmert sich die Stiftung Switch in Zürich. Fällt das DNS aus, scheint das ganze Internet kaputt, obwohl alle Leitungen in Ordnung sind.

## Regeln für jeden Zweck
| Protokoll | wofür |
| HTTPS | Webseiten, verschlüsselt |
| SMTP | Mail versenden |
| IMAP | Mail abholen |
| DHCP | gibt jedem Gerät eine IP |

Ein Protokoll ist wie die Regeln am Funk der Bergrettung: Wer ruft, nennt zuerst den Empfänger, dann sich selbst, und beendet mit «Antworten». Ohne Abmachung reden alle durcheinander.

## Pakete über den Gotthard
!steps Daten zerlegen ; nummerieren ; losschicken ; fehlende neu verlangen ; zusammensetzen

Glasfasern laufen in der Schweiz entlang von Bahnlinien und durch Tunnel. Wird eine beim Baggern durchtrennt, suchen Router in Sekundenbruchteilen einen **anderen Weg**.

::: Wie lange dauert es?
? Ein Video hat 90 MB. Die Leitung schafft 40 Mbit/s.
90 × 8 = 720 Mbit
720 : 40 = 18
= 18 Sekunden
:::

## Selber erkunden
Öffnet die Eingabeaufforderung oder das Terminal. Mit ping switch.ch messt ihr, wie viele Millisekunden ein Signal hin und zurück braucht. Mit tracert (Windows) oder traceroute (Mac) seht ihr jede Zwischenstation. Vergleicht eine Schweizer Seite mit einer aus Neuseeland. Licht legt in der Glasfaser etwa 200’000 km pro Sekunde zurück. Warum kann der Ping nach Neuseeland nie unter etwa 180 ms fallen?
