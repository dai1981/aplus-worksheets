## Ein Zeichenprogramm und ein großes if

Ein Programm verwaltet Kreise, Rechtecke und Dreiecke. In jeder Funktion steht dieselbe Kette: falls Kreis, dann …, falls Rechteck, dann …. Kommt ein Sechseck hinzu, muss man alle Stellen finden und ergänzen. Vergisst man eine, stürzt das Programm Wochen später ab.

Polymorphie dreht die Zuständigkeit um. Nicht der Aufrufer entscheidet, was zu tun ist, sondern **das Objekt selbst**.

```py n
class Figur:
    def flaeche(self):
        raise NotImplementedError

class Rechteck(Figur):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def flaeche(self):
        return self.a * self.b

class Quadrat(Rechteck):
    def __init__(self, a):
        super().__init__(a, a)

class Dreieck(Figur):
    def __init__(self, g, h):
        self.g = g
        self.h = h
    def flaeche(self):
        return self.g * self.h / 2

for f in [Rechteck(3, 4), Quadrat(5), Dreieck(6, 3)]:
    print(type(f).__name__, f.flaeche())
---
Rechteck 12
Quadrat 25
Dreieck 9.0
```

Zeile 23 kennt keine einzige Figurenart. Ein neues Sechseck braucht nur seine eigene Methode flaeche, an der Schleife ändert sich nichts.

## So findet Python die richtige Methode

Beim Aufruf sucht Python zuerst in der Klasse des Objekts. Steht die Methode dort nicht, geht es eine Stufe nach oben, bis sie gefunden wird. Beim Quadrat gibt es kein eigenes flaeche, also wird die von Rechteck verwendet. Zeichne die Klassen untereinander und fahre mit dem Finger **von unten nach oben**. Der erste Treffer gilt.

::: Eine gemeine Falle
? Klasse A hat hallo(), das self.name() ausgibt. A.name() liefert „A“, B erbt von A und überschreibt nur name() mit „B“. Was gibt B().hallo() aus?
hallo() steht nur in A, wird also dort gefunden.
self ist aber weiterhin das B-Objekt.
self.name() wird darum wieder ab B gesucht.
= B
:::

Das nennt man **dynamische Bindung**.

## super() statt Abschreiben

Überschreibt eine Unterklasse den Konstruktor, läuft der der Oberklasse nicht mehr von selbst. Mit `super().__init__(…)` rufst du ihn ausdrücklich auf. Fehlt diese Zeile, fehlen später Attribute, und du bekommst einen AttributeError an einer ganz anderen Stelle.

## Abstrakte Klassen

Von „Figur“ an sich gibt es keine Fläche. Die Klasse existiert nur, um Gemeinsames festzulegen und zu versprechen, dass jede Unterklasse eine Methode flaeche hat. Im UML-Diagramm schreibt man solche Namen kursiv. In Java verhindert das Schlüsselwort `abstract`, dass jemand ein Objekt davon erzeugt.

## Ist-ein ist strenger, als es klingt

Der Satz muss **immer** gelten, auch für das Verhalten. Mathematisch ist ein Quadrat ein Rechteck. Hat Rechteck aber eine Methode setze_breite, die nur a verändert, dann wäre ein Quadrat hinterher keins mehr. Die Regel dahinter: Überall, wo ein Objekt der Oberklasse erwartet wird, muss auch eines der Unterklasse funktionieren.

| Paar | Beziehung |
| Cello – Streichinstrument | Vererbung |
| Orchester – Musikerin | Assoziation |
| Stapel – Liste | besser Assoziation |

Ein Stapel, der von Liste erbt, hätte plötzlich auch insert und könnte seine eigene Regel verletzen.

## Was du vermeiden solltest

- Vererben, nur um Code zu sparen. Eine gemeinsame Hilfsklasse als Attribut ist oft die bessere Lösung. <!--wrong-->
- Überschreiben und Überladen verwechseln. Überladen heißt: gleicher Name, andere Parameter. Python kennt das so nicht. <!--wrong-->
- „Die Oberklasse kann die neuen Methoden der Unterklasse benutzen.“ Vererbt wird nur nach unten. <!--wrong-->
