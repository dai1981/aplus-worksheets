## Når graden er tre eller højere
Der findes en formel for tredjegradsligninger, men den er lang. I praksis *gætter* man en rod, dividerer den ud og løser resten.
::: Med en kendt rod
? x³ − x² − 22x + 40 = 0, x = 2 er rod
Divider med (x − 2): x² + x − 20
d = 1 + 80 = 81, x = 4 eller x = −5
= −5, 2 og 4
:::
!fn -7 6 -40 90 1 20 x^3-x^2-22*x+40 -5,0 2,0 4,0 | Tre rødder, tre skæringer.
## Beviset for faktorsætningen
Divider p(x) med (x − a): p(x) = (x − a) · q(x) + r, hvor r er et tal. Sæt x = a. Så er p(a) = r. Altså er resten *lig med* p(a), og (x − a) går op, netop når p(a) = 0. ∎ To sætninger for én linjes arbejde.
Resten, når −x³ deles med (x − 3), er altså bare −27. Ingen lang division.
## Hvilke tal skal man gætte?
Har polynomiet hele koefficienter, og er tallet foran højeste led 1, går alle *heltallige* rødder op i konstantleddet. For 40 er det ±1, ±2, ±4, ±5, ±8, ±10, ±20 og ±40.
## Numerisk løsning
x³ + x − 1 = 0 har ingen pæn rod. **Newtons metode** er kernestof på A: Det nye x er x − {f(x)//f′(x)}. Begynd i x = 1: 1 − {1/4} = 0,75. Næste gang 0,6860 og så 0,6823. Fire rigtige decimaler på tre skridt.
| Skridt | x |
| 0 | 1 |
| 1 | 0,75 |
| 2 | 0,6860 |
| 3 | 0,6823 |
Metoden følger tangenten ned til x-aksen, igen og igen. Den kan gå galt, hvis f′(x) er tæt på 0.
## Kontrol med sum og produkt
For x³ − x² − 22x + 40 er summen af rødderne 1 og produktet −40. −5 + 2 + 4 = 1, og −5 · 2 · 4 = −40. Passer.
## Skriv alle rødder i svaret
Glem ikke den rod, du fik foræret. L = &#123;−5, 2, 4&#125; er hele løsningsmængden.
## Komplekse rødder
x³ + 5x² + 28x − 34 = 0 har roden 1. Resten, x² + 6x + 34 = 0, har d = −100 og rødderne −3 ± 5i. Med komplekse tal har et n’tegradspolynomium altid n rødder, når dobbeltrødder tælles to gange. Det kaldes *algebraens fundamentalsætning*, og den er supplerende stof.
