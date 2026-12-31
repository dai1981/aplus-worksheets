## Vier Bedingungen
Zwei Ausgänge, feste Anzahl, gleiche Wahrscheinlichkeit, unabhängig. Fehlt eine, passt die Formel nicht. Beim Ziehen **ohne** Zurücklegen ändert sich p. Ist die Grundmenge riesig, darf man es trotzdem näherungsweise benutzen.

## Die Formel lesen
P(X = k) = «n über k» · pᵏ · (1 − p)ⁿ⁻ᵏ.

| Teil | bedeutet |
| pᵏ | k Treffer |
| (1 − p)ⁿ⁻ᵏ | der Rest Nieten |
| «n über k» | wo die Treffer liegen können |

::: Penaltyschiessen
? Eine Spielerin trifft 80 % ihrer Penaltys. Wie wahrscheinlich sind genau 4 Treffer aus 5?
«5 über 4» = 5
5 · 0.8⁴ · 0.2 = 5 · 0.4096 · 0.2
= 0.4096, rund 41 %
:::

Fünf Treffer: 0.8⁵ ≈ 33 %. Mindestens vier also rund 74 %.

## Wörter in Rechnungen übersetzen
Höchstens 3: 0, 1, 2, 3 addieren. Mehr als 3: ab 4. Mindestens einer: 1 − P(keiner). Weniger als 3: bis 2. Der Taschenrechner summiert meistens von 0 bis k. «Mindestens 4» ist dann 1 minus «höchstens 3».

## Wie oft muss ich?
Wie viele Würfe braucht es, damit mit 95 % mindestens eine Sechs dabei ist? ({5/6})ⁿ ≤ 0.05. n ≥ lg 0.05 : lg({5/6}) ≈ 16.4. Also 17 Würfe. Beim Teilen durch einen negativen Logarithmus dreht sich das Zeichen um!

## Erwartungswert und Streuung
E = n · p, σ = √(n · p · (1 − p)). Bei 100 Münzwürfen 50 und 5. Rund zwei Drittel der Serien liegen zwischen 45 und 55, rund 95 % zwischen 40 und 60. Erhält jemand 70-mal Kopf, darfst du die Münze verdächtigen.
!bell 50 5 45:55 | n = 100, p = 0.5: Für grosse n sieht die Verteilung aus wie eine Glocke.

## Galtonbrett
Kugeln fallen durch ein Nagelbrett und biegen an jedem Nagel zufällig links oder rechts ab. Unten entsteht fast immer dieselbe Form. Im Technorama in Winterthur kannst du solche Zufallsexperimente in gross anschauen. Baue eines mit Stecknadeln auf einer Korkplatte. Neun Reihen reichen.

## Jakob Bernoulli
Die Kette ist nach dem Basler Mathematiker benannt. In seinem Buch «Ars conjectandi» (erschienen 1713, nach seinem Tod) bewies er das Gesetz der grossen Zahlen: Je öfter man wiederholt, desto näher liegt der **Anteil** der Treffer bei p. Der absolute Abstand kann dabei wachsen. Bei einer Million Würfen sind 500 zu viel nichts Besonderes, denn σ ist genau 500.
