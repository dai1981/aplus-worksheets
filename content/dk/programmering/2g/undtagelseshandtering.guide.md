## Fire blokke
```py
def læs(tekst):
    try:
        n = int(tekst)
    except ValueError:
        return "ikke et tal"
    else:
        return n * 2
    finally:
        print("slut")

print(læs("21"))
print(læs("enogtyve"))
---
slut
42
slut
ikke et tal
```
`else` kører kun uden fejl, og `finally` kører *altid*, selv efter return. Den er til oprydning: luk filen, slip låsen.
## Fang smalt
`except:` uden navn fanger også din egen slåfejl og gør den usynlig. Skriv den type, du *forventer*, og hold try-blokken kort. Én linje er ofte nok.
| Fejl | Årsag |
| ValueError | rigtig type, umulig værdi |
| TypeError | forkert type |
| KeyError | nøglen mangler |
| IndexError | uden for listen |
| FileNotFoundError | forkert sti |
## Spørg først eller prøv først?
I Python er det normalt at *prøve* og fange. Men er fejlen almindelig, som en bruger, der taster forkert, er en venlig `if` tydeligere. En fejlbesked til brugeren skal sige, hvad der er galt, og hvad man kan gøre. »Error 0x80« siger intet.
## Læs en traceback
Begynd *nederst*: typen og beskeden. Gå så op, til du finder den første linje i **din egen** kode. Fejlen er dér eller lige før.
## Sæt stoppunkt
En debugger lader dig gå linje for linje og se alle variable. Skriv ned, hvad du *tror*, værdien er, før du kigger. Afviger det, har du fundet stedet.
## Tre slags kvalitet
**Test** viser, at noget virker i de tilfælde, du prøver. **Undtagelser** hjælper i dem, du ikke styrer: nettet falder ud, filen er væk, brugeren skriver »syv«. **Logning** fortæller dig bagefter, hvad der skete. Et program til en rigtig kunde har brug for alle tre. Skriv en liste over fem ting, der kan gå galt i dit projekt, og sæt ét af de tre ord ved hver.
## raise
Din egen funktion må gerne sige fra: `raise ValueError("alder kan ikke være negativ")`. Det er bedre at stoppe tidligt end at sende noget vrøvl videre. Skriv en test, der kontrollerer, at den *faktisk* siger fra.
