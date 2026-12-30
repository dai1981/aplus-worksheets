## Vad kostar ett steg till?
En metod som är snabb för tio element kan vara hopplös för tio miljoner. Därför räknar man inte sekunder utan frågar: vad händer med arbetet när mängden fördubblas?

| Ordo | När n fördubblas | Exempel |
| O(1) | samma arbete | hämta t[5] |
| O(log n) | ett steg till | binärsökning |
| O(n) | dubbelt | hitta det största |
| O(n log n) | drygt dubbelt | samsortering |
| O(n²) | fyra gånger | urvalssortering |

## Urval, skriven för hand
```py
def urval(t):
    jamf = 0
    for i in range(len(t) - 1):
        m = i
        for j in range(i + 1, len(t)):
            jamf += 1
            if t[j] < t[m]:
                m = j
        t[i], t[m] = t[m], t[i]
    return jamf

tal = [8, 3, 9, 1, 5]
print(urval(tal), tal)
---
10 [1, 3, 5, 8, 9]
```
Antalet jämförelser är n(n − 1)/2 vilken ordning talen än har. Insättningssortering kan däremot bli färdig på n − 1 jämförelser om listan redan är sorterad.

::: Uppskatta tiden
? Urvalssortering av 5 000 element tar 2 sekunder. Ungefär hur länge tar 50 000?
Tio gånger fler element ger hundra gånger mer arbete.
2 · 100 = 200
= Drygt tre minuter.
:::

## Jämför för en lista med åtta tal
!cells Start: 6 2 7 1 8 3 5 4 noidx / Urval,_2_varv: 1* 2* 7 6 8 3 5 4 noidx / Insättning,_2_varv: 2* 6* 7* 1 8 3 5 4 noidx | Urval har de minsta på plats. Insättning har de första i ordning.

## Stabil sortering
Sortera en klasslista först efter förnamn och sedan efter klass. Med en stabil metod ligger förnamnen fortfarande i ordning inom varje klass. Insättning och samsortering är stabila, urval är det inte. Pythons sorted är stabil.

## Sök med rätt verktyg
Binärsökning kräver att listan är sorterad efter just det du söker. En lista sorterad efter namn hjälper inte när du letar efter telefonnummer. Söker du ofta på exakt värde slår en ordbok alla metoder.

## Mät själv
Med time.perf_counter() före och efter får du tiden. Mät flera gånger, ta det minsta värdet och rita en kurva för 1 000, 2 000, 4 000 och 8 000 element. Fyrdubblas tiden vid varje steg? Då har du sett O(n²) med egna ögon.
