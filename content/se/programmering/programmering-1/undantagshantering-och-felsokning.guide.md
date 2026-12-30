## Användaren skriver alltid något du inte tänkt på
Du frågar efter ålder. Någon svarar ”sjutton”. Utan skydd möts hen av en hög röd text på engelska. Med ett litet try blir det en vänlig fråga till.

!pic sed-tryexcept tr,ja,ex,fi | Tre vägar genom samma block.
```py
def las(text):
    try:
        alder = int(text)
    except ValueError:
        return "Skriv åldern med siffror."
    else:
        return "Nästa år fyller du " + str(alder + 1)

print(las("17"))
print(las("sjutton"))
---
Nästa år fyller du 18
Skriv åldern med siffror.
```

## Fånga smalt
except utan namn sväljer allt, även dina egna stavfel, och du kan leta i timmar. Fånga bara det undantag du väntar dig och ha så få rader som möjligt i try.

| Undantag | Vanlig orsak |
| ValueError | rätt typ men orimligt innehåll |
| TypeError | "3" + 4 |
| IndexError | en plats för långt |
| KeyError | nyckeln finns inte |
| ZeroDivisionError | tom lista vid medelvärde |
| FileNotFoundError | fel mapp eller filnamn |

## Kasta själv
Upptäcker en metod något orimligt kan den säga ifrån med raise ValueError("Beloppet måste vara positivt"). Felet syns då där det uppstod, inte tio rader senare där ett konstigt saldo skrivs ut.

::: Följ ordningen
? try öppnar en fil som saknas. Vilka block körs av except FileNotFoundError, else och finally?
Felet uppstår, så except körs.
else körs bara när allt gick bra.
finally körs alltid.
= except och sedan finally.
:::

## Avlusaren slår gissningar
Sätt en brytpunkt på raden före felet och kör. Programmet pausar och du ser alla variabler. Stega in i en funktion om du misstänker den, stega över om du litar på den. Skriv ner vad du tror att värdet ska vara innan du tittar, annars är det lätt att nicka åt vad som helst.

## Förebygg
- Kör programmet efter var femte rad du skriver.
- Testa tomt, noll, negativt och mycket stort.
- Förklara koden högt för någon, eller för en gummianka. Ofta hör du felet själv.

## Övning: stryktålig kalkylator
Skriv ett program som läser två tal och ett räknesätt och aldrig kraschar. Låt en kompis försöka förstöra det i två minuter. Skriv upp varje undantag som dök upp och hur du löste det.
