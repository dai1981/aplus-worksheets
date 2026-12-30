## Tannhjul i serie
Dreier det første hjulet det andre 3 ganger så fort, og det andre dreier det tredje 4 ganger så fort, går det tredje 12 ganger så fort. Vekstfarter i kjede **ganges**.
Med g som indre og f som ytre funksjon: (f(g(x)))′ = f′(g(x)) · g′(x).
## Finn kjernen
| Funksjon | Kjerne u | Ytre | Derivert |
| (3x² + 1)⁵ | 3x² + 1 | u⁵ | 5(3x² + 1)⁴ · 6x |
| e^(−x²) | −x² | eᵘ | e^(−x²) · (−2x) |
| ln(x² + 4) | x² + 4 | ln u | {2x//x² + 4} |
| sin 4x | 4x | sin u | 4 cos 4x |
| cos³x | cos x | u³ | −3cos²x sin x |
Spør: Hva ville du regnet ut *sist* på kalkulatoren? Det er den ytre.
cos³x og cos x³ er helt ulike funksjoner. I den andre er kjernen x³.
## Ikke rør kjernen for tidlig
Den ytre funksjonen deriveres med kjernen *uendret* inni. 5(6x)⁴ er en vanlig feil. Den riktige er 5(3x² + 1)⁴ · 6x.
::: To lag
? f(x) = e^(sin 2x)
Ytterst: e^(sin 2x)
Neste: cos 2x
Innerst: 2
= f′(x) = 2 cos 2x · e^(sin 2x)
:::
## Koblede vekstfarter
En ballong blåses opp med 100 cm³ i sekundet. Hvor fort vokser radien når r = 10? V = {4/3}πr³ gir V′ = 4πr² · r′. Altså 100 = 400π · r′, og r′ ≈ 0,08 cm/s. Jo større ballong, desto langsommere vokser radien.
## Baklengs: substitusjon
∫ 2x · e^(x²) dx: Den deriverte av kjernen x² står der allerede. Svaret er e^(x²) + C. Å lete etter en kjerne med sin egen derivert ved siden av er selve kunsten.
## Kontroller med tall
Er du i tvil om svaret, regn ut {f(1,001) − f(1)//0,001} på kalkulatoren og sammenlikn med f′(1). For (3x² + 1)⁵ er f′(1) = 5 · 4⁴ · 6 = 7 680. Glemte du kjernen, får du 1 280, og avviket er tydelig. Slik kan du alltid avsløre en glemt faktor uten å se i fasiten. Vanen er særlig nyttig når det er tre lag.
## Snøballen som smelter
Lag en snøball eller en iskule, og mål diameteren hvert femte minutt. Hypotese: Volumet minker med en fart som er proporsjonal med overflata. Bruk kjederegelen til å vise at da minker *radien* med konstant fart. Stemmer målingene? Hva kan forklare avviket?
