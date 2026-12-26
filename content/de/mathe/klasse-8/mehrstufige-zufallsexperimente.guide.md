## Stufe für Stufe
Dreimal würfeln, vier Karten ziehen, fünf Fragen raten: Das alles sind Versuche in mehreren Stufen. Der Baum wächst dabei schnell, mit zwei Ausgängen und fünf Stufen hat er schon 32 Enden. Deshalb zeichnest du bald nur noch die Pfade, die du brauchst.

## Zwei Regeln
**Pfadregel:** entlang multiplizieren. **Summenregel:** verschiedene Pfade addieren.

!ptree T:0.7 N:0.3 ; T:0.7 N:0.3 ; T:0.7 N:0.3 | Eine Spielerin trifft beim Freiwurf mit 70 %. T: Treffer, N: nicht. Zwei Würfe.

Genau ein Treffer: 0,7 · 0,3 + 0,3 · 0,7 = 0,42. Alle vier Enden zusammen ergeben 0,49 + 0,21 + 0,21 + 0,09 = 1. Diese Kontrolle kostet nur Sekunden.

## Mit oder ohne Zurücklegen?
::: Zwei Lose
? In einer Trommel sind 10 Lose, davon 3 Gewinne. Du ziehst zwei. Wie wahrscheinlich ist genau ein Gewinn?
Gewinn, Niete: {3/10} · {7/9} = {21/90}
Niete, Gewinn: {7/10} · {3/9} = {21/90}
{21/90} + {21/90} = {42/90}
= {7/15} ≈ 47 %
:::

Auf einmal zwei ziehen ist dasselbe wie nacheinander **ohne** Zurücklegen.

## Mindestens einmal
| Ereignis | Bester Weg |
| mindestens ein Treffer | 1 − kein Treffer |
| höchstens zwei Treffer bei drei Würfen | 1 − drei Treffer |
| genau ein Treffer | Pfade zählen und addieren |

Bei drei Würfen mit 70 %: mindestens ein Treffer 1 − 0,3³ = 1 − 0,027 = 0,973.

## Pfade zählen
Genau zwei Treffer bei drei Würfen: TTN, TNT, NTT. Drei Pfade mit gleicher Wahrscheinlichkeit 0,7 · 0,7 · 0,3 = 0,147. Zusammen 0,441. Du musst nicht jeden Pfad neu ausrechnen, es reicht zu wissen, **wie viele** es sind.

## Wenn man auf etwas wartet
Wie oft muss man würfeln, damit die Wahrscheinlichkeit für mindestens eine Sechs über 90 % liegt? Kein Treffer in n Würfen: ({5/6})ⁿ. Probiere: n = 12 ergibt 0,112, n = 13 ergibt 0,093. Also 13 Würfe. Gefühlsmäßig hätten die meisten 6 gesagt.

## Raten beim Multiple-Choice-Test
Ein Test hat 4 Fragen mit je 3 Antworten, nur eine ist richtig. Wie wahrscheinlich sind durch Raten alle vier richtig, wie wahrscheinlich keine? Rechnet und spielt es danach mit Würfeln nach (1 und 2 bedeuten „richtig“), jeder zehnmal. Tragt die Ergebnisse der ganzen Klasse zusammen. Wie müsste ein Test aussehen, bei dem sich Raten fast nie lohnt?
