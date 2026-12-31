## Kerckhoffs: Der Feind kennt das System
Sicher ist ein Verfahren erst, wenn alle wissen, wie es geht, und es **trotzdem** hält. Nur der Schlüssel ist geheim. Selbst erfundene Geheimverfahren sind fast immer schwach.

## Symmetrisch und asymmetrisch
| | symmetrisch | asymmetrisch |
| Schlüssel | einer | ein Paar |
| Tempo | sehr schnell | langsam |
| Problem | Übergabe | Echtheit |
| Beispiel | AES | RSA |

In der Praxis nimmt man **beides**: RSA oder Diffie-Hellman für den Schlüssel, AES für die Daten.

::: Wie viele Schlüssel in der Klasse?
? 25 Leute wollen paarweise geheim schreiben.
symmetrisch: 25 · 24 : 2 = 300
asymmetrisch: 25 Paare
= 300 gegen 50 einzelne Schlüssel
:::

## RSA zum Nachrechnen
```py
p, q, e = 5, 11, 3
n, phi = p * q, (p - 1) * (q - 1)
d = next(k for k in range(1, phi) if k * e % phi == 1)
m = 9
c = m ** e % n
print(n, d, c, c ** d % n)
---
55 27 14 9
```
Öffentlich: (3, 55). Privat: 27. Wer 55 zerlegt, hat gewonnen. Bei 600 **Dezimalstellen** schafft das heute niemand, ein großer Quantencomputer vielleicht.

## Diffie-Hellman mit Farbe
Beide mischen in dieselbe gelbe Farbe ihre eigene geheime. Sie tauschen die Mischungen und geben ihr Geheimnis noch einmal dazu: Am Ende haben beide **denselben** Ton. Wer nur die Mischungen sah, kann ihn nicht entmischen.

## Hash und Signatur
```py
import hashlib
for t in ("Prater", "prater"):
    print(hashlib.sha256(t.encode()).hexdigest()[:12])
print(hashlib.sha256(b"x").hexdigest() == hashlib.sha256(b"x").hexdigest())
---
04aab65c59ce
b046181b2904
True
```
Ein Buchstabe anders, alles anders. Aus dem Hash kommt man nicht zurück. Passwörter speichert man nur als Hash mit **Salz**.

Signieren geht umgekehrt: mit dem **privaten** Schlüssel unterschreiben, mit dem öffentlichen prüfen. Mit der **ID Austria** am Handy unterschreibst du so rechtsgültig ein PDF.

## Aus Graz in die ganze Welt
An der TU Graz deckte ein Team um Daniel Gruss 2018 mit anderen die Lücken Meltdown und Spectre auf, die fast alle Prozessoren trafen. Ebenfalls aus Graz kommt **Ascon**, das die USA als Standard für kleine Geräte wie Sensoren auswählten.

## Mann in der Mitte
Was hilft es, verschlüsselt mit dem Falschen zu reden? Zertifikate bestätigen, wem ein öffentlicher Schlüssel gehört. Klick im Browser aufs Schloss und lies, **wer** für die Seite deiner Schule bürgt und wie lange es gilt.
