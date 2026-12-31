## Treppe bauen
Ziel ist die **Stufenform**: unten eine Unbekannte, in der Mitte zwei, oben drei. Von unten nach oben rechnest du dich hinauf.

!flow drei Gleichungen ; x zweimal weg ; y einmal weg ; rückwärts einsetzen

Wichtig: Aus drei Gleichungen musst du **zwei verschiedene** neue ohne x machen. Benutzt du dabei die dritte gar nicht, drehst du dich im Kreis und landest bei 0 = 0.

::: Schritt für Schritt
? I: x + y + z = 6, II: 2x − y + z = 3, III: x + 2y − z = 2
II − 2·I: −3y − z = −9
III − I: y − 2z = −4
aus der letzten: y = 2z − 4
einsetzen: −6z + 12 − z = −9, also z = 3
y = 2, x = 1
= (1 | 2 | 3)
:::

Probe in allen drei: 6, 3, 2. Stimmt.

## Nur Zahlen schreiben
Fachleute lassen x, y, z weg und notieren die Koeffizienten in einer **Matrix**. Erlaubt sind: Zeilen vertauschen, eine Zeile mit einer Zahl (nicht 0) multiplizieren, ein Vielfaches einer Zeile zu einer anderen addieren. Das ist der Gauss-Algorithmus, und genau so rechnet dein Computer.

## Geometrisch gesehen
Jede Gleichung ist eine Ebene im Raum. Drei Ebenen treffen sich im Normalfall in einem Punkt, wie Boden und zwei Wände in der Zimmerecke.

| Lage der Ebenen | Lösungen |
| Zimmerecke | genau eine |
| Buchseiten am Rücken | eine ganze Gerade |
| Zeltform (Prisma) | keine |

Beim Rechnen erkennst du den zweiten Fall an 0 = 0, den dritten an einem Widerspruch.

## Parabel durch drei Punkte
Gesucht ist y = ax² + bx + c durch (0 | 1), (1 | 4) und (2 | 11). Der erste Punkt liefert c = 1. Dann a + b = 3 und 4a + 2b = 10, also a = 2, b = 1. Zu drei Punkten mit verschiedenen x gibt es immer genau eine solche Kurve (oder Gerade).

## Stromnetze
Der Physiker Gustav Kirchhoff formulierte die Regeln, nach denen sich Strom an Knoten aufteilt. Jeder Knoten ergibt eine Gleichung, jede Masche auch. Bei drei Zweigen hast du drei Unbekannte. Die Netzgesellschaft Swissgrid löst täglich Systeme mit Tausenden davon.

## Müsli mischen
Aus Haferflocken, Nüssen und Trockenfrüchten sollen 500 g Müesli mit festgelegtem Eiweiss- und Zuckeranteil entstehen. Lies die Nährwerte auf den Packungen, stell drei Gleichungen auf und löse. Kommt eine negative Menge heraus, ist dein Wunsch unerfüllbar. Übrigens: Das Birchermüesli erfand der Aarauer Arzt Maximilian Bircher-Benner um 1900 in Zürich.
