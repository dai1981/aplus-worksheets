## La pregunta antes del cálculo
¿Se puede repartir **exactamente**? Toda la divisibilidad nace de ahí. Si 91 : 7 = 13 con resto 0, decimos tres cosas a la vez: 91 es múltiplo de 7, 7 es divisor de 91 y 91 no es primo.

Los divisores vienen por **parejas**: 1 y 84, 2 y 42, 3 y 28, 4 y 21, 6 y 14, 7 y 12. Cuando las parejas se cruzan, ya los tienes todos. 84 tiene 12.

## Criterios que se combinan
Un número es divisible entre 6 si lo es entre 2 **y** entre 3. Entre 12, si lo es entre 3 y entre 4. Pero ser múltiplo de 2 y de 6 no garantiza serlo de 12: prueba con 18.

Funciona cuando los dos números no comparten factores. 3 y 4, sí. 2 y 6, no.

Para el **11**: resta las cifras de lugar par de las de lugar impar. En 9284: 4 + 2 = 6 y 8 + 9 = 17. 17 − 6 = 11. Es múltiplo.

## Factorizar en columna o en árbol
!draw 340 190 ; t 170 25 "360" 18 K ; - 155,35 105,65 K 2 ; - 185,35 235,65 K 2 ; t 95 82 "36" 16 K ; t 245 82 "10" 16 K ; - 85,90 55,120 K 2 ; - 105,90 135,120 K 2 ; - 235,90 215,120 K 2 ; - 255,90 275,120 K 2 ; t 50 137 "4" 16 K ; t 140 137 "9" 16 K ; t 212 137 "2" 16 G ; t 280 137 "5" 16 G ; - 45,143 30,165 K 2 ; - 55,143 70,165 K 2 ; - 135,143 120,165 K 2 ; - 145,143 160,165 K 2 ; t 28 182 "2" 16 G ; t 72 182 "2" 16 G ; t 118 182 "3" 16 G ; t 162 182 "3" 16 G | 360 = 2³ · 3² · 5. Los primos quedan en las puntas.

Da lo mismo por dónde partas: la factorización es **única**. Por eso el 1 no se considera primo. Si lo fuera, podrías añadir unos sin fin y dejaría de ser única.

## Contar divisores sin escribirlos
Suma 1 a cada exponente y multiplica. 360 = 2³ · 3² · 5¹ → 4 · 3 · 2 = **24 divisores**. ¿Por qué? Para fabricar un divisor eliges cuántos doses (0, 1, 2 o 3), cuántos treses y cuántos cincos.

## m.c.d. y m.c.m. a la vez
::: 90 y 165
? Factorizo los dos y comparo.
90 = 2 · 3² · 5
165 = 3 · 5 · 11
Comunes con el menor exponente: 3 · 5 = 15
Todos con el mayor: 2 · 3² · 5 · 11 = 990
= m.c.d. 15 y m.c.m. 990
:::

Control: 15 · 990 = 14 850 y 90 · 165 = 14 850. El producto **siempre** coincide.

## El algoritmo de Euclides
Hace 2300 años ya había un método sin factorizar. Divide el mayor entre el menor; después, el divisor entre el resto; y así hasta que el resto sea 0. El último divisor es el m.c.d.

| Dividendo | Divisor | Resto |
| 1071 | 462 | 147 |
| 462 | 147 | 21 |
| 147 | 21 | 0 |

m.c.d.(1071, 462) = **21**. Con números de cien cifras, este método tarda un suspiro y factorizar, siglos. Parte de la seguridad de internet se apoya en esa diferencia.

## Problemas: dibuja la frase
- «Dos autobuses salen juntos y vuelven a coincidir»: el tiempo crece → **múltiplo** común.
- «Cortar dos cintas en trozos iguales sin que sobre»: los trozos son más pequeños → **divisor** común.

Y contesta a lo que piden: si preguntan la *hora*, a las 8:00 hay que sumarle los 60 minutos.

## Programa a Euclides
```
mientras b no sea 0:
  r = resto de a : b
  a = b
  b = r
mostrar a
```
Ejecútalo a mano con 252 y 198, anotando a, b y r en una tabla. ¿Qué pasa si pones primero el número pequeño?
