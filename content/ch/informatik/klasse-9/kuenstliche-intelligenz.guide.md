## Regeln schreiben oder aus Beispielen lernen
| klassisches Programm | maschinelles Lernen |
| Mensch schreibt Regeln | Modell findet Muster |
| wenn Rand rot und dreieckig | 5’000 Fotos mit «Warnsignal» |
| erklärbar | oft schwer erklärbar |

!tree Hat_es_Flügel?(Hat_es_Federn?(Vogel,Insekt),Hat_es_Fell?(Säugetier,Reptil)) yn | Ein kleiner Entscheidungsbaum. Wo landet die Fledermaus?

Die Fledermaus wird «Insekt». Der Baum ist nur so gut wie die Fragen. Repariere ihn, indem du nach dem Fell **zuerst** fragst.

## Trainieren und testen
Nie mit denselben Bildern prüfen, mit denen gelernt wurde. Sonst belohnst du Auswendiglernen, wie bei einer Prüfung, deren Lösungen schon herumgingen.

::: Wie gut ist die Pilz-App?
? Von 200 Testpilzen sind 20 giftig. Die App sagt immer «essbar». Wie hoch ist die Trefferquote?
180 von 200 richtig
180 : 200 = 0.9
= 90 %, und trotzdem lebensgefährlich
:::

Schau darauf, **welche** Fehler passieren. Von 20 giftigen hat sie keinen erkannt. In der Schweiz kontrollieren amtliche Pilzkontrolleure das Sammelgut gratis oder günstig. Eine App ersetzt sie nicht.

## Nachbarn fragen
Neuer Apfel: 170 g, Röte 8. Bekannt sind: Gala (160, 7), Gala (165, 9), Boskoop (230, 5), Granny (180, 1). Die nächsten drei Nachbarn stimmen ab. Achtung: Gramm und Röte haben verschiedene Skalen. Ohne Anpassen entscheidet fast nur das Gewicht.

## Sprachmodelle
Ein Sprachmodell sagt das wahrscheinlich nächste Wortstück voraus, immer wieder. Es schlägt nicht nach. Darum kann es eine Schweizer Gemeinde erfinden, die überzeugend klingt. ETH und EPFL veröffentlichten 2025 mit **Apertus** ein offenes Modell, das auch Rätoromanisch und Schweizerdeutsch gesehen hat. Gerechnet wurde es auf dem Supercomputer Alps in Lugano.

Probiert: Fragt drei Modelle nach dem Hauptort von Glarus, nach eurem Dorfbach und nach einem Sprichwort auf Rumantsch. Notiert richtig, falsch, **erfunden**.

## Unfaire Daten
Lernt ein Modell aus alten Bewerbungen, in denen selten Frauen eingestellt wurden, rät es weiter von Frauen ab. Es ist nicht böse, es kopiert. Wer trägt die Verantwortung: die Entwicklerin, der Betrieb oder die Person, die auf «OK» drückt?

## Regeln fürs Lernen
| hilft dir | schadet dir |
| Erkläre es mir anders | Schreib meinen Aufsatz |
| Stell mir Prüfungsfragen | Ergebnis ungeprüft abgeben |

Gib an, wofür du KI verwendet hast. Tipp keine persönlichen Daten ein.

## Selbst trainieren
Trainiert mit einem Webcam-Werkzeug die drei Zeichen Schere, Stein, Papier. Nehmt zuerst nur Bilder **einer** Hand vor weissem Hintergrund, testet dann mit fremden Händen vor dem Büchergestell. Wie stark fällt die Quote? Sammelt vielfältigere Bilder und messt erneut. Haltet fest, was mehr brachte: mehr Bilder oder verschiedenere.
