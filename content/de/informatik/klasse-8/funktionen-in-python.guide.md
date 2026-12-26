## Rezeptkarten für dein Programm

In einer Bäckerei steht nicht bei jedem Kuchen neu, wie man Eischnee schlägt. Es gibt eine Karte „Eischnee“, und in allen anderen Rezepten steht nur: siehe dort. Eine Funktion ist so eine Karte. Du schreibst sie einmal, gibst ihr einen Namen und rufst sie auf, sooft du willst.

```py n
def preis_mit_rabatt(preis, prozent):
    rabatt = preis * prozent / 100
    return preis - rabatt

print(preis_mit_rabatt(80, 25))
print(preis_mit_rabatt(12, 50))
---
60.0
6.0
```

Die Zeilen 1 bis 3 werden beim Start nur gelesen und gemerkt. Gerechnet wird erst ab Zeile 5.

## Der Weg der Werte

1. Beim Aufruf stehen 80 und 25 in der Klammer. Das sind die **Argumente**.
2. Sie werden der Reihe nach an die **Parameter** preis und prozent übergeben.
3. Der Rumpf rechnet damit.
4. `return` schickt das Ergebnis zurück. An der Stelle des Aufrufs steht jetzt sozusagen 60.0.

Vertauschst du die Argumente, rechnet Python brav mit 80 Prozent Rabatt auf 25 €. Es weiß ja nicht, was gemeint war.

## return oder print?

Das ist die Frage, an der die meisten hängen bleiben. `print` zeigt etwas auf dem Bildschirm, für Menschen. `return` gibt etwas an das Programm zurück, zum Weiterrechnen.

```py
def a(x):
    print(x + 1)

def b(x):
    return x + 1

print(b(1) + b(2))
ergebnis = a(5)
print(ergebnis)
---
5
6
None
```

Aus b kann man eine Summe bauen, aus a nicht. Die Funktion a hat kein return und liefert deshalb None, also nichts.

## Nach return ist Feierabend

Sobald Python auf return trifft, verlässt es die Funktion. Zeilen darunter laufen nicht mehr. Das kann man nutzen:

::: Was kommt heraus?
? def f(n): if n > 10: return "groß" und darunter, eine Stufe weniger eingerückt, return "klein". Was liefert f(10), was f(11)?
f(10): 10 ist nicht größer als 10, also weiter zur letzten Zeile.
f(11): Die Bedingung stimmt, die Funktion endet sofort.
= f(10) liefert "klein", f(11) liefert "groß"
:::

Ein `else` ist hier nicht nötig.

## Lokale Variablen bleiben im Zimmer

Was in der Funktion entsteht, ist draußen unbekannt. Fragst du nach dem ersten Beispiel außerhalb nach `rabatt`, bekommst du einen NameError. Das ist Absicht: So kommen sich zwei Funktionen nicht in die Quere, auch wenn beide eine Variable x benutzen.

## Gute Funktionen erkennen

- Sie tun **eine** Sache. Brauchst du beim Beschreiben das Wort „und“, sind es vielleicht zwei.
- Ihr Name enthält ein Verb oder eine Frage: `berechne_umfang`, `ist_volljaehrig`.
- Sie bekommen, was sie brauchen, über Parameter statt über Variablen von draußen.
- Sie lassen sich einzeln testen.

Voreinstellungen machen Aufrufe kürzer: `def gruss(name, wort="Hallo")` kommt auch mit einem Argument aus.

## Das geht schief

- Die Klammern vergessen: `print(b)` zeigt nur eine Beschreibung der Funktion, sie wird nicht ausgeführt. <!--wrong-->
- Aufrufen, bevor die Definition gelesen wurde. Python kennt den Namen noch nicht. <!--wrong-->
- Zu wenige Argumente. Die Meldung sagt sogar, welches fehlt: „missing 1 required positional argument“. <!--wrong-->

## Werkstatt

Schreib `ist_schaltjahr(jahr)`. Regel: durch 4 teilbar, aber nicht durch 100, außer durch 400. Teste mit 2024 (ja), 2100 (nein) und 2000 (ja). Schreib dann eine zweite Funktion, die mit der ersten arbeitet und die Tage eines Jahres liefert.
