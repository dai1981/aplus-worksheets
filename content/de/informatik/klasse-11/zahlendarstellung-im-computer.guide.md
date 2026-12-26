## 0,1 + 0,2 ist nicht 0,3

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(abs(0.1 + 0.2 - 0.3) < 1e-9)
---
0.30000000000000004
False
True
```

Python ist nicht kaputt. Jede Sprache, die mit üblichen Gleitkommazahlen rechnet, verhält sich so. Um zu verstehen, warum, schreiben wir Brüche im Zweiersystem.

## Kommazahlen binär

Rechts vom Komma stehen Halbe, Viertel, Achtel und so fort. Zum Umrechnen verdoppelt man fortlaufend und notiert, was vor dem Komma erscheint.

::: 0,625 und 0,1
? Wandle beide in Binärbrüche um.
0,625 · 2 = 1,25 ergibt 1. 0,25 · 2 = 0,5 ergibt 0. 0,5 · 2 = 1 ergibt 1. Fertig.
0,1 · 2 = 0,2 ergibt 0, dann 0,4 (0), 0,8 (0), 1,6 (1), 1,2 (1), 0,4 (0) …
Ab der 0,4 wiederholt sich alles.
= 0,625 ist 0,101. 0,1 ist periodisch: 0,000110011…
:::

Endlich darstellbar sind genau die Brüche, deren Nenner gekürzt eine Zweierpotenz ist. 1/10 gehört nicht dazu, so wie 1/3 im Zehnersystem keine endliche Kommazahl hat.

## Wie eine Gleitkommazahl gebaut ist

Nach dem Standard IEEE 754 sieht eine Zahl mit 32 Bit so aus:

!cells Bits: 1! 8 23* / Teil: Vz! Exponent Mantisse* noidx | Vorzeichen, Exponent und Mantisse. Bei 64 Bit sind es 1, 11 und 52.

Man normiert auf die Form 1,… mal eine Zweierpotenz. Die Zahl 6,5 heißt binär 110,1. Daraus wird 1,101 · 2². Die führende 1 speichert man gar nicht, denn sie ist immer da. Der Exponent wird um 127 erhöht abgelegt, hier also 129. So kommt man ohne eigenes Vorzeichen für den Exponenten aus.

## Große Zahlen haben große Lücken

Die Mantisse hat eine feste Länge. Je größer eine Zahl, desto weiter liegen darstellbare Nachbarn auseinander. Bei 64 Bit ist ab 2⁵³ nicht einmal mehr jede ganze Zahl dabei:

```py
print(2.0**53 == 2.0**53 + 1)
---
True
```

Addiert man eine sehr kleine zu einer sehr großen Zahl, kann sie spurlos verschwinden. Beim Summieren vieler Werte beginnt man deshalb am besten mit den kleinen.

## Ganze Zahlen: Bereich abschätzen

Mit n Bit reicht das Zweierkomplement von −2ⁿ⁻¹ bis 2ⁿ⁻¹ − 1. Für 32 Bit sind das rund ±2,1 Milliarden. Systeme, die die Zeit in Sekunden seit 1970 in 32 Bit zählen, laufen am 19. Januar 2038 über. Viele wurden bereits auf 64 Bit umgestellt.

Beim Verlängern von 8 auf 16 Bit füllt man vorn mit dem **Vorzeichenbit** auf: 11111011 wird zu 11111111 11111011. Beides ist −5.

## Zeichen: Nummer und Speicherform trennen

Unicode vergibt jedem Zeichen eine Nummer. UTF-8 legt fest, wie sie als Bytes gespeichert wird.

| Zeichen | Unicode | Bytes in UTF-8 |
| A | U+0041 | 1 |
| ä | U+00E4 | 2 |
| € | U+20AC | 3 |
| Emoji | über U+FFFF | 4 |

Steht irgendwo „fÃ¼r“ statt „für“, wurde ein UTF-8-Text mit der falschen Tabelle gelesen. Die Daten sind heil, nur die Deutung stimmt nicht.

## Konsequenzen für dein Programm

- Geldbeträge in Cent als ganze Zahlen speichern oder einen Dezimaltyp benutzen.
- Gleitkommazahlen nie mit == vergleichen, sondern mit einer kleinen Toleranz.
- Bei Schleifen ganze Zahlen zählen und erst innen teilen, statt 0,1 aufzusummieren.

## Kurz richtiggestellt

- „Mehr Stellen beseitigen das Problem.“ Sie machen den Fehler kleiner, aber 0,1 bleibt periodisch. <!--wrong-->
- „UTF-8 heißt: 8 Bit je Zeichen.“ Es heißt, dass in Einheiten von 8 Bit gespeichert wird. <!--wrong-->
- „Hexadezimal spart Speicher.“ Es ist nur eine kürzere Schreibweise für Menschen. <!--wrong-->
