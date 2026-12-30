## Bankomaten har ett humör
Den gör olika saker när du trycker på 1 beroende på var i samtalet ni är: en siffra i koden, eller ett val i menyn. Programmet måste alltså minnas sitt tillstånd. Rita tillstånden först, så skriver sig koden nästan själv.

!net Väntar=60,40 Kod=190,40 Meny=320,40 Spärrad=190,130 Väntar>Kod Kod>Meny Kod>Spärrad 370x170 | Kortet in, rätt kod, eller tre fel.

| Tillstånd | Händelse | Nytt tillstånd |
| väntar | kort in | kod |
| kod | rätt | meny |
| kod | tredje felet | spärrad |
| meny | avbryt | väntar |
En tom ruta i tabellen är en fråga du har glömt ställa.

## Tillståndet i kod
```py
regler = {("väntar", "kort"): "kod",
          ("kod", "rätt"): "meny",
          ("meny", "avbryt"): "väntar"}

def steg(nu, handelse):
    return regler.get((nu, handelse), nu)

nu = "väntar"
for h in ["avbryt", "kort", "rätt", "avbryt"]:
    nu = steg(nu, h)
    print(nu, end=" ")
print()
---
väntar kod meny väntar 
```
Okända händelser ignoreras, eftersom get då lämnar kvar det gamla tillståndet.

## Skilj på tre roller
Modellen håller data och regler, vyn visar och kontrollern tar emot händelser. Då kan du testa reglerna utan att öppna ett enda fönster, och byta utseende utan att röra räkningen.

## Lambda när knappen behöver ett värde
Skriver du command=valj(3) körs valj direkt. Skriv command=lambda: valj(3). Skapar du knappar i en loop måste du dessutom låsa värdet: lambda i=i: valj(i), annars får alla knappar det sista talet.

::: Vad händer?
? Tre knappar skapas i for i in range(3) med command=lambda: print(i). Vad skriver den första knappen ut?
Funktionen läser i först när man klickar.
Då är loopen klar och i är 2.
= 2, precis som de andra två.
:::

## Tillgängligt från början
Offentliga webbplatser i Sverige måste enligt lag gå att använda även med skärmläsare och tangentbord, och sedan 2025 gäller liknande krav för många tjänster som säljs till konsumenter. Text på knappar, tillräcklig kontrast och tydligt fokus kostar nästan ingenting om de finns med från första skissen.

## Säg vad som gick fel och vad man gör nu
”Fel 0x43” hjälper ingen. ”Datumet ska skrivas som 2027-03-14” gör det. Lägg meddelandet bredvid fältet och låt det användaren redan har skrivit stå kvar.

## Övning: mikrovågsugnen
Rita ett tillståndsdiagram med tillstånden tom, tid inställd, kör och pausad. Glöm inte att luckan kan öppnas när som helst. Låt någon annan leta efter en händelse du inte har tänkt på.
