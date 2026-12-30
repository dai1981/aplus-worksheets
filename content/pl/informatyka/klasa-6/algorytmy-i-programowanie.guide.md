## Od bloków do liter
W Scratchu nie dało się źle połączyć klocków, bo po prostu do siebie nie pasowały. W Pythonie kształt zastępują dwukropek i wcięcie. Reszta jest ta sama.

| Scratch | Python |
| powtórz 3 razy | for i in range(3): |
| jeżeli … to | if …: |
| w przeciwnym razie | else: |
| powiedz | print(…) |

## Kajaki na Krutyni
Wypożyczalnia ma zasady: poniżej 7 lat tylko z rodzicem, do 14 lat w kamizelce dziecięcej, starsi w zwykłej.
```py n
wiek = 6
if wiek < 7:
    print("z rodzicem")
elif wiek <= 14:
    print("kamizelka dziecięca")
else:
    print("zwykła kamizelka")
---
z rodzicem
```
Sześciolatek spełnia też drugi warunek, a jednak widzimy jeden napis. Python zatrzymuje się na pierwszej prawdziwej gałęzi i omija resztę. Gdyby zamienić linijki miejscami, sześciolatek popłynąłby sam.

## Wcięcie decyduje
```py
for i in range(3):
    print("wiosłuj")
print("brzeg")
---
wiosłuj
wiosłuj
wiosłuj
brzeg
```
Wsuń ostatnią linijkę o cztery spacje, a „brzeg” pojawi się trzy razy.

## range liczy do przedostatniej
range(2, 6) to 2, 3, 4, 5. Szóstka jest znakiem stop, a nie ostatnim przystankiem. Liczbę powtórzeń dostajesz, odejmując: 6 − 2 = 4.

::: Prześledź pętlę
? Na początku k = 10. Pętla for i in range(1, 4) wykonuje k = k − i. Ile wynosi k na końcu?
i przyjmuje wartości 1, 2 i 3.
10 − 1 = 9, potem 9 − 2 = 7, na końcu 7 − 3 = 4.
= k = 4
:::

## for czy while?
```py
woda = 0
wiadra = 0
while woda < 25:
    woda = woda + 8
    wiadra = wiadra + 1
print(wiadra, woda)
---
4 32
```
Nie wiedzieliśmy z góry, ile wiader potrzeba, dlatego użyliśmy **while**. Gdy znasz liczbę okrążeń, wygodniejsza jest pętla **for**. W while pamiętaj o linijce, która zmienia warunek: bez niej wiadro lałoby się bez końca.

## Jeden znak, inny sens
**=** wkłada wartość do zmiennej, **==** pyta, czy są równe. Czytaj na głos: „niech będzie” i „czy jest”.

## Twoja wypożyczalnia
Napisz program, który dla 1, 2, 3 i 4 godzin wypisuje cenę: 15 zł za pierwszą i 10 zł za każdą następną. Sprawdź wyniki na palcach.
