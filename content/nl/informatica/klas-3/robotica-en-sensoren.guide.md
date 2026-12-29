## De koe die zichzelf laat melken
Op veel boerderijen staat een melkrobot. Een koe loopt naar binnen wanneer ze zelf wil. Een chip aan haar halsband vertelt wie ze is. Een camera en een laser zoeken de spenen, een arm sluit de bekers aan. Is de melk op, dan laat hij los. Was ze een uur geleden nog hier? Dan gaat het hekje gewoon open zonder melken.

Dat is de hele robotica: **meten, beslissen, doen**, en dan weer opnieuw.
!cycle meten ; beslissen ; doen ; wachten | Deze lus draait vaak tientallen keren per seconde.

## Voelen is iets anders dan doen

| Sensor | Meet | Actuator | Doet |
| lichtcel | licht | lamp | schijnt |
| microfoon | geluid | zoemer | piept |
| vlotter | waterstand | pomp | pompt |

Een sensor levert een getal. Wat dat getal betekent, zegt het programma pas met een **drempelwaarde**.

## Knipperende lampen bij schemering
Een lantaarn gaat aan als het licht onder 100 komt, en uit als het erboven komt. In de schemering schommelt de meting: 99, 101, 98, 102. De lamp knippert als een discobol. De oplossing: twee drempels.
```py
aan = False
for licht in [120, 99, 101, 98, 131, 140]:
    if licht < 100:
        aan = True
    elif licht > 130:
        aan = False
    print(licht, aan)
---
120 False
99 True
101 True
98 True
131 False
140 False
```
Tussen 100 en 130 blijft alles zoals het was. Je thermostaat thuis doet precies hetzelfde.

## Een sluis die zichzelf controleert
!pic nld-sluis | De peilen worden vergeleken, dan pas mag de motor draaien.

Bij een sluis is een fout gevaarlijk. Daarom hangen er vaak twee waterstandsmeters. Verschillen ze te veel, dan doet het programma niets en waarschuwt het een mens. Niets doen is hier de veilige keuze. Bij een brandalarm is het andersom: bij twijfel juist wél alarm.

::: Remmen op tijd
? Een robotkar rijdt 50 cm per seconde. De sensor meet twee keer per seconde en de remweg is 20 cm. Vanaf welke afstand moet hij remmen?
Tussen twee metingen rijdt hij 50 : 2 = 25 cm.
Daar komt de remweg bij: 25 + 20 = 45.
= Vanaf 45 cm, en neem voor de zekerheid iets meer.
:::

## Alles aan internet
Een slimme deurbel, een vuilcontainer die meldt dat hij vol is, een sensor in de akker: samen het **Internet of Things**. Handig, maar stel bij elk apparaat drie vragen.
- Werkt het nog als internet uitvalt?
- Naar wie gaat de data, en filmt de deurbel ook de buren?
- Krijgt het over vijf jaar nog updates? Verander in elk geval meteen het standaardwachtwoord.

## Bedenk een helper
Kies een klein probleem op school: een deur die openstaat, een plant die droogstaat, een lokaal waar het benauwd is. Teken een schema met sensor, drempelwaarde en actuator. Schrijf erbij wat er moet gebeuren als de sensor stuk is.
