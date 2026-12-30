## En dator gissar inte
Säger du ”gå dit” till en kompis kan hen gissa. En robot kan inte det. Den gör precis det du skriver, ett steg i taget.

!orterkarta 5x4 start:A1 mål:D3 A1>D1>D3 | Tre rutor åt höger och två uppåt.

Programmet blir: höger, höger, höger, upp, upp.
## Kortare med upprepning
Tre höger i rad är tråkigt att skriva. Skriv i stället ”upprepa 3 gånger: höger”. Det är lika många steg, men färre rader.
```
upprepa 3 gånger
  gå höger
upprepa 2 gånger
  gå upp
```
## Hitta buggen
Roboten hamnade en ruta för långt åt höger. Vilken rad är fel? Gå igenom programmet med fingret på kartan. Stanna där fingret lämnar rätt väg. Ett fel i ett program kallas **bugg**.
## Vänd är inte gå
Vissa robotar kan bara gå framåt. Då behövs ett kommando för att vända. ”Vänd höger” flyttar inte roboten. Den står kvar men tittar åt ett nytt håll.
|Kommando|Flyttar roboten?|Byter riktning?|
|framåt|ja|nej|
|vänd höger|nej|ja|
|vänd vänster|nej|ja|
## Vems höger?
När roboten går mot dig är dess höger din vänster. Ställ dig på samma sätt som roboten, eller vrid kartan. Då blir det lättare.
::: Tillbaka hem
? Vägen till mål var höger, höger, upp. Hur ser vägen hem ut?
Börja bakifrån och byt riktning.
= ner, vänster, vänster
:::
## Finns det en kortare väg?
Räkna stegen i två olika program till samma mål. Ofta blir de lika många. Det blir bara längre om du går förbi målet och tillbaka.
## Programmera en vuxen
Skriv ett program för att göra en smörgås. Låt någon följa det bokstavligt. ”Ta smöret” kan bli mycket roligt om du har glömt kniven.
