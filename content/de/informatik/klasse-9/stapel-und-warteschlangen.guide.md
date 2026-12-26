## Strg + Z und der Fahrkartenschalter

Du schreibst drei Wörter und drückst Strg + Z. Verschwindet das erste oder das letzte? Natürlich das letzte. Am Fahrkartenschalter wäre das empörend: Dort kommt dran, wer am längsten wartet. Zwei Alltagserfahrungen, zwei Datenstrukturen.

| Frage | Stapel | Schlange |
| Wo kommt Neues hin? | oben | hinten |
| Was geht zuerst? | das Neueste | das Älteste |
| Kürzel | LIFO | FIFO |

Beide verbieten dir absichtlich etwas: Du darfst nicht in die Mitte greifen. Gerade diese Einschränkung macht Programme übersichtlich und schnell.

## Einen Stapel auf Papier führen

Zeichne ein oben offenes Glas. Bei push schreibst du oben hinein, bei pop streichst du das Oberste.

::: Was liegt am Ende wo?
? Leerer Stapel: push(A), push(B), push(C), pop, pop, push(D), push(E), pop.
Nach drei push: unten A, dann B, oben C.
Zweimal pop entfernt C und B. Es bleibt A.
D und E kommen darauf, das letzte pop nimmt E.
= unten A, oben D
:::

Dieselben Befehle bei einer Schlange ergäben etwas anderes. Zuerst gingen A und B hinaus, danach C. Übrig blieben D und E.

## In Python

Eine Liste kann als Stapel dienen, denn append und pop arbeiten beide am Ende. Für Schlangen gibt es `deque`, weil das Entfernen vorne bei einer normalen Liste langsam ist: Alle anderen Elemente müssten aufrücken.

```py
from collections import deque

stapel = []
stapel.append("Buch")
stapel.append("Heft")
print(stapel.pop())

schlange = deque()
schlange.append("Ida")
schlange.append("Omar")
print(schlange.popleft())
---
Heft
Ida
```

Vor dem Entnehmen solltest du prüfen, ob überhaupt etwas da ist. Ein pop auf einem leeren Stapel löst einen IndexError aus.

## Klammern prüfen mit einem Stapel

Dein Editor merkt sofort, wenn eine Klammer fehlt. Der Trick: Jede öffnende Klammer kommt auf den Stapel. Bei jeder schließenden nimmt man die oberste herunter und schaut, ob sie zusammenpassen.

> ( [ ] &#123; ) &#125;

1. ( und [ werden abgelegt.
2. ] passt zu [, das verschwindet.
3. &#123; kommt obendrauf.
4. ) trifft oben auf &#123;. Das passt nicht, also ist der Ausdruck falsch.

Am Ende muss der Stapel außerdem leer sein. Sonst wurde etwas nie geschlossen.

## Der Aufrufstapel

Ruft eine Funktion eine andere auf, muss sich der Computer merken, wo er danach weitermacht. Er legt einen Zettel auf den Aufrufstapel. Ist die innere Funktion fertig, nimmt er den obersten Zettel und kehrt genau dorthin zurück. In einer Python-Fehlermeldung siehst du diesen Stapel als „Traceback“. Lies ihn von unten: Dort steht der eigentliche Fehler.

## Schlangen überall

- Druckaufträge aus mehreren Klassenzimmern
- Datenpakete, die im Router auf eine freie Leitung warten
- Tastendrücke, wenn der Rechner kurz hängt
- Videos, die ein paar Sekunden im Voraus geladen werden

Manchmal gibt es eine Überholspur: In der Notaufnahme geht der Schwerverletzte vor. Das ist dann eine **Vorrangwarteschlange**.

## Aufgeräumt denken

- „pop gibt nichts zurück.“ In den meisten Sprachen entfernt es das Element **und** liefert es. Nur nachsehen heißt top oder peek. <!--wrong-->
- „Der Zurück-Knopf im Browser ist eine Schlange.“ Du kommst zur zuletzt besuchten Seite, also ist es ein Stapel. <!--wrong-->
- „In eine Schlange kann man sich vorne einreihen.“ Nein, Neues kommt hinten an. <!--wrong-->
