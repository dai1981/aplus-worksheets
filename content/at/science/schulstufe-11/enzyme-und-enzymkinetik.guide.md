## Das Energieprofil
!draw 300 170 ; c K 2 "M30,110 L80,110" ; c R 3 "M80,110 C120,110 120,20 150,20 C180,20 180,140 230,140 L280,140" ; c G 3 "M80,110 C120,110 125,70 150,70 C175,70 180,140 230,140" ; t 226 30 "ohne Enzym" 13 R ; t 234 74 "mit Enzym" 13 G ; t 50 128 "Edukte" 13 K ; t 256 158 "Produkte" 13 K | Start und Ziel bleiben gleich hoch, nur der Berg wird niedriger.
Ein Enzym verändert also **nicht**, ob eine Reaktion möglich ist oder wie viel am Ende entsteht. Es verkürzt nur die Wartezeit.

## Kurve mit Sättigung
!fn 0 10 0 100 1 20 100*x/(x+2) 100*x/(x+5) | Oben ohne, unten mit kompetitivem Hemmstoff: Tempo in % gegen Substrat in mmol/l
v max ist der Wert, dem sich die Kurve nähert. Bei der **halben** Höhe liest du auf der x-Achse den K_M-Wert ab.

::: Ablesen
? Welche K_M-Werte haben die beiden Kurven?
Halbe Höhe ist 50 %.
Obere Kurve: 50 % bei 2, untere bei 5
= 2 mmol/l und 5 mmol/l. Großer K_M heißt: Das Enzym braucht mehr Substrat, die Bindung ist lockerer.
:::

## Hemmungen auseinanderhalten
| | kompetitiv | nichtkompetitiv |
| bindet | im aktiven Zentrum | woanders |
| mehr Substrat hilft | ja | nein |
| v max | gleich | kleiner |
| K_M | größer | gleich |

Eselsbrücke: Bei der kompetitiven Hemmung stehen zwei um einen Sessel, und wer öfter kommt, gewinnt.

## Menten und die Mathematik
Die Theorie dazu stammt von Leonor Michaelis und Maud **Menten** (1913). Menten war eine der ersten Kanadierinnen mit Medizinstudium. In Graz forscht man heute stark an Enzymen für die Industrie: Sie arbeiten bei Raumtemperatur in Wasser und ersetzen giftige Metalle.

## Regulation im Stoffwechsel
Das Endprodukt hemmt oft das **erste** Enzym der Kette. Ist genug da, stoppt die Produktion. Diese Endprodukthemmung ist fast immer allosterisch.

## Medikamente
| Wirkstoff | hemmt |
| Acetylsalicylsäure | Cyclooxygenase (Schmerz) |
| Penicillin | Zellwandbau von Bakterien |
| Statine | Bildung von Cholesterin |

## Maturatraining
Eine Grafik zeigt Pepsin bei pH 1 bis 8, eine zweite Trypsin bei pH 5 bis 10. Beschreibe, erkläre, **beurteile**: Kann Pepsin im Dünndarm weiterarbeiten? Die drei Operatoren verlangen drei verschiedene Antworten. Schreib sie getrennt.
