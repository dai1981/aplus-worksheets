## Derivasjon baklengs
F er en **antiderivert** til f når F′ = f. Vi skriver ∫ f(x) dx = F(x) + C.
| f(x) | F(x) |
| xⁿ (n ikke −1) | {xⁿ⁺¹//n + 1} |
| {1/x} | ln &#124;x&#124; |
| eᵏˣ | {eᵏˣ//k} |
| 5 | 5x |
| √x | {2/3} x^(3/2) |
Kontroller *alltid* ved å derivere svaret. Det tar fem sekunder.
## Hvorfor C?
x² + 3, x² − 8 og x² har samme derivert. Grafene er den samme kurven, flyttet opp eller ned.
!fn -3 3 -4 8 1 2 x^2 ~x^2+3 ~x^2-3 | Alle tre har den deriverte 2x.
Kjenner du ett punkt, finner du C. F′(x) = 6x² − 4 og F(1) = 5: F(x) = 2x³ − 4x + C, 5 = 2 − 4 + C, C = 7.
::: Bremsing
? En bil i 20 m/s bremser med a(t) = −5 m/s². Hvor lenge og hvor langt?
v(t) = −5t + 20, null ved t = 4
s(t) = −2,5t² + 20t
s(4) = −40 + 80
= 4 sekunder og 40 meter
:::
Startfarten 20 er integrasjonskonstanten. Den har altså en fysisk betydning.
## Forbered uttrykket
Det finnes ingen produktregel for integraler som virker faktor for faktor. Gang ut eller del opp først:
- ∫ (x + 2)² dx: gang ut til x² + 4x + 4.
- ∫ {x³ + 1//x} dx: skriv x² + {1/x}.
{x³//3} + 2x² + 4x + C er det første svaret.
## Notasjon
dx forteller hvilken variabel det gjelder. I ∫ 2at dt er a et tall, og svaret er at² + C.
## Fra akselerasjon til posisjon
Hver integrasjon gir én ny konstant. Fra akselerasjon til fart trengs startfarten, fra fart til posisjon startstedet. To integrasjoner, to opplysninger. Mangler én, finnes uendelig mange riktige bevegelser.
## Hvem er opphavet?
Lag seks kort med funksjoner og seks med deres antideriverte, men bytt to C-er og gjør én fortegnsfeil. En medelev skal parre kortene og finne feilen ved å derivere. Prøv også ∫ e^(x²) dx i CAS. Hva svarer programmet, og hva betyr det at ikke alle funksjoner har en antiderivert vi kan skrive opp?
