## Hilfspaket aus dem Flugzeug

Ein Flugzeug soll ein Paket auf ein Feld werfen. Lässt der Pilot genau über dem Ziel los, landet es Hunderte Meter zu weit. Denn das Paket behält die Geschwindigkeit des Flugzeugs. Wann muss er abwerfen? Mit zwei Zeilen Rechnung wissen wir es.

::: Abwurfpunkt
? Höhe 125 m, Geschwindigkeit 60 m/s, g = 10 m/s², ohne Luft. Wie weit vor dem Ziel?
Senkrecht: 125 = 5 · t², also t² = 25, t = 5 s
Waagerecht: 60 · 5 = 300
= 300 m vorher
:::

Aus Sicht des Piloten fällt das Paket genau unter ihm senkrecht hinab. Vom Boden aus sieht man eine Parabel. Beides ist richtig, das **Bezugssystem** ist verschieden.

## Das Unabhängigkeitsprinzip

Zerlege jede Wurfbewegung in zwei Spalten und mische sie nie:

| | waagerecht (x) | senkrecht (y) |
| Beschleunigung | 0 | g |
| Geschwindigkeit | v₀ | g · t |
| Weg | v₀ · t | {1/2} · g · t² |

Verbindungsglied ist nur die **Zeit**. Fast immer berechnet man sie aus der Fallhöhe und setzt sie dann waagerecht ein.

Eliminiert man t, erhält man die Bahngleichung y = g · x² : (2 · v₀²). Quadratisch in x, also eine Parabel. Das ist dieselbe Funktion wie in Mathe, nur mit einer Bedeutung.

## Mit welchem Tempo und Winkel trifft es auf?

Die Teilgeschwindigkeiten stehen senkrecht aufeinander, also Pythagoras. Beim Paket: v(y) = 10 · 5 = 50 m/s, v(x) = 60 m/s. Zusammen √(60² + 50²) = √6100 ≈ 78 m/s. Der Winkel zum Boden folgt aus tan α = 50 : 60, das sind knapp 40°.

## Diagramme übersetzen

- s-t-Diagramm: Steigung ist die Geschwindigkeit.
- v-t-Diagramm: Steigung ist die Beschleunigung, Fläche der Weg.
- a-t-Diagramm: Fläche ist die Geschwindigkeits**änderung**.

Nach oben geht es per **Ableitung**, nach unten per **Integral**. Liegt die v-Kurve unter der Achse, bewegt sich der Körper rückwärts, seine Fläche zählt negativ. Bei einem senkrecht hochgeworfenen Ball ist am höchsten Punkt v = 0, aber a ist **nicht** null, sondern weiterhin −g. Diese Frage steht in fast jeder Prüfung.

## Ampelaufgabe

::: Reicht es noch?
? Ein Auto fährt 50 km/h (14 m/s), die Ampel ist 40 m entfernt. Reaktionszeit 1 s, Bremsverzögerung 7 m/s². Kommt es rechtzeitig zum Stehen?
Reaktionsweg: 14 · 1 = 14 m
Bremsweg: 14² : (2 · 7) = 196 : 14 = 14 m
14 + 14 = 28 m
= Ja, mit 12 m Reserve
:::

Rechne es mit 70 km/h (19,4 m/s) nach. Du bekommst über 46 m. Zwanzig Kilometer pro Stunde entscheiden.

## Schiefer Wurf als Ausblick

Beim schrägen Wurf teilt man v₀ in v₀ · cos α und v₀ · sin α. Ohne Luft ist die Weite auf ebener Fläche bei **45°** am größten, und 30° und 60° geben dieselbe Weite. Kugelstoßer werfen flacher, etwa 37 bis 42°, weil die Kugel in über zwei Metern Höhe startet und der Arm flach mehr Kraft entwickelt. Theorie und Praxis unterscheiden sich, wenn Voraussetzungen fehlen.

## Mit Luftwiderstand wird es numerisch

Ein Fallschirmspringer erreicht nach einiger Zeit konstante Geschwindigkeit, denn die Luftkraft wächst mit v². Eine einfache Formel gibt es dann nicht mehr. Man rechnet in kleinen Zeitschritten: Kraft bestimmen, Beschleunigung, neue Geschwindigkeit, neuer Ort, von vorn. Diese **Methode der kleinen Schritte** steht in Bayern im naturwissenschaftlichen Zweig sogar verbindlich im Plan. Eine Tabellenkalkulation genügt. Probiere Zeitschritte von 1 s und 0,1 s und vergleiche.

## Videoanalyse

Filme einen geworfenen Ball vor einer Wand mit Meterstab. Lies Bild für Bild den Ort ab (30 Bilder pro Sekunde) und trage x und y gegen t auf. x sollte eine Gerade werden, y eine Parabel. Wo weicht es ab, und spricht das eher für Luftwiderstand oder für eine schräg gehaltene Kamera?
