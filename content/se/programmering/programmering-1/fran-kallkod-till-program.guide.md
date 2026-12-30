## Receptet på ett språk kocken inte kan
Processorn förstår bara tal. Du skriver ord som while och print. Någon måste översätta, och det går att göra på två sätt: hela boken i förväg, eller en mening i taget medan maten lagas.

| | Kompilator | Tolk |
| när översätts det? | före körningen | under körningen |
| fart | snabbt program | långsammare |
| syntaxfel | hittas innan något körs | hittas när filen läses in |
| flytta till annan dator | kompilera om | samma källkod, annan tolk |

## Mellanvägen
!pic sed-kedja ka,by,vm,cp | Python och Java går via bytekod.
Python översätter först hela filen till bytekod, och sedan kör en virtuell maskin den. Mappen __pycache__ som ibland dyker upp innehåller just färdig bytekod, så att nästa start går fortare.

## Titta på bytekoden
Kör `import dis` och `dis.dis(funktion)` på en egen funktion. Du ser rader som LOAD_FAST och RETURN_VALUE. Precis hur de ser ut skiljer mellan Pythonversioner, men mönstret är detsamma: hämta värden, räkna, lägg tillbaka.

## Tre fel, tre tillfällen
```py
kod = "for i in range(3) print(i)"
try:
    compile(kod, "test", "exec")
except SyntaxError:
    print("stoppas före körning")
---
stoppas före körning
```
Kolon saknas, alltså går koden inte att översätta. Division med noll syns däremot först när raden verkligen körs, och ett logiskt fel syns aldrig av sig självt.

::: Vad behövs på den andra datorn?
? Du skickar filen spel.py till en kompis som inte har Python installerat. Vad händer?
Filen är bara text.
Det finns ingen tolk som kan köra den.
= Inget. Kompisen måste installera Python, eller så packar du ihop programmet med tolken.
:::

## Körtidsmiljön
Till miljön hör tolken, standardbiblioteket, paket du installerat och delar av operativsystemet. ”Det fungerar på min dator” beror ofta på att miljöerna skiljer sig. Skriv därför upp vilken version du använder och vilka paket som krävs.

## Vad operativsystemet gör åt dig
Raden open("data.txt") låter enkel. Bakom den frågar programmet operativsystemet, som kontrollerar rättigheter, hittar filen på SSD:n och läser in den. Du slipper veta vilket märke disken har.

## Övning: följ en rad hela vägen
Skriv raden x = 3 + 4 på ett papper. Beskriv med pilar vad som händer från att du trycker på kör till att talet ligger i minnet. Använd orden källkod, bytekod, virtuell maskin, processor och minne.
