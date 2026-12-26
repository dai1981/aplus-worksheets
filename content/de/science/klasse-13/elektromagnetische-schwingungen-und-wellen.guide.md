## Der Funke von Karlsruhe

1886 ließ Heinrich Hertz an der Technischen Hochschule Karlsruhe Funken überspringen. Einige Meter weiter lag ein offener Drahtring. Auch in dessen winziger Lücke blitzte es. Etwas war durch den Raum gekommen. Gefragt, wozu man das brauchen könne, soll Hertz gesagt haben: zu gar nichts. Heute trägst du mehrere solcher Sender in der Hosentasche.

## Schwingkreis und Federpendel: dieselbe Mathematik

| Mechanik | Elektrik |
| Auslenkung s | Ladung Q |
| Geschwindigkeit v | Strom I |
| Masse m | Induktivität L |
| Federhärte D | 1 : C |
| Spannenergie | elektrische Energie |
| Bewegungsenergie | magnetische Energie |

Damit kannst du vieles übersetzen, was du schon weißt. T = 2π · √(m : D) wird zu **T = 2π · √(L · C)**. Und warum hört die Schwingung nicht auf, wenn der Kondensator leer ist? Weil die Spule **träge** ist wie eine Masse und den Strom weitertreibt.

::: Mittelwelle einstellen
? Ein Schwingkreis hat L = 0,2 mH und C = 127 pF. Welche Frequenz empfängt er?
L · C = 2 · 10⁻⁴ · 1,27 · 10⁻¹⁰ = 2,54 · 10⁻¹⁴
Wurzel daraus: 1,59 · 10⁻⁷ s
f = 1 : (2π · 1,59 · 10⁻⁷) ≈ 1,0 · 10⁶ Hz
= etwa 1 MHz
:::

Mit einem Drehkondensator änderst du C und wählst so den Sender: **Resonanz**.

## Die Differenzialgleichung

Im widerstandsfreien Kreis ist die Summe der Spannungen null:

> L · Q″(t) + Q(t) : C = 0

Gesucht ist eine Funktion, deren zweite Ableitung bis auf einen negativen Faktor sie selbst ist. Das leistet der Kosinus: Q(t) = Q₀ · cos(ωt) mit ω² = 1 : (L · C). Setz ein und rechne nach, das dauert drei Zeilen und ist im Leistungskurs Standard.

Mit Widerstand klingt die Schwingung ab. Ein Transistor kann im richtigen Takt Energie nachschieben (**Rückkopplung**), wie jemand, der eine Schaukel anstößt.

## Vom Kreis zur Antenne

Zieh die Kondensatorplatten auseinander und biege die Spule gerade. Übrig bleibt ein Stab, der **Hertz’sche Dipol**. L und C sind jetzt winzig, die Frequenz sehr hoch. Die Felder lösen sich ab und wandern davon.

Optimal ist eine Länge von **λ : 2**. Für UKW mit 100 MHz (λ = 3 m) wären das 1,5 m. Beim WLAN mit 2,4 GHz ist λ = 12,5 cm, da passt die Antenne ins Handy.

Sender und Empfänger müssen **parallel** stehen. Drehst du die Empfangsantenne um 90°, verschwindet das Signal. Die Wellen sind also polarisiert und damit transversal.

## Maxwells Ahnung

Ein sich änderndes Magnetfeld erzeugt ein elektrisches, das wusste man. Maxwell ergänzte 1864 die Umkehrung: Ein sich änderndes **elektrisches** Feld erzeugt ein magnetisches. Beide treiben sich gegenseitig an, ganz ohne Stoff. Aus zwei Laborkonstanten berechnete er das Tempo: c = 1 : √(ε₀ · µ₀) ≈ 3 · 10⁸ m/s. Das war die bekannte **Lichtgeschwindigkeit**. Also musste Licht selbst eine solche Welle sein.

## Das Spektrum in Alltagsgrößen

| Bereich | λ etwa so groß wie |
| Radio | Haus |
| Mikrowelle, Radar | Finger |
| Infrarot | Haarbreite |
| Licht | Bakterium |
| Röntgen | Atom |
| Gamma | Atomkern |

Ionisierend sind erst UV-C, Röntgen- und Gammastrahlung, weil nur dort ein Photon genug Energie hat. Mobilfunk erwärmt Gewebe geringfügig. Ob es darüber hinaus Wirkungen gibt, wird seit Jahrzehnten untersucht, einen gesicherten Nachweis unterhalb der Grenzwerte gibt es bisher nicht.

## Stehende Welle in der Mikrowelle

Nimm den Drehteller heraus, lege eine Tafel Schokolade hinein, 20 Sekunden bei kleiner Leistung. Sie schmilzt nur an einzelnen Stellen. Deren Abstand ist **λ : 2**, etwa 6 cm. Mal zwei, mal der Frequenz auf dem Typenschild (2,45 GHz):

> 0,12 m · 2,45 · 10⁹ Hz ≈ 2,9 · 10⁸ m/s

Du hast die Lichtgeschwindigkeit mit Schokolade gemessen.

## Information aufladen

Ein Ton von 440 Hz lässt sich nicht direkt senden, die Antenne müsste Hunderte Kilometer lang sein. Man verändert stattdessen eine schnelle Trägerwelle: ihre Höhe (**AM**) oder ihre Frequenz (**FM**). Digitalradio und 5G schalten zwischen festen Zuständen um.

## Verbindungen herstellen

In den letzten Wochen vor der Prüfung lohnt ein großes Blatt: Schwingkreis in der Mitte, Pfeile zu Kondensator, Spule, Induktion, Pendel, Interferenz, Photon. Schreib an jeden Pfeil **eine** Formel oder ein Experiment. Wo dir nichts einfällt, liegt dein nächster Lernabend.
