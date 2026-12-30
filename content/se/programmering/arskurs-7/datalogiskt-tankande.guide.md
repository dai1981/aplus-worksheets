## Laga pannkakor åt sextio
Klassen ska sälja pannkakor på skolans öppet hus. Den som börjar steka direkt får snart problem: smeten tar slut, tallrikar saknas och kön växer. Den som först tänker som en programmerare delar i stället upp jobbet, letar efter sådant som upprepas och skriver en plan som vem som helst kan följa.

| Tankesteg | I pannkaksståndet |
| dela upp | smet, stekning, kassa, disk |
| hitta mönster | varje sats smet görs på samma sätt |
| ta bort det oviktiga | färgen på förklädena påverkar inte planen |
| skriv en algoritm | häll, vänta, vänd, vänta, lägg upp |

## Hur små ska delarna bli?
Dela tills varje del känns lätt. ”Fixa kassan” är fortfarande för stort. ”Skriv prislista”, ”ordna växel” och ”sätt upp swish-skylt” går däremot att bocka av en efter en.
!tree Pannkaksstånd(Smet(mjölk,mjöl),Kassa(priser,växel)) | Ett problem som delats två gånger.

## Räkna i stället för att gissa
::: Hur många satser smet?
? En sats räcker till 12 pannkakor. Ni vill kunna sälja 60 stycken och ha 6 i reserv.
60 + 6 = 66 pannkakor behövs.
66 : 12 = 5,5
= 6 satser, för en halv sats räcker inte och det är enklast att göra hela.
:::
Mönstret ”12 per sats” gör att du slipper planera varje pannkaka för sig.

## Roboten som tar dig på orden
!robot 5 4 1,1,R F2 TR F2 goal=3,3 | Två rutor fram, sväng höger, två rutor fram.
En robot gör exakt det som står. Skriver du ”gå till stjärnan” händer ingenting. Skriver du två steg för mycket går den två steg för långt.

## Var brukar planen spricka?
- Ett steg är så självklart att du glömmer skriva det, till exempel att slå på plattan.
- Stegen ligger i fel ordning: vända innan smeten har stelnat.
- Ordet är luddigt: ”en stund” betyder olika för olika personer.

## Prova hemma: osthyveln
Skriv en instruktion för hur man gör en ostmacka. Låt någon annan följa den bokstavligt, utan att gissa vad du menar. Skriv om de rader där det gick snett och låt en ny person testa version två.
