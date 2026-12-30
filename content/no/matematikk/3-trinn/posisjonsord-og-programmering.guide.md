## En beskjed må være nøyaktig
En robot forstår ikke «gå litt bort dit». Den trenger tall og retning: «3 ruter til høyre». Flere slike beskjeder etter hverandre er et **program**.
!turkart 6x5 start:A1 skatt:D4 A1>D1>D4 | 3 til høyre, 3 opp.
Finn en annen vei til skatten. Hvor mange ruter må roboten gå uansett, når den ikke går omveier?
## Til høyre eller snu til høyre?
- «Gå 1 til høyre» flytter deg én rute.
- «Snu til høyre» flytter deg *ikke*. Du blir stående, men ser en ny vei.
Etter fire «snu til høyre» ser du samme vei som i starten.
## Punkter på kartet
Ruta har et navn med bokstav og tall, for eksempel D4. Først går du bortover til D, så oppover til 4. Bytter du om, finner du ikke fram på større kart med to tall.
## Gjenta
I stedet for å skrive «fram 1, fram 1, fram 1, fram 1» kan du skrive «gjenta 4 ganger: fram 1». Et kvadrat blir da ganske kort:
1. Gjenta 4 ganger:
2. gå fram 3
3. snu til høyre
!cycle fram_3 ; snu ; fram_3 ; snu | Det samme om og om igjen.
::: Finn feilen
? Roboten starter i B2 og skal til E2. Programmet sier: 2 til høyre.
Fra B til C, D, E er det tre ruter.
= Det skal stå 3 til høyre
:::
## Å rette feil er en del av jobben
Når programmet ikke virker, går du gjennom det ett skritt om gangen med fingeren. Stopp der det blir galt, og endre bare *den* beskjeden. Prøv på nytt.
## Lag en bane på gulvet
Bruk teip eller ark som ruter. Legg ut et hinder. Skriv et program på et ark, og la en annen gå det med lukkede øyne og hånda di å holde i. Kom dere fram?
