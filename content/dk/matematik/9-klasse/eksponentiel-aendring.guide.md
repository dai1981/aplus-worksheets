## Samme procent, ikke samme beløb
**Lineær** vækst lægger det samme *til*. **Eksponentiel** vækst ganger med det samme *tal*. En by med 2.000 indbyggere og 20 % vækst får 400 nye første år, 480 det næste og 576 det tredje.
!fn 0 8 0 9000 1 1000 2000*1.2^x 2000+400*x | Kurven og linjen følges ad i begyndelsen.
Formlen: **y = b · aˣ**. b er startværdien, a er fremskrivningsfaktoren.
| Situation | a |
| +20 % pr. år | 1,20 |
| −15 % pr. år | 0,85 |
| fordobling hver time | 2 |
| halvering hver dag | 0,5 |
::: Bilen
? 87.000 kr. falder 20 % om året. Værdi efter 2 år?
87.000 · 0,80² = 87.000 · 0,64
= 55.680 kr.
:::
Ganger du med 0,20 i stedet, har du regnet *tabet* og ikke det, der er tilbage.
## Halveringstid
240 g med halveringstid 3 år. Efter 9 år er der gået **tre** halveringer: 240, 120, 60, 30 g. Der bliver aldrig nul, kun mindre og mindre.
!trend 0 60 240 0:240 3:120 6:60 9:30 12:15 | Hvert trin er halvdelen af det forrige.
Arkæologer bruger kulstof-14 med halveringstiden cirka 5.700 år. Er der en fjerdedel tilbage, er genstanden omkring 11.400 år gammel. Tollundmanden er dateret på den måde.
## Find faktoren
Fra 1.800 til 1.620 på et år: 1.620 : 1.800 = 0,9. Næste år: 1.620 · 0,9 = 1.458. Tre lige lange tidsrum med samme forhold er et godt tegn på eksponentiel udvikling.
## Hvilken model?
| Tal | Forskel | Forhold | Model |
| 5, 8, 11, 14 | 3, 3, 3 | – | lineær |
| 5, 10, 20, 40 | – | 2, 2, 2 | eksponentiel |
## Intet vokser evigt
Åkander i en sø fordobler sig hver dag, og på dag 30 er søen fuld. Hvornår var den halvt fuld? På dag **29**. Derefter stopper væksten, for der er ikke mere vand. En eksponentiel model er næsten altid kun sand i et stykke tid.
## I regnearket
Skriv 2000 i A1 og `=A1*1,2` i A2, og kopiér ned. Hvornår passerer byen en million? År 35. Prøv med 2 % i stedet, og se, hvor meget tålmodighed der skal til.
