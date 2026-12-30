## Två frågor styr valet
Spelar ordningen roll? Får samma sak väljas igen?
|Ordning|Återläggning|Antal|Exempel|
|ja|ja|nᵏ|fyrsiffrig kod: 10⁴|
|ja|nej|P(n, k) = {n!//(n − k)!}|prispall|
|nej|nej|C(n, k) = {n!//k!(n − k)!}|kommitté|
## Varför delas det med k!?
Välj 3 av 10 i ordning: 10 · 9 · 8 = 720. Varje trio har räknats i 3! = 6 ordningar. Alltså 120 olika trior. Dela med antalet gånger samma sak räknats, det är hela idén.
## Upprepade bokstäver
KATT har 4 bokstäver men två T. 4! : 2! = 12 ordningar. MATEMATIK har M, A och T två gånger var: {9!//2! · 2! · 2!} = 45 360.
## Dela upp i fall eller räkna komplementet
Fem ur 6 flickor och 4 pojkar, minst en pojke. Alla: C(10, 5) = 252. Utan pojkar: C(6, 5) = 6. Svaret är 246. Att först välja en pojke och sedan fyra av resten räknar många grupper flera gånger.
::: Sitta bredvid varandra
? Sex vänner sitter på en rad. Två av dem vill sitta ihop. På hur många sätt går det?
Paret är ett block: 5! = 120
Blocket kan vändas: · 2
= 240 sätt
:::
## Binomialsatsen
I (a + b)ⁿ väljer varje parentes ett a eller ett b. Termen aⁿ⁻ᵏbᵏ fås på C(n, k) sätt. (a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴. Koefficienterna är en rad i Pascals triangel.

I (2x − 1)⁵ är x³-termen C(5, 2) · (2x)³ · (−1)² = 80x³.
## Lådprincipen
Bland 13 personer har minst två födelsedag i samma månad. Fler föremål än lådor betyder att någon låda får minst två. Enkelt att säga, men förvånansvärt starkt i bevis.
## C(n, k) + C(n, k + 1)
Bevisa att summan är C(n + 1, k + 1) **utan** formler: tänk på en grupp där en person är du. Antingen är du med eller inte. Skriv ner argumentet i tre meningar och pröva det på någon som inte läser kursen.
