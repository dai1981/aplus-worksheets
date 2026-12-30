## Lita på mindre du
När du skriver en rekursiv funktion ska du inte följa hela kedjan i huvudet. Anta i stället att funktionen redan fungerar för ett mindre problem och fråga bara: vad gör jag med det svaret?

| Problem | Det mindre problemet | Vad jag gör med svaret |
| summan av en lista | summan av resten | adderar första elementet |
| vända på en text | vända på resten | lägger första tecknet sist |
| längden på en text | längden på resten | adderar 1 |

## Siffersumman
```py
def siffersumma(n):
    if n < 10:
        return n
    return n % 10 + siffersumma(n // 10)

print(siffersumma(472))
---
13
```
472 % 10 plockar ut 2 och 472 // 10 lämnar 47. När bara en siffra finns kvar är svaret siffran själv.

## Före eller efter anropet
```py
def f(n):
    if n == 0:
        return
    print(n, end=" ")
    f(n - 1)
    print(n, end=" ")

f(3)
print()
---
3 2 1 1 2 3 
```
Det som står före anropet sker på vägen ner, det som står efter sker på vägen upp. Den insikten löser de flesta uppgifter där du ska säga vad ett program skriver ut.

::: Spåra ett anrop
? g(a, b) returnerar a om b är 0, annars g(b, a % b). Vad är g(48, 18)?
g(48, 18) blir g(18, 12)
g(18, 12) blir g(12, 6)
g(12, 6) blir g(6, 0)
= 6, den största gemensamma delaren.
:::

## Samma arbete gång på gång
Den direkta Fibonacci-funktionen räknar ut samma tal tusentals gånger. Spara färdiga svar i en ordbok, så räknas varje tal bara en gång. Det kallas memoisering.
```py
minne = {}
def fib(n):
    if n <= 2:
        return 1
    if n not in minne:
        minne[n] = fib(n - 1) + fib(n - 2)
    return minne[n]

print(fib(50))
---
12586269025
```

## Minnet tar slut
Varje väntande anrop tar plats på anropsstacken. Python stoppar efter ungefär tusen nivåer med RecursionError. Får du det felet är det oftast basfallet som aldrig nås, inte gränsen som är för låg.

## Övning: palindrom
Skriv en rekursiv funktion som avgör om ett ord är ett palindrom, till exempel ”anna” eller ”kajak”. Vilka två basfall behövs? Skriv därefter samma funktion med en loop och jämför vilken som är lättast att förklara för någon annan.
