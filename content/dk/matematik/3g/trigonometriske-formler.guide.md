## Grundrelationen
cos²(v) + sin²(v) = 1. **Bevis:** (cos v, sin v) ligger på cirklen med radius 1, og afstandsformlen giver det direkte. ∎
::: Find den anden
? sin(v) = {9/41}, v spids
cos²(v) = 1 − {81/1681} = {1600/1681}
= cos(v) = {40/41}
:::
Er v stump, er svaret −{40/41}. Fortegnet kan formlen ikke se. Det skal *du* afgøre.
## Additionsformlerne
| Formel | |
| cos(u − v) | cos u cos v + sin u sin v |
| cos(u + v) | cos u cos v − sin u sin v |
| sin(u + v) | sin u cos v + cos u sin v |
| sin(u − v) | sin u cos v − cos u sin v |
**Bevis med vektorer** (stærkt på A): Enhedsvektorerne med retningsvinklerne u og v har prikproduktet cos u cos v + sin u sin v. Men prikproduktet er også 1 · 1 · cos(u − v). ∎ Resten følger ved at sætte −v ind.
## Dobbelte vinkler
Sæt u = v: sin(2v) = 2 sin v cos v og cos(2v) = cos²v − sin²v = 1 − 2sin²v = 2cos²v − 1. De tre former for cos(2v) er den samme, omskrevet med grundrelationen.
!fn 0 360 -1.5 1.5 90 0.5 sin(x*0.01745329) sin(2*x*0.01745329) 45,1 | sin(2v) i orange svinger dobbelt så hurtigt som sin(v). sin(2v) er *ikke* 2 sin(v).
## Eksakt værdi af cos 15°
cos(45° − 30°) = {√2//2} · {√3//2} + {√2//2} · {1/2} = {(√6 + √2)//4} ≈ 0,966. Uden lommeregner.
## Et trick til integraler
sin²(x) = {(1 − cos(2x))//2}. Kvadratet er forsvundet, og så er det let at finde en stamfunktion. Netop det integral skal man bruge for at finde middeleffekten af vekselstrøm: Gennemsnittet af sin² er {1/2}. Derfor er 230 V i stikkontakten 325 V : √2.
## Omskriv til noget, der kan løses
1 − 2sin²(x) = cos(2x). Står der cos(2x) + sin(x) = 0, skifter du til sinus: 1 − 2s² + s = 0, en andengradsligning i s. Sådan bruges formlerne oftest: til at få *én* slags funktion.
## Test, før du tror
Tror du på en formel, så sæt u = 30° og v = 60° ind. sin(30° + 60°) = 1. sin 30° + sin 60° = 1,37. Forkert formel afsløret på fem sekunder.
