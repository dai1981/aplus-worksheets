## Ein Bote, dem man nicht traut

Cäsar musste Befehle an seine Truppen schicken und konnte nie wissen, ob der Bote abgefangen wird. Von ihm wird berichtet, dass er jeden Buchstaben um drei Stellen verschob. Ein Räuber, der den Brief öffnet, sieht nur Buchstabensalat.

!cells Klar: A B C D E F / Geheim: D* E* F* G* H* I* noidx | Schlüssel 3: Die untere Reihe beginnt drei Buchstaben später.

Zum Verschlüsseln liest du von oben nach unten, zum Entschlüsseln von unten nach oben. Aus X wird dabei A, denn nach Z geht es von vorn los.

## Bau dir eine Scheibe

Schneide zwei Kreise aus Pappe, einen etwas kleiner als den anderen. Schreib auf beide Ränder das Alphabet, für jeden Buchstaben gleich viel Platz. Steck sie in der Mitte mit einer Musterklammer zusammen. Drehst du die innere Scheibe um 5 Stellen, hast du den Schlüssel 5 und kannst einfach ablesen.

::: Aus PAUSE wird …
? Verschlüssle PAUSE mit dem Schlüssel 4.
P rückt auf T, A auf E, U auf Y, S auf W, E auf I.
= TEYWI
:::

Beim Rückweg nimmst du denselben Schlüssel, gehst aber rückwärts. Wer beim Entschlüsseln noch einmal vorwärts dreht, landet bei Schlüssel 8 und versteht gar nichts.

## Knack den Code ohne Schlüssel

Es gibt nur 25 brauchbare Schlüssel. Wer Geduld hat, probiert alle aus. Es geht aber auch klüger. In deutschen Texten kommt **E** mit Abstand am häufigsten vor, danach folgen N, I und S. Zähle also im Geheimtext, welcher Buchstabe am öftesten auftaucht. Wahrscheinlich steht er für E.

1. Der häufigste Buchstabe im Geheimtext sei H.
2. Von E bis H sind es drei Schritte.
3. Probiere den Schlüssel 3 an einem kurzen Wort.
4. Ergibt es Sinn? Dann entschlüssle den Rest.

Bei sehr kurzen Nachrichten klappt das schlecht. In „KOMM UM ACHT“ gibt es gar kein E.

## Besser als Cäsar

- **Wort als Schlüssel**: Beim Vigenère-Verfahren wird jeder Buchstabe um einen anderen Wert verschoben. Das Wort HUND bedeutet zum Beispiel: erst 7, dann 20, dann 13, dann 3 Stellen.
- **Buchstaben umstellen**: Statt sie zu ersetzen, schreibt man sie in anderer Reihenfolge, etwa zeilenweise in ein Kästchen und spaltenweise wieder heraus.
- **Computer**: Heute rechnen Geräte mit Schlüsseln, bei denen es mehr Möglichkeiten gibt, als man je durchprobieren könnte.

## Wo heute verschlüsselt wird

Beim Aufrufen einer Seite mit https, in den meisten Messengern, beim Bezahlen mit Karte und beim Entsperren eines Autos per Funk. Viele Messenger werben mit **Ende-zu-Ende-Verschlüsselung**. Das heißt: Nur die beiden Handys an den Enden können den Text lesen, nicht einmal der Betreiber dazwischen.

## Kein Schloss ohne Fehler

- „Rückwärts schreiben ist verschlüsseln mit Schlüssel.“ Es gibt keinen Schlüssel. Wer den Trick kennt, liest alles. <!--wrong-->
- „Das Verfahren muss geheim bleiben.“ Gute Verfahren sind öffentlich bekannt. Geheim ist nur der Schlüssel. <!--wrong-->
- „Schlüssel 26 ist besonders sicher.“ Nach 26 Schritten steht das Alphabet wieder am Anfang, und der Text ist unverändert. <!--wrong-->

## Rätsel zum Mitnehmen

Entschlüssle mit dem Schlüssel 2: **KPHQTOCVKM**. Lösung: INFORMATIK. Schreib jetzt selbst eine Nachricht und gib nur den Tipp weiter, welcher Buchstabe für E steht.
