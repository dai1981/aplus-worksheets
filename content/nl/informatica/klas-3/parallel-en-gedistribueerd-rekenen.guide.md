## Tachtig pannenkoeken
Voor een schoolkamp moeten tachtig pannenkoeken gebakken worden. Beslag maken duurt 10 minuten. Bakken kost 2 minuten per stuk. Met één pan ben je 170 minuten bezig. Met vier pannen gaat het bakken vier keer zo snel, maar het beslag niet.

| Pannen | Beslag | Bakken | Samen |
| 1 | 10 | 160 | 170 min |
| 2 | 10 | 80 | 90 min |
| 4 | 10 | 40 | 50 min |
| 8 | 10 | 20 | 30 min |

Van 1 naar 2 pannen win je 80 minuten, van 4 naar 8 nog maar 20. Zelfs met duizend pannen blijf je boven de 10 minuten.

## Kernen, processors, computers
- **Parallel**: meerdere kernen in één apparaat. Je telefoon heeft er vaak acht. Een videokaart heeft duizenden eenvoudige rekenkernen, ideaal voor pixels.
- **Gedistribueerd**: meerdere computers die via een netwerk samenwerken, zoals in een datacenter.

In het tweede geval kost praten tijd. Een taak die steeds moet overleggen, kan met meer computers zelfs trager worden.

## Versnelling uitrekenen
::: Hoeveel keer sneller?
? Een tekenfilm berekenen kost 20 s voorbereiding en 180 s aan beelden. Er zijn 6 kernen. Wat is de versnelling?
Met één kern: 20 + 180 = 200 s.
Met zes kernen: 20 + 180 : 6 = 20 + 30 = 50 s.
200 : 50 = 4.
= 4 keer sneller, en niet 6 keer.
:::

## Eerlijk verdelen is een puzzel
Vier taken duren 7, 5, 4 en 2 minuten. Er zijn twee kernen. Samen is het 18, dus beter dan 9 minuten kan nooit. Geef je kern 1 de taken 7 en 5, dan is hij pas na 12 minuten klaar, terwijl kern 2 staat te wachten. Met 7 + 2 en 5 + 4 zijn ze tegelijk klaar. Begin daarom met de grootste taak en geef de volgende steeds aan wie het minst heeft.

## Tegelijk aan hetzelfde kasboek
Twee kassa’s lezen allebei: er zijn nog 10 kaartjes. Beide verkopen er één en schrijven 9 op. Er zijn er twee verkocht, maar het boek zegt 9 in plaats van 8.
!flow A leest 10 ; B leest 10 ; A schrijft 9 ; B schrijft 9 | Eén verkocht kaartje is verdwenen uit het boek.

Dit heet een **race condition**. Oplossing: wie het boek pakt, zet er een slotje op tot hij klaar is. Dat maakt het weer iets langzamer.

## Reserve is geen verspilling
In een datacenter gaat elke dag wel iets stuk. Daarom staat elk bestand op meerdere schijven, liefst in verschillende gebouwen. Valt er een uit, dan merkt niemand het. Zulke **redundantie** kost ruimte en stroom. Datacenters gebruiken ook koelwater en grond, en daar wordt in Nederland flink over gediscussieerd: willen we dat, en waar dan?

## Klassenrekenwerk
Laat één leerling twintig sommen maken en meet de tijd. Verdeel daarna twintig andere sommen over vier leerlingen, waarbij iemand uitdeelt en aan het eind alles optelt. Hoeveel keer sneller ging het? Schrijf op welk deel niet te verdelen was.
