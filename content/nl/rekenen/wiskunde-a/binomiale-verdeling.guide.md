## Vier keer schieten
Een basketballer scoort 70% van zijn vrije worpen. Hij gooit er vier. Hoe groot is de kans op precies drie treffers? Raak-raak-raak-mis heeft kans 0,7³ · 0,3. Maar het missen kan ook bij de eerste, tweede of derde worp. Dat zijn 4 volgordes, dus 4 · 0,7³ · 0,3 = **0,4116**.

!pic nl_binom | Een binomiale verdeling: elke staaf is de kans op dat aantal successen.

## Mag je binomiaal rekenen?
Controleer vier dingen en schrijf ze op.

1. Vast aantal herhalingen n.
2. Alleen succes of mislukking.
3. Steeds dezelfde kans p.
4. De herhalingen beïnvloeden elkaar niet.

Trek je 5 leerlingen uit een klas van 25, dan klopt nummer 3 niet. Trek je er 5 uit heel Nederland, dan is het verschil verwaarloosbaar en mag het wel.

## Van woorden naar de rekenmachine
| In de tekst | Bedoeld | Intoetsen |
| precies 4 | P(X = 4) | pdf |
| hoogstens 4 | P(X ≤ 4) | cdf |
| minder dan 4 | P(X ≤ 3) | cdf |
| minstens 4 | 1 − P(X ≤ 3) | 1 − cdf |
| meer dan 4 | 1 − P(X ≤ 4) | 1 − cdf |

Schrijf bij twijfel de getallen uit: minstens 4 is 4, 5, 6, … Wat gooi je weg? 0 tot en met 3. Dan weet je welke grens je nodig hebt.

## Wat verwacht je?
::: Overboeken
? Een vliegtuig heeft 180 stoelen. Van de reizigers komt 5% niet opdagen. Er zijn 186 tickets verkocht. Hoe groot is de kans dat er te veel mensen komen?
X = aantal dat komt, n = 186 en p = 0,95. Verwacht: 176,7.
P(X > 180) = 1 − P(X ≤ 180)
= Ongeveer 0,09
:::

De standaardafwijking is √(186 · 0,95 · 0,05) ≈ 2,97. Het aantal 181 ligt dus ruim één standaardafwijking boven de verwachting. Een kans van rond de 10% past daarbij.

## Toetsen van een bewering (vwo)
Een fabrikant zegt dat hoogstens 2% van de lampen kapot is. In een steekproef van 200 vind je er 9. Neem aan dat p = 0,02 klopt. Dan is P(X ≥ 9) ≈ 0,02. Dat is kleiner dan een significantieniveau van 5%, dus je verwerpt de bewering. Je hebt dan niets **bewezen**: het blijft mogelijk dat je pech had.

## De knop die je niet mag vertrouwen
Schrijf bij rekenmachinewerk altijd op wat n, p en de grens zijn. Alleen “binomcdf(186;0,95;180)” zonder uitleg is te weinig, want de nakijker moet zien welk model je koos.

## Proefje: kun jij water proeven?
Laat iemand 12 bekertjes neerzetten, elk met kraanwater of flessenwater. Raad steeds wat het is. Wie gokt, heeft p = 0,5. Bereken vooraf vanaf hoeveel goede antwoorden je gelooft dat iemand het echt proeft (kans onder de 5%). Voer de proef uit bij vijf mensen en trek per persoon een conclusie.
