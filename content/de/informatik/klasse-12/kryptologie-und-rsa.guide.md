## Rechnen mit Resten

RSA braucht nur eine einzige Rechenart: den Rest beim Teilen. 17 mod 5 ist 2. Beim Potenzieren darf man **zwischendurch immer wieder** den Rest nehmen, das Ergebnis bleibt gleich. Ohne diesen Trick wären die Zahlen unhandlich groß.

::: 7¹³ mod 33
? Berechne mit fortgesetztem Quadrieren.
13 = 8 + 4 + 1.
7² = 49, Rest 16. 7⁴: 16² = 256, Rest 25. 7⁸: 25² = 625, Rest 31.
31 · 25 = 775, Rest 16. 16 · 7 = 112, Rest 13.
= 13
:::

Statt zwölf Multiplikationen waren es fünf. Bei Exponenten mit Hunderten Stellen entscheidet das zwischen Millisekunden und Ewigkeit.

## Ein vollständiges Schlüsselpaar

Wir nehmen p = 5 und q = 11, viel zu klein für die Praxis, aber gut zum Nachrechnen.

1. n = 5 · 11 = 55.
2. φ(n) = 4 · 10 = 40.
3. Wähle e = 3. Es ist teilerfremd zu 40.
4. Gesucht d mit 3 · d mod 40 = 1. Probiere 41, 81, 121 …: 81 : 3 = 27. Also d = 27.

Öffentlich sind (3, 55), geheim bleibt 27, und p, q und φ(n) werden vernichtet.

```py
n, e, d = 55, 3, 27
m = 8
c = pow(m, e, n)
print(c, pow(c, d, n))
---
17 8
```

`pow` mit drei Argumenten rechnet genau mit dem oben gezeigten Trick.

## d systematisch finden

Raten klappt nur bei kleinen Zahlen. Der **erweiterte euklidische Algorithmus** liefert d direkt. Für e = 7 und φ(n) = 40:

> 40 = 5 · 7 + 5
> 7 = 1 · 5 + 2
> 5 = 2 · 2 + 1

Rückwärts einsetzen: 1 = 5 − 2 · 2 = 3 · 5 − 2 · 7 = 3 · 40 − 17 · 7. Der Faktor vor der 7 ist −17, und −17 + 40 = 23. Probe: 7 · 23 = 161 = 4 · 40 + 1.

## Worauf die Sicherheit beruht

Wer n in p und q zerlegen kann, kennt φ(n) und damit d. Bei 55 geht das im Kopf. Für n mit 2048 Bit, also mehr als 600 Dezimalstellen, ist kein Verfahren bekannt, das auf heutigen Rechnern in vertretbarer Zeit zum Ziel kommt. Bewiesen ist das nicht. Ein genügend großer **Quantencomputer** könnte es mit dem Algorithmus von Shor schaffen. Deshalb werden bereits Verfahren eingeführt, die auf anderen Problemen beruhen.

## Diffie-Hellman: gemeinsam mischen

Zwei Leute können sich öffentlich auf ein Geheimnis einigen. Bild dazu: Beide starten mit derselben gelben Farbe und rühren heimlich je eine eigene hinein. Die Mischungen werden ausgetauscht, jeder gibt noch einmal seine eigene dazu. Beide erhalten denselben Ton. Eine Lauscherin sieht nur die Zwischentöne, und Farben entmischen kann sie nicht.

| Verfahren | wozu |
| Diffie-Hellman | Schlüssel vereinbaren |
| RSA | Schlüssel übertragen, signieren |
| AES | große Datenmengen verschlüsseln |

## Mann in der Mitte

Weder RSA noch Diffie-Hellman sagen dir, **mit wem** du sprichst. Schaltet sich jemand dazwischen und gibt sich beiden Seiten gegenüber als die jeweils andere aus, liest er alles mit. Erst eine Signatur mit einem beglaubigten Schlüssel schließt diese Lücke. Das ist die Aufgabe der Zertifikate bei https.

## Klassisches als Warnung

Die Vigenère-Verschlüsselung galt lange als unknackbar. Friedrich Kasiski zeigte 1863, wie man aus Abständen gleicher Buchstabengruppen die Schlüssellänge findet. Danach bleibt nur noch eine Reihe einfacher Caesar-Verschiebungen. Perfekt sicher ist dagegen das **One-Time-Pad**: ein zufälliger Schlüssel, so lang wie die Nachricht und nur einmal benutzt.

## Rechen- und Denkfehler

- m größer als n wählen. Dann geht beim Entschlüsseln Information verloren. <!--wrong-->
- d als Kehrwert von e **modulo n** statt modulo φ(n) berechnen. <!--wrong-->
- Mit dem eigenen privaten Schlüssel verschlüsseln und das für geheim halten. Den öffentlichen kennt jeder. <!--wrong-->
