## Linjen som ligger närmast
Regressionslinjen är den som gör summan av de **kvadrerade** lodräta avstånden så liten som möjlig. Metoden kallas minsta kvadratmetoden. Linjen går alltid genom punkten med medelvärdet av x och medelvärdet av y.
## Korrelationskoefficienten r
|r|Betyder|
|1|alla punkter på en stigande linje|
|0,9|tydligt linjärt, stigande|
|−0,6|måttligt, fallande|
|0|inget **linjärt** samband|

r säger inget om lutningens storlek. En nästan platt linje kan ha r = 0,99. Och r = 0 kan dölja en perfekt parabel.
## Rita alltid först
Den brittiske statistikern Frank Anscombe konstruerade 1973 fyra datamängder med samma medelvärden, samma linje och samma r ≈ 0,82. Ritade ser de helt olika ut: en vanlig svärm, en båge, en rak linje med en avvikare och en lodrät rad med en ensam punkt.
## Välj modell
Punkter som böjer uppåt kan vara exponentiella eller andragradare. Fråga vad som **orsakar** förändringen. Lika procent per år? Exponentiell. Area mot sida? Kvadratisk. Ett högre r räcker inte som argument, eftersom en krångligare kurva nästan alltid passar gamla data bättre.
::: Förutsäg
? Modellen y = 4,2x + 15 bygger på x mellan 2 och 10. Vad ger den vid x = 7, och bör den användas vid x = 60?
4,2 · 7 + 15 = 44,4
60 ligger långt utanför mätningarna
= 44,4; nej, det vore osäker extrapolering
:::
## Orsak är en annan fråga
Glassförsäljning och drunkningsolyckor följs åt. Värmen påverkar båda. Regression hittar mönster men aldrig skälet. För orsak behövs ett experiment eller mycket noggrann kontroll av andra faktorer.
## Residualer
Skillnaden mellan mätt och beräknat värde kallas residual. Rita dem mot x. Slumpmässigt över och under noll: bra modell. Bågform: fel sorts kurva.
## Skostorlek och längd
Samla in båda från minst femton personer. Gör en linjär regression, ange r och rita residualerna. Förutsäg skostorleken för en sextonde person. Blev det bättre med vuxna för sig och barn för sig? Vad säger det om blandade grupper?
