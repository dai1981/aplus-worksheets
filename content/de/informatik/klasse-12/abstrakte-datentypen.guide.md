## Was, nicht wie

Du bestellst im Restaurant eine Suppe. Welcher Topf benutzt wird, steht nicht auf der Karte. Ein abstrakter Datentyp ist so eine Karte: Sie nennt die Operationen und was man von ihnen erwarten darf. Die Küche dahinter darf umgebaut werden, ohne dass ein Gast es bemerkt.

Für einen Stapel genügen diese Versprechen:

- Nach push(x) liefert top() das x.
- push(x), gefolgt von pop(), lässt den Stapel so zurück, wie er war.
- isEmpty() ist beim neuen Stapel wahr.

Beachte: Kein Wort über Arrays oder Knoten. Genau dadurch kann man die Umsetzung austauschen.

## Die verkettete Liste von innen

Jeder Knoten kennt nur zwei Dinge: seinen Inhalt und seinen Nachfolger. Die Liste selbst kennt nur den ersten Knoten.

```py n
class Knoten:
    def __init__(self, inhalt, naechster=None):
        self.inhalt = inhalt
        self.naechster = naechster

class Liste:
    def __init__(self):
        self.erster = None

    def vorn_einfuegen(self, x):
        self.erster = Knoten(x, self.erster)

    def laenge(self):
        n, k = 0, self.erster
        while k is not None:
            n += 1
            k = k.naechster
        return n

l = Liste()
for name in ["Zoe", "Ali", "Mia"]:
    l.vorn_einfuegen(name)
print(l.erster.inhalt, l.laenge())
---
Mia 3
```

Zeile 11 ist kurz und doch die wichtigste. Rechts wird zuerst ein neuer Knoten gebaut, der auf den **bisherigen** ersten zeigt. Erst danach wird der Verweis umgehängt.

## Die Reihenfolge beim Umhängen

::: Zwischen A und C soll B
? A.naechster zeigt auf C. In welcher Reihenfolge setzt man die Verweise?
Zuerst B.naechster = A.naechster. B kennt jetzt C.
Dann A.naechster = B.
Umgekehrt wäre C von niemandem mehr erreichbar.
= erst der neue Knoten, dann der alte
:::

Beim Löschen von B genügt eine Zeile: A.naechster = B.naechster. Dazu brauchst du allerdings den **Vorgänger**. Beim Durchlaufen merkt man sich ihn oder schaut immer einen Knoten voraus.

## Rekursiv gedacht: das Kompositum

Statt am Ende None zu speichern, kann man einen besonderen Abschlussknoten verwenden. Dann ist eine Liste entweder ein **Abschluss** oder ein **Datenknoten mit einer Restliste**. Die Länge ist beim Abschluss 0 und beim Datenknoten 1 plus die Länge des Rests. Kein einziges if nach None ist mehr nötig, die Polymorphie erledigt die Unterscheidung. In Bayern ist dieses Entwurfsmuster in der Jahrgangsstufe 12 ausdrücklich vorgesehen.

## Kosten im Vergleich

| Operation | Array | verkettete Liste |
| i-tes Element lesen | O(1) | O(n) |
| vorn einfügen | O(n) | O(1) |
| nach bekanntem Knoten einfügen | O(n) | O(1) |

Eine Schlange aus einer verketteten Liste braucht zusätzlich einen Verweis auf den **letzten** Knoten. Ohne ihn müsste man bei jedem Anstellen die ganze Schlange entlanglaufen.

## Klausurtipps

1. Zeichne Knoten als zwei Kästchen und jeden Verweis als Pfeil.
2. Prüfe jede Methode mit drei Listen: leer, ein Element, mehrere Elemente.
3. Achte auf den Sonderfall, dass der erste Knoten entfernt wird.

## Verbreitete Irrtümer

- „Ein Stapel ist eine Liste.“ Er lässt sich mit einer Liste **umsetzen**, bietet aber weniger Operationen an. <!--wrong-->
- „In der Mitte einfügen kostet immer O(1).“ Das Umhängen ja, das Hinfinden kostet O(n). <!--wrong-->
- `k.naechster` aufrufen, ohne zu prüfen, ob k None ist. Das ergibt am Listenende einen AttributeError. <!--wrong-->
