## Het tourniquet op het station
Een poortje kent twee toestanden: dicht en open. Houd je een geldige kaart ervoor, dan gaat het open. Loop je erdoor, dan gaat het dicht. Duw je zonder kaart, dan gebeurt er niets. Het poortje hoeft niet te weten wie er vanochtend was. Alleen de **toestand** telt.
!draw 360 150 ; o 90 70 34 G ; o 270 70 34 B ; t 90 75 "dicht" 15 W ; t 270 75 "open" 15 W ; > 126,56 234,56 K ; > 234,86 126,86 K ; t 180 46 "kaart" 14 ; t 180 108 "erdoor lopen" 14 ; t 90 126 "duwen: blijft dicht" 12 | Twee toestanden en twee overgangen. Meer onthoudt het poortje niet.

## Van tekening naar tabel

| Toestand | kaart | duwen |
| dicht | open | dicht |
| open | open | dicht |

Een tabel dwingt je om aan alles te denken. Wat gebeurt er als iemand twee keer zijn kaart ervoor houdt? In de tekening vergeet je dat makkelijk, in de tabel blijft er een vakje leeg.

## Een automaat die postcodes keurt
Een Nederlandse postcode is vier cijfers, dan twee letters. De automaat heeft een toestand voor “hoeveel goed tot nu toe”: 0 tot en met 6. Alleen 6 is een eindtoestand.

| Invoer | Verloop | Uitslag |
| 1234AB | 0-1-2-3-4-5-6 | goed |
| 123AB | 0-1-2-3-fout | afgekeurd |
| 1234A | 0-1-2-3-4-5 | afgekeurd: 5 is geen eindtoestand |

Als reguliere expressie schrijf je hetzelfde korter:
```py
import re
patroon = "[1-9][0-9]{3}[A-Z]{2}"
for p in ["1234AB", "0123AB", "1234A"]:
    print(p, bool(re.fullmatch(patroon, p)))
---
1234AB True
0123AB False
1234A False
```
Een postcode begint nooit met een 0, dus staat er vooraan [1-9].

## Lees een reguliere expressie

| Teken | Betekenis | Past bij a…b |
| `ab*` | nul of meer b’s | a, ab, abb |
| `ab+` | minstens één b | ab, abb |
| `ab?` | hoogstens één b | a, ab |
| `(ab)+` | het paar herhalen | ab, abab |

## Wat een automaat níét kan
Kun je controleren of een tekst evenveel openende als sluitende haakjes heeft? Voor elk aantal open haakjes heb je een eigen toestand nodig, en het aantal kan altijd groter. Met eindig veel toestanden lukt het dus niet. Geef de automaat een stack, en het lukt wel.

Nog verder ging Alan Turing in 1936. Hij bewees dat er zelfs voor de krachtigste computer vragen zijn die geen programma altijd kan beantwoorden, zoals: “stopt dit programma ooit?”

## Logica met pijlen
“Als het regent, dan is de straat nat” zegt niets over een droge dag: een straat kan ook nat zijn door een tuinslang. Alleen regen met een droge straat maakt de zin onwaar.

::: Omdraaien of niet?
? “Als je 18 bent, mag je stemmen.” Volgt daaruit: “Wie niet mag stemmen, is geen 18”?
Draai om én zet in beide delen “niet”.
= Ja. Maar “wie mag stemmen, is 18” volgt er niet uit: 45 mag ook.
:::

## Teken een snoepautomaat
Een reep kost € 1,50 en de automaat neemt alleen 50 cent en € 1. Kies als toestand het bedrag dat erin zit. Teken alle overgangen. Wat doe je met te veel geld? Laat een ander jouw tekening uitvoeren met een zakje munten.
