## De sluisdeuren mogen niet tegelijk open
Een schutsluis heeft aan twee kanten deuren. Staan ze allebei open, dan stroomt het hoge water zo het lage kanaal in. De besturing moet dat onmogelijk maken. Met A = “hoge deur open” en B = “lage deur open” is er alarm bij A AND B.

Met zulke kleine ja-nee-beslissingen rekent elke processor, alleen dan miljarden per seconde.

## Vier poorten in gewone zinnen

| Poort | Zin |
| AND | Je mag rijden met een rijbewijs én een sleutel. |
| OR | De bel gaat bij de voordeur óf de achterdeur, of bij allebei. |
| XOR | Een lamp met twee schakelaars op de trap: elke klik draait hem om. |
| NOT | De koelkastlamp brandt als de deur níét dicht is. |

In gewone taal betekent “of” vaak XOR: soep of salade. In logica betekent OR: minstens één, en allebei mag ook.
!gate AND OR NOT | De tabellen naast de tekens zeggen alles wat een poort kan.

## Een tabel zonder gaten
Schrijf de rijen alsof je binair telt: 00, 01, 10, 11. Dan vergeet je niets. Met drie ingangen tel je door tot 111 en heb je acht rijen. Neem bij een lange uitdrukking een kolom per tussenstap.

::: (A OR B) AND NOT C
? A = 1, B = 0, C = 1. Wat komt eruit?
A OR B: 1 OR 0 geeft 1.
NOT C: NOT 1 geeft 0.
1 AND 0 geeft 0.
= 0
:::

## In Python
```py
regen = True
paraplu = False
binnen = False
nat = regen and not paraplu and not binnen
print(nat)
print(not (regen and binnen))
---
True
True
```
Python doet eerst not, dan and, dan or. Zet haakjes als je twijfelt, want haakjes lezen altijd prettiger dan een regel onthouden.

Een bekende val: `if dag == "za" or "zo":` is altijd waar. Python leest het als (dag is za) of ("zo"), en een tekst die niet leeg is telt als waar. Schrijf twee keer wat je vergelijkt: `dag == "za" or dag == "zo"`.

## NOT door een haakje heen
“Niet (moe en hongerig)” is hetzelfde als “niet moe óf niet hongerig”. AND en OR wisselen om. Dat heet een wet van De Morgan.

| A | B | NOT (A AND B) | NOT A OR NOT B |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

Twee kolommen die overal gelijk zijn, betekenen: je mag de ene door de andere vervangen.

## Van poort naar optelsom
Tel twee bits op. 1 + 1 is binair 10: je schrijft 0 op en onthoudt 1. De som-bit is precies XOR, de onthoud-bit is precies AND. Met acht van zulke blokjes achter elkaar tel je twee bytes op.

## Ontwerp een kluis
Een kluis heeft knoppen A, B en C. Hij gaat open als A en B samen ingedrukt zijn, maar niet als C ook is ingedrukt. Schrijf de uitdrukking, maak de tabel met acht rijen en tel in hoeveel rijen hij opengaat. Als het er precies één is, klopt je ontwerp.
