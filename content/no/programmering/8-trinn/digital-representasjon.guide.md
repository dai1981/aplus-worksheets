## Av og på er nok
En transistor er av eller på. Åtte av dem gir 256 mønstre, og da kan vi *bli enige om* hva hvert mønster betyr. Selve mønsteret betyr ingenting før noen har bestemt en kode.
!pic nod-morse | Morse er en eldre avtale om to tegn. Prinsippet er det samme.
!bits 00101101 | 32 + 8 + 4 + 1 er tent. Tallet er 45.
## Fra titall til totall
Del på 2, noter resten, og les nedenfra.
| Tall | Halvparten | Rest |
| 13 | 6 | 1 |
| 6 | 3 | 0 |
| 3 | 1 | 1 |
| 1 | 0 | 1 |
13 blir altså 1101. Kontroll: 8 + 4 + 1.
Hver ny bit *dobler* antall muligheter. Med ti biter: 1 024.
## Bokstaver
A er 65, B er 66. ASCII hadde ikke plass til æ, ø og å. Derfor har mange sett «Ã¸» i gamle e-poster: Avsender og mottaker brukte ulik tabell. **Unicode** har nummer til alle skriftspråk, også nordsamiske bokstaver som č, đ og ŋ.
## Bilder
!pixel 0011100 0111110 1111111 0100010 0100010 | Fem rader med sju ruter: 35 biter for et enkelt bilde.
Med farger trengs tre tall per piksel: rødt, grønt og blått, fra 0 til 255.
::: Hvor stort er bildet?
? 1 200 · 800 piksler med 3 byte hver. Hvor mange megabyte blir det?
1 200 · 800 = 960 000 piksler
960 000 · 3 = 2 880 000 byte
= Omtrent 2,9 MB før komprimering
:::
## Lyd
Mikrofonen måler lufttrykket 44 100 ganger i sekundet. Hver måling blir et tall. Flere målinger gir bedre lyd og større fil.
## Alt er tolkning
Mønsteret 01000001 er 65 som tall, A som tekst og en mørk grå som farge. Filendelsen og programmet bestemmer.
## Hemmelig tegning
Lag en tegning på 8 · 8 ruter. Skriv hver rad som et tall fra 0 til 255. Send bare de åtte tallene til en venn i et annet rom. Får hen fram riktig bilde? Hva må dere ha avtalt på forhånd? Prøv så med fire farger, og regn ut hvor mange biter det krever.
