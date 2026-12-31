## Regeln schreiben oder Regeln finden
Früher: Mensch schreibt Regel, Computer wendet an. Beim maschinellen Lernen: Mensch gibt **Beispiele**, Computer sucht die Regel.

::: Nächster Nachbar
? Bekannt: Forelle 30 cm/300 g, Forelle 34/400, Karpfen 45/1800, Karpfen 50/2300. Neuer Fisch: 40 cm, 1500 g.
Er liegt am nächsten beim Karpfen 45/1800.
= Vorschlag: Karpfen. Eine Äsche würde das System aber **auch** so einordnen, denn etwas anderes kennt es nicht.
:::

## Drei Arten zu lernen
| Art | Material | Beispiel |
| überwacht | mit Etikett | Spam oder nicht |
| unüberwacht | ohne Etikett | Kundengruppen |
| bestärkend | Belohnung | Schachprogramm |

## Training und Test trennen
Lernst du genau die Fragen der Schularbeit auswendig, hast du einen Einser und nichts verstanden. Bei KI heißt das **Overfitting**. Darum hält man etwa ein Fünftel der Daten zurück.

::: Ist 95 % gut?
? Eine Krankheit hat 1 von 100. Ein Programm sagt immer „gesund“.
99 von 100 richtig
= 99 % Trefferquote und völlig nutzlos. Frag nach den Kranken: gefunden 0 %.
:::

## Ein Neuron
```py
def neuron(x, w, b):
    s = sum(a * c for a, c in zip(x, w)) + b
    return 1 if s > 0 else 0
for x in ((0, 0), (0, 1), (1, 0), (1, 1)):
    print(x, neuron(x, (1, 1), -1.5))
---
(0, 0) 0
(0, 1) 0
(1, 0) 0
(1, 1) 1
```
Dieses Neuron hat UND gelernt. Mit b = −0,5 wird es ODER. XOR schafft ein einzelnes **nie**, dafür braucht man eine zweite Schicht.

## Sprachmodelle
Sie sagen das nächste Wortstück voraus und würfeln ein wenig. Darum klingt Falsches genauso überzeugend wie Wahres. Der Linzer Forscher Sepp **Hochreiter** entwickelte in den 1990ern mit dem Netz LSTM ein Gedächtnis für Sprache, das jahrelang in Millionen Handys steckte.

## Verzerrung
2018 wollte das AMS Arbeitslose per Algorithmus in Gruppen einteilen. Frauen bekamen dabei Punkte abgezogen, weil sie in den alten Daten schlechtere Chancen hatten. Es gab heftige Kritik und einen langen Rechtsstreit. Daten zeigen, wie es **war**, nicht wie es sein soll.

## EU-Regeln
Der AI Act ordnet nach Risiko: verboten (soziale Bewertung), hoch (Bewerbungen, Noten), begrenzt (Chatbot muss sich zu erkennen geben), gering (Spamfilter).

## Experiment
Trainiert im Browser mit Teachable Machine drei Gesten. Lasst danach jemanden mit anderer Hautfarbe, Brille oder Hintergrund testen. Was müsst ihr an den **Daten** ändern, nicht am Programm?
