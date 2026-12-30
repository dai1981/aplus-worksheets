## To måder at beskrive en følge på
**Rekursivt**: aₙ₊₁ = 2aₙ + 2 med a₀ = 9. Du får det næste fra det forrige: 20, 42, 86. **Lukket formel**: aₙ direkte fra n. Diskret matematik er supplerende stof, men rekursion er også det, dit regneark gør, når du trækker en formel ned.
| Type | Rekursivt | Lukket |
| aritmetisk | læg d til | aₙ = a₁ + (n − 1)d |
| geometrisk | gang med k | aₙ = a₁ · kⁿ⁻¹ |
Aritmetisk er lineær vækst i hak, geometrisk er eksponentiel vækst i hak.
::: Led nummer 43
? a₁ = −4, d = −5
−4 + 42 · (−5)
= −214
:::
42 skridt, ikke 43. Tænk på hegnspæle.
## Gauss’ sum
Læreren bad klassen lægge tallene fra 1 til 100 sammen. Gauss parrede 1 + 100, 2 + 99 …: 50 par på 101, altså 5.050. Generelt S = {n(a₁ + aₙ)//2}.
## Bevis for den geometriske sum
S = a + ak + ak² + … + akⁿ⁻¹. Gang med k, og træk fra: kS − S = akⁿ − a. Alt i midten går ud. **S = {a(kⁿ − 1)//(k − 1)}**. ∎ 1 + 2 + 4 + … med 10 led er 2¹⁰ − 1 = 1.023.
Annuitetsformlerne fra 1.g er denne sum og intet andet.
## Skakbrættet
Ét riskorn på første felt, to på det næste, fire på det tredje. 2⁶⁴ − 1 ≈ 1,8 · 10¹⁹ korn vejer over 400 milliarder ton. Det er mange hundrede års rishøst i hele verden.
## Uendelige rækker
Er |k| < 1, går kⁿ mod 0, og summen bliver {a//(1 − k)}. 0,9 + 0,09 + 0,009 + … er {0,9//(1 − 0,1)} = 1. Så 0,999… *er* 1. Præcis, ikke næsten.
!trend 0 0.25 1 1:0.5 2:0.75 3:0.875 4:0.9375 5:0.96875 | Summen af 1/2 + 1/4 + 1/8 + … klatrer op mod 1.
## Hvor begynder den?
Nogle følger starter med a₀, andre med a₁. For a₀ = 2 og aₙ₊₁ = 3aₙ er aₙ = 2 · 3ⁿ, uden minus 1 i eksponenten. Skriv de tre første led op, og sæt n ind i formlen. Passer det for n = 0 og n = 1, har du ramt rigtigt. Den kontrol tager et halvt minut og redder mange opgaver.
## Fibonacci
1, 1, 2, 3, 5, 8, 13 … Hvert led er summen af de to forrige. Divider to naboer: 13 : 8 = 1,625, 89 : 55 ≈ 1,618. Forholdet nærmer sig det gyldne snit, (1 + √5) : 2. Tæl spiralerne på en grankogle. Hvilke to tal får du?
