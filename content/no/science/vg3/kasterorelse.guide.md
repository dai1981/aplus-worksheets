## Galileis deling
To kuler: Den ene slippes, den andre skytes vannrett. De lander *samtidig*. Vannrett bevegelse merker ikke tyngden, og loddrett merker ikke farten.
| | x-retning | y-retning |
| akselerasjon | 0 | −g |
| fart | v₀ cos α | v₀ sin α − gt |
| posisjon | v₀ cos α · t | v₀ sin α · t − {1/2}gt² |
Tida er broen mellom kolonnene.
!fn 0 42 0 14 6 2 x*tan(50*pi/180)-9.81*x^2/(2*20^2*cos(50*pi/180)^2) ~x*tan(30*pi/180)-9.81*x^2/(2*20^2*cos(30*pi/180)^2)@0:35.3 | Kast med 20 m/s i 50° (heltrukket) og 30° (stiplet), uten luftmotstand.
::: Treffer ballen over tverrliggeren?
? En ball skytes med 22 m/s i 20° fra 20 m. Tverrliggeren er 2,44 m høy.
t = 20 : (22 · cos 20°) ≈ 0,967 s
y = 22 · sin 20° · 0,967 − 4,905 · 0,967² ≈ 7,28 − 4,59
= 2,69 m. Rett over
:::
## 45° er ikke alltid best
I kulestøt slippes kula 2 m over bakken, og utøveren får større fart i lavere vinkel. Beste vinkel er nærmere 37°. I spyd og skihopp er *lufta* med på laget.
## Numerisk med luftmotstand
```
x, y, vx, vy, dt = 0, 0, 25, 20, 0.001
while y >= 0:
    v = (vx**2 + vy**2) ** 0.5
    vx = vx - 0.01 * v * vx * dt
    vy = vy - (9.81 + 0.01 * v * vy) * dt
    x = x + vx * dt
    y = y + vy * dt
print(round(x, 1))
```
Banen blir skjev: brattere ned enn opp. Sett konstanten 0.01 til 0, og kontroller mot formelen.
## Elektronet som ball
Mellom to plater er kraften qE konstant. Alt fra kast kan brukes om igjen, men med a = qE/m. Tyngden er neglisjerbar: 10¹⁴ ganger mindre er vanlig.
::: Akselerert elektron
? Et elektron går gjennom 100 V. Finn farten.
{1/2}mv² = qU
v = √(2 · 1,60 · 10⁻¹⁹ · 100 : 9,11 · 10⁻³¹)
= 5,9 · 10⁶ m/s, to prosent av lysfarten
:::
## Magnetfelt gir sirkel
qvB står alltid vinkelrett på farten, så den *gjør ikke arbeid*. r = mv/(qB). Slik veies ioner i et massespektrometer, og slik styres partikler i CERN. Partikler fra sola skrur seg ned langs feltlinjene til nordlysovalen.
## Skyt på mål
Bygg en rampe som sender en kule vannrett ut fra bordet. Mål farten med to lysporter eller video. Regn ut landingspunktet *med usikkerhet*, tegn et felt på gulvet, og skyt én gang. Traff du feltet? Hvilket ledd i beregningen bidro mest til usikkerheten?
