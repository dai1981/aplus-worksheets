## Tre ord som ofta blandas ihop
Tänk på en skidlift. **Spänningen** är hur hög backen är. **Strömmen** är hur många åkare som passerar varje sekund. **Resistansen** är hur trång pisten är.

| Storhet | Tecken | Enhet | Mätare kopplas |
| spänning | U | volt (V) | parallellt, över lampan |
| ström | I | ampere (A) | i serie, i kretsen |
| resistans | R | ohm (Ω) | på lös komponent utan spänning |

Kopplar du amperemetern parallellt blir det nästan kortslutning och säkringen i den går.

## Ohms lag åt tre håll
!triangel U R I

!fn 0 5 0 20 1 5 4*x@0:5 .A,2,8 | En resistor på 4 Ω. Vågrätt: ström i ampere. Lodrätt: spänning i volt.

Rak linje genom origo: strömmen och spänningen är proportionella. En glödlampa ger en böjd kurva, för när tråden blir het ökar resistansen.

::: Vilken resistor behövs?
? En lysdiod tål 0,02 A och behöver 2 V. Batteriet ger 9 V. Vilken resistans ska sitta i serie?
Resistorn får 9 − 2 = 7 V
R = U : I = 7 : 0,02 = 350
= Minst 350 Ω.
:::

## Serie och parallellt i siffror
| | Serie, 2 Ω och 4 Ω | Parallell, 2 Ω och 4 Ω |
| batteri 12 V | R = 6 Ω | varje gren får 12 V |
| ström | 2 A överallt | 6 A och 3 A, totalt 9 A |

Fler lampor parallellt drar alltså **mer** ström. Därför kan säkringen gå när mikro, ugn och vattenkokare är på samma ledning.

## Effekt och elräkning
P = U · I. En vattenkokare på 230 V och 8,7 A har ungefär 2 000 W.

Energin räknas i kilowattimmar: effekt i kW gånger tid i timmar. Tio minuter med kokaren blir 2 · {1/6} ≈ 0,33 kWh.

## Jordfelsbrytaren räddar liv
Brytaren jämför strömmen som går ut med den som kommer tillbaka. Fattas det lite, kanske för att den går genom en människa, bryter den på några hundradels sekunder. Testa den med knappen ett par gånger om året.

- Dra aldrig ut kontakten i sladden.
- Fast elinstallation får bara göras av en auktoriserad elektriker.
- Fåglar kan sitta på en ledning, för de rör bara en tråd.

## Klassiska misstag
- mA i stället för A. 20 mA är 0,020 A.
- "Spänningen går genom lampan." Spänning finns *över* något, ström går *genom*.
- "Strömmen tar slut i första lampan." I serie är den lika stor hela vägen.

## Jaga standby
Låna en elmätare. Mät teve, spelkonsol och laddare i viloläge. Räkna ut kostnaden för ett år med familjens elpris. Är det värt att skaffa ett grenuttag med knapp?
