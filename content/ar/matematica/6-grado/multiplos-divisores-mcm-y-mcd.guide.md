## Cortar sin desperdicio
Hay dos cintas, una de 84 cm y otra de 126 cm. Se quieren cortar en pedazos iguales, lo más largos posible, sin que sobre nada. ¿Cuánto mide cada pedazo?

Buscamos el divisor más grande que comparten. Hacer las dos listas completas es largo. Hay un camino mejor: mirar **de qué están hechos** los números.

## Descomponer en primos
!tree 84(4(2,2),21(3,7)) | 84 = 2 × 2 × 3 × 7

126 = 2 × 63 = 2 × 3 × 3 × 7.

| Primo | En 84 | En 126 | m.c.d. | m.c.m. |
| 2 | 2 veces | 1 vez | 1 vez | 2 veces |
| 3 | 1 vez | 2 veces | 1 vez | 2 veces |
| 7 | 1 vez | 1 vez | 1 vez | 1 vez |

- **m.c.d.:** lo que comparten, la menor cantidad de veces. 2 × 3 × 7 = 42 cm.
- **m.c.m.:** todo, la mayor cantidad de veces. 2 × 2 × 3 × 3 × 7 = 252.

Salen 84 : 42 = 2 pedazos y 126 : 42 = 3. En total, 5.

## Una relación sorprendente
m.c.d. × m.c.m. = producto de los dos números. 42 × 252 = 10.584 y 84 × 126 = 10.584. Sirve para controlar, o para obtener uno a partir del otro.

## Decidir cuál usar
::: Las tres alarmas
? Una suena cada 6 horas, otra cada 8 y otra cada 9. Sonaron juntas el lunes a las 8. ¿Cuándo vuelven a coincidir?
Se trata de coincidir: m.c.m.
6 = 2 × 3, 8 = 2 × 2 × 2, 9 = 3 × 3
2 × 2 × 2 × 3 × 3 = 72 horas
= el jueves a las 8
:::

La palabra «mayor» en m.c.d. confunde: el resultado es el mayor **de los divisores**, así que es *chico*. El m.c.m. es el menor **de los múltiplos**, y es *grande*. Usar uno por el otro es el error número uno. <!--wrong-->

## Coprimos
8 y 15 no comparten ningún primo. Su m.c.d. es 1 y se llaman *coprimos*, aunque ninguno de los dos sea primo. Para ellos, el m.c.m. es directamente el producto: 120.

## Criterios combinados
Un número es divisible por 6 si lo es por 2 **y** por 3. Por 15, si lo es por 3 y por 5. 4290: termina en 0, y 4 + 2 + 9 = 15. Cumple todo: es divisible por 2, 3, 5, 6, 10, 15 y 30.

Por 4, mirá las dos últimas cifras: 7316 → 16 es múltiplo de 4. Sí.

## ¿Para qué sirven en fracciones?
El m.c.d. simplifica de una vez: {84/126} = {2/3}. El m.c.m. da el denominador más cómodo para sumar.

## Engranajes
Un engranaje de 12 dientes mueve a otro de 18. Marcá con tiza los dos dientes que se tocan. ¿Después de cuántas vueltas de cada uno vuelven a tocarse esas marcas? Construilo con dos discos de cartón corrugado, o simulalo con tiras de papel. Probá también con 12 y 17. ¿Por qué a los ingenieros les suele gustar que los números sean coprimos? Pista: el desgaste se reparte mejor.
