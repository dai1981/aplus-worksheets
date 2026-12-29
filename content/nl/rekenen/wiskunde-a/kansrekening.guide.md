## Een test die 95% betrouwbaar is
Van 1000 mensen hebben er 10 een ziekte. Een test pakt 9 van de 10 zieken eruit, maar geeft ook bij 5% van de gezonden een positieve uitslag. Je test positief. Is de kans dat je ziek bent groot?

| | Positief | Negatief | Samen |
| Ziek | 9 | 1 | 10 |
| Gezond | 50 | 940 | 990 |
| Samen | 59 | 941 | 1000 |

Van de 59 positieven zijn er 9 ziek: ongeveer **15%**. Niet 95%! Met zo’n kruistabel maak je lastige kansen doodgewoon.

## Voorwaardelijke kansen
P(A | B) lees je als: de kans op A, **gegeven** dat B al zo is. Je kijkt dan alleen naar de groep B, dus naar één rij of kolom. Verwissel de volgorde niet: P(positief | ziek) = 0,9 en P(ziek | positief) = 0,15.

## Onafhankelijk of niet?
Gebeurtenissen zijn onafhankelijk als P(A en B) = P(A) · P(B). Bij twee dobbelstenen is dat zo. Bij twee knikkers **zonder terugleggen** niet: de eerste trekking verandert de inhoud van de vaas.

::: Vaas met 7 rode en 3 witte
? Je pakt er 3 zonder terugleggen. Hoe groot is de kans op precies 2 rode?
Eén volgorde, R-R-W: {7/10} · {6/9} · {3/8} = {126/720}
Er zijn 3 volgordes: RRW, RWR en WRR.
3 · {126/720} = {378/720}
= 0,525
:::

De noemers zijn 10, 9 en 8. Vergeten met het aantal volgordes te vermenigvuldigen is de populairste fout op toetsen.

## Verwachtingswaarde: eerlijk spel?
Je betaalt € 2 en draait een rad. Met kans 0,1 win je € 10, met kans 0,2 win je € 3. De verwachte uitbetaling is 0,1 · 10 + 0,2 · 3 = € 1,60. Per spel verlies je gemiddeld 40 cent. Dat zegt niets over één keer draaien, maar wel over een avond vol.

| Uitbetaling | € 10 | € 3 | € 0 |
| Kans | 0,1 | 0,2 | 0,7 |

## Simuleren
Is een kans te ingewikkeld, dan kan een computer het duizenden keren naspelen. Hoe meer herhalingen, hoe dichter de relatieve frequentie bij de kans komt: de **wet van de grote aantallen**. Hij zegt niet dat het toeval een achterstand “goedmaakt”.

## Verjaardagen in de klas
Hoe groot is de kans dat in een klas van 25 minstens twee mensen op dezelfde dag jarig zijn? Schat eerst. Reken daarna met het complement: 1 − {365/365} · {364/365} · {363/365} · … Gebruik een spreadsheet. Controleer het bij vijf klassen op school. Bij hoeveel leerlingen gaat de kans over de 50%?
