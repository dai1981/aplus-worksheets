## Eine Idee auf der Autobahn

Kary Mullis erzählte, ihm sei die Polymerase-Kettenreaktion 1983 nachts beim Autofahren eingefallen. Zehn Jahre später bekam er den Nobelpreis. Vorher brauchte man für eine DNA-Analyse sichtbare Mengen Gewebe. Heute genügt der Rand eines Glases.

## PCR verstehen statt aufsagen

| Schritt | °C | Warum gerade so? |
| Denaturierung | 94 | Wasserstoffbrücken lösen sich |
| Hybridisierung | 50–65 | Primer finden ihre Stelle |
| Elongation | 72 | Optimum der Taq-Polymerase |

Ins Röhrchen gehören: DNA-Probe, **zwei** Primer, Taq-Polymerase, die vier Nukleotide, Puffer mit Mg²⁺. Die Primer bestimmen, **welcher** Abschnitt kopiert wird. Ist die Temperatur beim Anlagern zu niedrig, binden sie auch an falschen Stellen. Zu hoch, binden sie gar nicht. Je mehr G und C im Primer, desto höher darf sie sein. Begründung: drei Wasserstoffbrücken statt zwei.

::: Wie viele Zyklen?
? Aus 100 Molekülen sollen mindestens 100 Millionen werden. Wie viele Zyklen braucht man?
Nötiger Faktor: 100 000 000 : 100 = 1 000 000
2¹⁰ = 1024, 2²⁰ ≈ 1 050 000
= 20 Zyklen
:::

Bei der **quantitativen PCR** misst man, ab welchem Zyklus ein Leuchtsignal sichtbar wird. Der ct-Wert aus den Coronatests ist genau das: **Kleiner ct-Wert heißt viel Virus.** Drei Zyklen Unterschied bedeuten rund achtmal so viel.

## Gelelektrophorese lesen

DNA ist wegen der Phosphatgruppen negativ und wandert zum Pluspol. Das Agarosegel wirkt als Sieb. Daneben läuft ein **Größenmarker** mit bekannten Längen. Achtung: Der Abstand ist nicht proportional zur Länge, sondern etwa logarithmisch.

- **Vaterschaftstest:** Jede Bande des Kindes muss von Mutter **oder** Vater stammen. Streiche zuerst die mütterlichen. Was übrig ist, muss der Mann besitzen.
- **Spur am Tatort:** Alle Banden müssen übereinstimmen.

Verwendet werden **STR** (kurze Wiederholungen), beim Menschen heute 16 Orte gleichzeitig. Zufällige Übereinstimmung ist dann extrem unwahrscheinlich, eineiige Zwillinge ausgenommen.

## Sequenzieren

Beim Verfahren von **Sanger** mischt man wenige Abbruch-Nukleotide zu, denen eine OH-Gruppe fehlt. Die Kette endet, wo sie eingebaut werden. Sortiert man alle Stücke nach Länge, ergibt sich die Reihenfolge. Achte darauf, dass man den **neu gebildeten** Strang abliest, nicht die Vorlage. Moderne Geräte lesen Millionen Stücke gleichzeitig. Das erste menschliche Genom kostete Milliarden, heute sind es wenige hundert Euro.

## Klonieren mit doppelter Prüfung

Ein Plasmid trägt zwei Marker, etwa eine Ampicillinresistenz und das Gen lacZ. Das Fremdgen wird **in** lacZ eingesetzt. Auf Platten mit Ampicillin und dem Farbstoff X-Gal gilt:

- keine Kolonie: kein Plasmid aufgenommen
- **blaue** Kolonie: Plasmid ohne Fremdgen
- **weiße** Kolonie: Plasmid mit Fremdgen

Für Gene aus Eukaryoten braucht man außerdem **cDNA**, denn Bakterien können keine Introns entfernen. Sie wird mit reverser Transkriptase aus reifer mRNA hergestellt.

## CRISPR/Cas

Emmanuelle Charpentier, heute in Berlin, und Jennifer Doudna erhielten 2020 den Chemie-Nobelpreis. Bakterien wehren damit Viren ab. Eine **Leit-RNA** führt das Schneideenzym Cas9 an die passende Stelle. Die Zelle repariert den Bruch, dabei fällt ein Gen aus oder es wird eine Vorlage eingebaut. Unerwünschte Schnitte an ähnlichen Stellen (Off-Target-Effekte) sind das wichtigste Risiko.

## Methode wählen

Prüfungen geben ein Ziel vor. „Ist ein bestimmtes Allel vorhanden?“: PCR und Gel. „Welche Mutation genau?“: Sequenzierung. „Ist das Gen gerade aktiv?“: mRNA nachweisen (Chip, RT-PCR). „Protein in großer Menge?“: Klonieren. Schreib zu jeder Methode einen Satz mit „Man wählt sie, **wenn** …“. Mehr Vorbereitung gibt es kaum.
