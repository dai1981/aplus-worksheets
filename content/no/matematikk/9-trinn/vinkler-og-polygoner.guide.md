## Parallelle linjer
Når ei linje krysser to parallelle, er **samsvarende** vinkler like. Vinklene på hver sin side av tverrlinja, inne mellom de parallelle, er også like. De kalles *alternerende*.
!geo A=0,0 B=8,0 C=0,3 D=8,3 P=1,-0.8 Q=5,3.8 AB CD PQ | Fire vinkler i hvert kryss, men bare to størrelser.
Regelen går begge veier: Snekkeren kontrollerer at to bord er parallelle ved å måle samme vinkel to steder.
## Vinkelsum i mangekanter
Del figuren i trekanter fra ett hjørne. n hjørner gir n − 2 trekanter.
| Mangekant | Sum | Regulær: hver vinkel |
| femkant | 540° | 108° |
| sekskant | 720° | 120° |
| tikant | 1440° | 144° |
| tolvkant | 1800° | 150° |
## Ytre vinkler
Gå rundt figuren. I hvert hjørne dreier du litt, og når du er tilbake, har du snudd 360° i alt. Derfor er summen av de ytre vinklene *alltid* 360°. I en regulær n-kant er hver av dem 360° : n.
Hvor mange kanter har figuren når hver indre vinkel er 156°? Ytre: 24°. 360 : 24 = 15.
::: Trekant på en trekant
? I trekant ABC er AB = AC, og vinkel A er 40°. D ligger på AC slik at BD halverer vinkel B. Finn vinkel BDC.
Vinkel B og C er 70° hver
Halve B er 35°
180° − 35° − 70°
= 75°
:::
## Program for mangekanter
```
n = 9
for i i range(n)
  gå fram 50
  snu 360 / n
```
Skriver du 180 − 360 / n i stedet, tegner skilpadda en stjerne eller går seg vill.
## Thales’ setning
Tegn en sirkel med diameter AB. Velg et hvilket som helst punkt C på sirkelen. Vinkel C er alltid 90°. Forklar det med to likebeinte trekanter: De har radien som bein.
## Fliser uten hull
Rundt hvert hjørne må vinklene bli 360°. Hvilke *kombinasjoner* av regulære mangekanter går? Eksempel: trekant, trekant, firkant, trekant, firkant. Finn minst fem, klipp dem ut, og legg et mønster. Hvor i byen din finnes slike gulv?
