## Un pozzo, un bastone, un genio
A mezzogiorno del 21 giugno, a Siene, il Sole arriva in fondo ai pozzi: è a picco. Ad Alessandria, più a nord, un bastone fa ombra e l’angolo è di 7,2°. **Eratostene**, nel III secolo a.C., capì che la causa era la curvatura della Terra.

!draw 330 170 ; f L "M20,165A200,200 0 0 1 310,165Z" ; c K 2 "M20,165A200,200 0 0 1 310,165" ; - 165,107 165,85 K 4 ; - 85,127 76,106 K 4 ; > 165,10 165,80 O ; > 76,10 76,100 O ; t 212 100 "Siene" 13 ; t 42 118 "Alessandria" 12 ; t 122 30 "raggi paralleli" 12 O ; ~ 85,127 120,210 K 1 | I raggi del Sole sono paralleli; i due bastoni no.

::: Il conto
? 7,2° è quale parte di 360°? Se la distanza tra le città è circa 800 km, quanto è lunga la circonferenza terrestre?
360 : 7,2 = 50
800 · 50 = 40 000
= 40 000 km. Il valore moderno è 40 008 km lungo un meridiano.
:::

## Non proprio una sfera
La rotazione gonfia l’equatore: raggio equatoriale 6378 km, polare 6357. La forma vera, con le sue piccole gobbe dovute alla massa delle rocce, si chiama **geoide**. In una palla da basket sarebbe una differenza di meno di un millimetro.

## Indirizzo di un punto
- **Latitudine**: distanza angolare dall’equatore, 0°–90° N o S.
- **Longitudine**: distanza angolare da Greenwich, 0°–180° E o O.

Roma è circa a 42° N, 12° E. Un grado di latitudine vale sempre circa 111 km; un grado di longitudine 111 km solo all’equatore, zero ai poli.

## Che ora è?
!cells noidx città: New_York Roma Tokyo / fuso: −5 +1 +9 / ora: 6:00 12:00 20:00 | In inverno, quando a Roma è mezzogiorno.

::: Un volo
? Parti da Roma alle 10:00 (UTC+1) e atterri a New York (UTC−5) dopo 9 ore. Che ora segna l’orologio dell’aeroporto?
All’arrivo a Roma sono le 19:00.
Differenza: 6 ore in meno a ovest.
19 − 6 = 13
= Le 13:00. Attraversando il 180° meridiano verso ovest, invece, si salta avanti di un giorno.
:::

## Le prove dei moti
**Rotazione.** Nel 1851 **Foucault** appese un pendolo di 67 metri al Panthéon di Parigi: il piano di oscillazione sembrava ruotare. In realtà girava il pavimento! Lo provano anche la deviazione dei venti (forza di Coriolis) e i corpi che cadono leggermente a est.

**Rivoluzione.** Le stelle vicine sembrano spostarsi a sei mesi di distanza (parallasse), e la loro luce arriva inclinata (aberrazione).

Il **giorno sidereo** dura 23 h 56 min; quello **solare** 24 h, perché mentre ruota la Terra avanza sull’orbita e deve girare un po’ di più per ritrovare il Sole.

## Stagioni: calcolare l’altezza del Sole
A mezzogiorno, per una latitudine φ dell’emisfero nord fuori dai tropici:

| Data | Altezza del Sole |
| equinozi | 90° − φ |
| solstizio di giugno | 90° − φ + 23,5° |
| solstizio di dicembre | 90° − φ − 23,5° |

Palermo (38° N) a giugno: 90 − 38 + 23,5 = 75,5°. Milano (45,5° N) a dicembre: 90 − 45,5 − 23,5 = 21°. Raggi più inclinati distribuiscono la stessa energia su più superficie.

## Moti lentissimi
L’asse oscilla come una trottola in 26 000 anni (**precessione**): un giorno la stella del nord sarà Vega. Insieme alle variazioni di inclinazione ed eccentricità, sono i cicli di **Milanković**, che regolano le glaciazioni.

## Falsi amici
- «Al Polo Nord d’estate fa buio.» C’è il Sole per sei mesi.
- «Al tropico il Sole è a picco tutto l’anno.» Solo un giorno; tra i due tropici, due volte.
- «Un anno bisestile ogni quattro, sempre.» Gli anni secolari lo sono solo se divisibili per 400: il 2000 sì, il 2100 no.

## Rifai Eratostene
Con una scuola gemellata più a nord o a sud, lo stesso giorno a mezzogiorno solare, misurate l’ombra di un’asta di un metro. L’angolo è quello la cui tangente vale ombra : asta. Cercate la distanza nord–sud sulla mappa e calcolate la circonferenza. Qual è il vostro errore relativo?
