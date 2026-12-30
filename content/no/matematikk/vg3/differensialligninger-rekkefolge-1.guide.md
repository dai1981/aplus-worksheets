## En likning der svaret er en funksjon
y′ = 0,3y sier: «Vekstfarten er 30 % av det som er der.» Vi leter etter en *kurve*, ikke et tall. Uten startverdi finnes det uendelig mange, én for hver C.
!fn 0 5 0 12 1 2 2*e^(0.3*x) ~1*e^(0.3*x) ~3*e^(0.3*x)@0:4.6 | Tre løsninger av y′ = 0,3y. Startverdien velger kurven.
I R2 møter du slike likninger når du modellerer og tolker praktiske situasjoner. Teknikkene her er også starten på universitetsmatematikken.
## Separable likninger
Samle y på den ene siden og x på den andre: {dy/dx} = 2xy. Da er {1/y} dy = 2x dx. Integrer begge: ln y = x² + K, og y = C · e^(x²).
Husk konstanten *idet du integrerer*. Legger du den til i siste linje, y = e^(x²) + C, er svaret galt.
## Lineære likninger
y′ + ay = b. Gang med **integrerende faktor** e^(ax). Da blir venstre side (y · e^(ax))′. Integrer, og del: y = {b/a} + Ce^(−ax).
::: Badekaret
? Et kar får 6 liter i minuttet, og det renner ut 0,1 av innholdet per minutt. Karet er tomt ved start. V′ = 6 − 0,1V.
Likevekt når V′ = 0: 60 liter
V(t) = 60 + Ce^(−0,1t), V(0) = 0 gir C = −60
= V(t) = 60(1 − e^(−0,1t))
:::
Karet nærmer seg 60 liter, men renner aldri over hvis det er større.
## Kontroller ved innsetting
Deriver løsningen, og sett inn i likningen. V′ = 6e^(−0,1t), og 6 − 0,1V = 6e^(−0,1t). Stemmer.
## Retningsfelt
I hvert punkt (x, y) forteller likningen stigningen. Tegn en liten strek der. Kurvene følger strekene som blader på en elv.
## Eulers metode
Når ingen formel finnes, går du små skritt: ny y = y + y′ · Δx. Programmer det for y′ = x − y med y(0) = 1 og steg 0,5, 0,1 og 0,01. Eksakt svar er y = x − 1 + 2e⁻ˣ. Hvor mye mindre blir feilen i x = 2 når steget blir ti ganger kortere?
