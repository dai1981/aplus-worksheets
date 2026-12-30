## Typen er en kontrakt
Samme tegn, forskellig handling:
```py
print(7 / 2, 7 // 2, 7 % 2)
print("7" * 2, 7 * 2)
print(type(7 / 1))
---
3.5 3 1
77 14
<class 'float'>
```
`/` giver *altid* float, også når divisionen går op. Skal svaret bruges som indeks, må du vælge `//`.
## Hvorfor er 0.1 + 0.2 ikke 0.3?
```py
print(0.1 + 0.2)
print(abs(0.1 + 0.2 - 0.3) < 1e-9)
print(sum([10, 20]) == 30)
---
0.30000000000000004
True
True
```
{1/10} er en uendelig brøk i totalsystemet, ligesom {1/3} er det i titalssystemet. Sammenlign derfor med en lille tolerance. Regn penge i **øre** som heltal, så slipper du helt.
## Rækkefølgen
!steps ( ) ; potens ; * / // % ; + − ; < > == ; not ; and ; or | Læs fra venstre: Det første binder stærkest.
::: Regn i hovedet
? `10 - 2 ** 3 // 3 * 2`
Potensen giver 8, og 8 // 3 giver 2
2 * 2 giver 4
= 6
:::
Er du i tvivl, så sæt parenteser. Koden bliver ikke langsommere, og den næste læser takker dig.
## Fælden med or
`if svar == "ja" or "JA":` er *altid* sand, for en tekst, der ikke er tom, tæller som sand. Skriv `svar == "ja" or svar == "JA"`, eller bedre `svar.lower() == "ja"`.
| Tæller som falsk | Tæller som sand |
| 0, 0.0, "", [], None | alt andet, også "0" og "False" |
## Operatorer, der sparer tid
```py
x = 17
x += 3
print(x, 10 <= x < 30, x % 2 == 0)
a, b = divmod(135, 60)
print(a, "t", b, "min")
---
20 True True
2 t 15 min
```
Python tillader dobbelte uligheder som i matematik. Mange andre sprog gør ikke, og så skal du skrive to sammenligninger med `and` imellem.
## Datatyper i en database
I informatik møder du de samme typer igen som felter i tabeller: heltal, tekst, dato, sand/falsk. Skal postnummeret 0800 være et tal? Nej, for så forsvinder nullet. Beslut typen ud fra, hvad man skal *gøre* med værdien.
