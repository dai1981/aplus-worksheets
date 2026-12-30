## Räkna på något som inte har hänt
Hur många vargar finns det om tio år? Hur lång blir kön på konserten? Ingen kan prova på riktigt, men det går att räkna. En simulering är ett ”tänk om” som datorn genomför steg för steg.

## Från fråga till modell
!pic sed-simulering | Efter varje steg börjar nästa från det nya värdet.
Bestäm vad du vill veta, välj några få storheter och skriv en regel för hur de ändras. Allt annat hoppar du över, och du skriver upp vad du hoppade över.

## Kaffet som svalnar
Varje minut minskar skillnaden till rummets temperatur med en tiondel.
```py
kaffe = 80
rum = 20
for minut in range(1, 4):
    kaffe = kaffe - 0.1 * (kaffe - rum)
    print(minut, round(kaffe, 1))
---
1 74.0
2 68.6
3 63.7
```
Det svalnar snabbast i början. Stämmer det med dina egna erfarenheter? Mät med en termometer och jämför.

| Växer med | Exempel | Efter 1, 2 och 3 steg från 100 |
| lika mycket varje gång | 20 kronor i spargrisen | 120, 140, 160 |
| samma faktor varje gång | dubblering | 200, 400, 800 |

## Slumpen som medarbetare
Kastar du tio mynt kan det bli åtta krona. Kastar datorn en miljon hamnar det nära hälften. När utfallet beror på slump kör man därför modellen många gånger och tittar på hur svaren sprider sig, inte bara på ett svar.

::: En rimlighetskoll
? En modell säger att en fiskart fördubblas varje år. I dag finns 500. Hur många blir det efter 6 år?
2 upphöjt till 6 är 64.
500 · 64 = 32 000
= 32 000 fiskar. Kan sjön föda dem? Troligen inte, så modellen saknar en gräns.
:::

## Tre sorters fel
- Regeln är för enkel.
- Startvärdena är dåligt uppmätta.
- Tidsstegen är för långa, så att förändringar hoppas över.
Ett snyggt diagram säger ingenting om vilket av dem du har.

## Simulera bilkön
Lägg tjugo knappar i rad som bilar. Varje sekund får en bil flytta en ruta om rutan framför är tom. Låt den första bilen stå stilla i två sekunder. Hur långt bak märks stoppet? Skriv upp regeln och ändra en sak i taget.
