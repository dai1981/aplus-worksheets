## Tid er pengenes multiplikator
Sparer du 1 000 kr i måneden med 0,4 % rente per måned, får hver innbetaling vokse forskjellig lenge. Den første vokser lengst.
| År | Innbetalt | Verdi, omtrent |
| 5 | 60 000 | 67 600 |
| 10 | 120 000 | 153 700 |
| 20 | 240 000 | 402 000 |
Etter 20 år er mer enn {1/3} av beløpet renter.
## To lån
Lån 200 000 kr, 5 % rente, 10 år, én betaling i året.
| | Serielån | Annuitetslån |
| avdrag første år | 20 000 | ≈ 15 900 |
| renter første år | 10 000 | 10 000 |
| betaling første år | 30 000 | ≈ 25 900 |
| betaling siste år | 21 000 | ≈ 25 900 |
| renter i alt | 55 000 | ≈ 59 000 |
Serielånet er billigst totalt, men tyngst i starten. Annuitetslånet er lett å planlegge med.
## Terminbeløpet er ikke prisen
«Bare 299 kr i måneden» kan skjule 60 måneder. 60 · 299 = 17 940 kr. Sammenlikn alltid *totalkostnaden* og den **effektive renta**.
::: Effektiv rente med gebyr
? Du låner 10 000 kr i ett år til 12 % nominell rente og betaler et etableringsgebyr på 500 kr med en gang. Hva koster lånet i prosent?
Du får egentlig 9 500 kr
Du betaler tilbake 11 200 kr
11 200 : 9 500 ≈ 1,179
= Omtrent 18 % effektiv rente
:::
## Program for nedbetaling
```
gjeld = 200000
rente = 0.05
belop = 25900
ar = 0
while gjeld > 0:
    gjeld = gjeld * (1 + rente) - belop
    ar = ar + 1
print(ar)
```
Sett beløpet til 10 000. Hva skjer, og hvorfor? Programmet stopper aldri, for hele betalingen går til renter.
## Skatt på renter
Renteinntekter skattlegges, og renteutgifter gir fradrag. Med prisvekst i tillegg kan sparing i bank gi negativ *realavkastning*. Aksjefond kan gi mer, men verdien svinger, og du kan tape.
## Leie eller eie?
Lag en modell i regneark for å leie en hybel eller kjøpe en liten leilighet i byen din i fem år. Ta med lån, felleskostnader, vedlikehold, renter og endring i boligpris. Finn ut hvilken antakelse svaret er mest følsomt for, ved å endre én om gangen. Skriv hva du ville rådet en venn til.
