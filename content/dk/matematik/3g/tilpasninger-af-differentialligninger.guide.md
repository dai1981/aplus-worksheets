## Oversæt fra dansk til matematik
| Sætning | Ligning |
| Væksten er proportional med antallet | N′ = kN |
| Kaffen køler proportionalt med temperaturforskellen | T′ = −k(T − Tᵣ) |
| Der tilføres 5 L i minuttet, og 2 % løber ud | V′ = 5 − 0,02V |
| Væksten bremses mod et loft M | N′ = aN(M − N) |
»Proportional med« bliver altid til en konstant *gange*. »Væksthastigheden« er altid den afledede.
::: Newtons afkølingslov
? T′ = −0,1(T − 19), T(0) = 80
T = 19 + 61e^(−0,1t)
t = 17: 19 + 61 · 0,1827
= cirka 30 °C
:::
!fn 0 50 0 90 10 10 19+61*2.718282^(-0.1*x) ~19 0,80 17,30.1 | Kaffen nærmer sig rummets 19 °C, men kommer aldrig under.
Er et svar på 15 °C muligt? Nej. Kaffen kan ikke blive koldere end stuen. Sådan en kontrol er mere værd end tre ekstra decimaler.
## Ligevægt uden at løse
Sæt den afledede lig 0. V′ = 5 − 0,02V = 0 giver V = 250 L. Er der mindre i karret, stiger vandet, og er der mere, falder det. Ligevægten er **stabil**. Det kaldes *kvalitativ analyse* og er direkte nævnt i læreplanen for A.
## Halveringstid
e^(−kT) = {1/2} giver k = {ln(2)//T}. For 31 år er k ≈ 0,0224 pr. år.
## Logistisk vækst
N′ = aN(M − N) er størst, når N = {M/2}. **Bevis:** Højresiden er en parabel i N med rødderne 0 og M, og toppunktet ligger midt imellem. ∎ Fiskeribiologer bruger det: En bestand på halvdelen af loftet giver mest fisk pr. år. Fisker man den længere ned, vokser den *langsommere*.
## Eulers metode i regneark
N′ = 0,12N, N(0) = 600, skridt 1 år: `=A2+0,12*A2`. Efter 4 år får du 944. Den eksakte løsning er 600e^(0,48) ≈ 970. Med skridt på 0,1 år kommer du op på 967. Mindre skridt, bedre svar, mere arbejde for computeren.
## Enheder på k
Er t i minutter, er k pr. minut. Skifter du til timer, ganges k med 60.
## Skriv modellens grænser
Hvad har du glemt? Vind, vandring, vaccine? To ærlige sætninger om det løfter en opgave en hel karakter.
