## Træet vokser nedad
I datalogi står roden øverst og bladene nederst.
!tree 8(3(1,6),10(9,14)) | Mindre til venstre, større til højre, ved *hver* node.
::: Find 6
? Begynd ved 8
6 er mindre: gå til 3
6 er større: gå til højre
= fundet efter 3 kig ud af 7 tal
:::
Hvert kig smider halvdelen væk, ligesom binær søgning. Men her kan du *også* sætte nye tal ind uden at flytte de andre.
## Når træet vælter
Sæt 1, 2, 3, 4, 5 ind i den rækkefølge. Hver ny går til højre, og træet bliver en lang pind. Så er det ikke hurtigere end en liste. Rækkefølgen betyder altså noget. Rigtige databaser retter træet op undervejs.
## Tre ture gennem parken
| Tur | Husk | I figuren |
| preorder | rod først | 8 3 1 6 10 9 14 |
| inorder | rod i midten | 1 3 6 8 9 10 14 |
| postorder | rod sidst | 1 6 3 9 14 10 8 |
Tegn en streg rundt om hele træet mod uret. Skriv tallet første gang, du passerer til venstre for det, og du får preorder. Under det giver inorder, og til højre giver postorder.
## Hvornår er en graf et træ?
Når den hænger sammen og ikke har ringe. Så har den altid *én kant mindre* end noder. Tæl figuren: 7 noder, 6 kanter.
## Træ eller graf?
| Situation | Model |
| mapper på computeren | træ |
| cykelruter i Aarhus | graf |
| turnering med udslagning | træ |
| hvem følger hvem | graf med retning |
Spørgsmålet er altid det samme: Kan man komme frem ad *to* veje? Så er det ikke et træ. I en udslagningsturnering med 16 hold spilles der 15 kampe. Ser du sammenhængen med kanter og noder?
## Beslutninger
!tree Feber?(Ring_til_lægen,Hoste?(Bliv_hjemme,Gå_i_skole)) yn | Et beslutningstræ. Maskiner kan selv bygge dem ud fra data.
Et beslutningstræ kan man *læse* og være uenig i. Det er en fordel frem for et stort neuralt netværk, når mennesker skal have en forklaring.
