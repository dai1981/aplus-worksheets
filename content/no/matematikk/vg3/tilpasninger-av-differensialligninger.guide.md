## Fra setning til likning
| Setning | Likning |
| vekstfarten er proporsjonal med mengden | y′ = ky |
| mengden avtar proporsjonalt | y′ = −ky |
| avkjøling følger forskjellen til omgivelsene | T′ = −k(T − T₀) |
| veksten bremses når det blir trangt | y′ = ky(1 − {y/B}) |
| noe tilføres jevnt, noe tapes | y′ = a − ky |
«Er proporsjonal med» betyr alltid «lik en konstant ganger».
## Logistisk vekst
!fn 0 14 0 1000 2 200 900/(1+17*e^(-0.6*x)) ~900 .V,4.72,450 | Bestanden nærmer seg bæreevnen 900. Veksten er størst i V, ved halve bæreevnen.
Når y er liten, er parentesen nesten 1, og veksten er eksponentiell. Når y nærmer seg B, nærmer parentesen seg null.
Fiskeforvaltere bruker dette: Bestanden *tåler* mest fangst når den holdes rundt halve bæreevnen, for da er tilveksten størst.
::: Når døde kaffekoppen?
? Kaffen var 85 °C kl. 8.00 og 65 °C kl. 8.10. Rommet er 20 °C. Når var den 40 °C?
T = 20 + 65e^(−kt)
45 = 65e^(−10k) gir k ≈ 0,0368
20 = 65e^(−0,0368t) gir t ≈ 32
= Omtrent kl. 8.32
:::
## Finn likevekten uten å løse
Sett y′ = 0. For y′ = 50 − 0,2y er likevekten 250. Er y større, er y′ negativ, og y synker mot 250. Er den mindre, stiger den. Likevekten er **stabil**.
## Hva utelater modellen?
Årstider, tilfeldigheter, forsinkelser og andre arter. En god modell er enkel nok til å forstå og god nok til formålet. Skriv alltid hvilke forutsetninger du gjorde.
## Løs med små skritt
Programmet under virker også når ingen formel finnes.
```
y = 50
for t in range(0, 140):
    y = y + 0.6 * y * (1 - y / 900) * 0.1
print(y)
```
## Gauper og harer
Rovdyr og byttedyr gir to koblede likninger: h′ = ah − bhg og g′ = chg − dg. Programmer dem med små skritt. Finn verdier som gir jevne svingninger. Hvem topper først? Finn fangststatistikk eller bestandstall, og drøft hvor mye av virkeligheten modellen fanger.
