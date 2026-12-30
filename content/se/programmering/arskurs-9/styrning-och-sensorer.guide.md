## Dörren som vet att du kommer
Vid mataffären glider dörren upp innan du hinner sträcka ut handen. En sensor ovanför har känt av rörelsen, ett litet program har bestämt sig och en motor har gjort jobbet. Mäta, bestämma, göra: samma tre steg i en hiss, en robotgräsklippare och ett växthus.

## En sommarstuga på distans
!pic sed-hus | Den som är hemma i stan ser i mobilen om det börjar bli för kallt.
| Mätning | Tröskelvärde | Åtgärd |
| 4 °C inne | under 5 °C | starta värmen |
| hög fukt | över 70 procent | kör fläkten |
| dörren öppen | när ingen är där | skicka larm |

## Loopen som aldrig tar slut
```blocks
forever
  set temperatur to sensor
  if temperatur < 5
    turn on värme
  else
    turn off värme
  wait 60 seconds
```
Utan pausen mäter programmet tusentals gånger i sekunden i onödan och tömmer batteriet.

## Två gränser i stället för en
Slår värmen på vid 5 och av vid 5 hackar den fram och tillbaka när temperaturen ligger precis där. Välj i stället på under 5 och av över 7. Avståndet emellan kallas hysteres och skonar utrustningen.

::: Slår den på eller av?
? På under 5, av över 7. Temperaturen är 6 och värmen är redan på.
6 är inte under 5, så inget nytt ”på”.
6 är inte över 7, så inget ”av”.
= Inget ändras. Värmen fortsätter vara på.
:::

## Mikrokontrollern
!pic sed-microbit | Knappar är indata och lysdioderna utdata. Stiften längst ner tar emot egna sensorer.
Kortet har inget vanligt operativsystem. Det kör ett enda program om och om igen från det att strömmen slås på.

## Sensorer har dåliga dagar
En termometer i solen visar solens värme, inte luftens. En avståndssensor missar mjuka gardiner. Ta därför flera mätningar och använd medianen, och bestäm vad som ska ske när ett värde är orimligt, till exempel −127 °C.

## Säkerheten hos saker på nätet
En kamera med lösenordet ”admin” är öppen för vem som helst. Byt lösenord direkt, installera uppdateringar och koppla bara upp det som verkligen har nytta av det.

## Skissa en uppfinning
Välj ett irriterande vardagsproblem, som torra krukväxter. Rita vilka sensorer och ställdon som behövs och skriv regeln med tröskelvärde. Vad är det värsta som kan hända om sensorn går sönder, och hur skyddar du dig?
