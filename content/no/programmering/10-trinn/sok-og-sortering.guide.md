## Et navn blant 1 000
Du skal finne én elev i en alfabetisk liste på tusen navn. Starter du øverst, kan det ta tusen forsøk. Slår du opp i midten og kaster den halvdelen som er feil, tar det høyst ti. Ved en *million* navn er forskjellen en million mot tjue.
!pic nod-tog | Hver vogn peker på neste. Her nytter det ikke å hoppe til midten, så søket må starte forrest.
```py
def binaersok(liste, mal):
    lav, hoy = 0, len(liste) - 1
    steg = 0
    while lav <= hoy:
        steg = steg + 1
        midt = (lav + hoy) // 2
        if liste[midt] == mal:
            return midt, steg
        if liste[midt] < mal:
            lav = midt + 1
        else:
            hoy = midt - 1
    return -1, steg

print(binaersok(list(range(0, 1000, 2)), 346))
---
(173, 9)
```
Forutsetningen er at lista er **sortert**. Er den ikke det, kan binærsøk si «finnes ikke» om noe som er der.
## Tre måter å rydde kort på
| Metode | Slik gjør du |
| boble | bytt naboer som står feil, runde etter runde |
| utvalg | finn det minste, legg det først, gjenta |
| innsetting | ta neste kort, og stikk det inn på plass |
Ved 5, 2, 9, 1 gir første runde med boble 2, 5, 1, 9. Den *største* har boblet bakerst.
Innsetting er rask når lista nesten er i orden, som når én ny elev begynner.
## Splitt og hersk
!flow 8_kort ; 4_og_4 ; 2_2_2_2 ; flett_sammen | Å flette to sorterte bunker er lett: Sammenlikn bare de øverste.
| Antall | boble, omtrent | fletting, omtrent |
| 100 | 5 000 | 700 |
| 10 000 | 50 000 000 | 130 000 |
Python har `sorted()`, som kombinerer innsetting og fletting. Bruk den, men forstå ideen.
## Lønner sorteringen seg?
Skal du søke *én* gang, er det raskest å lete rett fram. Skal du søke tusen ganger, lønner det seg å sortere først.
## Løp mot algoritmen
Skriv tall på 16 lapper. To lag sorterer, ett med utvalg og ett med fletting, og en dommer teller sammenlikninger. Gjør det igjen med 32. Hvem ble minst plaget av doblingen? Skriv så begge i Python, ta tida med 1 000, 2 000 og 4 000 tall, og sammenlikn kurvene.
