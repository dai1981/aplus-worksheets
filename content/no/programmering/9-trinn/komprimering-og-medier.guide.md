## Å si det samme med færre ord
«Fem poteter» er kortere enn «potet potet potet potet potet». Det er hele ideen med tapsfri komprimering.
```py
tekst = "VVVVSSVVV"
ut = ""
antall = 1
for i in range(1, len(tekst) + 1):
    if i < len(tekst) and tekst[i] == tekst[i - 1]:
        antall = antall + 1
    else:
        ut = ut + str(antall) + tekst[i - 1]
        antall = 1
print(ut)
---
4V2S3V
```
Prøv med «NORGE». Resultatet blir *lengre*! RLE passer bare når mye gjentas, som i enkle tegninger.
!pixel YYYYYY YYYBBB YYBBBB YBBBBB | Solnedgang i 24 ruter: 6Y, 3Y3B, 2Y4B, 1Y5B.
## Med eller uten tap?
| | Tapsfri | Med tap |
| bilde | PNG | JPEG |
| lyd | FLAC | MP3, AAC |
| får du alt tilbake? | ja | nei |
| passer til | tekst, logo, kode | foto, film, musikk |
Å lagre et JPEG-bilde på nytt mange ganger gjør det dårligere for hver gang. Ta vare på originalen.
Programkode *må* komprimeres tapsfritt. Én feil bit, og programmet krasjer.
## Hva kan kastes?
Øret hører ikke en svak tone rett ved siden av en sterk. Øyet ser lysforskjeller bedre enn fargeforskjeller. MP3 og JPEG utnytter nettopp det.
::: Video
? 1 920 · 1 080 piksler, 3 byte per piksel, 25 bilder i sekundet. Hvor mye er ett sekund uten komprimering?
1 920 · 1 080 · 3 = 6 220 800 byte
6 220 800 · 25
= Omtrent 156 MB. En strømmetjeneste bruker under 1 MB
:::
Trikset er at bakgrunnen nesten ikke endrer seg fra bilde til bilde. Bare *forskjellen* sendes.
## Lag tekst, lyd og bilde sammen
Når du lager en film eller podkast, velg format etter hvor den skal brukes. Høy kvalitet mens du redigerer, komprimert når du publiserer. Undertekst er en egen liten tekstfil med tider.
## Kvalitetsduellen
Lagre samme foto som JPEG med kvalitet 90, 50, 20 og 5. Noter størrelsen. La fem personer rangere dem uten å vite hvilken som er hvilken. Ved hvilken grense merker de forskjellen? Gjenta med et bilde av tekst. Hvorfor blir svaret et annet?
