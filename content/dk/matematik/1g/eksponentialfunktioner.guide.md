## Forskriften f(x) = b · aˣ
b er **begyndelsesværdien** f(0). a er **fremskrivningsfaktoren**, og r = a − 1 er **vækstraten**. Er a = 1,05, er r = 5 %. Når x vokser med 1, ganges y med a. Når x vokser med 10, ganges med a¹⁰.
| a | Udvikling |
| a > 1 | voksende |
| 0 < a < 1 | aftagende |
| a = 1 | konstant |
!fn -3 5 0 20 1 2 3*2^x 12*0.5^x 0,3 0,12 | Voksende med a = 2 og aftagende med a = 0,5. Ingen af dem rører x-aksen.
## Beviset for a
**Sætning.** Går grafen gennem (x₁, y₁) og (x₂, y₂), er a den (x₂ − x₁)’te rod af {y₂//y₁}.
**Bevis.** y₂ = b · a^(x₂) og y₁ = b · a^(x₁). Divider dem: b går ud, og {y₂//y₁} = a^(x₂ − x₁). Tag roden. ∎
Læg mærke til ligheden med det lineære bevis. *Subtraktion* er blevet til *division*.
::: Fra to punkter
? (1, 6) og (4, 48)
a³ = 48 : 6 = 8, så a = 2
b = 6 : 2¹ = 3
= f(x) = 3 · 2ˣ
:::
## Fordobling og halvering
**Fordoblingskonstanten** T₂ er den tid, det tager at blive dobbelt så stor. Den er den samme, uanset hvor du begynder. Halvering hver 3. time: 240 g bliver til 120, 60 og 30 g på 9 timer.
## Enkeltlogaritmisk papir
Tegner man eksponentiel vækst med logaritmisk y-akse, bliver grafen en *ret linje*. Derfor brugte man den slags under coronaepidemien: En knækket linje viste straks, at smitten ændrede sig.
## Uden hjælpemidler
f(x) = 1.800 · 0,5ˣ i x = 2: {1/4} af 1.800 er 450. Regn potensen først. 1.800 · 0,5 · 2 er en helt anden opgave.
## Er væksten eksponentiel?
Lav en tabel med lige store skridt i x, og divider hver y-værdi med den foregående. Er *forholdet* næsten det samme, passer modellen.
## Tolkning, der giver point
»a = 0,85 betyder, at bilens værdi falder med 15 % om året, og b = 200.000 er prisen fra ny.« Nævn tal, enhed og sammenhæng. Skriv også, hvornår modellen ikke holder: En bil bliver ikke 0,3 kr. værd efter 80 år. Den bliver skrot eller veteranbil.
