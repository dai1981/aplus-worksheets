## Der Bremser im Freifallturm

Aus sechzig Metern stürzt die Gondel hinunter. Unten bremst sie weich ab, selbst bei Stromausfall. Kupferplatten gleiten zwischen starken Dauermagneten hindurch, und das genügt. Kein Belag, der verschleißt, keine Steuerung, die versagen kann. Nur ein Naturgesetz: **Induktion**.

## Fluss: wie viel Feld geht durch den Ring?

> Φ = B · A · cos α

α ist der Winkel zwischen Feld und **Flächennormale**. Steht die Schleife quer im Feld, ist der Fluss maximal. Liegt sie längs, ist er null. Stell dir einen Reifen im Regen vor: waagerecht gehalten fällt viel hindurch, senkrecht nichts.

Drei Wege, ihn zu ändern: B ändern, A ändern, α ändern. Zu jedem kennst du ein Gerät: Transformator, Leiterschaukel, Generator.

## Das Induktionsgesetz

> U = −N · ΔΦ : Δt, genauer U = −N · Φ′(t)

Die Spannung ist die **Ableitung** des Flusses. Mathe hilft: Steigt Φ geradlinig, ist U konstant. Ist Φ ein Sinus, ist U ein Kosinus. Ist Φ maximal, ist U **null**. An dieser Stelle verlieren viele Punkte, weil sie „viel Fluss, viel Spannung“ denken.

::: Schleife fährt durchs Feld
? Eine quadratische Schleife (Kante 10 cm, 50 Windungen) bewegt sich mit 2 m/s in ein Feld von 0,4 T. Welche Spannung entsteht, während sie eintaucht?
Zeit zum Eintauchen: 0,1 : 2 = 0,05 s
ΔΦ = 0,4 · 0,01 = 0,004 Wb
U = 50 · 0,004 : 0,05 = 4
= 4 V beim Eintauchen, 0 V ganz im Feld, 4 V umgekehrt beim Austreten
:::

Ist sie ganz im Feld, bewegt sie sich zwar, aber der Fluss ändert sich nicht. Zeichne zu dieser Aufgabe das U-t-Diagramm: zwei Rechtecke mit entgegengesetztem Vorzeichen.

## Lenz ist Energieerhaltung

Das Minuszeichen heißt: Der Induktionsstrom wirkt der **Änderung** entgegen, nicht dem Feld. Wird der Fluss kleiner, stützt er ihn. Begründe die Richtung in drei Schritten:

1. Welche Änderung findet statt?
2. Welches Gegenfeld würde sie bremsen?
3. Welche Stromrichtung erzeugt dieses Feld? (Rechte-Faust-Regel)

Würde der Strom die Änderung unterstützen, bekäme man Energie aus dem Nichts.

## Generator und Netz

Dreht sich eine Schleife gleichmäßig, ist Φ = B · A · cos(ωt) und U = N · B · A · ω · sin(ωt). Schneller drehen erhöht **Frequenz und Spannung**. Im europäischen Verbundnetz laufen alle Generatoren im gleichen Takt. Sinkt die Frequenz unter 49,8 Hz, springen sofort Reserven ein. Die Frequenz ist das Fieberthermometer des Netzes.

## Selbstinduktion: Spulen sind träge

Schaltet man einen Strom ein, baut die Spule ihr Feld auf und induziert sich selbst eine Gegenspannung. Eine Lampe in Reihe mit einer Spule leuchtet darum **verzögert** auf. Beim Ausschalten will die Spule den Strom weitertreiben. Die Spannung kann hundertmal so hoch werden wie die der Batterie. So zündet der Funke an der Zündkerze.

> U = −L · I′(t), W = {1/2} · L · I²

Vergleiche mit der Mechanik: Induktivität L entspricht der Masse, Strom der Geschwindigkeit. Und mit dem Kondensator: {1/2} · C · U². Diese Parallelen brauchst du später beim Schwingkreis.

## Wirbelströme: Freund und Feind

Beim ICE 3 helfen sie beim Bremsen, im Induktionsherd heizen sie den Topf. Im Transformator verschwenden sie Energie. Deshalb besteht sein Kern aus dünnen, gegeneinander isolierten **Blechen**. Schlitzt man eine Aluminiumplatte wie einen Kamm, bremst sie im Magnetfeld kaum noch. Warum?

## Klausurtaugliche Skizze

Üblich sind drei Diagramme übereinander: B(t), Φ(t), U(t). Zeichne sie für ein Feld, das 2 s lang gleichmäßig steigt, 3 s konstant bleibt und in 1 s auf null fällt. Kontrolle: Die Spannung ist zuerst klein, dann null, dann doppelt so groß und umgekehrt gepolt. Die beiden Flächen unter U müssen gleich groß sein.
