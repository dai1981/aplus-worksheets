## Ritningen och husen
Av en ritning kan man bygga hundra hus. De ser likadana ut i planen men har olika färg och olika familjer. Klassen är ritningen, objekten är husen.
```py
class Kajak:
    def __init__(self, namn, platser):
        self.namn = namn
        self.platser = platser
        self.uthyrd = False

    def hyr(self):
        if self.uthyrd:
            return self.namn + " är redan ute"
        self.uthyrd = True
        return self.namn + " är din"

a = Kajak("Tärnan", 1)
b = Kajak("Ejdern", 2)
print(a.hyr())
print(a.hyr())
print(b.uthyrd)
---
Tärnan är din
Tärnan är redan ute
False
```
Att a hyrs ut påverkar inte b. Varje objekt har sina egna attribut.

## Vad är self?
Anropet a.hyr() betyder ungefär Kajak.hyr(a). Python stoppar in objektet först, och i metoden heter det self. Glömmer du self i parameterlistan får du felet att metoden tar 0 argument men fick 1.

::: Var är felet?
? I __init__ står namn = namn. Vad händer vid print(a.namn)?
Raden ändrar bara den lokala parametern.
Inget attribut skapas i objektet.
= AttributeError. Det ska stå self.namn = namn.
:::

## Klassdiagram
!pic sed-klasser su,at,me | Rutan har tre fack: namn, attribut och metoder.
Rita diagrammet före koden. Substantiv i uppgiften blir ofta klasser eller attribut, verb blir ofta metoder.

## Kapsla in
Ett underscore först i namnet, _saldo, betyder ”rör inte utifrån”. Python hindrar dig inte, men andra programmerare förstår. Låt i stället metoder ändra värdet och kontrollera att det är rimligt, så kan saldot aldrig bli negativt av misstag.

## Snyggare utskrift
Skriver du bara print(a) syns något i stil med ett klassnamn och en minnesadress. Med metoden __str__ bestämmer du själv vilken text objektet ska visa.

| Metod | Körs när |
| __init__ | objektet skapas |
| __str__ | objektet skrivs ut |
| __eq__ | två objekt jämförs med == |

## När är en klass överdriven?
Har du bara data utan beteende räcker det ofta med en ordbok eller en tupel. En klass lönar sig när data och regler hör ihop, eller när du behöver många likadana saker.

## Övning: tamagotchin
Skapa ett husdjur med hunger och humör. Metoderna mata och leka ändrar värdena, och en metod avgör om djuret mår bra. Skapa två djur och kontrollera att de lever helt skilda liv.
