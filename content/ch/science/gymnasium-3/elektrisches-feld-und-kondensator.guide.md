## Feldlinien lesen
!draw 340 170 ; r 40 20 260 10 R ; r 40 140 260 10 B ; > 70,34 70,134 G ; > 120,34 120,134 G ; > 170,34 170,134 G ; > 220,34 220,134 G ; > 270,34 270,134 G ; o 145 86 9 Y ; > 145,74 145,46 K ; t 320 30 "+" 20 R ; t 320 152 "−" 20 B ; t 160 92 "e⁻" 13 s | Überall gleicher Abstand: homogenes Feld. Das Elektron wird nach oben gezogen.

Dichte Linien heissen starkes Feld. Sie kreuzen sich **nie**, beginnen bei Plus und enden bei Minus. Ein Elektron läuft gegen die Pfeile.

::: Kraft auf ein Elektron
? Platten mit 2.0 cm Abstand liegen an 500 V. Wie gross sind Feldstärke und Kraft? (e = 1.6 · 10⁻¹⁹ C)
E = 500 : 0.020 = 25’000 V/m
F = 1.6 · 10⁻¹⁹ · 25’000
= 4.0 · 10⁻¹⁵ N
:::

Winzig? Das Elektron wiegt auch nur 9.1 · 10⁻³¹ kg. Die Beschleunigung ist rund 4.4 · 10¹⁵ m/s².

## Kapazität
C = ε₀ · εᵣ · A : d. Mehr Fläche, weniger Abstand, besserer Isolator.

| Änderung | Batterie dran | Batterie weg |
| Abstand verdoppeln | Q halb | Q gleich |
| Spannung dabei | gleich | verdoppelt |
| Energie | halb | verdoppelt |

Diese Tabelle fragt fast jede Lehrperson ab. Überlege zuerst: Was ist **festgehalten**, U oder Q?

## Energie speichern
W = ½ · C · U². In Genf fuhr der Elektrobus TOSA: An Haltestellen lädt ein Arm in 15 bis 20 Sekunden mit sehr hoher Leistung nach. In Trams und Kränen helfen **Superkondensatoren** beim Anfahren.

::: Defibrillator
? C = 150 µF, geladen auf 1’600 V. Welche Energie ist gespeichert? Welche mittlere Leistung bei 10 ms?
½ · 150 · 10⁻⁶ · 1’600² = 192 J
192 : 0.010 = 19’200
= 192 J, 19 kW
:::

## Ein- und Ausschalten
!fn 0 5 0 10 1 2 10*(1-exp(-x)) ~10*exp(-x) | Zeit in Vielfachen von τ = R · C, Spannung in Volt

Nach einem τ sind 63 Prozent geladen, nach fünf praktisch alles. Bei R = 100 kΩ und C = 220 µF ist τ = 22 s.

## Blitz über dem Säntis
Der Sendeturm wird im Jahr rund **hundertmal** getroffen, so oft wie kaum ein anderer Ort in Europa. 2021 lenkte dort ein starker Laser erstmals Blitze über Dutzende Meter. In Luft braucht es etwa 1 MV/m, im Gewitter genügen örtlich kleinere Werte. Im Auto bist du sicher, denn die Karosserie ist ein **Faraday-Käfig**. Unter einem einzelnen Baum nicht.

## Messung mit dem Multimeter
Ladet einen Kondensator auf und entladet ihn über 47 kΩ. Notiert U alle fünf Sekunden. Tragt ln U gegen t auf. Die Steigung ist −1 : τ. Vergleicht mit dem aufgedruckten Wert, der bis zu 20 Prozent abweichen darf. Wie verfälscht der Innenwiderstand des Messgeräts von 1 MΩ das Ergebnis?
