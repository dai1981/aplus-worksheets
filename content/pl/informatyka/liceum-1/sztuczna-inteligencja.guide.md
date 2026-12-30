## Grzyb czy trujak?
Dziadek nie zna wzoru na borowika. Pokazywał wnuczce przez lata: ten tak, ten nie. Uczenie maszynowe działa podobnie: zamiast reguł dostaje przykłady z odpowiedziami. I ma tę samą wadę: czego nie było w koszyku, tego się nie nauczy.

## Sąsiedzi głosują
Zaznaczamy grzyby na wykresie: szerokość kapelusza i wysokość trzonu w centymetrach. Nowy okaz X dostaje etykietę większości z trzech najbliższych.
!draw 340 200 ; - 40,170 320,170 K 2 ; - 40,170 40,15 K 2 ; o 90 130 8 G ; o 120 110 8 G ; o 100 95 8 G ; o 230 60 8 O ; o 260 80 8 O ; o 160 90 8 O ; o 135 95 8 K ; t 150 122 "X" 15 ; t 200 192 "kapelusz (cm)" 13 ; t 75 30 "trzon" 13 | Najbliżej X są dwa zielone i jeden pomarańczowy punkt, więc wygrywa zielony.
Nieparzyste k zapobiega remisom. Zbyt małe k słucha pojedynczego dziwaka, zbyt duże zaciera różnice.

## Sprawdzian z zadań, których nie było
Uczeń, który dostał wcześniej klucz odpowiedzi, wypadnie znakomicie i niczego to nie dowodzi. Dlatego część danych odkładamy i pokazujemy modelowi dopiero na końcu. Gdy na treningowych ma 99%, a na testowych 60%, to **przeuczenie**: nauczył się na pamięć.

::: Pułapka wysokiej dokładności
? Na 1000 grzybów 10 jest trujących. Model zawsze mówi „jadalny”. Jaką ma dokładność?
Myli się 10 razy.
990 : 1000 = 0,99.
= 99%, a mimo to jest bezużyteczny i niebezpieczny. Trzeba osobno policzyć, ile trujących wykrył.
:::

## Skąd bierze się uprzedzenie
Jeśli w dawnych danych firma zatrudniała głównie mężczyzn, model uzna, że tak ma być. Nie jest złośliwy, tylko wierny przeszłości. Usunięcie kolumny „płeć” nie zawsze pomaga, bo zdradzają ją inne kolumny.

## Chatbot przewiduje słowa
Duży model językowy oblicza, co pasuje jako następny fragment tekstu. Brzmi pewnie również wtedy, gdy się myli. Rozsądny użytek:
- poproś o wyjaśnienie tematu, który i tak sprawdzisz
- poproś o wskazanie słabych miejsc w twoim tekście
- nie wklejaj danych osobowych swoich ani cudzych
- napisz, do czego go użyłeś, jeśli wymaga tego nauczyciel

## Co mówi prawo?
W Unii Europejskiej obowiązuje akt o sztucznej inteligencji. Dzieli zastosowania według ryzyka: im większy wpływ na życie człowieka, tym więcej obowiązków. Niektóre praktyki, na przykład ocenianie obywateli punktami za zachowanie, są zakazane.

## Uczysz model
W darmowym narzędziu do rozpoznawania obrazów pokaż po dwadzieścia zdjęć kubka i butelki. Potem zmień tło i światło. Kiedy zaczyna się mylić i jakie zdjęcia trzeba dołożyć?
