## Spørgsmålet bag log
log(1.000) spørger: »10 i *hvilken* potens giver 1.000?« Svaret er 3. log og 10ˣ er **omvendte funktioner**: log(10ˣ) = x og 10^(log x) = x for x > 0.
!fn -3 6 -3 6 1 1 10^x log(x)/2.302585@0.001:6 ~x 0,1 1,0 | Graferne for 10ˣ og log(x) er spejlbilleder i linjen y = x.
## De tre logaritmeregneregler
| Regel | Eksempel |
| log(a · b) = log(a) + log(b) | log 4 + log 25 = 2 |
| log(a : b) = log(a) − log(b) | log 200 − log 2 = 2 |
| log(aˣ) = x · log(a) | 3 · log 5 = log 125 |
**Bevis for den første.** Skriv a = 10^p og b = 10^q, hvor p = log(a) og q = log(b). Så er a · b = 10^(p + q), og log(a · b) = p + q. ∎ Produkter bliver til summer. Derfor kunne man før lommeregneren gange med en *regnestok*.
::: Uden hjælpemidler
? log 100.000 + log 1.000
5 + 3
= 8
:::
## Andre grundtal
log₅ 25 = 2, fordi 5² = 25. Med lommeregner: log₅ x = {log(x)//log(5)}. I gymnasiet bruger du mest log₁₀ og den naturlige logaritme **ln** med grundtallet e.
## Skalaer, du kender
- **pH** = −log[H₃O⁺]. Fra pH 7 til pH 4 bliver opløsningen 1.000 gange så sur.
- **Decibel**: 10 dB mere er ti gange så stor lydintensitet.
- **Jordskælv**: Hvert trin er 10 gange så store udsving og cirka 32 gange så meget energi.
Vores sanser arbejder næsten logaritmisk. Det er grunden til, at skalaerne føles naturlige.
## Pas på
log(a + b) er *ikke* log(a) + log(b). Prøv 10 + 10: log 20 ≈ 1,30, mens 1 + 1 = 2. Og log(0) og log(−5) findes ikke, for 10ˣ er altid positiv.
## Skriv om begge veje
10³ = 1.000 og log 1.000 = 3 er *samme* sætning på to sprog. Er du i tvivl om en logaritme, så oversæt til potens. log(0,01) = −2, fordi 10⁻² = 0,01.
## Hvem fandt på det?
Skotten John Napier udgav de første logaritmetabeller i 1614. Astronomerne jublede: Lange gangestykker blev til plusstykker, og fejlene blev færre.
## Overslag
log 231 må ligge mellem 2 og 3, for tallet har tre cifre. Generelt har et helt tal med k cifre en logaritme mellem k − 1 og k. Hvor mange cifre har 2¹⁰⁰? 100 · log 2 ≈ 30,1, altså 31 cifre.
