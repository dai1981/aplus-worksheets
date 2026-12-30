## Vad händer på en halv sekund?
!pic sed-resan mo,ca,se,dn | Från mobilen till servern och tillbaka.
Du trycker på en länk. Innan du hunnit blinka har mobilen frågat en DNS-server, paket har passerat ett tiotal routrar och kanske korsat Atlanten på havets botten, och svaret har pusslats ihop till en sida.

## Namn för människor, tal för maskiner
!pic sed-webbadress | Läs domännamnet från höger: landet eller typen sist, ägaren före.
Slutet .se förvaltas av Internetstiftelsen. Subdomäner står till vänster: bibliotek.exempel.se hör till exempel.se. Men exempel.se.vinst.net hör till vinst.net, och det är ett vanligt knep hos bedragare.

## Internet är inte webben
| | Internet | Webben |
| vad är det? | nätet av kablar, routrar och regler | sidor med länkar emellan |
| när kom det? | växte fram från 1969 | uppfanns 1989 av Tim Berners-Lee |
| andra tjänster | e-post, spel, samtal | |
Slutar webben fungera men spelet går bra är det alltså inte ”internet” som är nere.

## Varför klarar det ett avbrott?
!net A=40,90 B=130,30 C=130,150 D=240,30 E=240,150 F=330,90 A-B A-C B-D C-E D-F E-F B-E 370x180 | Klipps B–D finns andra vägar kvar till F.
Ingen router känner hela kartan. Varje router vet bara vilken granne som är ett bra nästa steg. Försvinner en förbindelse berättar grannarna det för varandra och trafiken hittar runt.

## Hur många adresser finns det?
::: IPv4 mot IPv6
? En IPv4-adress har 32 bitar. Ungefär hur många adresser blir det?
10 bitar ger ungefär tusen.
30 bitar ger ungefär tusen · tusen · tusen, en miljard.
2 bitar till ger fyra gånger så många.
= Drygt fyra miljarder, färre än antalet människor. IPv6 har 128 bitar och räcker till allt.
:::

## Ljusets hastighet sätter gränsen
I en optisk fiber går ljuset ungefär 200 000 kilometer i sekunden. Till en server 6 000 kilometer bort tar det minst 60 millisekunder fram och tillbaka. Därför placerar stora tjänster kopior av sina filmer nära dig.

## Spåra en väg
Öppna kommandotolken på en dator och skriv tracert skolverket.se (på Mac och Linux: traceroute). Varje rad är en router. Hur många hopp blev det? Prova en webbplats i en annan världsdel och jämför tiderna.
