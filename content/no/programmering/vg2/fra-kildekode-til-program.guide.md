## Prosessoren kan ikke Python
Den kan flytte tall, legge sammen, sammenlikne og hoppe. Alt annet er oversettelse.
!flow kildekode ; bytekode ; virtuell_maskin ; maskinkode | Pythons vei. C går rett fra første til siste.
```py
def dobbel(x):
    return 2 * x
print(dobbel.__code__.co_consts[-1], dobbel.__code__.co_varnames)
---
2 ('x',)
```
Med `import dis; dis.dis(dobbel)` ser du instruksjonene Python egentlig utfører.
| | Kompilert (C, Rust) | Tolket (Python) |
| oppdager typefeil | før kjøring | når linja kjøres |
| fart | høy | 10–100 ganger langsommere i løkker |
| flyttbar | må bygges per system | samme fil overalt |
| tid fra idé til test | lengre | kort |
Java og C# er midt imellom, med **JIT**: De varmeste delene kompileres mens programmet kjører.
## Hvorfor NumPy er raskt
`a + b` på en million tall kjører *én* ferdig kompilert løkke i C. Python-løkka tolker hvert steg. Du får farten uten å forlate Python. Det er grunnen til at forskere bruker språket.
## Tall slik maskinen ser dem
Heksadesimalt pakker fire biter i ett tegn: 1011 0111 er B7.
::: Regn om
? Hva er 2F i titallsystemet, og hva er 200 i heksadesimalt?
2 · 16 + 15 = 47
200 : 16 = 12 rest 8, og 12 er C
= 47 og C8
:::
Fargekoder på nett, MAC-adresser og feilmeldinger er skrevet slik. Desimaltall lagres som fortegn, eksponent og brøkdel i 64 biter, med omtrent 16 sifres nøyaktighet.
## Fra tekst til tre
Kompilatoren deler teksten i ord, bygger et **syntakstre**, sjekker det og lager instruksjoner. En syntaksfeil er rett og slett en setning den ikke kan tegne tre av.
## Avhengigheter
Programmet ditt hviler på biblioteker, operativsystem og versjoner. Skriv dem i requirements.txt. «Det virker på min maskin» er ikke reproduserbar forskning. Åpen kildekode kan leses av alle, men lisensen sier hva du har lov til.
## Skriv din egen lille maskin
Lag en tolk i Python for fem instruksjoner: LAST, ADDER, TREKK, HOPP_NULL og SKRIV. Skriv et program for den som ganger to tall ved gjentatt addisjon. Tell instruksjonene. Hva mangler for å gjøre den *behagelig* å programmere, og hvilke av dem har Python lagt til for deg?
