## Hva, eller hvor mye?
**Kvalitativ** analyse: Hva finnes? **Kvantitativ**: Hvor mye? Velg metode etter spørsmålet, mengden og prisen.
| Metode | Svarer på | Trenger |
| kolorimetri | hvor mye av et farget stoff | mikrogram |
| gasskromatografi | hva og hvor mye, flyktig | nanogram |
| HPLC | også ikke-flyktig | nanogram |
| MS | molar masse og biter | pikogram |
| IR | funksjonelle grupper | milligram |
| NMR | hele strukturen | milligram |
## Standardkurven
!fn 0 10 0 1 2 0.2 0.085*x .A,6,0.51 | Absorbans mot konsentrasjon i mg/L. Ukjent prøve med A = 0,51 gir 6,0 mg/L.
::: Jern i vann
? Prøven er fortynnet 5 ganger. Absorbansen er 0,34. Hvor mye jern var det i vannet?
0,34 : 0,085 = 4,0 mg/L
4,0 · 5
= 20 mg/L
:::
Beer–Lambert er en rett linje bare i lave konsentrasjoner. Ligger prøven over kurven: *fortynn*, ikke forleng linja.
Velg bølgelengden der stoffet absorberer **mest**. En blå løsning absorberer oransje.
## Kromatografi
Alt handler om hvor glad stoffet er i det som *står stille* mot det som *beveger seg*.
::: TLC
? Flekken flyttet seg 3,6 cm, fronten 6,0 cm.
3,6 : 6,0
= Rf = 0,60
:::
Upolart løsemiddel på polar plate: De upolare flekkene går lengst. Kjør alltid standard på samme plate.
I GC gir *tida* identiteten og *arealet* mengden.
## Les et massespekter
Toppen lengst til høyre er ofte molekylionet. Biter forteller om bygningen: 15 er CH₃, 29 er C₂H₅ eller CHO, 45 er COOH. Klor avslører seg med to topper i forholdet 3 : 1, to enheter fra hverandre.
## Presisjon og nøyaktighet
!draw 340 130 ; o 85 60 42 #fff K 2 ; o 85 60 22 #eef5fb K 2 ; o 108 36 4 #c23b3b ; o 113 41 4 #c23b3b ; o 106 43 4 #c23b3b ; o 255 60 42 #fff K 2 ; o 255 60 22 #eef5fb K 2 ; o 240 52 4 #c23b3b ; o 268 74 4 #c23b3b ; o 264 44 4 #c23b3b ; t 85 122 "presis, ikke nøyaktig" 13 ; t 255 122 "nøyaktig, ikke presis" 13 | Til venstre: systematisk feil. Til høyre: tilfeldig feil.
Flere målinger hjelper mot tilfeldige feil, *aldri* mot systematiske. En blindprøve og en sertifisert referanse avslører de siste.
## Virkelige laboratorier
Doping måles i pikogram ved et laboratorium i Oslo. Mattilsynet sjekker sprøytemiddelrester. Hver påstand trenger to uavhengige metoder. Tenk på hva et falskt positivt svar betyr for den som blir tatt.
## Koffein i energidrikk
Ekstraher koffein fra tre drikker, og kjør TLC mot ren standard. Lag så en standardkurve ved 274 nm hvis skolen har UV, ellers bruk rødfarge ved 500 nm. Sammenlikn med etiketten. Skriv rapporten med gjeldende siffer, usikkerhet og en vurdering av *selektivitet*: Kan noe annet i drikken absorbere det samme?
