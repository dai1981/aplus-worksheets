## Hvad betyder 30 % regn?
Ikke, at det regner 30 % af dagen. Men at ud af mange dage med den slags udsigt regner det på cirka 3 af 10. Sandsynlighed handler om *mange gange*, ikke om én.
## Brøk, decimaltal eller procent
| Hændelse | Brøk | Procent |
| krone | {1/2} | 50 % |
| ulige tal på en terning | {3/6} | 50 % |
| spar fra kortspillet | {13/52} | 25 % |
| 7 ud af 12 felter på hjulet | {7/12} | cirka 58 % |
Værdien ligger altid mellem 0 og 1. Får du {7/5}, har du byttet om på tæller og nævner.
## Det modsatte er lettere
Er chancen for rød {5/12}, er chancen for *ikke rød* {7/12}. Tilsammen er de 1. Den regel sparer tit arbejde: Chancen for mindst én sekser i to kast er 1 minus chancen for slet ingen.
## To terninger
Der er 6 · 6 = 36 udfald.
::: Sum 7
? Hvor stor er sandsynligheden for summen 7?
1+6, 2+5, 3+4, 4+3, 5+2, 6+1: seks udfald
{6/36} = {1/6}
= {1/6}
:::
Summen 12 har kun ét udfald: {1/36}. Derfor er 7 et godt tal at satse på.
!graph 1 6 2:1 3:2 4:3 5:4 6:5 7:6 8:5 9:4 10:3 11:2 12:1 | Antal måder at få hver sum på.
## Forvent, men tro ikke
Træk en seddel fra 1 til 10, og læg den tilbage, 120 gange. Du *forventer* 12 syvere. 9 eller 15 er helt normalt. Får du 40, er der nok flere syvere i posen.
## Simulering
I et regneark giver `=SLUMPMELLEM(1;6)` et terningkast. Kopiér den til 1.000 celler, og tæl seksere med `=TÆL.HVIS(A1:A1000;6)`. Tryk F9, og se, hvordan tallet hopper omkring 167.
## Er lotto en god idé?
Der er over 8 millioner måder at vælge syv tal ud af 36. Køber du én række om ugen, skal du i gennemsnit vente cirka 160.000 år på alle syv rigtige. Regn selv efter: 8.300.000 : 52.
