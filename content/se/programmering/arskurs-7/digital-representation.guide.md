## Runor och bitar
!pic sed-runor | Samma ord på två sätt. Den som inte har tabellen ser bara streck, eller bara nollor och ettor.
En kod är en överenskommelse. För tusen år sedan visste ristaren och läsaren vilket streck som stod för vilket ljud. I dag vet mobilen att 82 står för R. Bryts överenskommelsen blir texten obegriplig, och det är just det som har hänt när å, ä och ö visas som konstiga tecken.

## Räkna på lampor
Tänk dig fem lampor i rad. De är värda 16, 8, 4, 2 och 1. Tänd är 1, släckt är 0.
!bits 00010110 | 16 + 4 + 2 är tända.

::: Från tal till bitar
? Skriv 27 med ettor och nollor.
16 ryms: 27 − 16 = 11
8 ryms: 11 − 8 = 3
4 är för stort.
2 ryms: 3 − 2 = 1
1 ryms.
= 11011
:::

## Varför just åtta?
Åtta bitar ger 256 kombinationer. Det räcker till alla engelska bokstäver, stora och små, siffror och skiljetecken med god marginal. Det räcker däremot inte till alla världens tecken, så å tar två byte i den vanliga koden UTF-8 och en emoji tar ofta fyra.

## En bild är ett rutnät
!pixel 0110 1001 1111 1001 | Fyra gånger fyra pixlar, sexton bitar.
Med en bit per pixel finns bara två färger. Ett vanligt foto använder tre byte per pixel: en för rött, en för grönt och en för blått.

| Färg | R | G | B |
| svart | 0 | 0 | 0 |
| vitt | 255 | 255 | 255 |
| flaggans gula ungefär | 255 | 205 | 0 |

## Ljud i små bitar
Mikrofonen mäter hur hög ljudvågen är tiotusentals gånger i sekunden. Varje mätning blir ett tal. Fler mätningar ger bättre ljud men en större fil.

## Tre snubbeltrådar
- 10 läses ”ett noll” när det är binärt. Värdet är två.
- Med åtta bitar är det största talet 255, inte 256, eftersom nollan också är ett tal.
- Fler bitar ger inte större pixlar utan fler färger.

## Hemligt meddelande
Skriv ditt förnamn med koden A = 1, B = 2 och så vidare. Gör om varje tal till fem bitar och låt någon avkoda. Räcker fem bitar till hela det svenska alfabetet med 29 bokstäver?
