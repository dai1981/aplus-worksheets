## Sju testvärden som räcker
En funktion ska godkänna 1 till 10. Du kan prova alla heltal, eller tänka efter. Värdena faller i tre grupper: för små, giltiga, för stora. Prova ett ur varje grupp och sedan båda sidor om varje gräns.

| Grupp | Testvärden |
| för litet | −5 |
| gränsen nere | 0 och 1 |
| giltigt | 6 |
| gränsen uppe | 10 och 11 |
| för stort | 99 |
De flesta fel är av sorten < i stället för <=, och då är det bara gränsvärdena som avslöjar något.

## Enhetstest med assert
```py
def porto(gram):
    if gram <= 0:
        raise ValueError("vikt saknas")
    if gram <= 50:
        return 22
    return 44

assert porto(50) == 22
assert porto(51) == 44
try:
    porto(0)
except ValueError:
    print("alla tester klara")
---
alla tester klara
```
Priserna är påhittade. Ett test som aldrig kan misslyckas är värdelöst, så förstör funktionen med flit en gång och se att testet larmar.

::: Täcker testerna allt?
? if a: x, else: y följt av if b: z. Hur många tester behövs för att varje gren ska köras minst en gång?
Test 1: a sant, b sant.
Test 2: a falskt, b falskt.
= Två. Vill du ha alla kombinationer behövs fyra.
:::

## Kör om allt efter varje ändring
Regressionstest låter tråkigt men räddar projekt: det som fungerade i går ska fungera i dag. Därför automatiserar man. När en bugg hittas skriver man först ett test som visar den, sedan rättar man koden.

## Git: sparpunkter i spelet
!pic sed-git ma,ca,me | Prova något nytt i en gren medan huvudgrenen alltid fungerar.
```text
git switch -c rabatt
git add kassa.py
git commit -m "Lägg till studentrabatt"
git switch main
git merge rabatt
```
Skriv i meddelandet varför, inte bara vad. ”Fixade grejer” hjälper ingen om ett halvår.

## När två ändrar samma rad
Git kan inte veta vem som har rätt och markerar båda versionerna i filen. Läs, välj eller kombinera, ta bort markeringarna, kör testerna och gör en ny commit. Små grenar som lever kort ger få konflikter.

## Vad hör inte hemma i Git?
Lösenord, nycklar till tjänster och personuppgifter. Historiken finns kvar även om du raderar filen i nästa commit. Lägg sådant i en fil som räknas upp i .gitignore från början.

## Övning: förstör och laga
Låt en kompis smyga in ett fel i ditt program i en egen gren. Hitta det med tester, inte genom att läsa ändringen. Använd sedan git diff för att se om du hade rätt.
