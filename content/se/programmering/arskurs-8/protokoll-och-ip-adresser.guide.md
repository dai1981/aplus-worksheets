## Hur börjar ett telefonsamtal?
Någon svarar ”hallå”, du säger vem du är, ni pratar och avslutar med ”hej då”. Ingen har skrivit ner reglerna, men bryter du mot dem blir det förvirrat. Datorer behöver samma sorts regler, bara mycket noggrannare. De kallas protokoll.

## Fyra våningar med var sitt jobb
!pic sed-lager | Nedåt när du skickar, uppåt när du tar emot.
Våningarna gör att delar kan bytas ut. Webbläsaren bryr sig inte om ifall du sitter på kabel eller wifi, och routern bryr sig inte om ifall paketet innehåller en låt eller ett mejl.

| Protokoll | Frågan det löser |
| DNS | vilken adress har det här namnet? |
| IP | vart ska paketet? |
| TCP | kom allt fram, i rätt ordning? |
| HTTPS | hur ber jag om en sida utan att andra kan läsa? |

## Läs en IPv4-adress
Fyra tal med punkt emellan, vart och ett från 0 till 255. Så är det för att varje tal är en byte. Dyker talet 300 upp är adressen felskriven.

::: Samma nät eller inte?
? Masken är /24. Hör 192.168.1.40 och 192.168.2.40 till samma nätverk?
/24 betyder att de tre första talen är nätverket.
192.168.1 och 192.168.2 skiljer sig åt.
= Nej, de måste prata via en router.
:::

## Varför har grannen samma adress som du?
Adresser som börjar med 192.168 är privata. De används om och om igen i miljontals hem. Utåt syns bara routerns adress. Det fungerar som lägenhetsnummer: 1101 finns i många hus, men gatuadressen skiljer dem åt.

## TCP väntar, UDP kör på
Laddar du ner ett dokument måste varje byte stämma, så TCP begär om det som saknas. I ett videosamtal är en försenad bild värdelös. Då används ofta UDP, som skickar vidare utan att vänta.

## Vad hänglåset lovar
HTTPS betyder att förbindelsen är krypterad. Det betyder inte att den som äger sidan är ärlig. En bedragare kan också skaffa ett certifikat, så läs domännamnet noga.

## Spela protokoll
Bestäm tillsammans med en kompis ett eget protokoll för att skicka siffror med knackningar i bordet. Hur vet mottagaren att siffran är slut? Hur säger man ”om igen”? Skriv reglerna och låt två andra prova dem.
