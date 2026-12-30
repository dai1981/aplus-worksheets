## Räkna med resten
a ≡ b (mod n) betyder att n delar a − b, alltså att de har samma rest. Klockan gör det hela tiden: 9 + 5 ≡ 2 (mod 12).
|Tal|mod 7|
|23|2|
|100|2|
|−3|4|

Resten ska ligga mellan 0 och 6 även för negativa tal: −3 + 7 = 4.
## Varför får man byta ut?
Är a = b + kn och c = d + mn blir ac = bd + n(…). Alltså ac ≡ bd. Du kan byta tal mot sina rester i summor, differenser, produkter och potenser. **Inte** i exponenten och inte vid division.
## Höga potenser
Sista siffran i 7¹⁰⁰: 7² = 49 ≡ 9, 7⁴ ≡ 81 ≡ 1 (mod 10). 7¹⁰⁰ = (7⁴)²⁵ ≡ 1. Leta alltid efter en potens som ger 1 eller −1.
::: Resten vid division
? Vilken rest får 2⁵⁰ vid division med 7?
2³ = 8 ≡ 1
50 = 3 · 16 + 2
2² = 4
= resten 4
:::
## Delbarhetsregler förklarade
10 ≡ 1 (mod 9), så 10ᵏ ≡ 1. Talet 4 572 ≡ 4 + 5 + 7 + 2 = 18 ≡ 0. Siffersumman fungerar! Och 10 ≡ −1 (mod 11) ger **alternerande** summa: 2 − 7 + 5 − 4 = −4, alltså inte delbart med 11.
## Euklides algoritm
SGD(252, 198): 252 = 1 · 198 + 54, 198 = 3 · 54 + 36, 54 = 1 · 36 + 18, 36 = 2 · 18. Sista resten skild från noll är 18. Varje delare till a och b delar också resten, därför ändras inte SGD på vägen.
## Diofantiska ekvationer
6x + 9y = 20 saknar heltalslösning: 3 delar vänstra ledet men inte 20. 5x + 3y = 1 har (2, −3), och alla lösningar är x = 2 + 3t, y = −3 − 5t.
## Kontrollsiffran
I ett svenskt personnummer är sista siffran en kontrollsiffra enligt Luhns algoritm. Hitta på nio siffror (använd inte någons riktiga). Dubbla varannan med början på den första, lägg ihop alla siffror i svaren och fyll på till närmaste tiotal. Undersök: vilka skrivfel upptäcks, och finns det någon omkastning som slinker igenom?
