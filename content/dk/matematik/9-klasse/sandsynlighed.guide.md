## Når noget bliver væk
Træk to elever ved lodtrækning blandt 12 piger og 8 drenge. Første er en pige: {12/20}. Anden er også en pige: {11/19}. Begge tal er blevet mindre, for den første kommer ikke tilbage.
!ptree P:12/20 D:8/20 ; P:11/19 D:8/19 ; P:12/19 D:7/19 | Træk uden tilbagelægning.
P(to piger) = {132/380} ≈ 34,7 %. P(en af hver) = {96/380} + {96/380} ≈ 50,5 %.
## Tre redskaber
| Problem | Redskab |
| få, lige sandsynlige udfald | tæl i et skema |
| flere trin | tælletræ |
| »mindst én« | 1 minus »ingen« |
::: Mindst én sekser på fire kast
? Hvor stor er chancen?
P(ingen) = ({5/6})⁴ ≈ 0,482
1 − 0,482
= cirka 51,8 %
:::
Chevalier de Méré tjente penge på netop det væddemål i 1600-tallet, og brevene om det mellem Pascal og Fermat blev til sandsynlighedsregning.
## Både–og, enten–eller
»Første viser 3 *og* anden viser 1«: {1/6} · {1/6} = {1/36}. »En treer og en etter i vilkårlig orden«: to måder, {2/36}. Læs, om rækkefølgen er givet.
## Forventet værdi
Et lod koster 20 kr. 1 ud af 100 giver 1.000 kr., 5 ud af 100 giver 50 kr. I gennemsnit: 0,01 · 1.000 + 0,05 · 50 = 12,50 kr. Foreningen tjener 7,50 kr. pr. lod. Du støtter altså spejderne; du investerer ikke.
## Testen, der tager fejl
En sygdom rammer 1 ud af 1.000. Testen finder alle syge, men giver også 1 % af de raske et forkert ja. Af 100.000 er 100 syge og cirka 999 raske får falsk alarm. Er din test positiv, er chancen for sygdom altså kun omkring 100 : 1.099 ≈ 9 %. Læger overser det også.
## Simulering, når regning er for svær
Hvor mange chokoladeæg skal man købe for at få alle seks figurer? Slå med en terning, til alle tal er kommet, og tæl. Gør det 50 gange. Gennemsnittet lander omkring 14,7. Prøv at lave det i et regneark eller i Python.
