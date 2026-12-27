## Wie schnell gerade jetzt?
Auf 120 km in 2 Stunden warst du im Mittel 60 km/h schnell. Der Tacho aber zeigt, wie schnell du **in diesem Moment** bist. Der Mittelwert ist die Steigung einer **Sekante**, der Tachowert die einer **Tangente**.

Der Haken: Für eine Steigung braucht man zwei Punkte, bei der Tangente gibt es nur einen. Die Lösung: Nimm einen zweiten Punkt, der immer näher rückt, und beobachte, wohin die Steigungen streben.

| h | Sekantensteigung von x² bei 3 |
| 1 | 7 |
| 0,1 | 6,1 |
| 0,01 | 6,01 |
| 0,001 | 6,001 |

## Der Rechenweg dahinter
{(3 + h)² − 9//h} = {6h + h²//h} = 6 + h. Jetzt darf h gegen 0 gehen, und es bleibt 6. Vor dem Kürzen ginge es nicht, da stünde {0//0}. Dieser Grenzwert heißt **Ableitung** f′(3).

Macht man dasselbe allgemein, erhält man f′(x) = 2x: eine neue Funktion, die an jeder Stelle die Steigung angibt.

## Tangente und Normale
!fn -2 5 -4 12 1 2 x^2 6*x-9 P,3,9 | y = x² mit der Tangente im Punkt P(3 | 9).

::: Gleichung der Tangente
? f(x) = x³ − 2x im Punkt mit x = 2
f(2) = 8 − 4 = 4
f′(x) = 3x² − 2, f′(2) = 10
y = 10(x − 2) + 4
= y = 10x − 16
:::

f(2) liefert den **Punkt**, f′(2) die **Steigung**. Diese beiden zu verwechseln, ist der Klassiker in Klausuren. Die Normale steht senkrecht und hat die Steigung −{1/10}. Den Steigungswinkel erhältst du aus tan α = f′(x₀).

## Vom Graphen zur Ableitung
Fahr mit dem Lineal als Tangente den Graphen entlang. Wo er steigt, ist f′ positiv. Wo er waagrecht ist, hat f′ eine **Nullstelle**. Wo er am steilsten ist, hat f′ einen Hoch- oder Tiefpunkt.

## Knicke
|x| hat bei 0 von links die Steigung −1 und von rechts +1. Ein gemeinsamer Wert fehlt, also gibt es dort keine Ableitung. Die Funktion ist **stetig**, aber nicht **differenzierbar**. Umgekehrt ist jede differenzierbare Funktion auch stetig.

## Einheiten deuten
f(t) in Litern, t in Minuten: f′(t) in Litern **pro** Minute. f′(5) = −3 heißt: In der fünften Minute läuft der Tank gerade mit 3 l/min leer. Nicht: Es sind 3 l weg.

## Tacho selbst gebaut
Filmt eine rollende Kugel neben einem Maßband oder nutzt die Wegaufzeichnung eures Handys beim Fahrradfahren. Erstellt eine Tabelle mit Zeit und Weg. Berechnet die mittlere Geschwindigkeit in immer kürzeren Zeitabständen um denselben Moment. Ab wann werden die Werte unzuverlässig, obwohl h kleiner wird? Was unterscheidet die Messung vom Grenzwert in der Mathematik?

