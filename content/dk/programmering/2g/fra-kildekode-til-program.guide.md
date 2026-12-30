## Vejen fra tekst til strøm
!flow kildekode ; bytekode ; virtuel_maskine ; processor | Pythons vej. C springer de to midterste over.
| | Kompileret (C, Rust) | Fortolket (Python) |
| oversættes | før kørsel | undervejs |
| fart | høj | lavere |
| flytbar | ny fil pr. system | samme fil overalt |
| fejl findes | mange før start | først når linjen nås |
Den sidste række er vigtig: Et Python-program kan køre en time og *så* støde på en slåfejl i en gren, der sjældent bruges. Derfor tester man alle grene.
## Se bytekoden
```py norun
import dis
dis.dis("x = 2 + 3")
```
Du opdager, at 2 + 3 allerede er blevet til 5. Oversætteren regner det ud på forhånd.
## Tæl i 16
::: Fra binært til hexadecimalt
? 1011 0110
1011 er 11, altså B
0110 er 6
= B6
:::
::: Og tilbage til ti
? 2F
2 · 16 + 15
= 47
:::
Maskinkode og hukommelsesadresser vises sådan, fordi ét tegn præcis er fire bit.
## Hvorfor virker programmet ikke hos dig?
Forkert version, manglende bibliotek eller et andet styresystem. Et virtuelt miljø samler projektets egne biblioteker, og en liste (`requirements.txt`) fortæller andre, hvad der skal til. Skriv altid, hvordan programmet *startes*.
## Klient og server
Kører koden i browseren eller på serveren? Kode i browseren kan alle læse og ændre. Priser, adgangskoder og regler skal derfor kontrolleres på **serveren**. Det er kernestof i informatik, og det er en god ting at vise med en tegning til prøven.
## Åben kildekode
Linux og Python er åbne: Alle kan læse, rette og dele. Det giver mange øjne på fejlene, men er der kun én frivillig til at vedligeholde et bibliotek, hele verden bruger, er det også en risiko.
