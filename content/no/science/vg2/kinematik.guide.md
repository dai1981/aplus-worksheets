## Fart og banefart
I norsk fysikk er **fart** en vektor med retning, og **banefart** er størrelsen. En bil i rundkjøring kan ha konstant banefart, men farten endres hele tida. Da har den akselerasjon.
## Velg formel uten å gjette
Skriv opp de fem størrelsene s, v₀, v, a, t. Stryk den du verken har eller spør etter.
| Mangler | Formel |
| s | v = v₀ + at |
| v | s = v₀t + {1/2}at² |
| t | v² − v₀² = 2as |
| a | s = {1/2}(v₀ + v)t |
De gjelder *bare* når akselerasjonen er konstant.
::: Nødbrems for elg
? Du kjører 80 km/t. Reaksjonstida er 1,0 s, og bremsene gir −7,0 m/s². Elgen står 60 m foran. Rekker du det?
v₀ = 80 : 3,6 ≈ 22,2 m/s
Reaksjon: 22,2 m
Brems: 22,2² : (2 · 7,0) ≈ 35,2 m
= 57,4 m. Så vidt. Ved 90 km/t ville du truffet
:::
## Les v–t-grafen
!fn 0 10 -4 8 2 2 8-2*x@0:6 -4@6:10 | Et legeme bremser, snur ved 4 s og går bakover med konstant fart.
Arealet over aksen er forflytning framover, arealet under er bakover. Forflytning = +16 − 4 − 16 = −4 m. *Tilbakelagt vei* er 36 m.
## Kast rett opp
Øverst er farten null, men akselerasjonen er fortsatt 9,81 m/s² nedover. Var også den null, ville ballen blitt hengende.
## Når akselerasjonen ikke er konstant
Da regner vi i små steg:
```
v, s, dt = 0, 0, 0.01
while s < 100:
    a = 9.81 - 0.004 * v**2
    v = v + a * dt
    s = s + v * dt
```
Mindre dt gir bedre svar, men lengre kjøretid. Prøv 0.1, 0.01 og 0.001, og se når svaret slutter å endre seg.
## Fortegn
Velg positiv retning *før* du setter inn tall, og hold deg til den. De fleste feilene på eksamen skyldes et glemt minus.
## Finn g med telefonen
Film en fallende ball mot et målebånd i 120 bilder i sekundet. Les av posisjonen for hvert femte bilde, plott s mot t², og finn stigningen. Oppgi g med usikkerhet. Ligger 9,81 innenfor intervallet? Hvis ikke, hvilken *systematisk* feil peker i den retningen?
