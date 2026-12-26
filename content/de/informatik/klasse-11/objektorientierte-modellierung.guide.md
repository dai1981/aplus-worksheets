## Zwei Namen, ein Objekt

Beginnen wir mit der Stelle, an der in Klausuren die meisten Punkte verloren gehen:

```py
class Konto:
    def __init__(self, stand):
        self.stand = stand

a = Konto(100)
b = a
b.stand = 30
c = Konto(30)
print(a.stand)
print(a is b, b is c)
---
30
True False
```

Die Zuweisung `b = a` erzeugt kein zweites Konto. In a und b steht jeweils nur ein **Verweis** auf dasselbe Objekt, wie zwei Zettel mit derselben Adresse. c dagegen verweist auf ein anderes Objekt, auch wenn zufällig derselbe Betrag darin steht. Man unterscheidet also **Identität** (dasselbe) und **Gleichheit** (das Gleiche).

Zeichne in solchen Aufgaben Pfeile: links die Variablen, rechts die Objekte. Neue Objekte entstehen nur dort, wo ein Klassenname mit Klammern aufgerufen wird.

## Kapselung als Vertrag

Eine Klasse verspricht ihrer Umgebung etwas: „Der Kontostand ist nie kleiner als das Limit.“ So eine dauerhaft gültige Aussage heißt **Invariante**. Halten kann sie das Versprechen nur, wenn niemand an ihr vorbei schreibt.

```py
class Konto:
    def __init__(self, limit):
        self.__stand = 0
        self.__limit = limit

    def gib_stand(self):
        return self.__stand

    def buche(self, betrag):
        if self.__stand + betrag < -self.__limit:
            return False
        self.__stand += betrag
        return True

k = Konto(50)
print(k.buche(20), k.buche(-60), k.buche(-60), k.gib_stand())
---
True True False -40
```

Zwei Unterstriche erschweren den direkten Zugriff von außen. Python verhindert ihn nicht vollständig, Java mit `private` schon. In beiden Sprachen ist es vor allem eine klare Botschaft an andere Entwicklerinnen.

## Das Klassendiagramm lesen

| Zeichen | Bedeutung |
| − stand: float | privates Attribut |
| + buche(b: float): bool | öffentliche Methode mit Rückgabetyp |
| 1 und 0..* an der Linie | Multiplizitäten |

Eine Methode ohne Rückgabe heißt oft **Auftrag**, eine mit Rückgabe **Anfrage**. Gute Entwürfe mischen beides selten: Eine Anfrage sollte den Zustand nicht heimlich verändern.

## Beziehungen zwischen Klassen

Ein Kunde kennt seine Konten. Im Programm ist das ein Attribut, das Verweise speichert, bei mehreren eine Liste. Der Pfeil im Diagramm zeigt, wer wen kennt. Muss auch das Konto seinen Kunden kennen? Überlege, ob irgendeine Methode das wirklich benötigt. Jede überflüssige Verbindung macht spätere Änderungen teurer.

::: Welche Objekte bleiben übrig?
? Nacheinander: p = Punkt(1, 1), q = Punkt(2, 2), p = q. Wie viele Punkt-Objekte sind danach noch erreichbar?
Zunächst zwei Objekte.
Nach p = q zeigen beide Namen auf den zweiten Punkt.
Auf den ersten zeigt nichts mehr, Python räumt ihn weg.
= eines
:::

## Von der Beschreibung zum Entwurf

1. Substantive und Verben markieren, Synonyme zusammenfassen.
2. Verantwortlichkeiten verteilen: Wer weiß etwas? Wer tut es?
3. Einen typischen Ablauf als Sequenz von Aufrufen durchspielen.
4. Fehlt dabei eine Methode oder kennt jemand zu viel, den Entwurf ändern.

Der dritte Schritt wird gern übersprungen, zeigt aber fast jeden Denkfehler, bevor Code entsteht.

## Fehlvorstellungen

- „Der Konstruktor ist die Klasse.“ Er ist die Methode, die beim Erzeugen die Startwerte setzt. <!--wrong-->
- „Zu jedem Attribut gehören Getter und Setter.“ Ein Setter für alles hebt die Kapselung wieder auf. <!--wrong-->
- „`==` prüft, ob es dasselbe Objekt ist.“ Das prüft `is`. Was `==` bei eigenen Klassen tut, legt die Methode `__eq__` fest. <!--wrong-->
