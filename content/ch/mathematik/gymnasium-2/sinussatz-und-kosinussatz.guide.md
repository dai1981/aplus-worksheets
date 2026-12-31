## Dreiecke ohne rechten Winkel
!geo A=0,0 B=8,0 C=3,5 H=3,0 AB:c AC:b BC:a ~CH <CHB:90° | Die Höhe macht zwei rechtwinklige Dreiecke daraus.

**Herleitung Sinussatz.** Die Höhe ist links b · sin α und rechts a · sin β. Beides ist dieselbe Strecke, also b · sin α = a · sin β. Umgestellt: a : sin α = b : sin β. Mit einer anderen Höhe kommt c dazu.

**Herleitung Kosinussatz** (mit dem Winkel α). AH = b · cos α, HB = c − b · cos α. Pythagoras rechts: a² = (b · sin α)² + (c − b · cos α)². Ausmultiplizieren und sin² + cos² = 1 benutzen: a² = b² + c² − 2bc · cos α.

## Welcher Satz?
| gegeben | nimm |
| eine Seite, zwei Winkel | Sinussatz |
| Seite, Gegenwinkel, weitere Seite | Sinussatz |
| zwei Seiten und Zwischenwinkel | Kosinussatz |
| drei Seiten | Kosinussatz |

::: Über den See
? Von einem Punkt in Uttwil aus sind zwei Bojen 850 m und 1’200 m entfernt. Der Winkel dazwischen misst 74°. Wie weit sind sie auseinander?
d² = 850² + 1’200² − 2 · 850 · 1’200 · cos 74°
≈ 722’500 + 1’440’000 − 562’300 = 1’600’200
= rund 1’265 m
:::

## Die Zweideutigkeit
Beim Sinussatz findest du sin β = 0.8. Dann ist β 53.1° **oder** 126.9°. Prüfe beide: Bleibt für den dritten Winkel noch etwas übrig? Und liegt der längeren Seite der grössere Winkel gegenüber? Beim Kosinussatz tritt das Problem nicht auf, weil cos zwischen 0° und 180° jeden Wert nur einmal annimmt.

## Wie die Schweiz vermessen wurde
Ab den 1830er-Jahren leitete der Genfer Guillaume-Henri Dufour die Landesvermessung. Man mass im Flachland (im Grossen Moos) eine einzige Strecke äusserst genau, mehr als 13 km. Danach nur noch **Winkel** von Gipfel zu Gipfel. Der Sinussatz lieferte alle übrigen Längen. Dreieckspyramiden aus Holz oder Metall auf vielen Gipfeln erinnern daran.

## Fläche ohne Höhe
A = {1/2} · a · b · sin γ. Bei zwei Seiten 7 und 10 mit 30° sind es {1/2} · 70 · 0.5 = 17.5. Wann ist die Fläche am grössten? Bei γ = 90°.

## Selbst messen
Such ein unzugängliches Ziel, etwa einen Kirchturm hinter einem Fluss. Lege eine Grundlinie von 50 m fest, miss an beiden Enden den Winkel zum Ziel (Handy-Kompass, Unterschied der Richtungen) und berechne die Entfernung. Vergleiche mit map.geo.admin.ch. Wie stark ändert sich das Resultat bei 1° Messfehler?
