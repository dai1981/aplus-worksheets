## Begreper på plass
Et **utfall** er ett mulig resultat, en **hendelse** er en samling av dem. P(A) er mellom 0 og 1. Alle utfallene summerer til 1.
| Skrivemåte | Leses |
| A ∩ B | både A og B |
| A ∪ B | A eller B eller begge |
| P(B gitt A) | sannsynligheten for B når A har skjedd |
P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Du trekker fra det som er talt to ganger.
## Uavhengighet må undersøkes
A og B er uavhengige når P(A ∩ B) = P(A) · P(B). Regner man med uavhengighet uten grunn, kan det gå galt. Er én kjeller oversvømt, er nabokjelleren trolig det også.
!tree feil(ja(varsel,stille),nei(varsel,stille)) | Fire veier gjennom et varslingssystem.
::: Alarmen
? En alarm oppdager 98 % av innbruddene. Den går også falskt på 1 % av nettene uten. Sannsynligheten for innbrudd en natt er 0,1 %. Alarmen går. Hvor sannsynlig er det at det er innbrudd?
Ekte: 0,001 · 0,98 = 0,00098
Falsk: 0,999 · 0,01 = 0,00999
0,00098 : 0,01097
= Omtrent 9 %
:::
De fleste alarmene er falske selv om alarmen er god, fordi innbrudd er sjeldne.
## Minst én
Et kraftverk har tre pumper. Hver svikter med sannsynlighet 0,05. P(minst én virker) = 1 − 0,05³ = 0,999875, *hvis* de er uavhengige. Har de felles strømkilde, er tallet verdiløst.
## Risiko er to ting
Risiko = sannsynlighet *og* konsekvens. En liten sjanse for en stor ulykke kan være viktigere enn en stor sjanse for et skrubbsår. Forsikring lønner seg ikke i snitt, men beskytter mot det du ikke har råd til.
## Simulering
Når modellen er for komplisert, skriver du et program som gjør forsøket mange ganger og teller. Doble antallet, og se om svaret endrer seg. Gjør det det, trenger du flere.
## Køen på kantina
I snitt kommer det 3 elever i minuttet, og kassa klarer 4. Blir det kø? Simuler hvert minutt med tilfeldig antall fra 0 til 6. Tegn kølengden over 30 minutter, ti ganger. Hvorfor oppstår det kø når kapasiteten er større enn behovet? Gi et råd til kantina.
