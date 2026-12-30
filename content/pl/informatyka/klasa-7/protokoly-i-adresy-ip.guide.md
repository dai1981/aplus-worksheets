## Rozmowa przez krótkofalówkę
Harcerze umówili się: na początku mówisz, do kogo wołasz, na końcu „odbiór”, a gdy nie usłyszysz, prosisz o powtórzenie. Bez tych zasad wszyscy mówiliby naraz. Protokół sieciowy to właśnie taka umowa, tylko między maszynami.

## Kto za co odpowiada?
!pic pld-warstwy app,tra | Cztery warstwy: każda korzysta z tej pod spodem.
| Protokół | Jego zadanie | Porównanie |
| HTTP | prośba o stronę | treść listu |
| TCP | wszystko dotarło? | list polecony |
| IP | dokąd? | adres na kopercie |
| DNS | nazwa na liczbę | książka telefoniczna |

## Adres z czterech liczb
Każda z czterech liczb zajmuje bajt, więc może mieć wartość od 0 do 255. Adres 83.12.300.4 nie istnieje i widać to bez podłączania czegokolwiek. Adresy zaczynające się od 192.168 są domowe: mają je miliony mieszkań naraz, bo nie wychodzą poza router.

::: Ta sama sieć?
? Drukarka ma adres 192.168.1.20, laptop 192.168.1.77, a telefon 192.168.2.5. Maska to /24. Które urządzenia są w jednej sieci?
/24 oznacza, że porównujemy trzy pierwsze liczby.
Drukarka i laptop: 192.168.1.
Telefon: 192.168.2, czyli inna sieć.
= Drukarka i laptop.
:::

## Dlaczego wymyślono dłuższe adresy?
Cztery bajty dają około 4,3 miliarda adresów, mniej niż ludzi na świecie. Nowsza wersja, IPv6, używa 128 bitów. Taki adres wygląda na przykład tak: 2001:db8::1. Obie wersje działają obok siebie.

## Co się dzieje po naciśnięciu Enter?
!flow DNS: jaki adres? ; TCP: połącz ; HTTPS: zaszyfruj ; GET: daj stronę | Cztery rozmowy, zanim zobaczysz pierwszy obrazek.
Całość trwa ułamek sekundy, choć pakiety mogą odwiedzić kilkanaście routerów.

## Czy kłódka wystarczy?
HTTPS gwarantuje, że nikt po drodze nie podejrzy hasła. Nie gwarantuje, że po drugiej stronie jest uczciwy człowiek. Oszust też może mieć kłódkę. Czytaj domenę od końca: w adresie **bank.pl.logowanie.example** prawdziwym właścicielem jest **logowanie.example**, a nie bank.

## Szpieg na własnym komputerze
W wierszu polecenia Windows wpisz **ipconfig**, a w Linuksie **ip a**. Znajdź swój adres i maskę. Potem użyj **ping** z nazwą dowolnej strony i zapisz czasy. Czy każda odpowiedź przychodzi tak samo szybko?
