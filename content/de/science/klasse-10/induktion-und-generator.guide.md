## Faraday dreht die Frage um

Strom erzeugt Magnetismus, das wusste man seit 1820. Michael Faraday, Sohn eines Schmieds und fast ohne Schulbildung, fragte: Geht es auch andersherum? Elf Jahre probierte er. Er legte starke Magnete neben Spulen, und nichts geschah. 1831 bemerkte er endlich: Der Zeiger zuckt nur in dem Moment, in dem sich etwas **ändert**.

## Der eine Satz

> In einer Spule entsteht eine Spannung, solange sich das Magnetfeld in ihr ändert.

„Solange sich ändert“ entscheidet jede Aufgabe:

| Situation | Spannung? |
| Magnet ruht in der Spule | nein |
| Magnet wird hineingeschoben | ja |
| Magnet wird herausgezogen | ja, umgekehrt gepolt |
| Magnet und Spule bewegen sich gemeinsam | nein |
| Nachbarspule wird eingeschaltet | ja, kurz |

Größer wird die Spannung durch schnellere Bewegung, stärkere Magnete, mehr Windungen und einen Eisenkern.

## Lenz: Die Natur wehrt sich

Lass einen starken Magneten durch ein Kupferrohr fallen. Kupfer ist nicht magnetisch, trotzdem schwebt er langsam hinab. Der Induktionsstrom im Rohr erzeugt ein Gegenfeld, das den Magneten bremst. **Lenzsche Regel:** Der Induktionsstrom wirkt immer seiner Ursache entgegen. Wäre es anders, würde sich der Magnet selbst beschleunigen, und man bekäme Energie geschenkt.

Darum wird der Fahrraddynamo schwerer zu drehen, sobald das Licht angeht. Die Energie für die Lampe kommt aus deinen Beinen. Achterbahnen und ICE-Züge bremsen nach demselben Prinzip ohne Berührung.

## Generator: der Motor rückwärts

Dreht sich ein Magnet vor einer Spule, nähert und entfernt sich abwechselnd ein Nord- und ein Südpol. Die Spannung wechselt ständig ihr Vorzeichen: **Wechselspannung**. In Europa 50 Schwingungen pro Sekunde, sie geht also 100-mal pro Sekunde durch null.

!draw 360 190 ; - 30,80 340,80 K 1.5 ; - 30,10 30,150 K 1.5 ; c B 3.5 "M30 80C55 -8 95 -8 120 80S185 168 210 80S275 -8 300 80" ; <> 30,162 210,162 O "" 2.5 ; t 122 182 "20 ms" ; t 326 98 "Zeit" 13 ; t 56 14 "U" | Eine volle Schwingung dauert {1/50} Sekunde.

„230 Volt“ ist ein Mittelwert, der Effektivwert. Die Spitze liegt bei etwa 325 V.

## Transformator: Spannung nach Maß

Zwei Spulen, ein gemeinsamer Eisenkern, keine leitende Verbindung. Der Wechselstrom links ändert ständig das Feld, das induziert rechts eine Spannung. Mit Gleichstrom ändert sich nichts, also passiert auch nichts.

Spannung hoch heißt Strom runter: U₁ · I₁ = U₂ · I₂, ohne Verluste gerechnet. Energie wird nicht vermehrt.

::: Ladegerät
? Ein Trafo macht aus 230 V eine Spannung von 11,5 V. Rechts fließen 2 A. Wie viele Windungen braucht die Sekundärspule bei 2000 links, und wie groß ist der Strom links?
230 : 11,5 = 20, also 2000 : 20 = 100 Windungen
Leistung: 11,5 · 2 = 23 W
23 : 230 = 0,1
= 100 Windungen, 0,1 A
:::

## Warum 380 000 Volt über den Acker laufen

Leitungen werden warm, der Verlust wächst mit dem **Quadrat** der Stromstärke. Zehnfache Spannung heißt bei gleicher Leistung ein Zehntel des Stroms und nur ein **Hundertstel** des Verlusts. Vom Kraftwerk geht es mit 380 kV übers Land, mit 110 kV in die Region, mit 20 kV ins Viertel und mit 230 V in die Steckdose. An jeder Stufe steht ein Transformator. Sehr lange Trassen baut man heute mit Hochspannungs-Gleichstrom, die Umwandlung übernimmt Elektronik.

## Induktion in deiner Küche und Tasche

- **Kochfeld:** Ein Wechselfeld lässt im Topfboden Ströme kreisen, der Topf wird heiß, das Glas kaum. Haftet ein Magnet am Topf, ist er geeignet.
- **Kabelloses Laden:** Trafo ohne Eisenkern, daher ungenau aufgelegt langsamer.
- **Zahnbürste, Gitarren-Tonabnehmer, Ampelschleife** im Asphalt.

## Klausurtraining

Erkläre in einer Kette aus fünf Sätzen, wie Wind dein Handy lädt. Jeder Satz muss mit einer **Ursache** beginnen. Danach die Gegenprobe: Was geschähe an jeder Stelle, wenn das Netz Gleichspannung hätte? Wenn du bei Generator, Trafo und Ladegerät verschiedene Antworten findest, bist du vorbereitet.
