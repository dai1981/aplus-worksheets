## Daheim und draußen
!net L=50,40,Laptop H=50,150,Handy R=160,95,!Router A=262,95,Anbieter I=372,95,!Internet L-R H~R R-A A-I 430x190 | Gestrichelt: WLAN. Der Router steht an der Grenze.
Innen hat jedes Gerät eine private Adresse, meist 192.168.x.x. Nach außen treten alle mit **einer** gemeinsamen Adresse auf. Der Router merkt sich, wer welche Seite bestellt hat.

## IP-Adresse prüfen
| Adresse | gültig? |
| 10.0.0.7 | ja |
| 192.168.300.1 | nein, höchstens 255 |
| 172.16.4 | nein, vier Teile |

Jeder Teil hat 8 Bit. Zusammen sind es 32 Bit und rund 4,3 Milliarden Adressen, weniger als Menschen. Deshalb kommt **IPv6** mit 128 Bit.

## DNS: Telefonbuch
Für schule.at merkst du dir den Namen, die Maschine braucht eine Nummer. Fällt der DNS-Dienst aus, „geht das Internet nicht“, obwohl alle Leitungen in Ordnung sind. Die Endung **.at** verwaltet nic.at in Salzburg, mehr als 1,4 Millionen Namen sind vergeben.

::: Fehler finden
? Eine Seite lädt nicht. Eine andere schon. Was ist es wohl nicht?
Kabel, WLAN und Router funktionieren ja.
= Vermutlich liegt es am Server der einen Seite.
:::

## Protokolle sind Höflichkeitsregeln
Am Telefon: „Hallo“, „Ja, bitte?“, reden, „Baba“. Rechner machen es genauso.
| Protokoll | wofür |
| HTTPS | Webseiten, verschlüsselt |
| SMTP | Mail verschicken |
| IMAP | Mail abholen |
| DHCP | Adresse zuteilen |
| MQTT | Sensoren im Smart Home |

## Bandbreite und Latenz
Bandbreite ist, wie **viel** auf einmal kommt, Latenz, wie **lang** es dauert, bis das erste ankommt. Ein Lkw voller Festplatten von Wien nach Bregenz hätte enorme Bandbreite und sieben Stunden Latenz. Beim Spielen zählt Latenz, beim Film Bandbreite.

::: Download
? 750 MB bei 50 Mbit/s
750 · 8 = 6000 Mbit
6000 : 50 = 120
= 2 Minuten, im besten Fall
:::
Bit und Byte **nicht** verwechseln, sonst irrst du dich um das Achtfache.

## Offenes WLAN
Im Zug oder Kaffeehaus kann theoretisch jeder mithören. HTTPS schützt den Inhalt. Trotzdem: Bankgeschäfte lieber über das Handynetz.

## Ping messen
Öffne die Eingabeaufforderung und tippe ping orf.at und danach eine Adresse in Neuseeland. Vergleich die Millisekunden. Warum kann die zweite Zahl **nie** unter etwa 180 fallen, egal wie gut die Technik wird?
