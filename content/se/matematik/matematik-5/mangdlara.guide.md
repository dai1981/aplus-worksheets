## Tillhör eller är en del av?
∈ står mellan ett **element** och en mängd, ⊆ mellan två mängder. 3 ∈ A men mängden med bara 3 är ⊆ A. Ordning och upprepning saknar betydelse: mängden av 1, 2 och 2 är mängden av 1 och 2.
|Tecken|Läses|Elementen som|
|A ∪ B|union|finns i minst en|
|A ∩ B|snitt|finns i båda|
|A \ B|differens|finns i A men inte i B|
|Aᶜ|komplement|inte finns i A|
|∅|tomma mängden|saknas helt|

!draw 230 140 ; o 88 70 55 #dcefe3 G ; o 142 70 55 #f3ddc4 O ; t 60 74 "A" 17 G ; t 170 74 "B" 17 O ; t 115 74 "båda" 13 K | I mitten finns de som tillhör både A och B.
## Räkna utan att räkna dubbelt
|A ∪ B| = |A| + |B| − |A ∩ B|. De i mitten räknades två gånger och ska bort en gång.

För tre mängder: lägg till de tre, dra bort de tre parvisa snitten, lägg **tillbaka** det tredubbla. Den i mitten räknades +3, sedan −3, och måste återinföras.
::: Tre språk
? Av 60 elever läser 28 spanska, 25 franska, 20 tyska. 10 läser spanska och franska, 8 spanska och tyska, 6 franska och tyska och 3 alla tre. Hur många läser inget av dem?
28 + 25 + 20 − 10 − 8 − 6 + 3 = 52
60 − 52
= 8 elever
:::
Fyll annars i ett venndiagram **inifrån och ut**, med början på 3.
## De Morgans lagar
Komplementet till en union är snittet av komplementen. ”Inte (kaffe eller te)” betyder ”varken kaffe eller te”. Och ”inte (kaffe och te)” betyder att minst en saknas. Programmerare använder detta dagligen i villkor.
## Bevisa att två mängder är lika
Visa ⊆ åt båda håll. Tag ett godtyckligt x i den vänstra och följ definitionerna tills det ligger i den högra. Sedan tvärtom. Ett venndiagram är en bra gissning men inget bevis.
## Antalet delmängder
En mängd med n element har 2ⁿ delmängder: varje element är antingen med eller inte. Tre element ger åtta, inklusive ∅ och hela mängden.
## Oändligheter
De jämna talen är en äkta delmängd av de naturliga. Ändå kan de paras ihop en och en: n ↔ 2n. De är alltså lika många! Para ihop de naturliga talen med **alla** heltal på liknande vis. Läs sedan om Cantors bevis för att de reella talen inte går att para ihop så.
