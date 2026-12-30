## Regning på klokka
Klokka er 9. Om 40 timer er den 9 + 40 = 49, og 49 : 24 gir rest 1. Vi skriver 49 ≡ 1 (mod 24). Bare resten betyr noe.
Tallteori står ikke i R2-planen, men er en del av Matematikk X og grunnlaget for kryptering.
## Du kan bytte med resten underveis
| Regneart | Mod 7 |
| 38 + 25 | 3 + 4 = 7 ≡ 0 |
| 38 · 25 | 3 · 4 = 12 ≡ 5 |
| 38² | 3² = 9 ≡ 2 |
Pluss, minus, gange og potens er trygt. **Divisjon er det ikke**: 6 ≡ 16 (mod 10), men 3 og 8 er ikke kongruente mod 10.
Eksponenten kan heller ikke byttes med sin rest.
::: Siste to sifre
? Finn resten når 3¹⁰⁰ deles på 8.
3² = 9 ≡ 1 (mod 8)
3¹⁰⁰ = (3²)⁵⁰ ≡ 1⁵⁰
= 1
:::
Let alltid etter en potens som gir rest 1 eller −1.
## Regler forklart
10 ≡ 1 (mod 9). Da er 10ⁿ ≡ 1 også, og tallet er kongruent med *tverrsummen*. 10 ≡ −1 (mod 11), så annethvert siffer får minus. Er 2 728 delelig med 11? 8 − 2 + 7 − 2 = 11. Ja!
## Euklids algoritme
SFF(1071, 462): 1071 = 2 · 462 + 147, 462 = 3 · 147 + 21, 147 = 7 · 21. Siste rest som ikke er null, er 21. Bare noen få divisjoner, selv for tall med hundrevis av sifre.
## Kontrollsifre
Fødselsnummer, kontonummer og ISBN har siste sifre regnet ut mod 11 eller 10. Skriver du ett siffer feil, stemmer det ikke. Bytter du om to nabosifre, oppdages det også, fordi sifrene har ulike vekter.
## Hemmeligheter med rester
RSA-kryptering bruker at aᵏ mod n er lett å regne ut, men svært vanskelig å reversere når n er et produkt av to store primtall.
## Lag din egen kode
Velg primtallene 3 og 11. Da er n = 33. Med offentlig nøkkel 3 og hemmelig nøkkel 7 krypterer du m som m³ mod 33 og dekrypterer med c⁷ mod 33. Prøv med m = 5. Skriv program, og send en kort melding med tall for bokstaver. Hvorfor er 33 altfor lite i virkeligheten?
