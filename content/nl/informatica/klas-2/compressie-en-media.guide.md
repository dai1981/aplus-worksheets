## Inpakken als een verhuizer
Een verhuizer zet kommen in elkaar en vouwt een tent plat. Alles komt heel aan, alleen neemt het minder ruimte in. Dat is **lossless**. Een andere verhuizer zegt: “Die twintig lege jampotten mis je toch niet” en laat ze staan. Dat is **lossy**. Beide zijn handig, zolang je weet welke je hebt ingehuurd.

## Waarom foto’s zo groot zijn
::: Eén foto, zonder compressie
? Een foto is 4000 bij 3000 pixels. Elke pixel kost 3 bytes. Hoeveel MB is dat?
4000 × 3000 = 12.000.000 pixels.
12.000.000 × 3 = 36.000.000 bytes.
Delen door een miljoen: 36.
= 36 MB
:::

Je telefoon maakt er een JPEG van die vaak tien keer zo klein is. Zonder compressie paste een vakantie niet op je toestel.

## RLE wint niet altijd
RLE telt gelijke tekens die naast elkaar staan.

| Rij | RLE | Winst? |
| WWWWWWWW | 8W | van 8 naar 2 |
| WWWZZZWW | 3W3Z2W | van 8 naar 6 |
| WZWZW | 1W1Z1W1Z1W | van 5 naar 10! |

!pixel 00000000 01111110 01000010 01111110 00000000 | Een simpel plaatje met grote vlakken is ideaal voor RLE.

Een logo of schermafbeelding heeft lange stukken in één kleur. Een foto van een heideveld heeft die bijna nergens, dus daar helpt RLE nauwelijks.

## Een woordenboek onderweg
ZIP kijkt slimmer. In een tekst over sluizen staat het woord “sluisdeuren” misschien dertig keer. ZIP bewaart het één keer en zet verder alleen verwijzingen neer: “kijk 200 letters terug, neem er 11”. Daarom krimpt tekst flink, terwijl een JPEG in een zip bijna even groot blijft. Daar was de lucht al uit.

## Wat haalt lossy weg?
- **JPEG** deelt een foto in blokjes en laat fijne kleurverschillen weg. Je ogen letten meer op licht en donker dan op kleur.
- **MP3** laat zachte tonen weg die vlak na of onder een hard geluid zitten. Die hoor je toch niet.
- **Video** bewaart om de zoveel tijd een heel beeld, en verder alleen wat er beweegt. Een stilstaande achtergrond kost dan bijna niets.

Open je een JPEG, verander je iets en sla je hem telkens weer op, dan gaat er steeds iets extra’s verloren. Bewerk dus vanuit het origineel.

## Kies het juiste formaat

| Je hebt | Neem | Omdat |
| vakantiefoto | JPEG | veel kleuren, klein bestand |
| logo met tekst | PNG | scherpe randen blijven scherp |
| geluid om te monteren | WAV of FLAC | niets kwijt vóór het af is |
| podcast om te delen | MP3 | snel te downloaden |

## Pers een foto uit
Neem een foto en bewaar hem drie keer als JPEG met kwaliteit 90, 40 en 5. Noteer de bestandsgrootte. Zoom in op een rand met veel verschil, bijvoorbeeld takken tegen de lucht. Vanaf welke kwaliteit zie je blokjes? Laat iemand anders raden welke het kleinst is.
