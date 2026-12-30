## Alla utfall med två tärningar
En röd och en blå tärning ger 6 × 6 = 36 utfall. Men summorna är inte lika troliga.
|Summa|Antal sätt|Sannolikhet|
|2|1|{1/36}|
|5|4|{4/36}|
|7|6|{6/36} = {1/6}|
|11|2|{2/36}|

Sju är vanligast, för varje tal på den röda har precis en kompis på den blå.

!cells 1 2 3 4 5 6* 5 4 3 2 1 noidx | Antal sätt att få summorna 2 till 12.
## Tänk tvärtom
Hur stor är chansen att få **minst en** sexa med två tärningar? Räkna först utan sexa: 5 × 5 = 25 av 36. Då är resten 11 av 36. Mindre än en tredjedel, även om det känns mer.
## Väntat antal
Sannolikhet gånger antal försök. En lott vinner med 5 % chans. Köper 400 personer varsin lott väntar man sig 20 vinster. Det kan bli 14 eller 27. ”Väntat” är ett genomsnitt över många gånger.
## Lönar det sig?
::: Spelet på marknaden
? Betala 10 kr och slå en tärning. En sexa ger 40 kr. Vad händer på 60 spel?
Du betalar 600 kr. Ungefär 10 sexor ger 400 kr.
= Du förlorar omkring 200 kr
:::

Den som ordnar spelet har räknat i förväg. Det gäller alla kasinon och lotterier.
## Med eller utan återläggning
I påsen finns 3 röda och 2 blå. Drar du en röd och behåller den är det 2 röda av 4 kvar. Sannolikheten ändras från {3/5} till {1/2}. Lägger du tillbaka är allt som förut.
## Simulera på datorn
```
upprepa 1000 gånger
  om slumptal 1 till 6 = 6
    ändra sexor med 1
säg sexor
```
Kör programmet flera gånger. Du får kanske 158, 171, 166. Ju fler slag, desto närmare en sjättedel kommer andelen.
## Risk i vardagen
Hjälm tar inte bort risken för olycka, men minskar risken för skada. Försäkringsbolag och läkare arbetar med sådana andelar. Att något är osannolikt betyder inte att det är omöjligt.
## Eget lyckohjul
Gör ett hjul med åtta lika delar. Bestäm vinsterna så att den som ordnar spelet går ungefär jämnt upp. Räkna i förväg och prova sedan med 40 snurr.
