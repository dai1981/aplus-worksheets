## Das Problem mit dem Boten
Symmetrisch: ein Schlüssel für beides. Schnell, aber wie kommt er sicher zur anderen Person? Bei n Personen braucht es n · (n − 1) : 2 Schlüssel.

::: Schulhaus mit 500 Personen
? Wie viele Schlüssel braucht es symmetrisch, wie viele Paare asymmetrisch?
500 · 499 : 2 = 124’750
asymmetrisch: ein Paar pro Person
= 124’750 gegen 500 Paare
:::

## Farben mischen: Diffie und Hellman
Öffentlich bekannt sind p = 23 und g = 5. Anna wählt geheim 6, Beat 15.
```py
p, g = 23, 5
A = pow(g, 6, p)
B = pow(g, 15, p)
print(A, B)
print(pow(B, 6, p), pow(A, 15, p))
---
8 19
2 2
```
Beide erhalten **2**, ohne dass die Zahl je über die Leitung ging. Wer nur 8 und 19 sieht, müsste den Exponenten erraten. Bei 600-stelligen Zahlen ist das praktisch unmöglich.

## RSA mit kleinen Zahlen
p = 5, q = 11: n = 55, φ = 4 · 10 = 40. Wähle e = 3. d muss 3 · d ≡ 1 (mod 40) erfüllen: d = 27, denn 81 = 2 · 40 + 1.
```py
m = 9
c = pow(m, 3, 55)
print(c, pow(c, 27, 55))
---
14 9
```
**Öffentlich** sind n und e, geheim ist d. Wer 55 in 5 und 11 zerlegen kann, hat gewonnen. Bei 2’048 Bit schafft das heute niemand.

| Ziel | womit |
| nur Beat soll lesen | Beats öffentlicher Schlüssel |
| beweisen, dass es von Anna ist | Annas privater Schlüssel |

## Hash und Signatur
```py
import hashlib
for t in ["100 Fr.", "900 Fr."]:
    print(hashlib.sha256(t.encode()).hexdigest()[:12] != "", len(hashlib.sha256(t.encode()).hexdigest()))
---
True 64
True 64
```
Ein Zeichen anders, und der Hash sieht völlig verschieden aus. Er ist immer gleich lang und nicht umkehrbar. Unterschrieben wird der **Hash**. Passwörter speichert man ebenso nur als Hash, mit einer Zufallszahl namens Salt.

## Crypto AG
Eine Firma in **Steinhausen** bei Zug verkaufte jahrzehntelang Verschlüsselungsgeräte in über hundert Länder. 2020 wurde öffentlich belegt: Sie gehörte heimlich der CIA und dem deutschen Geheimdienst, und viele Geräte waren absichtlich geschwächt. Was folgt daraus? Offene, von vielen geprüfte Verfahren sind vertrauenswürdiger als geheime. Diesen Grundsatz formulierte Auguste **Kerckhoffs** schon 1883.

## Und morgen?
Grosse Quantencomputer könnten RSA brechen. IBM in Rüschlikon wirkte an neuen Verfahren mit, die 2024 zum Standard wurden. Heikel: Wer heute Daten abfängt, kann sie später entschlüsseln. Welche Daten müssen auch in 30 Jahren noch geheim sein? Ordnet Arztberichte, Fussballresultate, Diplomatenpost und Chatnachrichten.

## Challenge
Eure Gruppe veröffentlicht n = 3233 und e = 17. Jemand schickt c = 2790. Faktorisiert n (Tipp: um die 50 bis 60 suchen), berechnet d und entschlüsselt. Es ergibt 65, das ASCII-Zeichen A. Messt, wie lange euer Programm bei 6-, 9- und 12-stelligen n rechnet.
