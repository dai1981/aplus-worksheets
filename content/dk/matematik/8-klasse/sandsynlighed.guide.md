## Summen af to terninger
Der er 36 lige sandsynlige udfald. Skriv dem i et skema:
| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |
Summen 10 står tre steder: 4 + 6, 5 + 5 og 6 + 4. P(10) = {3/36} = {1/12}.
!graph 1 6 2:1 3:2 4:3 5:4 6:5 7:6 8:5 9:4 10:3 11:2 12:1 | Antal udfald for hver sum.
I spillet *Settlers* står 6 og 8 med rødt, fordi de kommer oftest næst efter 7.
## Både-og: gang. Enten-eller: læg sammen
Et hold vinder med sandsynligheden {2/3}. To sejre i træk: {2/3} · {2/3} = {4/9}. Det kræver, at kampene er **uafhængige**. Er de det? I virkeligheden påvirker en sejr måske humøret.
!ptree V:2/3 T:1/3 ; V:2/3 T:1/3 ; V:2/3 T:1/3 | Fire grene. Summen er 1.
::: Præcis én sejr
? Hvad er chancen for én sejr og ét tab?
VT: {2/3} · {1/3} = {2/9}
TV: {1/3} · {2/3} = {2/9}
= {4/9}
:::
## Den modsatte vej
»Mindst én« regnes næsten altid lettest som 1 minus »ingen«. Chancen for mindst én sejr i to kampe: 1 − {1/9} = {8/9}.
## Tro ikke på hukommelse
Fem gange rød i træk på rouletten ændrer intet. Kuglen husker ikke. Men *før* det første kast er chancen for seks røde i træk lille: cirka 1,3 %. Det er to forskellige spørgsmål, og kasinoer lever af, at folk blander dem sammen.
## Forsøg og forventning
51 tegnestifter ud af 400 landede på spidsen: frekvensen 0,1275. Ved 1.000 kast venter du cirka 128. Skriv *cirka*, for tilfældet svinger.
## Skriv i tre former
{1/12} = 0,083… ≈ 8,3 %. Vælg den, opgaven beder om.
## Fødselsdagsproblemet
Hvor mange skal der være i et lokale, før det er mere sandsynligt end ikke, at to har samme fødselsdag? Kun **23**. Med 30 er chancen omkring 70 %. Undersøg jeres egne klasser, og forklar det med »ingen har samme«: {364/365} · {363/365} · {362/365} …
