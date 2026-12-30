## Abstrakt og konkret
En **stak** er et løfte: push og pop i samme ende. *Hvordan* løftet holdes, er en anden sag. Det kan være en liste eller en lænket liste. Skift indmaden ud, og resten af programmet mærker intet.
| Handling | Liste | Lænket liste |
| hent nr. i | straks | gå i skridt |
| sæt ind forrest | flyt alle | straks |
| sæt ind bagerst | næsten straks | straks med halepeger |
## En lænket liste
!flow 7 ; 3 ; 9 ; None | Hver node kender kun den næste.
Klip mellem 7 og 3, og peg 7 på en ny node, der peger på 3. To pile, uanset om listen har ti eller ti millioner elementer. *Rækkefølgen af de to skridt* er vigtig. Peger du 7 om først, har du tabt resten.
## Søgetræ i kode
```py
def indsæt(t, x):
    if t is None: return [x, None, None]
    i = 1 if x < t[0] else 2
    t[i] = indsæt(t[i], x)
    return t

def inorder(t):
    return [] if t is None else inorder(t[1]) + [t[0]] + inorder(t[2])

rod = None
for x in [5, 2, 8, 1, 6]: rod = indsæt(rod, x)
print(inorder(rod))
---
[1, 2, 5, 6, 8]
```
Inorder sorterer *gratis*. Et balanceret træ med en million nøgler har kun 20 niveauer.
## Hashtabellen bag ordbogen
Nøglen regnes om til et tal, og tallet peger på en plads. Får to nøgler samme plads, ligger de i en lille liste dér. Derfor kræver Python, at nøgler ikke kan ændres: Ændrede de sig, lå de på den forkerte plads.
## Vælg med begrundelse
Skriv, hvilke handlinger der sker *oftest*: slå op, sæt ind, fjern eller løb igennem. Vælg derefter. En billetkø skal kun have to ender. En ordbog med navne skal have hurtige opslag. En rangliste skal være sorteret hele tiden. Begrundelsen er mere værd end valget.
## Databasen bruger det hele
Et **indeks** i en database er et søgetræ. Uden indeks læses hver række. Med indeks er det få kig, men hver ny række skal også skrives ind i træet. Gratis er det altså ikke.
