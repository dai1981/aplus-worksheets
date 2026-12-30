## Gissa en exponential
y″ + ay′ + by = 0. Pröva y = e^(rx): r²e^(rx) + are^(rx) + be^(rx) = 0. Exponentialen är aldrig noll och kan delas bort. Kvar står den **karakteristiska ekvationen** r² + ar + b = 0. Kalkylen har blivit algebra.
|Rötter|Allmän lösning|
|r₁ ≠ r₂, reella|C₁e^(r₁x) + C₂e^(r₂x)|
|dubbelrot r|(C₁x + C₂)e^(rx)|
|α ± βi|e^(αx)(C₁ cos βx + C₂ sin βx)|
## Varför x vid dubbelrot?
e^(rx) ger bara en konstant, men vi behöver två. Kontrollera xe^(rx) i y″ − 2ry′ + r²y: (2r + r²x) − 2r(1 + rx) + r²x = 0. Det fungerar precis för att roten är dubbel.
## Två villkor
Två konstanter kräver två uppgifter, till exempel y(0) och y′(0). Derivera hela lösningen **innan** du sätter in det andra.
::: Reella rötter
? Lös y″ − y′ − 6y = 0, y(0) = 5, y′(0) = 0.
r = 3 och r = −2
C₁ + C₂ = 5 och 3C₁ − 2C₂ = 0
= y = 2e³ˣ + 3e^(−2x)
:::
## Svängningar
y″ + 4y′ + 13y = 0 ger r = −2 ± 3i och y = e^(−2x)(C₁ cos 3x + C₂ sin 3x). Realdelen dämpar, imaginärdelen svänger.

!fn 0 3 -4 6 1 1 5*exp(-1*x)*cos(6*x) 5*exp(-1*x) -5*exp(-1*x) | En dämpad svängning mellan två avtagande exponentialkurvor.
## Inhomogen ekvation
y″ + y = 2x + 3 har partikulärlösningen 2x + 3, eftersom andraderivatan är noll. Allmän lösning: C₁ cos x + C₂ sin x + 2x + 3. Samma princip som för första ordningen.
## Fjädern
En vikt med massan m i en fjäder: my″ + cy′ + ky = 0, där c är dämpning. Är c² < 4mk svänger den. Är c² > 4mk kryper den tillbaka. Gränsfallet c² = 4mk kallas kritisk dämpning och är det man vill ha i en dörrstängare. Undersök en dörr med stängare, en gungbräda och en bil som du trycker ner i ena hörnet. Vilket fall hör var hemma?
## Läs beteendet ur rötterna
Negativa realdelar: allt dör ut. En positiv: lösningen växer i allmänhet utan gräns. Rent imaginära rötter: evig svängning utan dämpning. Du kan alltså beskriva framtiden innan du bestämt en enda konstant. Skriv gärna den meningen först i lösningen, som en förutsägelse att pröva mot svaret.
