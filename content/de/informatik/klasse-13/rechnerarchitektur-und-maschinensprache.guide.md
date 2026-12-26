## Zwischen deinem Programm und dem Strom

`x = a + b` sieht nach einem Schritt aus. Für den Prozessor sind es mindestens drei: einen Wert holen, den anderen addieren, das Ergebnis wegschreiben. Maschinensprache kennt weder Variablennamen noch Klammern noch Schleifen. Alles muss auf winzige Befehle heruntergebrochen werden, von denen moderne Prozessoren Milliarden in der Sekunde ausführen.

## Der Zyklus mit allen Registern

| Phase | was geschieht |
| Holen | Befehlszähler auf den Adressbus, Befehl kommt über den Datenbus ins Befehlsregister, Zähler + 1 |
| Dekodieren | Steuerwerk trennt Befehl und Operand |
| Ausführen | Rechenwerk rechnet, Akkumulator und Statusbits werden gesetzt |

Der Befehlszähler wird **schon beim Holen** erhöht. Ein Sprungbefehl überschreibt ihn danach einfach mit einer neuen Adresse. Mehr steckt hinter Schleifen und Verzweigungen nicht.

## Eine Schleife von Hand übersetzen

Aufgabe: 5 + 4 + 3 + 2 + 1 berechnen. In Python eine while-Schleife, im Modellrechner:

```text
        LOADI 5
        STORE n
        LOADI 0
        STORE s
start:  LOAD  s
        ADD   n
        STORE s
        LOAD  n
        SUBI  1
        STORE n
        JGT   start
        HOLD
```

LOADI lädt eine Zahl direkt, LOAD den Inhalt einer Speicherzelle. JGT springt, wenn der Akkumulator größer als 0 ist.

::: Zustand nach zwei Durchläufen
? Welche Werte stehen in n und s, nachdem JGT zum zweiten Mal erreicht wurde?
Erster Durchlauf: s = 5, n = 4.
Zweiter Durchlauf: s = 9, n = 3.
= n = 3 und s = 9, der Sprung wird ausgeführt
:::

Führe solche Aufgaben immer mit einer Tabelle: eine Spalte je Speicherzelle, eine für den Akkumulator. Die Befehlsnamen unterscheiden sich je nach Modellrechner, benutze die aus deinem Unterricht.

## Bedingungen drehen

Hochsprache: „falls a > b, dann X, sonst Y“. In Maschinensprache subtrahierst du und springst über X hinweg, wenn die Bedingung **nicht** erfüllt ist:

1. LOAD a, SUB b
2. JLE sonst (springe bei kleiner oder gleich 0)
3. Befehle von X, danach JMP ende
4. sonst: Befehle von Y
5. ende: weiter

Vergisst man den Sprung JMP ende, werden nach X auch noch die Befehle von Y ausgeführt.

## Der Flaschenhals

In der Architektur von John von Neumann teilen sich Programm und Daten einen Speicher und einen Bus. Der Prozessor kann viel schneller rechnen, als Nachschub kommt. Gegenmittel sind:

- **Cache**: kleiner, sehr schneller Zwischenspeicher für häufig Gebrauchtes.
- **Pipelining**: Während ein Befehl ausgeführt wird, wird der nächste schon dekodiert und der übernächste geholt.
- **Mehrere Kerne**: echte Gleichzeitigkeit, aber nur, wenn sich die Aufgabe aufteilen lässt.

Die Speicher ordnen sich zu einer Pyramide: Register, Cache, Arbeitsspeicher, SSD. Nach unten wird es größer und billiger, aber langsamer.

## Programme sind Daten

Weil beides im selben Speicher liegt, kann ein Programm andere Programme erzeugen. Ohne das gäbe es keine Compiler. Es hat aber eine Schattenseite: Schreibt ein Angreifer über das Ende eines Feldes hinaus, kann er unter Umständen eigene Befehle einschleusen. Heutige Systeme markieren Speicherbereiche darum als „nicht ausführbar“.

## Compiler oder Interpreter?

Ein **Compiler** übersetzt das ganze Programm vorher, etwa bei C. Ein **Interpreter** arbeitet Anweisung für Anweisung zur Laufzeit. Python und Java gehen einen Mittelweg über einen Bytecode für eine gedachte Maschine.

## Nachgehakt

- „Mehr Gigahertz ist immer schneller.“ Es zählt auch, wie viel pro Takt erledigt wird. <!--wrong-->
- „LOAD 5 lädt die Zahl 5.“ In manchen Modellen ja, in anderen den Inhalt von Zelle 5. Prüfe die Legende. <!--wrong-->
- „Das Rechenwerk holt die Befehle.“ Das macht das Steuerwerk. <!--wrong-->
