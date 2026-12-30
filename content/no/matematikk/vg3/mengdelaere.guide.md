## Språket all matematikk bygger på
En mengde er en samling der rekkefølge og gjentakelser ikke teller. &#123;1, 2, 3&#125; og &#123;3, 1, 2, 2&#125; er den samme.
| Symbol | Leses | Eksempel |
| ∈ | er element i | 3 ∈ ℕ |
| ⊂ | er delmengde av | ℕ ⊂ ℤ |
| ∪ | union, eller | alt som er i minst én |
| ∩ | snitt, og | alt som er i begge |
| ∖ | uten | i den første, ikke i den andre |
| ∅ | den tomme mengden | ingen elementer |
3 ∈ A handler om et *element*. &#123;3&#125; ⊂ A handler om en *mengde*. Skillet er viktig i program også: et tall mot en liste med ett tall.
## Tell uten å telle dobbelt
|A ∪ B| = |A| + |B| − |A ∩ B|. For tre mengder: Legg sammen de tre, trekk fra de tre parvise snittene, og *legg til* det felles for alle, for det ble trukket fra én gang for mye.
::: Fagvalget
? Av 90 elever tar 42 fysikk, 38 kjemi og 30 biologi. 15 tar fysikk og kjemi, 9 fysikk og biologi, 12 kjemi og biologi, og 4 tar alle tre. Hvor mange tar ingen?
42 + 38 + 30 = 110
110 − 15 − 9 − 12 + 4 = 78
= 12 elever
:::
Fyll ut venndiagrammet *innenfra*: Begynn med de 4 i midten.
## De Morgans lover
Komplementet til en union er snittet av komplementene: «Ikke (kaffe eller te)» betyr «ikke kaffe *og* ikke te». I programmering: `not (a or b)` er det samme som `not a and not b`.
## Hvor mange delmengder?
Hvert element er enten med eller ikke. n elementer gir 2ⁿ delmengder, den tomme og hele mengden medregnet. Med ti pålegg finnes 1 024 pizzaer.
## Ulike størrelser på uendelig
Det er like mange partall som hele tall, for du kan pare 1–2, 2–4, 3–6 … Men de reelle tallene kan ikke listes opp. Cantors diagonalbevis viser at det alltid mangler ett.
## Hotellet med uendelig mange rom
Hilberts hotell er fullt. Det kommer én ny gjest. Hva sier du til dem som allerede bor der? Så kommer en buss med uendelig mange. Og så uendelig mange slike busser. Finn en løsning for hver, og forklar hvorfor det ikke går når gjestene er alle reelle tall mellom 0 og 1.
