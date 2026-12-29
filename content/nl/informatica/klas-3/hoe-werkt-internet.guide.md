## Zeventien november 1988
Op die middag kreeg een systeembeheerder in Amsterdam een mailtje uit Amerika. Het onderzoeksinstituut CWI was als een van de eerste plekken in Europa aangesloten op het netwerk dat we nu internet noemen. Nu ligt in Amsterdam een van de grootste internetknooppunten ter wereld, de AMS-IX, waar honderden netwerken hun verkeer uitwisselen. Internet is dus geen ding van één bedrijf, maar een afspraak tussen netwerken om elkaars pakketten door te geven.

## Volg je klik
!net telefoon=50,40 router=150,40 provider=265,40 server=265,130 zeekabel=150,130 telefoon-router router-provider provider-zeekabel zeekabel-server 340x170 | Van je telefoon naar een server aan de andere kant van de zee, en terug.

::: Hoe snel kan het?
? Licht gaat door glasvezel met ongeveer 200.000 km per seconde. Een server in New York ligt op 6000 km kabel. Hoelang duurt heen en terug minstens?
Heen en terug: 12.000 km.
12.000 : 200.000 = 0,06 s.
= Minstens 60 milliseconden. Alle routers onderweg doen daar nog iets bij.
:::

Daarom zetten grote sites kopieën van hun video’s op servers dicht bij jou. Zo’n netwerk van kopieën heet een **CDN**.

## Internet is niet het web

| Internet | Het web |
| kabels, routers en afspraken | pagina’s met links erop |
| ook voor mail, games en videobellen | één van de diensten |
| sinds de jaren 70 en 80 | sinds ongeveer 1990 |

En een browser is weer iets anders dan een zoekmachine. De browser haalt pagina’s op, de zoekmachine is zelf een website.

## DNS vraagt van achter naar voren
Voor `www.wad.test` begint het zoeken achteraan: wie gaat er over `.test`? Die weet wie er over `wad` gaat, en die kent het adres van `www`. Voor .nl houdt de stichting SIDN in Arnhem de lijst bij. Je computer onthoudt het antwoord een tijdje, zodat hij het niet elke klik hoeft te vragen.

## De adressen zijn op
IPv4 heeft 32 bits, ruim 4 miljard adressen. Dat leek veel, tot iedereen een telefoon, tv en laptop had. Twee oplossingen bestaan naast elkaar.
- **NAT**: je router deelt één adres met het hele huis en onthoudt wie wat vroeg.
- **IPv6**: 128 bits. Elke bit erbij verdubbelt het aantal, dus 96 bits erbij is onvoorstelbaar veel. Je schrijft het in hexadecimale groepjes, zoals 2001:db8::7. De dubbele dubbele punt staat voor een rij nullen.

## Een kaart met zee eronder
Wolken zijn een misleidend beeld. Bijna al het verkeer tussen landen gaat door kabels op de zeebodem, zo dik als een tuinslang. Ankers en vissersnetten beschadigen ze soms. Omdat er veel kabels zijn, merk je daar meestal niets van. Voor schepen en afgelegen plekken zijn er wel satellieten.

## Reken de route na
Open een opdrachtvenster en typ `tracert` (Windows) of `traceroute` (Mac, Linux) met een website erachter. Elke regel is een router. Schrijf op hoeveel er zijn en bij welke stap de tijd ineens omhoogspringt. Daar steekt je pakket misschien wel een zee over. Mag het niet op de schoolcomputer? Probeer het thuis.
