## Värden som överlever natten
En variabel dör när programmet slutar. En fil ligger kvar. Använd alltid with, så stängs filen även om något går fel på vägen.
```py keep
with open("logg.csv", "w", encoding="utf-8") as f:
    f.write("tid;grader\n")
with open("logg.csv", "a", encoding="utf-8") as f:
    f.write("08:00;4,5\n")
    f.write("12:00;9,0\n")
with open("logg.csv", encoding="utf-8") as f:
    rader = f.read().splitlines()
print(len(rader), rader[1])
---
3 08:00;4,5
```
| Läge | Vad händer med gammalt innehåll? |
| r | läses, orört |
| w | raderas direkt |
| a | behålls, nytt läggs sist |
Ett w på fel ställe är ett dyrt tecken. Skriv encoding="utf-8", annars kan å, ä och ö förstöras på en annan dator.

## Semikolon i svenska CSV-filer
Eftersom decimaltecknet är komma används semikolon mellan fälten. Dela med split(";") och byt komma mot punkt innan du gör float. För riktiga filer finns modulen csv, som klarar citattecken också.

## När filen inte räcker
Tänk dig ett bibliotek där varje lån är en rad med elevens namn, klass och telefon. Byter Ebba nummer måste hundra rader ändras, och missar du en säger filen emot sig själv.
!pic sed-tabeller pk,fk,va | Uppgiften om eleven finns på ett enda ställe.

## Fråga på SQL
```sql
SELECT Elev.namn, Bok.titel
FROM Lan
JOIN Elev ON Lan.elev_id = Elev.id
JOIN Bok ON Lan.bok_id = Bok.id
WHERE Lan.inlamnad IS NULL
ORDER BY Elev.namn;
```
Läs den i ordningen FROM, JOIN, WHERE, SELECT, ORDER BY. Så arbetar databasen också.

::: Hur många rader?
? Lan har 40 rader, varav 12 inte är inlämnade. Hur många rader ger frågan ovan?
Varje lån hör till precis en elev och en bok.
Villkoret behåller 12 lån.
= 12. Samma elev kan stå flera gånger.
:::

## SQL-injektion
Klistrar du ihop frågan av text som användaren har skrivit kan någon skriva SQL i namnfältet. Använd alltid frågetecken som platshållare: `execute("SELECT * FROM Elev WHERE namn = ?", (namn,))`. Då behandlas texten som ett värde och aldrig som kod.

## Allt eller inget
En överföring består av två ändringar: minus på ett konto och plus på ett annat. Går strömmen mitt emellan får bara den ena inte ha skett. I en transaktion gäller båda eller ingen.

## Övning: ditt skivskåp
Rita tabeller för artister, album och låtar. Vilken är primärnyckel i varje, och var sitter de främmande nycklarna? Vad händer om en låt finns på två album? Då behövs en tabell till.
