## Ein Tierheim wird digital

Das Tierheim möchte seine Tiere verwalten. Bevor jemand eine Zeile programmiert, setzen sich alle zusammen und reden. Aus dem Gespräch schreibt Nora auf:

> Jedes **Tier** hat einen Namen, eine Art und ein Alter. Man kann es füttern und vermitteln. Eine **Pflegerin** betreut mehrere Tiere.

Mit einem Stift macht sie daraus ein Modell. **Hauptwörter** werden zu Klassen oder Attributen, **Verben** zu Methoden. Diese kleine Technik bringt dich bei fast jeder Textaufgabe auf den richtigen Weg.

## Klasse oder Attribut?

Name, Art, Alter: alles Hauptwörter, aber keine eigenen Klassen. Prüfe mit einer Frage: Hat das Ding selbst wieder Eigenschaften, die uns interessieren? Eine Pflegerin hat Name und Telefonnummer, also ist sie eine Klasse. Das Alter ist nur eine Zahl, also ein Attribut.

| Klasse Tier | |
| Attribute | name, art, alter, vermittelt |
| Methoden | fuettere(), vermittle(), gib_alter() |

## Aus dem Plan werden Tiere

```py n
class Tier:
    def __init__(self, name, art):
        self.name = name
        self.art = art
        self.vermittelt = False

    def vermittle(self):
        self.vermittelt = True

    def info(self):
        if self.vermittelt:
            return self.name + " hat ein Zuhause."
        return self.name + " wartet noch."

a = Tier("Balu", "Hund")
b = Tier("Minka", "Katze")
b.vermittle()
print(a.info())
print(b.info())
---
Balu wartet noch.
Minka hat ein Zuhause.
```

Zeile 7 gibt es einmal, aber sie wirkt nur auf das Objekt vor dem Punkt. `self` bedeutet „ich selbst“. Bei `b.vermittle()` ist self Minka. Balu merkt davon nichts.

## Die Objektkarte

Zeichne für jedes Objekt ein Kästchen mit abgerundeten Ecken: oben Name und Klasse, darunter die aktuellen Werte. Nach jedem Methodenaufruf streichst du alte Werte durch. So verfolgst du auch längere Programme sicher.

::: Zustände verfolgen
? Eine Klasse Zaehler hat das Attribut stand (Start 0) und die Methoden plus() für + 1 und reset() für 0. Es laufen: x.plus(), y.plus(), x.plus(), y.reset(), y.plus(). Welche Stände haben x und y?
x wird zweimal erhöht: 2.
y: erst 1, dann 0, dann 1.
= x hat 2, y hat 1
:::

## Warum man nicht einfach hineingreift

Steht irgendwo im Programm `konto.stand = -500`, hat niemand geprüft, ob das erlaubt ist. Geht jede Änderung über `abheben(betrag)`, gibt es **eine** Stelle, an der die Regel steht. Das ist der Sinn der Kapselung. In UML zeigt ein Minus vor dem Attribut, dass es privat ist, ein Plus, dass etwas öffentlich ist.

## Eine Klasse baut auf einer anderen auf

Hunde müssen zusätzlich Gassi gehen. Statt alles abzuschreiben, erbt die Klasse Hund von Tier und bekommt nur die neue Methode dazu. Teste mit dem Satz „Ein … **ist ein** …“. Ein Hund ist ein Tier: passt. Ein Zwinger ist ein Tier: Unsinn, also keine Vererbung.

## Was gern schiefläuft

- „Klasse und Objekt sind zwei Wörter für dasselbe.“ Die Ausstechform ist kein Keks. <!--wrong-->
- `self` beim Zugriff vergessen. Dann entsteht nur eine lokale Variable, die nach der Methode verschwindet. <!--wrong-->
- Eine Klasse „Verwaltung“, die alles kann. Gib jeder Klasse eine Aufgabe, die man in einem Satz nennen kann. <!--wrong-->

## Modelliere selbst

Wähle ein Brettspiel, das du gut kennst. Welche Klassen gibt es? Welche Attribute braucht eine Spielfigur? Welche Methoden ein Würfel? Zeichne die Klassenkarten und lass eine zweite Person damit eine Runde „spielen“. Wo fehlt etwas?
