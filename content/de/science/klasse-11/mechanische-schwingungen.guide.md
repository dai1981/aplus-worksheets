## Der Kronleuchter im Dom

Der Legende nach beobachtete Galilei als Student einen schwingenden Leuchter im Dom von Pisa und stoppte ihn mit seinem Puls. Ob weit oder kaum ausgelenkt, eine Schwingung dauerte immer gleich lang. Diese Eigenschaft machte Pendeluhren möglich. Häng einen Schlüssel an einen Faden und prüf es nach.

## Was „harmonisch“ bedeutet

Nicht jedes Hin und Her ist harmonisch. Die Bedingung lautet: Die rücktreibende Kraft ist **proportional zur Auslenkung** und zeigt zur Ruhelage.

> F = −D · s

Doppelt so weit gezogen, doppelt so stark zurück. Nur dann ist die Zeit-Kurve ein Sinus. Beim Fadenpendel stimmt das für kleine Winkel, bis etwa 10°. Ein springender Ball schwingt periodisch, aber nicht harmonisch.

## Orte und Größen

| | Umkehrpunkt | Ruhelage |
| Auslenkung | maximal | 0 |
| Geschwindigkeit | 0 | maximal |
| Beschleunigung | maximal | 0 |
| Energie | Lage oder Spannung | Bewegung |

Wo die Geschwindigkeit null ist, ist die Beschleunigung am größten. Das fühlt sich falsch an. Aber genau dort muss ja umgekehrt werden. Mit Ableitungen sieht man es sofort: Aus s = A · sin(ωt) folgt v = A · ω · cos(ωt) und a = −A · ω² · sin(ωt). Also a = −ω² · s.

## Zwei Formeln, zwei Welten

::: Ein Pendel für den Mond
? Ein Sekundenpendel braucht T = 2 s. Wie lang muss es auf der Erde (g = 9,81) und auf dem Mond (g = 1,62) sein?
Umstellen: l = g · T² : (4π²), dabei ist 4π² ≈ 39,5
Erde: 9,81 · 4 : 39,5 ≈ 0,99 m
Mond: 1,62 · 4 : 39,5 ≈ 0,16 m
= etwa 1 m und 16 cm
:::

Beim **Federpendel** (T = 2π · √(m : D)) steht kein g. Es schwingt auf dem Mond genauso. Auf der ISS bestimmt man damit die Körpermasse: Astronautinnen setzen sich auf einen federnden Stuhl, und man misst T.

## Messen wie ein Profi

Stoppe nie **eine** Schwingung. Die Reaktionszeit von 0,2 s würde das Ergebnis ruinieren. Miss zehn und teile durch zehn, dann bleibt ein Fehler von 0,02 s. Beginne in der **Ruhelage** zu stoppen, dort ist das Pendel am schnellsten und der Zeitpunkt am schärfsten. Und zähle beim Start „null“, nicht „eins“.

Trägt man T gegen l auf, entsteht eine gekrümmte Kurve. Trägt man **T² gegen l** auf, wird es eine Gerade, deren Steigung 4π² : g ist. So bestimmst du g mit Faden, Mutter und Handy auf etwa 1 % genau. Dieses **Linearisieren** ist eine der wichtigsten Techniken der Oberstufe.

## Dämpfung und Resonanz

Reibung macht die Amplitude kleiner, die Dauer aber kaum länger. Regt man im richtigen Takt an, schaukelt sich das System auf. Kinder auf der Schaukel wissen das ohne Physik.

- **Nützlich:** Gitarrenkorpus, Radioempfang, Kernspintomografie
- **Gefährlich:** 1940 brach die Tacoma-Brücke, weil Wind sie zum Schwingen brachte. Ihr Fall ist komplizierter als einfache Resonanz, die Bewegung verstärkte sich selbst.

Moderne Hochhäuser tragen oben tonnenschwere Pendel, die gegen das Schwanken arbeiten. Der Berliner Fernsehturm hat ein kleineres in der Spitze.

!draw 360 180 ; - 40,14 40,156 340,156 K 2 ; c R 4 "M44 132C150 126 160 24 186 24S220 134 330 146" ; c B 4 "M44 134C140 126 160 88 184 88S230 134 330 146" ; ~ 186,24 186,156 S 1.5 ; t 186 174 "Eigenfrequenz" 13 ; t 272 46 "wenig gedämpft" 13 R ; t 104 100 "stark gedämpft" 13 B | Resonanzkurven: Amplitude in Abhängigkeit von der Anregungsfrequenz

## Brücke zur Welle

Koppelt man viele Schwinger nebeneinander, wandert die Bewegung weiter: eine **Welle**. In Bayern folgt sie im selben Lernbereich, einschließlich Interferenz und Doppelspalt. In anderen Ländern gehört das zur Qualifikationsphase. Verstehst du hier Phase, Frequenz und Amplitude, ist dort die Hälfte schon getan.

## Drei Behauptungen, begründe

„Bohrt man das Pendel hohl und füllt es mit Sand, der langsam ausläuft, ändert sich T.“ Stimmt das? Denk an den Schwerpunkt. „Verdoppelt man Masse und Federhärte, bleibt T gleich.“ „Eine Uhr mit Pendel geht im Sommer nach.“ Für die letzte brauchst du etwas aus der Wärmelehre der Mittelstufe.
