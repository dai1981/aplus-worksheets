## Vier bruggen, één brugwachter
In een stadje liggen vier bruggen over dezelfde vaart. Een zeilboot wil erdoor. De brugwachter fietst met de boot mee en doet bij elke brug hetzelfde. Zonder het te weten denkt hij als een programmeur.

| Denkstap | Wat de brugwachter doet |
| opdelen (decompositie) | niet “de boot erdoor”, maar vier keer één brug |
| patroon zoeken | bij elke brug komen dezelfde handelingen terug |
| weglaten (abstractie) | de naam van de boot doet er niet toe, de hoogte van de mast wel |
| stappenplan (algoritme) | licht op rood, slagboom dicht, brug open, boot erdoor, en weer terug |

!flow licht op rood ; slagboom dicht ; brug open ; boot vaart door | Eén keer goed bedacht, vier keer gebruikt.

## Hoe klein is klein genoeg?
Een groot probleem hak je in stukken tot je bij elk stuk weet wat je moet doen. “Een schoolkrant maken” is te groot. “Drie foto’s van de sportdag kiezen” kan morgen af zijn.
!tree Schoolkrant(Tekst(interview,recept),Beeld(foto’s,strip)) | Bij elk blad van de boom kun je een naam zetten: wie doet het?

Stop met opdelen als een stuk door één persoon in één keer te doen is. Nog kleiner maakt de lijst alleen langer.

## Wat laat je weg?
Abstractie is kiezen, en dat hangt af van je vraag. Neem een kaart van je dorp.
- Voor een fietser tellen paden, bruggen en tunneltjes.
- Voor de postbode tellen huisnummers en brievenbussen.
- Voor de brandweer tellen brede straten en brandkranen.

Drie goede kaarten van hetzelfde dorp, en geen van de drie is compleet. Dat is geen fout: een kaart met álles erop kan niemand lezen.

## De robot kijkt een kant op
Bij opdrachten als “rechts” hangt alles af van de richting waarin de robot nú kijkt. Schrijf daarom na elke opdracht twee dingen op: het vakje én de richting.
!robot 5 4 1,4,U F2 TR F3 goal=4,2 | Twee vooruit, draaien, drie vooruit. Bij het draaien blijft de robot op zijn plek.

::: Volg de robot
? De robot staat op (0, 0) en kijkt naar het noorden. Opdrachten: vooruit, vooruit, rechts, vooruit, rechts, vooruit. Waar staat hij?
Twee keer vooruit naar het noorden: (0, 2).
Rechts: hij kijkt naar het oosten. Vooruit: (1, 2).
Rechts: hij kijkt naar het zuiden. Vooruit: (1, 1).
= Op (1, 1), en hij kijkt naar het zuiden.
:::

## Is dit wel een algoritme?
Een algoritme is duidelijk, staat op volgorde en stopt een keer.

| Zin | Wat ontbreekt er? |
| “Roer tot het lekker is.” | niet duidelijk: wanneer is het lekker? |
| “Doe je schoenen aan. Doe je sokken aan.” | verkeerde volgorde |
| “Blijf rondjes lopen.” | er is geen einde |
| “Loop vijf rondjes.” | niets: dit kan een robot |

## Speel robot en programmeur
Schrijf in hoogstens acht opdrachten hoe iemand van de deur naar het raam loopt. Geef het briefje aan een klasgenoot, die alleen doet wat er staat. Botst hij tegen een tafel? Dan zit de fout in jouw briefje. Verbeter één regel en probeer het opnieuw.
