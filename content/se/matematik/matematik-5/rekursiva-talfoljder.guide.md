## Två sätt att beskriva
Rekursivt: start och regel för nästa. a₁ = 5, aₙ₊₁ = aₙ + 3. Slutet: direkt formel, aₙ = 5 + 3(n − 1). Den första är lätt att hitta, den andra lätt att använda långt fram.
|Slag|Rekursion|Formel|Summa av n termer|
|aritmetisk|aₙ₊₁ = aₙ + d|a₁ + (n − 1)d|{n(a₁ + aₙ)//2}|
|geometrisk|aₙ₊₁ = k · aₙ|a₁kⁿ⁻¹|{a₁(kⁿ − 1)//k − 1}|
## Varifrån kommer den geometriska summan?
S = a + ak + … + akⁿ⁻¹. Multiplicera med k: kS = ak + … + akⁿ. Subtrahera: allt i mitten försvinner och kS − S = akⁿ − a. Bryt ut och dela. Kräver k ≠ 1.
## Sparande
1 000 kr i början av varje år med 4 % ränta. Efter tionde årets slut: 1 000(1,04 + 1,04² + … + 1,04¹⁰). Första termen är 1 040, **inte** 1 000. Summan: {1 040(1,04¹⁰ − 1)//0,04} ≈ 12 486 kr. Räkna antalet termer noga.
::: Läkemedel
? En patient tar 200 mg varje dag. Under dygnet försvinner 60 %. Vilken mängd närmar sig kroppen precis efter en tablett?
aₙ₊₁ = 0,4aₙ + 200
Jämvikt: a = 0,4a + 200
= a ≈ 333 mg
:::
## Linjär rekursion på två rader
aₙ₊₁ = 0,4aₙ + 200 har jämvikten 333,3. Avvikelsen därifrån multipliceras med 0,4 varje steg. Alltså aₙ = 333,3 + C · 0,4ⁿ. Det liknar en differentialekvation, med homogen och partikulär lösning.

!trend 0 100 400 1:200 2:280 3:312 4:325 5:330 6:332 | Mängden stiger allt långsammare mot 333 mg.
## Andra ordningen
Fibonacci: Fₙ₊₂ = Fₙ₊₁ + Fₙ. Ansatsen rⁿ ger r² = r + 1 och roten {1 + √5//2} ≈ 1,618. Därför närmar sig kvoten mellan två på varandra följande tal just det värdet.
## Trappan
På hur många sätt kan du gå uppför n trappsteg om du tar ett eller två steg i taget? Räkna för n = 1, 2, 3, 4. Förklara mönstret genom att fråga vilket det **sista** steget var. Vad händer om tre steg också är tillåtet?
