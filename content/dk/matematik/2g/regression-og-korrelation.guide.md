## Mindste kvadraters metode
For hvert punkt måles den *lodrette* afstand til linjen, **residualet**. Regressionslinjen er den, hvor summen af de kvadrerede residualer er mindst. Den går altid gennem punktet med de to middeltal.
!fn 0 10 0 40 1 10 2.5*x+10 1,13 2,14 3,19 4,18 5,24 6,25 7,26 8,31 9,33 | Punkterne ligger skiftevis over og under linjen. Sådan skal det se ud.
## Forklaringsgrad
r ligger mellem −1 og 1. **r²** er forklaringsgraden: r = 0,95 giver r² ≈ 0,90, altså at 90 % af variationen i y følger x. Men et højt tal *beviser ikke*, at modellen er rigtig. Se på residualplottet: Danner residualerne en bue, skulle du have valgt en anden model.
| r | I ord |
| 0,95 | stærk, positiv |
| 0,3 | svag, positiv |
| 0 | ingen lineær |
| −0,8 | stærk, negativ |
## Fortolk koefficienterne
»y = 0,5x + 55 beskriver vægten i kg af en hund efter x måneder.« Hunden tager i gennemsnit 0,5 kg på om måneden, og modellen siger 55 kg ved x = 0. En hvalp på 55 kg? Så er modellen kun rimelig for *voksne* hunde.
::: Forudsig
? y = 2,7x + 48 med x = alder og y = højde i cm, x = 38
2,7 · 38 + 48
= 150,6 cm
:::
Regningen er rigtig, men modellen er meningsløs for voksne: Vi vokser ikke hele livet. At gå uden for dataområdet kaldes **ekstrapolation**.
## Vælg model
Prøv lineær, eksponentiel og potens på samme data. Spørg så: Hvad ved jeg om *emnet*? Bakterier deler sig, altså eksponentielt. En taxa tager en fast pris pr. km, altså lineært.
## Anscombes kvartet
Fire datasæt har samme middeltal, samme linje og samme r = 0,82. Tegnet ser de helt forskellige ud: en sky, en bue, en linje med ét vildt punkt og en lodret stribe. Slå det op. Bagefter glemmer du aldrig at tegne, før du regner.
## Husk ordene
**Uafhængig variabel** er x, **afhængig variabel** er y. Bytter du dem om, får du en anden linje.
## Data tæt på
Hent temperatur og elforbrug for din kommune, eller mål højde og armspand i klassen. Skriv modellen, fortolkningen og én *svaghed*. Det er præcis det, en projektrapport skal indeholde.
