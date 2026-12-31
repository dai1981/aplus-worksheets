## Neues Wissen verkleinert die Welt
P(B | A) bedeutet: Wir wissen, dass A eingetreten ist. Alles ausserhalb von A streichen wir. Dann fragen wir, welcher Anteil des **Rests** zu B gehört.

Beim Würfel: P(6) = {1/6}. Weisst du, dass es gerade ist, bleiben 2, 4, 6. P(6 | gerade) = {1/3}.

## Zwei Richtungen, zwei Zahlen
P(Regen | Wolken) und P(Wolken | Regen) sind völlig verschieden. Bei Regen gibt es praktisch immer Wolken, umgekehrt nicht. Vor Gericht hat die Verwechslung schon zu Fehlurteilen geführt.

## Bayes als Baum lesen
!ptree K:1/100 G:99/100 ; +:9/10 −:1/10 ; +:1/20 −:19/20 | K = krank, G = gesund, + = Test positiv (erfundene Zahlen)

::: Wie ernst ist der positive Test?
? 1 % sind krank. Der Test erkennt 90 % davon und schlägt bei 5 % der Gesunden falsch an. Jemand testet positiv.
krank und positiv: 0.01 · 0.9 = 0.009
gesund und positiv: 0.99 · 0.05 = 0.0495
0.009 : (0.009 + 0.0495) ≈ 0.154
= nur rund 15 %
:::

Darum folgt auf ein auffälliges Screening immer eine zweite Untersuchung. Wiederholst du die Rechnung mit 15.4 % als neuem Startwert, landest du nach einem zweiten (unabhängigen) positiven Test bei rund 77 %. Wissen wächst schrittweise.

| Schritt | Name |
| 1 % | vorher |
| 15 % | nach einem Test |
| 77 % | nach zwei Tests |

## Unabhängig?
A und B sind unabhängig, wenn P(A ∩ B) = P(A) · P(B), oder gleichwertig P(B | A) = P(B). «Unabhängig» ist nicht «unvereinbar». Schliessen sich A und B aus, sind sie sogar stark abhängig: Tritt A ein, ist B unmöglich.

## Drei Türen
Hinter einer von drei Türen steht ein Preis. Du wählst Tür 1. Die Spielleiterin, die alles weiss, öffnet eine andere **leere** Tür und bietet dir an, zu wechseln. Wechseln gewinnt mit {2/3}. Denn du verlierst durchs Wechseln nur, wenn du am Anfang richtig lagst, also in {1/3} der Fälle. Spielt es zu zweit 30-mal mit drei Bechern und zählt.

## Gedankenspiel
Eine Familie hat zwei Kinder. Mindestens eines ist ein Mädchen. Wie wahrscheinlich sind beide Mädchen? Mögliche Paare: MM, MK, KM. Also {1/3}, nicht {1/2}. Weisst du aber, dass das **ältere** ein Mädchen ist, bleiben MM und MK: {1/2}. Kleine Wörter, grosse Wirkung.
