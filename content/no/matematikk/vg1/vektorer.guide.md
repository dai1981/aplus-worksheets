## Mer enn et tall
«5 km» sier ikke hvor du havner. «5 km mot nordøst» gjør det. En vektor har *lengde og retning*, men ingen fast plass. To piler som er like lange og peker likt, er samme vektor. Vi skriver §AB fra A til B.
!fn 0 8 0 7 1 1 (2/5)*x@0:5 (2/5)*5+2*(x-5)@5:7 ~(6/7)*x@0:7 .A,5,2 .B,7,6 | Først [5, 2], så [2, 4]. Den stiplede er summen [7, 6].
I norske lærebøker brukes ofte hakeparenteser, [5, 2], for vektorer og vanlige for punkter.
## Regn med koordinater
| Operasjon | Eksempel |
| sum | [5, 2] + [2, 4] = [7, 6] |
| differanse | [5, 2] − [2, 4] = [3, −2] |
| tall ganger vektor | 3 · [2, −1] = [6, −3] |
| lengde | [3, 4] har lengden 5 |
Lengden av en sum er *ikke* summen av lengdene, med mindre de peker samme vei.
## Fra punkt til punkt
A(1, 4) og B(6, 2): §AB = [6 − 1, 2 − 4] = [5, −2]. Alltid **slutt minus start**. §BA = [−5, 2].
## Parallelle vektorer
[4, −6] og [−6, 9]: 4 ganges med −1,5 og gir −6. −6 ganges med −1,5 og gir 9. Samme tall, altså parallelle, men motsatt rettet.
Ligger A, B og C på linje? Undersøk om §AB og §AC er parallelle.
::: Båten på fjorden
? En båt styrer rett nord med 6 m/s. Strømmen går mot øst med 2,5 m/s. Hvor fort og i hvilken retning går båten?
Vest–øst og sør–nord hver for seg: [0; 6] + [2,5; 0] = [2,5; 6]
√(6,25 + 36) = √42,25
= 6,5 m/s, omtrent 23° øst for nord
:::
Vinkelen er tan⁻¹(2,5 : 6).
## Hvor møter du dem igjen?
Vektorer kommer for fullt i R1, der du også regner med skalarprodukt og parameterframstilling. Her holder det å være trygg på pluss, minus, lengde og parallellitet.
## Programmer en skilpadde
Skriv et program som starter i (0, 0) og legger til vektorer fra en liste. Tegn initialene dine med færrest mulig vektorer. Hva må summen av alle vektorene være for at figuren skal lukke seg? Hva skjer med figuren når alle vektorene ganges med 2, eller når rekkefølgen stokkes?
