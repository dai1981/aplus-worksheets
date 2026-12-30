## Et tre som vokser nedover
Roten er øverst, bladene nederst. Hver node har *én* forelder. Det finnes nøyaktig én vei mellom to noder og ingen ringer.
!tree 50(30(20,40),70(60,80)) | Mindre til venstre, større til høyre, i hver eneste node.
Leter du etter 60: 60 er større enn 50, gå høyre. Mindre enn 70, gå venstre. Funnet på tre skritt.
## Rekkefølgen avgjør formen
Settes 50, 30, 70, 20, 40, 60, 80 inn, blir treet pent. Settes 20, 30, 40, 50 … inn *sortert*, blir det en lang tråd til høyre, og søket er like tregt som i en liste. Ekte databaser retter opp treet underveis.
## Tre måter å gå gjennom
| Rekkefølge | Når besøkes noden? | Resultat i treet over |
| preorder | først | 50 30 20 40 70 60 80 |
| inorder | i midten | 20 30 40 50 60 70 80 |
| postorder | sist | 20 40 30 60 80 70 50 |
Inorder gir *alltid* sortert rekkefølge i et søketre. Postorder brukes når du sletter mapper: Innholdet må bort før mappa.
```py
tre = (50, (30, None, None), (70, (60, None, None), None))
def inorder(n):
    if n is None:
        return []
    return inorder(n[1]) + [n[0]] + inorder(n[2])
print(inorder(tre))
---
[30, 50, 60, 70]
```
## Trær rundt deg
Slektstre, mapper, HTML-siden du leser og en bestemmelsesnøkkel for fugler. Et tre med høyde 20 kan ha over en million noder, men du trenger bare 20 spørsmål. Leken «tjue spørsmål» virker av den grunn.
## Tre eller graf?
Alle trær er grafer, men ikke omvendt. Kommer det en ring, er det ikke lenger et tre. Et T-merket stinett med rundturer er en graf.
!pic nod-hytter | Hytter er noder og stier kanter. Tallene kan være timer.
Et **spenntre** beholder akkurat nok kanter til at alt henger sammen. Med 8 hytter trengs 7 stier.
## Et dyr i hodet
Lag spillet der datamaskinen gjetter dyr med ja/nei-spørsmål i et tre. Når den tar feil, skal den spørre brukeren om et nytt spørsmål og legge til en gren. Etter ti runder med klassen, hvor godt er det blitt? Hvilke spørsmål deler dyrene best i to?
