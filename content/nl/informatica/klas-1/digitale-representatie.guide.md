## Tellen met vier lampen
Op een oude dijk staan vier lampen naast elkaar. De dijkwacht kan ze aan of uit doen. Hoeveel verschillende berichten kan hij sturen? Zestien. De rechterlamp telt voor 1, de volgende voor 2, dan 4, dan 8.
!bits 00001011 | Drie lampen aan: 8 + 2 + 1 = 11.

Dat is alles wat **binair** is: tellen met waarden die steeds verdubbelen in plaats van tien keer zo groot te worden.

## Heen en terug
Van binair naar decimaal tel je de plaatswaarden op waar een 1 staat. De andere kant op zoek je steeds de grootste waarde die nog past.

::: Schrijf 45 binair
? Welke bits heb je nodig?
32 past: 45 − 32 = 13. Dus een 1 bij 32.
16 past niet: 0. 8 past: 13 − 8 = 5. Dus 1.
4 past: 5 − 4 = 1. Dus 1. 2 past niet: 0. 1 past: 1.
= 101101
:::

Twee snelle controles. Is het getal oneven, dan is de laatste bit 1. En zet je achteraan een 0, dan wordt het getal twee keer zo groot, net zoals een 0 erbij in ons stelsel tien keer zo groot is.

## Eén bit erbij verdubbelt alles

| Bits | Aantal combinaties | Genoeg voor |
| 1 | 2 | ja of nee |
| 3 | 8 | een windrichting |
| 5 | 32 | alle letters van het alfabet |
| 8 | 256 | één kleurwaarde van 0 tot en met 255 |

Bij 8 bits is het hoogste getal 255 en niet 256, want ook de 0 gebruikt een combinatie.

## Letters zijn afspraken
Een computer kent geen letters. Er is afgesproken dat 65 staat voor A, 66 voor B en 97 voor a. ASCII had genoeg aan Engelse letters. Voor de ë in *Zoë*, de € en emoji is er **Unicode**. Lees je tekst met de verkeerde afspraak, dan staat er ineens *ZoÃ«*. De bits zijn goed, alleen het woordenboek klopt niet.

## Schilderen met getallen
!pixel 0110 1111 1111 0110 | Zestien pixels, één bit per pixel: 16 bits, dus 2 bytes.

Bij een foto krijgt elke pixel drie getallen: rood, groen en blauw, elk van 0 tot en met 255.
- (255, 0, 0) is rood, (0, 0, 0) is zwart, (255, 255, 255) is wit.
- Licht mengt anders dan verf: rood en groen licht samen geeft geel.

Oranje zit dus ergens tussen rood en geel: veel rood, half zo veel groen, geen blauw. Bijvoorbeeld (255, 130, 0).

## Geluid in stapjes
Een microfoon meet duizenden keren per seconde hoe hard de lucht duwt. Elke meting wordt een getal. Meet je vaker, dan klinkt het beter en wordt het bestand groter. Dat geldt ook voor pixels: meer detail kost meer bits.

## Je leeftijd in lampen
Teken acht rondjes en kleur je leeftijd in. Doe daarna je huisnummer. Laat een ander het aflezen. Kun je met tien vingers verder tellen dan tien? Laat elke vinger een bit zijn. Hoe ver kom je?
