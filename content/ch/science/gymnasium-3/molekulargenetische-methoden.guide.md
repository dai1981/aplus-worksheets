## PCR: kopieren im Takt
!cycle Trennen_94° ; Primer_55° ; Verlängern_72° | Zweieinhalb Minuten pro Runde, dreissig Runden

::: Aus einem Molekül
? Wie viele Kopien entstehen aus einem DNA-Doppelstrang nach 30 Zyklen?
2¹⁰ = 1’024, also rund tausend
2³⁰ ≈ 1’000 · 1’000 · 1’000
= rund 1.07 Milliarden
:::

Warum muss man nicht jede Runde neues Enzym zugeben? Die **Taq-Polymerase** stammt aus Bakterien in heissen Quellen und hält 94 °C aus.

## Ct-Werte verstehen
In der quantitativen PCR leuchtet es, sobald genug Kopien da sind. Probe A leuchtet nach 20, Probe B nach 30 Runden. A enthielt am Anfang 2¹⁰, also rund **tausendmal** mehr. Ein tiefer Ct-Wert bedeutet viel Material, nicht wenig.

## Gelelektrophorese
DNA ist negativ und wandert zum Pluspol. Kleine Stücke schlüpfen schneller durch das Netz.
!draw 340 180 ; r 40 20 260 140 L ; t 52 14 "−" 18 B ; t 24 158 "+" 18 R ; r 66 28 34 7 K ; r 126 28 34 7 K ; r 186 28 34 7 K ; r 246 28 34 7 K ; r 66 56 34 5 G ; r 66 82 34 5 G ; r 66 110 34 5 G ; r 66 138 34 5 G ; r 126 56 34 5 B ; r 126 110 34 5 B ; r 186 82 34 5 B ; r 186 138 34 5 B ; r 246 56 34 5 B ; r 246 138 34 5 B ; t 83 174 "Leiter" 12 ; t 143 174 "Mutter" 12 ; t 203 174 "Mann" 12 ; t 263 174 "Kind" 12 | Vergleiche Bande für Bande.

::: Ist er der Vater?
? Das Kind hat zwei Banden: die oberste und die unterste. Woher stammen sie?
oberste: auch bei der Mutter
unterste: nicht bei der Mutter, aber beim Mann
= Der Mann kann der Vater sein. Für einen Nachweis braucht es viele solche Orte.
:::

Standard sind in der Schweiz **16 oder mehr** Merkmalsorte. Bei einer Zufallstreffer-Chance von je einem Zehntel ergibt sich 10⁻¹⁶.

## Was die Polizei darf
Seit August 2023 darf die Schweizer Polizei bei schweren Verbrechen aus einer Tatort-DNA auch Augen-, Haar- und Hautfarbe sowie ungefähres Alter und Herkunft bestimmen lassen. Das heisst **Phänotypisierung**. Es sind Wahrscheinlichkeiten, keine Fotos. Braune Augen erkennt man zu etwa 95 Prozent richtig, Zwischenfarben viel schlechter. Welche Gefahr besteht, wenn eine ganze Bevölkerungsgruppe verdächtigt wird?

## CRISPR
Eine Leit-RNA führt die Schere Cas9 an die gewünschte Stelle. Emmanuelle Charpentier und Jennifer Doudna erhielten dafür 2020 den Nobelpreis. Eine Behandlung gegen **Sichelzellkrankheit**, mitentwickelt von einer Firma mit Sitz in Zug, wurde Ende 2023 in Grossbritannien als erste weltweit zugelassen. Eingriffe in die Keimbahn verbietet die Schweizer Bundesverfassung. Unterscheide: Bei wem wirkt eine Veränderung in Blutstammzellen, bei wem eine in Eizellen?

## Plane selbst
Du willst wissen, ob in einer Lasagne Pferdefleisch steckt. Welche Primer brauchst du, welche Positiv- und Negativkontrolle? Zeichne das Gel für die drei möglichen Ausgänge, auch für den, dass die Kontrolle versagt.
