## Fra to punkter til ett
Fart krever to målinger: strekning delt på tid. Men hva er farten *akkurat nå*? Gjør tidsrommet kortere og kortere.
!fn 0 4 0 12 1 2 x^2 ~4*x-3@0.75:3.75 .A,1,1 .B,3,9 | Sekanten gjennom A og B har stigning 4. Når B glir mot A, blir den til tangenten.
For x² i x = 1:
| h | 2 | 1 | 0,1 | 0,001 |
| sekantens stigning | 4 | 3 | 2,1 | 2,001 |
Grensen er 2. Det er **den deriverte** i 1.
## Regn med definisjonen
::: f(x) = x² − 3x
? Finn f′(x).
f(x + h) = x² + 2xh + h² − 3x − 3h
Trekk fra f(x): 2xh + h² − 3h
Del på h: 2x + h − 3
La h → 0
= f′(x) = 2x − 3
:::
Du må dele på h *før* du lar h gå mot null. Setter du h = 0 først, står det null over null.
## Tre måter å tenke på
- **Geometrisk**: stigningen til tangenten.
- **Algebraisk**: grenseverdien av differanskvotienten.
- **Numerisk**: {f(a + 0,001) − f(a)//0,001} i et program.
## Når finnes den ikke?
- I en knekk: |x| i 0 har stigning −1 fra venstre og 1 fra høyre.
- I et sprang.
- Der tangenten er loddrett: ∛x i 0.
Er f deriverbar, er den kontinuerlig. Det omvendte er ikke sant.
## Enheten
V(t) i liter og t i minutter gir V′(t) i liter per minutt. V′(3) = −2 betyr at det *i det øyeblikket* renner ut 2 liter per minutt.
## Fra tabell til tangent
Har du bare måledata, kan du anslå den deriverte med to punkter tett på hver side. Vannstanden er 1,42 m kl. 13.50 og 1,58 m kl. 14.10. Da stiger den omtrent 0,16 m på 20 minutter kl. 14.00, altså rundt 48 cm i timen. Jo tettere målinger, jo bedre, helt til måleusikkerheten tar over.
## Hvor liten kan h bli?
Skriv et program som regner ut den numeriske deriverte av x³ i 2 med h = 10⁻¹, 10⁻² … 10⁻¹⁵. Riktig svar er 12. Tegn feilen. Hvorfor blir den først mindre og så *større*? Prøv {f(a + h) − f(a − h)//2h} i stedet. Hvor mye bedre er den?
