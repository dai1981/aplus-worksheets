## Das Drehkreuz am Skilift
```blocks
wenn Karte gelesen
falls Karte gültig, dann
  setze Tor auf offen
  ändere Zähler um 1
sonst
  sage "Bitte zur Kasse"
| Genau ein Teil läuft, nie beide.
```
Die **Bedingung** ist immer eine Ja-Nein-Frage. «Wie alt?» ist keine Bedingung. «Alter kleiner als 6?» schon.

::: Kinderpreis am Lift
? Falls Alter < 6: gratis, sonst falls Alter < 16: 28 Fr., sonst 46 Fr. Was zahlen Personen mit 5, 6, 15 und 16 Jahren?
5 ist kleiner als 6: gratis
6 ist nicht kleiner als 6, aber kleiner als 16: 28
15: 28
16 ist nicht kleiner als 16: 46
= 0, 28, 28 und 46 Fr.
:::

Teste immer die **Grenzen**: den Wert genau darauf, eins darunter und eins darüber. Dort sitzen die meisten Fehler.

## Variable als beschriftete Schachtel
«setze Punkte auf 5» wirft den alten Inhalt weg. «ändere Punkte um 5» legt dazu.

```blocks
setze x auf 2
wiederhole 3-mal
  ändere x um 4
sage x
| Verfolge x: 2, 6, 10, 14.
```

Mach dir eine Tabelle und schreib nach jeder Runde den Wert auf. Computer raten nicht, du auch nicht.

## Zählen, bis etwas passiert
| Schleife | wann |
| wiederhole 10-mal | Anzahl ist bekannt |
| wiederhole bis … | Ende hängt von etwas ab |
| wiederhole fortlaufend | Spiel, Ampel |

Eine Seilbahn lädt Gäste, **bis** zehn eingestiegen sind oder zwei Minuten um sind. Welche Schleife brauchst du? Schreib die Bedingung mit dem Wort «oder».

## Schleife in der Schleife
Die äussere läuft 3-mal, die innere 4-mal: Der Befehl innen läuft 3 × 4 = 12-mal, nicht 7-mal. Ein Schoggi-Automat füllt so eine Schachtel mit drei Reihen zu vier Pralinen.

## Projekt: Dorfquiz in Scratch
Baut ein Quiz über eure Gemeinde mit fünf Fragen. Punkte für richtige Antworten, nach der letzten Frage ein Urteil: 5 Punkte «Einheimisch», 3 bis 4 «Gut unterwegs», sonst «Komm uns besuchen». Zeichnet zuerst das **Flussdiagramm** auf Papier. Lasst jemanden testen, der die Antworten nicht kennt, und notiert, wo die Person hängen bleibt.
