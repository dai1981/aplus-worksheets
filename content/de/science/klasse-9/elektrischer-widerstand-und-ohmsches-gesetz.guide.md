## Wasser, Wassermühle, Wasserrohr

Strom sieht man nicht. Ein Vergleich hilft: Die **Spannung** ist wie der Höhenunterschied eines Baches, die **Stromstärke** wie die Wassermenge pro Sekunde, der **Widerstand** wie eine enge Stelle. Großes Gefälle, enge Stelle: Es kommt trotzdem wenig durch. Der Vergleich hinkt an einer Stelle: Schneidet man einen Schlauch durch, läuft Wasser heraus. Schneidet man ein Kabel durch, hört der Strom auf.

## Messen, ohne das Gerät zu zerstören

| | Stromstärke | Spannung |
| Einheit | Ampere (A) | Volt (V) |
| Messgerät | in Reihe | parallel |
| Vorstellung | Zählschranke | Höhenvergleich |

Für die Stromstärke musst du den Kreis **auftrennen** und das Gerät einbauen. Hältst du ein Amperemeter direkt an die Batterie, fließt ein riesiger Strom, und die Sicherung brennt durch. Beginne immer mit dem größten Messbereich.

## Kennlinie: gerade oder krumm

Man erhöht die Spannung schrittweise und trägt I gegen U auf. Bei Konstantandraht liegen alle Punkte auf einer Geraden durch null: doppelte Spannung, doppelter Strom. Nur dann gilt das **ohmsche Gesetz**. Beim Glühlämpchen wird die Kurve flacher. Der Draht wird heiß, seine Atome schwingen stärker, die Elektronen kommen schlechter durch. Die Formel R = U : I darfst du trotzdem immer benutzen. Sie sagt dann eben für jeden Punkt einen anderen Wert.

Umstellen? R = U : I, U = R · I, I = U : R. Mit dem Spruch „**URI**: U gleich R mal I“ ist es der Schweizer Kanton, den man nicht vergisst.

## Wovon der Widerstand abhängt

- doppelte **Länge** → doppelter Widerstand
- doppelte **Querschnittsfläche** → halber Widerstand
- **Material:** Silber und Kupfer leiten am besten, Konstantan viel schlechter
- **Temperatur:** bei Metallen wächst er mit der Wärme

Verlängerungskabel für den Rasenmäher sind deshalb dick. Und Kabeltrommeln muss man abwickeln: Im aufgerollten Kabel staut sich die Wärme bis zum Brand.

## Schaltungen berechnen

::: Zwei Widerstände, zwei Schaltungen
? 20 Ω und 30 Ω liegen an 12 V. Wie groß ist der Gesamtstrom in Reihe und parallel?
Reihe: 20 + 30 = 50 Ω, dann 12 : 50 = 0,24 A
Parallel: 12 : 20 = 0,6 A und 12 : 30 = 0,4 A
Zusammen 0,6 + 0,4 = 1 A, das entspricht 12 : 1 = 12 Ω
= 0,24 A in Reihe, 1 A parallel
:::

Der Gesamtwiderstand parallel (12 Ω) ist **kleiner als der kleinste** Einzelwiderstand. Logisch: Eine zweite Kasse im Supermarkt macht die Schlange immer kürzer, auch wenn die Kassiererin langsam ist.

In Reihe teilt sich die Spannung im Verhältnis der Widerstände: 0,24 · 20 = 4,8 V und 0,24 · 30 = 7,2 V, zusammen 12 V.

## Widerstände, die mitdenken

Ein **LDR** ändert seinen Widerstand mit dem Licht und schaltet Straßenlaternen. Ein **NTC** leitet bei Wärme besser und steckt im Fieberthermometer. Auf dem Touchscreen verändert dein Finger das elektrische Feld. Aus einfachen Widerstandsmessungen wird so ein Sinnesorgan für Maschinen.

## Gefahr richtig einschätzen

Gefährlich ist der Strom durch den Körper. Trockene Haut hat Tausende Ohm, nasse nur wenige Hundert. Bei 230 V und 1000 Ω fließen 0,23 A. Schon 0,05 A können das Herz aus dem Takt bringen. Experimentiere deshalb nur mit Batterien. An die Steckdose gehört ausschließlich ein Stecker.

## Verflixte Sätze

„Der Strom wird in der Lampe verbraucht.“ Davor und dahinter misst man **denselben** Wert. „In der Batterie ist Strom gespeichert.“ Gespeichert ist Energie. „Die erste Lampe bekommt mehr als die zweite.“ In einer Reihenschaltung gleicher Lampen leuchten alle gleich hell. Bau es nach, dann glaubst du es.
