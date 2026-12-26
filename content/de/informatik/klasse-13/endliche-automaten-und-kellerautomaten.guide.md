## Drei Maschinen, drei Arten von Gedächtnis

Der entscheidende Unterschied zwischen DEA, Kellerautomat und Turingmaschine ist nicht ihre Geschwindigkeit, sondern **was sie sich merken können**:

- DEA: nichts außer dem aktuellen Zustand.
- Kellerautomat: beliebig viel, aber er sieht nur das Oberste.
- Turingmaschine: beliebig viel, an jeder Stelle les- und beschreibbar.

Frag bei einer Sprache also zuerst: Was muss man sich beim Lesen merken?

## Einen DEA formal angeben

Er besteht aus fünf Teilen: Zustände, Eingabealphabet, Übergangsfunktion, Startzustand, Endzustände. „Deterministisch“ und „vollständig“ heißt: Zu jedem Paar aus Zustand und Zeichen gibt es genau einen Folgezustand. Fehlt einer in der Zeichnung, ergänzt man einen **Fangzustand**, aus dem kein Weg mehr herausführt.

```py
def dea(wort):
    delta = {("q0", "a"): "q1", ("q0", "b"): "q0",
             ("q1", "a"): "q1", ("q1", "b"): "q2",
             ("q2", "a"): "q1", ("q2", "b"): "q0"}
    z = "q0"
    for c in wort:
        z = delta[(z, c)]
    return z == "q2"

print([w for w in ["ab", "aab", "abb", "bab", "aba"] if dea(w)])
---
['ab', 'aab', 'bab']
```

Dieser Automat akzeptiert genau die Wörter, die auf ab enden. Ein DEA ist im Programm nichts weiter als eine Tabelle und eine Schleife.

## Nichtdeterminismus: raten erlaubt

Ein NEA darf für dasselbe Zeichen mehrere Wege haben. Er akzeptiert, wenn **mindestens einer** in einen Endzustand führt. „Drittletztes Zeichen ist a“ lässt sich so mit 4 Zuständen zeichnen, ein DEA braucht 8. Können tun beide dasselbe:

::: Potenzmengenkonstruktion
? NEA: Von z0 mit a nach z0 oder z1, mit b nach z0. Von z1 mit b nach z2. Endzustand z2. Baue den DEA.
Start: &#123;z0&#125;. Mit a: &#123;z0, z1&#125;, mit b: &#123;z0&#125;.
&#123;z0, z1&#125; mit a: &#123;z0, z1&#125;, mit b: &#123;z0, z2&#125;.
&#123;z0, z2&#125; mit a: &#123;z0, z1&#125;, mit b: &#123;z0&#125;.
= drei Zustände, Endzustand ist &#123;z0, z2&#125;
:::

Neue Mengen legst du nur an, wenn sie auftauchen. So bleiben von theoretisch 2³ = 8 hier drei übrig. Vergleiche mit dem Programm oben: Es ist derselbe Automat.

## Der Keller zählt mit

Für aⁿbⁿ legt der Kellerautomat bei jedem a eine Marke ab und nimmt bei jedem b eine weg. Ist der Keller genau am Wortende leer, stimmt die Anzahl. Kommt nach einem b wieder ein a, gibt es keinen Übergang, und das Wort wird abgelehnt.

| Eingabe | Keller (oben links) |
| a | A |
| a | A A |
| b | A |
| b | leer |

Für korrekte Klammerung mit mehreren Klammerarten legt man statt einer Einheitsmarke die jeweilige Klammer ab.

Bei aⁿbⁿcⁿ scheitert er. Nach den b ist der Keller leer, und niemand weiß mehr, wie viele c folgen müssen.

## Die Turingmaschine

Ein Band, ein Kopf, ein Zustand. Ein Übergang sagt: Lies ein Zeichen, schreibe eines, bewege dich um ein Feld, wechsle den Zustand. Für aⁿbⁿcⁿ streicht sie je ein a, b und c durch und läuft zurück, bis nichts mehr übrig ist.

Die **Church-Turing-These** besagt: Alles, was überhaupt berechenbar ist, kann auch eine Turingmaschine. Beweisen lässt sich das nicht, denn „überhaupt berechenbar“ ist kein mathematischer Begriff. Aber alle bekannten Rechenmodelle haben sich als höchstens gleich stark erwiesen.

## Bewertungsfallen

- Endzustände beim Umwandeln vergessen: **Jede** Menge, die einen alten Endzustand enthält, ist Endzustand. <!--wrong-->
- „NEA können mehr als DEA.“ Sie sind nur kompakter. <!--wrong-->
- „Zwei Keller bringen nichts Neues.“ Doch: Mit zwei Kellern lässt sich ein Band nachbilden, das ist so stark wie eine Turingmaschine. <!--wrong-->
