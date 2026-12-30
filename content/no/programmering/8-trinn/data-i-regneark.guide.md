## Regnearket som aldri blir lei
Endrer du ett tall, regner alt annet seg om. Derfor skal du skrive **formler**, ikke svar. Har du tastet inn 1 240 som sum, er den feil i det øyeblikket noen endrer en rad.
!cells 120* 85 240 60 noidx | Innholdet i A1, A2, A3 og A4. Den markerte cellen heter A1: kolonnen først, så raden.
| Formel | Gir |
| `=SUMMER(A1:A4)` | 505 |
| `=GJENNOMSNITT(A1:A4)` | 126,25 |
| `=STØRST(A1:A4)` | 240 |
| `=MIN(A1:A4)` | 60 |
| `=ANTALL.HVIS(A1:A4;">100")` | 2 |
Kolon betyr *til og med*, semikolon betyr *og så*. A1;A4 er bare to celler.
## Kopier formelen
Skriv `=B2*C2` og dra nedover. Rad 3 får `=B3*C3` av seg selv. Skal noe stå fast, som momsen i F1, skriver du `$F$1`.
::: Kiosken på klassekvelden
? Dere selger 32 pølser à 30 kr, 48 vafler à 20 kr og 60 saft à 10 kr. Varene kostet 780 kr. Hva ble overskuddet?
32 · 30 = 960
48 · 20 = 960
60 · 10 = 600
960 + 960 + 600 − 780
= 1 740 kr
:::
Lag det som regneark. Hva skjer med overskuddet hvis vaflene koster 25 kr og dere selger 40?
## Feilmeldinger på norsk
| Melding | Betyr |
| #DIV/0! | delt på null eller tom celle |
| #NAVN? | funksjonen er feilstavet |
| ##### | kolonnen er for smal |
| #VERDI! | tekst der det skulle vært tall |
Skriver du 12.5 med punktum, tror et norsk regneark ofte at det er tekst. Bruk komma. I Python er det omvendt!
## Velg diagram
Søyler sammenlikner, linje viser tid, sektor viser deler av en helhet. Tredimensjonale kakestykker ser fine ut og lurer øyet.
## Klassens skjermtid
Alle noterer skjermtid i sju dager, uten navn. Samle dataene i ett ark med én rad per person. Finn gjennomsnitt, største og minste, og tell hvor mange som er over tre timer. Lag to diagrammer: ett som får det til å se mye ut, og ett som er ærlig. Hva var trikset?
