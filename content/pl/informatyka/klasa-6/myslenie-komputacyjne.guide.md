## Szkolny kiermasz bez paniki
„Zorganizujcie kiermasz” brzmi jak góra. Nikt nie wie, od czego zacząć. Gdy samorząd rozpisze to na stoły, ciasta, plakaty i kasę, każdy dostaje coś, co umie zrobić. Góra zmienia się w kilka pagórków.
!tree Kiermasz(Miejsce(stoły,plakat),Pieniądze(ceny,kasa)) | Dekompozycja: duży problem rozpada się na części, które można robić osobno.

## Cztery pytania zamiast paniki
| Pytanie | Nazwa |
| Na jakie części to podzielę? | dekompozycja |
| Co się powtarza? | wzorzec |
| Co mogę pominąć? | abstrakcja |
| Jakie kroki po kolei? | algorytm |
Nie trzeba ich zadawać w tej kolejności. Często dopiero wzorzec podpowiada, jak dzielić.

## Mapa, która celowo kłamie
Schemat metra pokazuje proste linie i równe odległości, choć tunele naprawdę skręcają. Pasażerowi to nie szkodzi: musi wiedzieć, gdzie wsiąść i ile stacji minąć. Kierowca karetki potrzebowałby zupełnie innej mapy. O tym, co jest nieważne, decyduje więc **cel**.

::: Który koralik?
? Bransoletka ma wzór: czerwony, biały, biały, niebieski i znów od początku. Jaki kolor ma koralik numer 50?
Wzór powtarza się co 4 koraliki.
50 : 4 = 12 r. 2.
Drugi koralik we wzorze jest biały.
= Biały.
:::

## Robot i czytanie strzałek
!robot 5 5 1,5,U F3 TR F2 TR F1 goal=3,3 | Naprzód 3, w prawo, naprzód 2, w prawo, naprzód 1.
Trudniejsze niż wykonanie jest znalezienie błędu. Czytaj polecenia po jednym i po każdym zapisz pozycję oraz kierunek. Pierwsza niezgodność to miejsce błędu, wszystkie następne są tylko jego skutkiem.

## Trzy cechy dobrego algorytmu
- **Jednoznaczny**: dwie osoby zrobią to samo.
- **Skończony**: nie kręci się w kółko.
- **Ogólny**: działa dla każdych danych, a nie tylko dla przykładu z tablicy.
„Znajdź największą z liczb 4, 9 i 2: to 9” nie jest algorytmem. „Zapamiętaj pierwszą liczbę, porównaj z każdą następną i zostawiaj większą” już jest.

## Czy da się krócej?
Ułożony algorytm działa? Poszukaj powtórzeń. Osiem poleceń „naprzód” to jedno „powtórz 8 razy”. Krótszy zapis łatwiej sprawdzić i poprawić.

## Twój plan na sobotę
Weź jedno zadanie, które odkładasz, na przykład porządek w szafce. Rozpisz je na części, zaznacz powtórzenia i skreśl to, co niepotrzebne. Daj listę komuś innemu: czy zrobiłby to bez pytań?
