## Een Brabander uit 1883
Auguste Kerckhoffs, geboren in Nuth in Limburg, schreef in 1883 regels voor geheimschrift. De bekendste: een systeem moet veilig blijven, ook als de vijand precies weet hoe het werkt. Alleen de **sleutel** mag geheim zijn. Bijna anderhalve eeuw later is dat nog steeds de basis. De software in jouw telefoon is door iedereen te bestuderen, en juist daardoor zijn fouten eruit gehaald.

## Caesar kraken zonder sleutel
In het Nederlands is de *e* verreweg de meest gebruikte letter. Tel de letters in een geheime tekst. Komt H het vaakst voor, dan is H waarschijnlijk de *e*, en de sleutel 3.

| Klaar | A | B | C | … | X | Y | Z |
| Sleutel 3 | D | E | F | … | A | B | C |

::: Terugschuiven
? Ontcijfer GLMN met sleutel 3.
G → D, L → I, M → J, N → K.
= DIJK
:::

In code reken je met resten: `(plaats + sleutel) % 26`, met A als 0. Zo komt X vanzelf weer bij A uit.

## Hetzelfde slot of twee sleutels?

| | Symmetrisch | Asymmetrisch |
| sleutels | één, gedeeld | een publieke en een privésleutel |
| snelheid | snel | langzaam |
| probleem | hoe geef je hem veilig door? | is die publieke sleutel wel echt van jou? |
| voorbeeld | AES | RSA |

!pic nld-https | Bij https worden ze gecombineerd: eerst langzaam een sleutel afspreken, dan snel de gegevens.

Met tien mensen die allemaal in paren geheim willen praten, heb je symmetrisch 45 sleutels nodig: 10 × 9 : 2. Met publieke sleutels heeft ieder er gewoon twee van zichzelf.

## Een handtekening werkt andersom
Versleutel je met mijn publieke sleutel, dan kan alleen ik het lezen. Zet ik er iets op met mijn **privé**sleutel, dan kan iedereen met mijn publieke sleutel controleren dat het van mij komt. Verandert er onderweg één letter, dan klopt de handtekening niet meer.

## Vingerafdruk van een bestand
Een hash maakt van elk bestand een korte code van vaste lengte. Verander één komma en de hele code is anders. Terug kan niet: uit een vingerafdruk teken je ook geen persoon.

Websites bewaren alleen de hash van je wachtwoord, met wat willekeurige tekens erbij: een **salt**. Daardoor hebben twee mensen met hetzelfde wachtwoord toch een andere hash. Kan een website je jouw oude wachtwoord mailen? Dan bewaart ze het verkeerd.

## Alleen de eindpunten
Bij *end-to-end-versleuteling* kunnen alleen zender en ontvanger lezen, zelfs het bedrijf achter de app niet. Wel ziet het vaak wie met wie praat en wanneer. De inhoud is dicht, de envelop niet.

## Een geheime briefwisseling
Versleutel een zin van minstens honderd letters met een Caesarcijfer en geef hem aan een ander zonder de sleutel. Laat die ander letters turven en de sleutel vinden. Schrijf daarna een zin zonder een enkele *e*. Hoeveel langer duurt het nu?
