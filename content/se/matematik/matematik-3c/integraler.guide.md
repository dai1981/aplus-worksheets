## Summan av smala staplar
Dela arean under kurvan i n rektanglar med bredden Δx. Ju smalare, desto bättre. Integraltecknet är ett utdraget S som i summa.
|Rektanglar under y = x², 0 till 3|Övre summa|
|3|14|
|6|11,375|
|30|9,455|
|300|9,045|

De närmar sig 9.
## Därför räcker en primitiv funktion
Kalla arean från a till x för A(x). Öka x med h: arean växer med ungefär f(x) · h. Alltså {A(x + h) − A(x)//h} ≈ f(x), och i gränsen A′(x) = f(x). Arean är en primitiv funktion! Därför är integralen från a till b lika med F(b) − F(a). C försvinner i subtraktionen.
## Räkna
Från 0 till 3 av x²: F(x) = {x³//3}. F(3) − F(0) = 9. Från 1 till 4 av (2x + 1): F = x² + x, 20 − 2 = 18. Parentes runt F(a), särskilt när den har flera termer.
::: Mellan två kurvor
? Hur stor är arean mellan y = 4 − x² och y = x + 2?
4 − x² = x + 2 ger x = −2 och x = 1
F(x) = 2x − {x²//2} − {x³//3}
F(1) = {7/6}, F(−2) = −{10/3}
= 4,5 areaenheter
:::
!fn -3 3 -2 5 1 1 4-x*x x+2 .,-2,0 .,1,3 | Övre minus undre, mellan skärningarna.
## Under axeln
Integralen räknar det under x-axeln som negativt. Från 0 till 2π av sin x blir noll, trots att det finns area. Vill du ha **arean** delar du upp vid nollställena och byter tecken på de negativa delarna.
## Vad betyder den i verkligheten?
Hastighet i m/s över tid i s ger meter. Effekt i kW över timmar ger kWh. Flöde i l/min över minuter ger liter. Multiplicera axlarnas enheter så vet du vad arean är.
## Regnvatten
Leta upp ett diagram med nederbörd i mm per timme. Uppskatta integralen genom att räkna rutor. Hur mycket regn föll totalt? Gör om med trapetser i stället för rektanglar och jämför. Vilken av metoderna skulle du lita på, och varför?
