## Schritt für Schritt
Ein mehrstufiger Versuch ist eine Kette: zuerst das eine, dann das andere. Zeichne für jeden Schritt eine Ebene im Baum. Unten stehen alle Ausgänge, ihre Wahrscheinlichkeiten ergeben zusammen **genau 1**.
!tree Start(Treffer(Treffer,daneben),daneben(Treffer,daneben)) | Zwei Freiwürfe

Trifft eine Spielerin mit 0,8, dann ist die Chance auf zwei Treffer 0,8 · 0,8 = 0,64. Genau ein Treffer hat **zwei** Pfade: 0,8 · 0,2 + 0,2 · 0,8 = 0,32. Kein Treffer: 0,04. Summe: 1.

## Zurücklegen oder nicht?
| Text | bedeutet |
| zieht zwei Lose | ohne Zurücklegen |
| zieht, schreibt auf, legt zurück | mit |
| dreht zweimal am Glücksrad | wie mit |
| wählt drei Kinder aus | ohne |

::: Schwarze Socken
? In der Lade liegen 6 schwarze und 4 blaue Socken. Du nimmst im Dunkeln zwei. Wie wahrscheinlich ist ein Paar?
schwarz, schwarz: {6/10} · {5/9} = {30/90}
blau, blau: {4/10} · {3/9} = {12/90}
{30/90} + {12/90} = {42/90}
= {7/15} ≈ 47 %
:::
Mit drei Socken hättest du **sicher** ein Paar. Dafür brauchst du keine Rechnung, nur Nachdenken.

## Mindestens einmal
Zeichne nicht den ganzen Baum. Rechne das Gegenteil. Drei Würfe, mindestens ein Sechser: 1 − ({5/6})³ = 1 − {125/216} = {91/216} ≈ 42 %. Viele raten 50 %, weil sie dreimal {1/6} zusammenzählen. Bei sieben Würfen käme man so auf über 100 %, das zeigt den Denkfehler.

## Verkürzte Bäume
Interessiert dich nur „rot oder nicht rot“, brauchst du keine eigenen Äste für Blau, Grün und Gelb. Fass sie zusammen. Je weniger Äste, desto weniger Fehler.

## Mensch, ärgere dich nicht
Zu Beginn darfst du dreimal würfeln, um mit einem Sechser hinauszukommen. Die Chance dafür kennst du jetzt. Spielt zehn Runden und zählt mit, wie oft es wirklich gelingt. Wie weit weicht euer Anteil von 42 % ab, und was passiert, wenn die ganze Klasse ihre Ergebnisse zusammenlegt?
