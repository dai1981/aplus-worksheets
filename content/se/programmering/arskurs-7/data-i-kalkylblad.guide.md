## Klassresan till Göteborg
Föräldrar frågar vad resan kostar per elev. Du kan räkna på papper, men i morgon ändras tågpriset och då får du börja om. I ett kalkylblad skriver du in det nya priset och alla summor rättas på en gång.

| | A | B |
| 1 | tåg | 5 200 |
| 2 | museum | 1 300 |
| 3 | lunch | 2 600 |
| 4 | totalt | =SUMMA(B1:B3) |
| 5 | per elev (26 st) | =B4/26 |

::: Vad visar B4 och B5?
? Använd talen i tabellen.
5 200 + 1 300 + 2 600 = 9 100
9 100 : 26 = 350
= B4 visar 9 100 och B5 visar 350 kronor.
:::

## Cellen, formeln och det du ser
!pic sed-kalkylblad bar,row,act | I cellen syns svaret. Formeln bakom visas i formelfältet.
Klicka på en cell med ett tal och titta i formelfältet. Står det en formel där ska du inte skriva över den med ett tal, för då slutar den räkna om.

## Kolon eller semikolon?
`B1:B3` är alla celler från B1 till och med B3. Med semikolon räknar du upp enstaka celler: `=SUMMA(B1;B3)` hoppar över museet. I svenska kalkylprogram är decimaltecknet ett komma, och därför skiljs delarna i en formel åt med semikolon.

## Frågor som tabellen kan svara på
- Vad var dyrast? `=MAX(B1:B3)`
- Vad blev det i genomsnitt? `=MEDEL(B1:B3)`
- Hur många poster kostar mer än 2 000? `=ANTAL.OM(B1:B3;">2000")`

## När det blir knas
Visar cellen formeln i stället för svaret saknas ofta likhetstecknet, eller så är cellen formaterad som text. Visar den #### är kolumnen för smal. Visar den ett orimligt tal har du kanske tagit med totalsumman i summan.

## Ord eller tal i kolumnen?
Färdsätt, namn och favoritglass är kategorier. Dem räknar man, men det finns inget medelvärde av ”choklad”. Skriv enheten i rubriken, inte i cellen: ”12 km” blir text medan 12 blir ett tal.

## Gör en egen budget
Välj något du sparar till. Gör tre rader med inkomster och tre med utgifter. Lägg in en formel som visar vad som blir kvar, och ändra sedan en enda siffra. Hur många celler ändrades av sig själva?
