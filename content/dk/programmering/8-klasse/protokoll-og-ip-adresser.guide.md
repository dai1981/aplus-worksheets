## En aftale på forhånd
Når du ringer, siger den anden »det er Maja«, og så siger du dit navn. Det er en **protokol**. Computere er pinligt korrekte: De bruger den samme aftale hver eneste gang.
| Protokol | Opgave |
| IP | adresse og rute |
| TCP | alt frem, i orden |
| DNS | navn til tal |
| HTTPS | hjemmesider i lukket kuvert |
| DHCP | uddeler adresser derhjemme |
## Følg et klik
!flow skriv_dmi.dk ; DNS_finder_adressen ; HTTPS_låser ; siden_kommer | Fire trin på under et sekund.
Går DNS ned, virker nettet stadig, men ingen kan finde vej. Som en by uden vejskilte.
## Hængelåsen siger ikke alt
Den siger: Ingen kan *lytte med* undervejs. Den siger ikke, at modtageren er ærlig. En svindler kan også få en hængelås. Læs adressen **bagfra** til den første skråstreg: `nemkonto.dk.gave-nu.com` hører til gave-nu.com.
## Læs en IP-adresse
::: Samme netværk?
? 192.168.1.20 og 192.168.1.77 med /24
De første tre tal skal være ens
192.168.1 og 192.168.1
= ja
:::
Hvert tal ligger mellem 0 og 255, for det er 8 bit. 192.168.1.300 findes derfor ikke.
Adresser, der begynder med 192.168 eller 10, bruges *inde* i huset. Tusindvis af danske hjem har den samme 192.168.1.1. Routeren har så én adresse udadtil og oversætter.
## Flere adresser
IPv4 har godt fire milliarder adresser. Der er flere mennesker end det, og mange har tre enheder. Derfor kom **IPv6**, hvor adressen er 128 bit lang og skrives med hexadecimale tegn som `2a00:1450::200e`. Der er nok til hvert eneste sandkorn på stranden i Skagen og meget mere til.
## Prøv selv
Skriv `ping dmi.dk` i en terminal. Du ser adressen og tiden i millisekunder. Prøv en side i Danmark og en i Australien. Hvorfor tager den ene længere tid? Lys i fiber er hurtigt, men Jorden er stor.
