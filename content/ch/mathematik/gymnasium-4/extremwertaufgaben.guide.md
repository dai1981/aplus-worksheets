## Der rote Faden
!flow Skizze ; Zielfunktion ; Nebenbedingung ; f′ und Ränder

Die Zielfunktion hat zuerst zwei Variablen. Mit der Nebenbedingung wirfst du eine hinaus. Notiere den erlaubten Bereich: Längen sind nicht negativ.

::: Kuhweide am Fluss
? Mit 240 m Draht wird eine rechteckige Weide eingezäunt. Eine Seite ist der Fluss, dort braucht es keinen Draht. Wie gross kann sie werden?
2x + y = 240, also y = 240 − 2x
A(x) = x · (240 − 2x) = 240x − 2x²
A′ = 240 − 4x = 0, x = 60
y = 120
= 7’200 m²
:::

Die halbe Länge des Zauns geht in die Seite am Fluss. Das ist kein Zufall, sondern gilt für jede Zaunlänge.
!fn 0 120 0 80 20 20 (240*x-2*x^2)/100 A,60,72 | Fläche in Aren. Am Rand (0 und 120) ist sie null.

## Mit und ohne Ableitung
Bei Parabeln brauchst du gar keine Ableitung. Der Scheitel liegt in der Mitte der Nullstellen. Bei der Schachtel aus Karton ist die Zielfunktion dritten Grades, dort hilft nur f′.

| Aufgabe | Trick |
| Produkt bei fester Summe | beide gleich gross |
| Abstand minimal | quadrierten Abstand nehmen |
| Quotient | Kehrwert minimieren |

Der zweite Trick erspart die Wurzel. Ein kleiner quadrierter Abstand bedeutet immer auch einen kleinen Abstand.

## Schachtel aus A4
Schneide an jeder Ecke ein Quadrat mit Seite x aus und falte. V(x) = (29.7 − 2x) · (21 − 2x) · x. V′ = 12x² − 202.8x + 623.7 = 0 liefert x ≈ 4.04 und x ≈ 12.86. Die zweite ist unmöglich, denn 2 · 12.86 ist grösser als 21. Bastelt Schachteln mit x = 2, 4 und 6 cm, füllt sie mit Reis und wägt. Bestätigt sich die Rechnung?

## Licht nimmt den schnellsten Weg
Eine Rettungsschwimmerin rennt 6 m/s und schwimmt 1.5 m/s. Der kürzeste Weg ist nicht der schnellste: Sie sollte möglichst lange am Ufer laufen. Leitet man die Gesamtzeit ab, bekommt man das Brechungsgesetz der Optik. Licht «löst» also eine Extremwertaufgabe, wenn es ins Wasser eintritt.

## Johann Bernoullis Preisaufgabe
Auf welcher Bahn rollt eine Kugel am schnellsten von A schräg hinunter nach B? 1696 stellte Johann Bernoulli diese Frage allen Mathematikern Europas. Nicht auf der Geraden! Die Lösung ist eine Zykloide, die zuerst steil fällt. Hier sucht man nicht mehr eine beste **Zahl**, sondern eine beste **Kurve**. Bau zwei Bahnen aus Kabelkanal und lass zwei Murmeln starten.

## Antwort im Klartext
Schreib am Schluss einen ganzen Satz mit Einheit, und beantworte, was gefragt war: x, die Fläche oder beides? Kontrolliere mit zwei Nachbarwerten, ob es wirklich ein Maximum ist.
