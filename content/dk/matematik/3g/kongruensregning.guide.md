## Urets regning
Klokken er 22. Hvad er den om 5 timer? 3. Du regnede *modulo 24*. a ≡ b (mod n) betyder, at a og b giver samme rest, når man deler med n. Talteori er supplerende stof i stx og et klassisk emne, når matematik skal arbejde sammen med informatik eller historie.
!cycle 0 ; 1 ; 2 ; 3 | Modulo 4 går tallene i ring: Efter 3 kommer 0.
| Regel | Eksempel (mod 10) |
| rester kan lægges sammen | 27 + 48 ≡ 7 + 8 ≡ 5 |
| rester kan ganges | 27 · 48 ≡ 7 · 8 ≡ 6 |
| rester kan opløftes | 27³ ≡ 7³ ≡ 3 |
## Store potenser
::: Sidste ciffer i 7¹⁵⁸
? 7, 9, 3, 1, 7, 9, …
Perioden er 4
158 = 4 · 39 + 2
= nummer 2 i rækken, altså 9
:::
Lommeregneren kan ikke vise tallet, men du kender dets sidste ciffer. Det er næsten magi.
## Hvorfor virker tværsummen?
10 ≡ 1 (mod 9), så 10ⁿ ≡ 1 for alle n. Derfor er 5.283 ≡ 5 + 2 + 8 + 3 = 18 ≡ 0 (mod 9). ∎ For 11 er 10 ≡ −1, og derfor lægger man skiftevis til og trækker fra: 5.283 giver 3 − 8 + 2 − 5 = −8, og 11 går ikke op.
## Euklids algoritme
SFD(99, 45): 99 = 2 · 45 + 9, 45 = 5 · 9 + 0. Svaret er 9. Den er 2.300 år gammel og stadig den hurtigste metode. For tal med hundrede cifre tager den et øjeblik, mens primfaktorer ville tage evigheder.
## CPR-nummerets kontrol
Tidligere skulle CPR-numre bestå en *modulus 11*-prøve: Gang cifrene med 4, 3, 2, 7, 6, 5, 4, 3, 2 og 1. Summen skulle være delelig med 11. En enkelt tastefejl blev altid opdaget, fordi 11 er et primtal. Siden 2007 udstedes der også numre uden, for enkelte fødselsdatoer var ved at løbe tør.
## RSA
Netbankens hængelås bygger på, at det er let at gange to store primtal og ekstremt svært at finde dem igen. Krypteringen selv er én linje: c ≡ mᵉ (mod n). Prøv med p = 3, q = 11 og e = 3: Beskeden 4 bliver til 64 ≡ 31 (mod 33).
