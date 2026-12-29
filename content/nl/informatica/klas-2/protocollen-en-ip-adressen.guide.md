## Zeilen zonder afspraken
Op het IJsselmeer roept een schipper via de marifoon. Zonder regels zou iedereen door elkaar praten. Daarom is er een vast kanaal, zeg je eerst wie je roept, en sluit je af met “over”. Zulke afspraken over **hoe** je praat heten een **protocol**. Computers van verschillende merken begrijpen elkaar alleen dankzij protocollen.

## Vier lagen, elk een eigen zorg
!pic nld-lagen | Een bericht zakt bij de zender door de lagen en klimt bij de ontvanger weer omhoog.

| Laag | Vraag die hij oplost |
| applicatie (HTTP, DNS, mail) | wat betekent dit bericht? |
| transport (TCP) | is alles compleet en op volgorde? |
| internet (IP) | naar welk adres, langs welke weg? |
| toegang (wifi, kabel) | hoe krijg ik bits door de lucht of de draad? |

Het voordeel: verander je wifi in een kabel, dan merkt de website daar niets van.

## Een IP-adres is een binair getal
145.90.12.7 is een leesbare vorm van 32 bits. Elk deel is één byte, dus van 0 tot en met 255. Zie je 300 in een adres, dan kan het niet echt zijn. Dat is een handige truc bij een puzzel, en ook in een film.

In huis heeft je laptop vaak een adres als 192.168.1.12. Dat is een **privéadres**: in miljoenen huizen bestaat hetzelfde. Naar buiten gebruikt je router één adres voor het hele gezin.

## Het masker trekt een grens
/24 betekent: de eerste 24 bits zijn de straat, de laatste 8 het huisnummer.

::: Zitten ze in hetzelfde netwerk?
? Laptop: 192.168.5.37. Printer: 192.168.5.200. Telefoon: 192.168.6.10. Het masker is /24.
Vergelijk de eerste drie delen.
Laptop en printer: 192.168.5 en 192.168.5, gelijk.
Telefoon: 192.168.6, anders.
= De laptop bereikt de printer rechtstreeks. De telefoon moet via een router.
:::

Aantal plaatsen bij /24: 8 bits geeft 256 combinaties. Het eerste en het laatste zijn gereserveerd, dus er passen 254 apparaten in.

## Wat gebeurt er na Enter?
1. Je browser vraagt aan DNS: welk IP-adres hoort bij deze naam?
2. TCP klopt aan bij dat adres: “Ben je er?” – “Ja.” – “Goed, dan beginnen we.”
3. Bij https controleren browser en server het certificaat en spreken ze een sleutel af.
4. De browser vraagt met HTTP om de pagina en krijgt een code terug: 200 is goed, 404 is niet gevonden.

Doet internet het niet, maar werkt een site wel als je het IP-adres intypt? Dan is DNS de boosdoener.

## Wat het slotje níét zegt
Het slotje betekent dat niemand onderweg kan meelezen. Het zegt niets over wie er aan de andere kant zit. Ook een oplichter kan een slotje hebben. Lees dus de domeinnaam, van achter naar voren: in `mijnbank.veilig-login.test` is `veilig-login.test` de eigenaar.

## Zoek je eigen adres
Kijk bij de wifi-instellingen van je telefoon of laptop. Schrijf het IP-adres en het masker op (255.255.255.0 is hetzelfde als /24). Vraag een huisgenoot hetzelfde te doen. Welk deel is gelijk, en welk deel niet?
