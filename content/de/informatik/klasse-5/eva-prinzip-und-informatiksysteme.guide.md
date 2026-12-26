## Der Automat am Bahnhof denkt nicht, er arbeitet EVA

Du tippst am Fahrkartenautomaten auf „Köln“, wirfst Münzen ein und ziehst kurz darauf dein Ticket heraus. Dazwischen hat der Automat gerechnet: Preis suchen, Geld zählen, Rückgeld bestimmen. Genau diese drei Abschnitte findest du in jedem Informatiksystem wieder, egal ob es groß wie ein Rechenzentrum oder klein wie ein Fieberthermometer ist.

!flow Eingabe:_Ziel_und_Münzen ; Verarbeitung:_Preis_und_Rückgeld ; Ausgabe:_Ticket_und_Wechselgeld | Ein Fahrkartenautomat, zerlegt in drei Teile.

Wichtig ist die Frage: **Wohin wandern die Daten?** Gehen sie in das Gerät hinein, ist es Eingabe. Kommen sie heraus, ist es Ausgabe.

## Geräte, die beides können

Ein Touchscreen ist der Klassiker unter den Streitfällen. Er zeigt dir ein Bild (Ausgabe) und merkt zugleich, wo dein Finger liegt (Eingabe). Auch diese Geräte haben zwei Seiten:

- Headset: Kopfhörer geben Ton aus, das Mikrofon nimmt ihn auf.
- Spielecontroller: Die Knöpfe sind Eingabe, das Rütteln ist Ausgabe.
- Multifunktionsdrucker: Der Scanner liest ein Blatt ein, der Drucker gibt eins aus.

Wenn du unsicher bist, zerlege das Gerät in Gedanken. Ein Teil allein gehört fast immer nur auf eine Seite.

## Schreibtisch und Regal

Warum braucht ein Computer zwei Arten von Speicher? Stell dir deinen Schreibtisch vor. Darauf liegt alles, woran du gerade arbeitest. Du kommst schnell heran, aber der Platz ist knapp. Das ist der **Arbeitsspeicher**. Im Regal stehen deine Ordner. Dort ist viel Platz, der Weg dauert aber länger. Das ist die **SSD oder Festplatte**.

Schaltest du den Computer aus, wird der Schreibtisch leergeräumt. Was nicht im Regal steht, ist weg. Deshalb ist ein Referat, das du nie gespeichert hast, nach einem Stromausfall verschwunden.

## Ein Beispiel, Schritt für Schritt

::: Eine Türklingel mit Kamera
? Jemand drückt auf die Klingel. Auf deinem Handy erscheint das Bild der Person. Ordne nach EVA.
Eingabe: Der Knopf wird gedrückt, die Kamera nimmt Licht auf.
Verarbeitung: Das Bild wird verkleinert und an das Handy geschickt.
Ausgabe: Das Handy klingelt und zeigt das Bild.
= Knopf und Kamera sind Eingabe, Bildschirm und Ton sind Ausgabe
:::

## Hier verrennt man sich leicht

- „Der Bildschirm ist Eingabe, weil ich dort hinschaue.“ Nein: Entscheidend ist die Sicht des Geräts. Es schickt Daten zu dir heraus. <!--wrong-->
- „Ein USB-Stick ist ein Eingabegerät, weil ich ihn einstecke.“ Nein: Er speichert. Eingesteckt wird auch ein Drucker. <!--wrong-->
- „Eine App ist Hardware, sie ist ja auf dem Handy.“ Nein: Anfassen kannst du nur das Handy. Die App ist Software. <!--wrong-->

## Forscherauftrag für zu Hause

Such in der Küche drei Geräte, in denen ein kleiner Computer steckt, etwa Mikrowelle, Waschmaschine oder Küchenwaage. Schreib zu jedem eine Zeile mit E, V und A. Findest du auch ein Gerät, das sich etwas merkt?

1. Welche Knöpfe, Regler oder Sensoren nehmen etwas auf?
2. Was muss das Gerät ausrechnen oder entscheiden?
3. Woran merkst du das Ergebnis: Licht, Ton, Bewegung?

Ein alter Lichtschalter ist übrigens ein schönes Gegenbeispiel. Er schließt nur einen Stromkreis und verarbeitet keine Daten.

## Kurz nachgefragt

- Ist ein Barcode-Scanner an der Kasse Eingabe oder Ausgabe? Eingabe, er liest den Strichcode ein.
- Und der Kassenbon? Ausgabe.
- Was passiert mit dem Arbeitsspeicher, wenn der Akku leer ist? Sein Inhalt geht verloren.
