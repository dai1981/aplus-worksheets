## Das Problem mit dem Koffer

Du willst einer Freundin in Oslo einen verschlossenen Koffer schicken. Den Schlüssel dazulegen wäre dumm, ihn per Post hinterherzuschicken auch. Jahrhundertelang galt das als unvermeidlich: Wer geheim schreiben will, muss sich vorher treffen.

Die Lösung ist verblüffend einfach. Deine Freundin schickt dir ein **offenes Vorhängeschloss**. Du klickst es zu und schickst den Koffer. Aufmachen kann ihn nur sie, denn nur sie hat den Schlüssel. Das offene Schloss darf unterwegs jeder sehen.

## Zwei Schlüssel, vier Aufgaben

| Ich möchte … | Schlüssel |
| an Mia verschlüsseln | Mias öffentlicher |
| Post an mich lesen | mein privater |
| unterschreiben | mein privater |
| Mias Unterschrift prüfen | Mias öffentlicher |

Merksatz: **Privates benutzt immer nur die Person, der es gehört.** Wenn du eine Aufgabe löst, streiche zuerst alle Möglichkeiten, bei denen jemand einen fremden privaten Schlüssel haben müsste.

## Schlüssel zählen

Für symmetrische Verfahren braucht jedes Paar einen eigenen Schlüssel.

::: Eine Klasse schreibt geheim
? In einer Gruppe von 8 Personen soll jede mit jeder geheim schreiben können. Wie viele Schlüssel sind symmetrisch nötig, wie viele asymmetrisch?
Symmetrisch: 8 · 7 : 2 = 28 Paare.
Asymmetrisch: jede Person ein Paar, 8 · 2 = 16.
= 28 gemeinsame Schlüssel gegen 8 Schlüsselpaare
:::

Bei 1000 Personen wären es schon 499 500 gegen 1000 Paare.

## Warum man trotzdem beides nutzt

Asymmetrische Verfahren rechnen langsam. Beim Aufruf einer https-Seite einigen sich Browser und Server deshalb mit ihrer Hilfe nur auf einen kurzlebigen gemeinsamen Schlüssel. Den Rest der Unterhaltung verschlüsselt ein schnelles symmetrisches Verfahren wie AES. Man nennt das **hybrid**.

## Der digitale Fingerabdruck

Eine Hashfunktion macht aus beliebig langen Daten eine Zeichenkette fester Länge. Ändert man ein einziges Zeichen, sieht das Ergebnis völlig anders aus.

```py
import hashlib
for text in ["Treffen um 5", "Treffen um 6"]:
    print(hashlib.sha256(text.encode()).hexdigest()[:16])
---
a2b848d53bf19acb
380b31cc58f75808
```

Gezeigt sind nur die ersten 16 von 64 Zeichen. Zurückrechnen kann man nicht, deshalb speichern seriöse Seiten nie dein Passwort, sondern nur einen Hash davon mit einer zufälligen Zugabe, dem Salt.

## Unterschreiben ohne Papier

1. Aus der Nachricht wird ein Hashwert berechnet.
2. Der Absender bearbeitet ihn mit seinem **privaten** Schlüssel. Das ist die Signatur.
3. Der Empfänger prüft sie mit dem **öffentlichen** Schlüssel und berechnet den Hash der Nachricht selbst.
4. Stimmen beide überein, ist die Nachricht echt und unverändert.

Geheim ist sie dadurch nicht. Wer Vertraulichkeit will, muss zusätzlich verschlüsseln.

## Bleibt die Frage: Wem gehört das Schloss?

Ein Angreifer könnte dir sein eigenes Vorhängeschloss schicken und behaupten, es käme aus Oslo. Darum bestätigen **Zertifikate**, dass ein öffentlicher Schlüssel wirklich zu einer Webseite gehört. Ausgestellt werden sie von Stellen, denen dein Browser vertraut. Messenger bieten dafür einen Sicherheitscode an, den man beim Treffen vergleichen kann.

## Knack-Punkte

- „Länger geheim halten heißt sicherer.“ Verfahren werden besser, wenn viele Fachleute sie prüfen. Geheim ist nur der Schlüssel. <!--wrong-->
- „Hashen ist Verschlüsseln.“ Beim Verschlüsseln gibt es einen Weg zurück, beim Hashen nicht. <!--wrong-->
- „Eine Signatur macht die Nachricht unlesbar.“ Jeder kann sie weiterhin lesen. <!--wrong-->
