## Hvem ser hva?
Python leter etter et navn i denne rekkefølgen: lokalt, omsluttende funksjon, globalt, innebygd. Første treff vinner.
```py
rate = 0.25
def med_mva(p):
    return p * (1 + rate)
def feil(p):
    rate = 0.5
    return p * (1 + rate)
print(med_mva(100), feil(100), rate)
---
125.0 150.0 0.25
```
`feil` laget sin *egen* rate. Den globale er urørt.
## Bivirkninger
En **ren** funksjon gir alltid samme svar for samme inndata og endrer ingenting utenfor. Den er lett å teste og trygg å kjøre parallelt.
```py
def legg_til(x, liste=[]):
    liste.append(x)
    return liste
print(legg_til(1), legg_til(2))
---
[1, 2] [1, 2]
```
Overrasket? Standardverdien lages *én* gang. Skriv `liste=None`, og lag ny inni. Lister som sendes inn, kan også endres av funksjonen, for begge navnene peker på samme objekt.
| Type | Endres på utsiden? |
| int, float, str, tuple | nei |
| list, dict, objekt | ja, hvis innholdet endres |
## Funksjoner som verdier
```py
def deriver(f, h=1e-6):
    return lambda x: (f(x + h) - f(x - h)) / (2 * h)
g = deriver(lambda x: x ** 3)
print(round(g(2), 4))
---
12.0
```
`deriver` tar en funksjon og *returnerer* en funksjon. Den indre husker f og h selv etter at den ytre er ferdig. Det kalles en **lukking**, og er nyttig når samme simulering skal kjøres med ulike modeller.
## Kontrakt og test
```py
def snitt(tall):
    """Gjennomsnitt av en ikke-tom liste."""
    assert len(tall) > 0, "tom liste"
    return sum(tall) / len(tall)
assert snitt([2, 4]) == 3
print("ok")
---
ok
```
Skriv testen *før* funksjonen av og til. Da må du bestemme hva den egentlig skal gjøre.
## Moduler
Legg modellen i én fil, plottingen i en annen. `if __name__ == "__main__":` gjør at testkoden ikke kjører når fila importeres.
## Bytt motor uten å røre resten
Skriv `simuler(kraft, x0, v0, dt)` der `kraft` er en funksjon. Kjør med fritt fall, fall med luftmotstand og fjær, uten å endre én linje i `simuler`. Vis at energien er bevart der den skal. Hvor lite kode trengs for å legge til en fjerde kraft?
