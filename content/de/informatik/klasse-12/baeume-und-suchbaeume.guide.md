## Zwanzig Fragen für eine Million Namen

In einem ausgeglichenen Suchbaum mit einer Million Einträgen findet man jeden nach höchstens 20 Vergleichen. Eine Liste würde im Schnitt eine halbe Million brauchen. Der Preis dafür ist eine einzige strenge Regel, die an **jedem** Knoten gelten muss: Alles im linken Teilbaum ist kleiner, alles im rechten größer.

„Alles“ ist wörtlich gemeint. Dieser Baum verletzt die Regel, obwohl jedes Kind zu seinem direkten Elternknoten passt:

!tree 20(10(5,25*),30) | Die 25 ist größer als 10, steht aber im linken Teilbaum der 20.

## Einfügen heißt suchen und scheitern

Du suchst den neuen Wert. Dort, wo die Suche ins Leere läuft, ist sein Platz. Neue Werte werden also immer Blätter, bestehende Knoten bewegen sich nicht.

::: Baum aufbauen
? Füge 40, 20, 60, 30, 50, 25 nacheinander ein. Wo landet die 25?
25 < 40: links zur 20.
25 > 20: rechts zur 30.
25 < 30: links, dort ist frei.
= als linkes Kind der 30
:::

!tree 40(20(,30(25*,)),60(50,)) | Der fertige Baum. Höhe: drei Kanten von der Wurzel bis zur 25.

## Drei Wege durch denselben Baum

Zieh einen Strich außen um den Baum herum, links an der Wurzel beginnend. An jedem Knoten kommst du dreimal vorbei: links, unten und rechts.

- Aufschreiben beim Vorbeikommen **links** ergibt Preorder: 40, 20, 30, 25, 60, 50.
- **Unten** ergibt Inorder: 20, 25, 30, 40, 50, 60.
- **Rechts** ergibt Postorder: 25, 30, 20, 50, 60, 40.

Die Inorder-Folge ist sortiert. Das ist zugleich die beste Kontrolle, ob du richtig eingefügt hast.

## Wofür welche Reihenfolge?

| Durchlauf | Anwendung |
| Preorder | Baum speichern und identisch wieder aufbauen |
| Inorder | sortiert ausgeben |
| Postorder | Ordnergrößen berechnen, Terme auswerten |

Bei Postorder sind die Kinder vor dem Elternknoten dran. Das braucht man immer dann, wenn das Ergebnis oben von den Ergebnissen unten abhängt.

## Höhe berechnen, in drei Zeilen

```py
def hoehe(baum):
    if baum is None:
        return 0
    wert, links, rechts = baum
    return 1 + max(hoehe(links), hoehe(rechts))

b = (40, (20, None, (30, (25, None, None), None)), (60, (50, None, None), None))
print(hoehe(b))
---
4
```

Hier zählen die **Ebenen**, es sind 4. Manche Bücher zählen die Kanten und kämen auf 3. Lies in der Aufgabe nach, welche Definition gilt.

## Wenn der Baum zur Liste wird

Füge 1, 2, 3, 4, 5 ein. Jeder Wert landet rechts vom vorigen, und die Suche kostet wieder O(n). Selbstbalancierende Bäume wie der AVL-Baum drehen deshalb nach dem Einfügen Teile um, sobald sich die Höhen zweier Teilbäume um mehr als eins unterscheiden. Datenbanken benutzen eine breitere Verwandte, den B-Baum.

## Löschen mit drei Fällen

1. Blatt: einfach entfernen.
2. Ein Kind: Das Kind rückt nach.
3. Zwei Kinder: Ersetze den Wert durch den kleinsten aus dem **rechten** Teilbaum und lösche diesen dort. Er hat höchstens ein Kind.

Lösche in Gedanken die 40 im Beispiel. Die 50 rückt an die Wurzel, denn sie ist der kleinste größere Wert.

## Genau hinsehen

- „Jeder Knoten eines Binärbaums hat zwei Kinder.“ Er hat **höchstens** zwei. <!--wrong-->
- „Aus der Inorder-Folge kann man den Baum rekonstruieren.“ Allein nicht, viele Bäume haben dieselbe. Mit Pre- und Inorder zusammen gelingt es. <!--wrong-->
- „Die Reihenfolge beim Einfügen ist egal.“ Sie bestimmt die Form und damit die Laufzeit. <!--wrong-->
