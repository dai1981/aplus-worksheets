## Hammer und Feder auf dem Mond

1971 ließ der Astronaut David Scott auf dem Mond einen Hammer und eine Falkenfeder gleichzeitig fallen. Beide landeten im selben Augenblick. Galilei hatte es 370 Jahre vorher behauptet. Auf der Erde bremst die Luft die Feder, und unser Gefühl macht daraus den falschen Satz „Schweres fällt schneller“.

## Was Beschleunigung meint

Von 0 auf 100 in 5 Sekunden, das versteht jeder. 100 km/h sind 27,8 m/s, also kommen in jeder Sekunde 5,6 m/s dazu: a = 5,6 m/s². Die merkwürdige Einheit heißt ausgesprochen „Meter pro Sekunde **pro Sekunde**“.

| Bewegung | a in m/s² |
| ICE beim Anfahren | 0,5 |
| Auto, normal | 2 |
| Vollbremsung | −8 |
| freier Fall | 9,81 |
| Achterbahn | bis 40 |
| Aufprall mit Gurt | −200 |

Auch **Bremsen** und **Kurven** sind Beschleunigungen. In der Kurve bleibt der Tacho gleich, aber die Richtung ändert sich.

## Zwei Diagramme, eine Bewegung

Im **t-v-Diagramm** ist a die Steigung. Und die Fläche darunter? Sie ist der **zurückgelegte Weg**. Mit diesem Trick kommst du ohne Formel aus:

!draw 360 210 ; f H+G "M50 170L230 60L230 170Z" ; r 230 60 90 110 H+G ; - 50,14 50,170 340,170 K 2 ; - 50,170 230,60 320,60 G 4 ; t 24 64 "12" ; t 230 190 "6 s" ; t 320 190 "9 s" ; t 92 22 "v in m/s" 13 ; t 170 148 "36 m" ; t 275 120 "36 m" | Anfahren und dann gleichmäßig weiterfahren

Dreieck: 6 · 12 : 2 = 36 m. Rechteck: 3 · 12 = 36 m. Zusammen 72 m.

Daraus folgt auch die Formel: Beim Anfahren aus der Ruhe ist die Fläche ein Dreieck, {1/2} · t · v, und mit v = a · t wird daraus s = {1/2} · a · t². So musst du sie nicht auswendig lernen.

## Der Sprung vom Zehner

::: Wie schnell ist man unten?
? Ein Springer fällt vom 10-m-Turm (g = 10 m/s², ohne Luft). Fallzeit und Geschwindigkeit beim Eintauchen?
10 = 5 · t², also t² = 2 und t ≈ 1,4 s
v = 10 · 1,4 = 14 m/s
= nach 1,4 s mit 14 m/s, etwa 50 km/h
:::

Vom Fünfer sind es 10 m/s. Doppelte Höhe bedeutet also **nicht** doppelte Geschwindigkeit, nur gut das 1,4-Fache.

## Straßenverkehr mit echten Zahlen

Der Bremsweg wächst mit dem **Quadrat** der Geschwindigkeit. Bei −8 m/s² auf trockener Straße:

- 50 km/h (13,9 m/s): 13,9² : 16 ≈ 12 m
- 100 km/h (27,8 m/s): 27,8² : 16 ≈ 48 m

Dazu kommt eine Sekunde Reaktion: 14 m und 28 m. Bei Nässe verdoppelt sich der Bremsweg ungefähr, bei Eis kann er zehnmal so lang werden. Die Faustformel der Fahrschule (100 m bei Tempo 100) enthält Sicherheitsreserven. Du darfst beides benutzen, solange du sagst, welches.

## Wurf: zwei Bewegungen, die sich nicht stören

Rollst du eine Münze vom Tisch und lässt gleichzeitig eine zweite senkrecht fallen, hörst du **einen** Aufschlag. Waagerecht läuft alles gleichförmig, senkrecht fällt alles wie immer. Probier es mit einem Lineal als Schleuder.

In vielen Ländern gehört der waagerechte Wurf zur 10. Klasse, in anderen erst zur Oberstufe. Die Idee der **Überlagerung** lohnt sich so oder so.

## Richtig aufschreiben

1. Gegeben und gesucht notieren, km/h **sofort** in m/s umrechnen.
2. Skizze oder t-v-Diagramm.
3. Formel, einsetzen, Einheit.
4. Plausibel? Ein Stein, der nach 3 s mit 300 m/s aufschlägt, wäre fast schallschnell. Dann fehlt irgendwo ein Komma.

Und: Im v-t-Diagramm heißt waagerecht **konstantes Tempo**, nicht Stillstand. Im s-t-Diagramm ist es umgekehrt.

## Handylabor

Installiert die kostenlose App phyphox der RWTH Aachen. Sie liest den Beschleunigungssensor aus. Legt das Handy in den Aufzug und startet die Messung. Ihr seht Anfahren, gleichmäßige Fahrt und Bremsen. Warum zeigt der Sensor in der Mitte denselben Wert wie im Stand?
