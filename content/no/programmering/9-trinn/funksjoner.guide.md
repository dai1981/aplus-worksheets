## Lær datamaskinen et nytt ord
`print` og `len` er ord noen har laget. Med `def` lager du dine egne. Kokeboka skriver «kok poteter» uten å forklare hver gang hvordan det gjøres.
```py
def pris(antall, medlem):
    sum = antall * 120
    if medlem:
        sum = sum * 0.8
    return sum

print(pris(3, False))
print(pris(3, True))
---
360
288.0
```
**Parameter** er navnet i definisjonen (antall). **Argument** er verdien du sender (3).
## return eller print?
| | return | print |
| hvem får svaret? | programmet | mennesket |
| kan regnes videre med? | ja | nei |
| avslutter funksjonen? | ja | nei |
```py
def dobbel(x):
    print(x * 2)

y = dobbel(4)
print(y)
---
8
None
```
Funksjonen viste 8, men ga *ingenting* tilbake. Den feilen har alle gjort.
## Kode etter return kjører aldri
Så snart return er nådd, er funksjonen ferdig. Det kan brukes smart: Sjekk ugyldige verdier øverst, og gå ut med en gang.
## Én jobb per funksjon
Klarer du ikke å gi den et navn uten «og», bør den deles. `les_og_regn_og_skriv` er tre funksjoner. Da kan hver testes for seg, og fire elever kan jobbe med hver sin.
## Bibliotek
`import math` gir math.pi og math.sqrt. `import random` gir tilfeldige tall. Noen andre har testet dem i tjue år, så ikke lag dem på nytt.
Kopierer du kode fra nettet, sjekk lisensen, forstå den og oppgi hvor den er fra.
## Funksjon i funksjon
f(g(2)) regnes *innenfra*. Er g(x) = x + 3 og f(x) = 10x, blir det f(5) = 50. Bytt rekkefølge, og du får 23.
## Verktøykasse for hverdagen
Lag en fil med fem funksjoner du faktisk har bruk for: km/t til m/s, karaktersnitt, dager til ferien, prisen per kilo, tilfeldig navn fra klasselista. Skriv én linje over hver som forklarer hva den gjør. Bytt fil med en annen. Kan hen bruke dem *uten* å lese koden inni?
