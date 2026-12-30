## ”Hej hej hej hej hej”
Skriv i stället ”hej, 5 gånger”. Budskapet är exakt detsamma men kortare. All komprimering letar efter sådant som upprepas eller som ingen märker om det försvinner.

## Prova RLE på en flagga
!pixel BBYBBB BBYBBB YYYYYY BBYBBB BBYBBB | Sex pixlar bred och fem hög.
Översta raden blir 2B 1Y 3B. Mittraden blir 6Y. Sex tecken i rad krymper till ett par, men raden med bara ett gult streck vinner inte lika mycket.

::: När blir RLE längre?
? Raden är B Y B Y B Y. Hur skrivs den, och blev den kortare?
1B 1Y 1B 1Y 1B 1Y
Sex tecken blev tolv.
= Nej, den blev dubbelt så lång. RLE passar bara när lika värden ligger intill varandra.
:::

## Med eller utan förlust
| Fråga | Förlustfri | Förstörande |
| går originalet att få tillbaka? | ja, bit för bit | nej |
| typiska format | PNG, ZIP, FLAC | JPEG, MP3 |
| passar till | text, program, skärmbilder | foton, musik, film |
Ett program där en enda bit saknas startar inte. Ett foto där en skugga ändrats lite märker ingen.

## Kopian av kopian
Spara ett JPEG-foto, ändra det och spara igen, tjugo gånger. Varje gång slängs lite mer bort. Till slut syns rutor kring kanterna. Behåll därför originalet och gör kopior av det, inte av den förra kopian.

## Hur stor är bilden innan den packas?
::: Affischen
? 1 200 gånger 800 pixlar, 24 bitar per pixel.
1 200 · 800 = 960 000 pixlar
24 bitar är 3 byte.
960 000 · 3 = 2 880 000 byte
= 2,88 MB. Som JPEG kan den bli en bråkdel av det.
:::

## Pixlar eller linjer?
!pic sed-vektor | När stjärnan förstoras syns skillnaden.
En logga som ska sitta både på en penna och på en husvägg bör vara en vektorbild. Ett foto av en skog går knappt att beskriva med linjer och sparas som raster.

## Det som följer med bilden
Metadata är uppgifter om filen: datum, kameramodell och ibland exakt plats. Stäng av platsen i kameran om du inte vill att en bild från ditt rum ska avslöja var du bor.

## Tävling i att packa
Rita ett motiv på rutat papper, åtta gånger åtta rutor. Skriv RLE-koden för varje rad. Vem i gruppen gör den kortaste koden som ändå föreställer något?
