## Dlaczego drukarka nie odpowiada?
Laptop ma adres 192.168.1.34, drukarka 192.168.10.5. Oba urządzenia działają, a wydruku nie ma. Winne nie są kable, tylko granica sieci: laptop uznał, że drukarka mieszka gdzie indziej, i wysłał dokument do routera.

## Maska jak linijka
Maska /26 mówi: pierwsze 26 bitów to sieć, pozostałe 6 to urządzenia.
| Maska | Zapis | Razem | Wolne |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | …128 | 128 | 126 |
| /26 | …192 | 64 | 62 |
| /30 | …252 | 4 | 2 |
Dwa adresy odpadają zawsze: pierwszy nazywa sieć, a ostatni woła do wszystkich.

::: Do której sieci należy .150?
? Sieć 192.168.1.0/24 podzielono maską /26. W której części leży 192.168.1.150?
Każda część ma 64 adresy: zaczynają się od 0, 64, 128 i 192.
150 leży między 128 a 191.
= W sieci 192.168.1.128/26. Rozgłoszenie to .191, a dla urządzeń zostają adresy od .129 do .190.
:::
Po co dzielić? Żeby goście w szkolnym Wi-Fi nie widzieli komputerów sekretariatu.

## Poranek nowego telefonu
!flow Czy jest tu DHCP? ; Proponuję .57 ; Biorę .57 ; Potwierdzam | Cztery wiadomości i telefon ma adres, maskę, bramę i serwer DNS.
Adres jest tylko wypożyczony. Serwerowi i drukarce lepiej nadać stały, żeby nikt ich nie zgubił.

## NAT, czyli recepcja hotelu
!pic pld-nat pr,pu | Wiele adresów prywatnych, jeden publiczny.
Goście dzwonią z różnych pokojów, ale na zewnątrz widać jeden numer. Router zapisuje w tabeli, kto o co pytał, i oddaje odpowiedź właściwemu urządzeniu.

## Porty: które okienko?
| Usługa | Port |
| HTTP | 80 |
| HTTPS | 443 |
| DNS | 53 |
| SSH | 22 |
Adres prowadzi do budynku, port do okienka. Dzięki portom jeden komputer obsługuje jednocześnie stronę i pocztę.

## Lekarz sieciowy
1. **ipconfig**: czy mam adres? Początek 169.254 oznacza, że DHCP nie odpowiedział.
2. **ping** do bramy: czy działa sieć domowa?
3. **ping** do 9.9.9.9: czy działa wyjście w świat?
4. **nslookup** z nazwą strony: czy działa DNS?
Gdy trzeci punkt się udaje, a czwarty nie, internet działa, tylko brakuje tłumacza nazw.

## Megabity i megabajty
Operator obiecuje 300 Mb/s, a pobieranie pokazuje 37 MB/s. To się zgadza: 300 : 8 = 37,5. Przy małych plikach ważniejsze bywa opóźnienie, dlatego gracz patrzy na ping, a nie na megabity.

## Mapa domowej sieci
Zaloguj się z rodzicem do routera i znajdź listę urządzeń. Rozpoznajesz wszystkie? Narysuj schemat z adresami. Sprawdź też, czy hasło administratora nie jest nadal fabryczne.
