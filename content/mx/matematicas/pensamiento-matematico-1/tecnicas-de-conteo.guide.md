## La contraseña y el equipo
Un candado de cuatro ruedas del 0 al 9: 10 000 claves. Elegir 4 compañeras de 10 para un equipo: 210. ¿Por qué tan distinto, si las dos cosas son “tomar 4 de 10”? Porque en el candado **importa el orden** y se puede repetir; en el equipo, ninguna de las dos.

## Dos preguntas bastan
| | Se repite | No se repite |
| Importa el orden | nᵏ | n!/(n − k)! |
| No importa | (casi no se usa aquí) | n!/(k!(n − k)!) |

- Clave de 4 dígitos: 10⁴.
- Presidenta, secretario, tesorera y vocal entre 10: 10 × 9 × 8 × 7 = 5 040.
- Cuatro representantes sin cargo: 5 040 ÷ 24 = 210.

El ÷ 24 borra los 4! órdenes del mismo equipo. Una combinación es una permutación a la que le **olvidas** el orden.

## Prueba del intercambio
¿Dudas? Toma un resultado y cambia dos elementos de lugar. ¿Es otro resultado? Medalla de oro a Ana y plata a Luis no es igual que al revés: permutación. Pizza de champiñón y elote es la misma que de elote y champiñón: combinación.

::: Letras repetidas
? ¿Cuántas ordenaciones tiene la palabra OAXACA?
6 letras: 6! = 720.
Hay 3 letras A que no se distinguen: divide entre 3! = 6.
= 120
:::

## Sumar o multiplicar
“Un agua **y** una torta”: multiplica. “Una torta **o** un tamal”: suma. Si en el menú hay 3 tortas, 2 tamales y 4 aguas, un plato con su agua: (3 + 2) × 4 = 20.

## Contar con restricciones
Placas de tres letras distintas (26 letras) que empiezan con vocal: 5 × 25 × 24 = 3 000. Resuelve primero **la condición más exigente**. Y si dice “al menos una”, resta: todas menos las que no tienen ninguna.

## De contar a probabilidad
En un grupo de 12 hay 7 mujeres. Se eligen 3 al azar. ¿Probabilidad de que sean todas mujeres? C(7, 3) ÷ C(12, 3) = 35 ÷ 220 ≈ 0.16. Usa la misma técnica arriba y abajo.

## Un sorteo muy conocido
Elegir 6 números de 56: C(56, 6) = 32 468 436. Si compraras un boleto cada semana, cubrirías todas las combinaciones en unos 624 000 años. Escoger 1, 2, 3, 4, 5, 6 es tan probable como cualquier otra.

## Triángulo que lo sabe todo
Las combinaciones forman el triángulo de Pascal: cada número es la suma de los dos de arriba. C(5, 2) = C(4, 1) + C(4, 2) = 4 + 6. ¿Por qué? El quinto sabor **está** o **no está** en tu elección.

## Errores
- Escribir 0! = 0. Hay una manera de ordenar nada: 0! = 1.
- Contar dos veces: “primero escojo 2 mujeres y luego otra de las que quedan”.
- Multiplicar opciones que no son independientes en número.

## Rutas en la colonia
En un mapa cuadriculado, vas 4 cuadras al este y 3 al norte sin retroceder. Escribe un camino como cadena de E y N: EENENEN. ¿Cuántas cadenas hay? C(7, 3) = 35. Verifícalo anotando en cada esquina cuántos caminos llegan a ella: aparece Pascal. Cierra una calle (hay una obra) y vuelve a contar. ¿Cuál cierre afecta más a los peatones?
