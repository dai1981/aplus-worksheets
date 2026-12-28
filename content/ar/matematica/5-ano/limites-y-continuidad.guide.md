## Aquiles y la tortuga
Aquiles corre diez veces más rápido y le da 100 m de ventaja a la tortuga. Cuando llega adonde ella estaba, ella avanzó 10. Cuando recorre esos 10, ella avanzó 1. Y así siempre. ¿Nunca la alcanza? Zenón creía haber demostrado que el movimiento era imposible.

La suma 100 + 10 + 1 + 0,1 + … tiene infinitos términos y sin embargo da **111,11…**, un número finito. Hacerse la idea de «a qué se acerca» es trabajar con límites.

## Acercarse sin llegar
¿Cuánto vale {x² − 9//x − 3} en x = 3? No existe: 0 sobre 0. ¿Y cerca?

| x | 2,9 | 2,99 | 3,01 | 3,1 |
| valor | 5,9 | 5,99 | 6,01 | 6,1 |

El límite es **6**, aunque la función en 3 no exista. El límite no pregunta qué pasa *en* el punto, sino alrededor.

## Resolver 0/0
Es una *indeterminación*: puede dar cualquier cosa. No es 0, ni 1, ni infinito. <!--wrong--> Hay que transformar.

- **Factorizar:** (x − 3)(x + 3) sobre (x − 3): queda x + 3, que en 3 da 6.
- **Conjugado:** {√(x + 4) − 2//x} en 0. Multiplicando por √(x + 4) + 2 queda {1//√(x + 4) + 2} = {1/4}.

## Hacia el infinito
Manda el término de mayor grado.

| Función | Límite en +∞ |
| {5x² − x//2x² + 7} | {5/2} |
| {3x + 1//x² − 4} | 0 |
| {x³//4x + 1} | +∞ |

¿Por qué? Dividí todo por la mayor potencia: los términos como {7//x²} desaparecen.

::: ∞ − ∞
? lím de √(x² + 6x) − x, en +∞
Por el conjugado: {6x//√(x² + 6x) + x}
Divido por x: {6//√(1 + 6/x) + 1}
= 3
:::

## Laterales
{1//x − 2}: por la derecha de 2, +∞; por la izquierda, −∞. No coinciden: el límite no existe, y hay una asíntota vertical. |x| : x vale 1 a la derecha del 0 y −1 a la izquierda. Tampoco hay límite.

## Continuidad: dibujar sin levantar el lápiz
Tres condiciones en a: existe f(a), existe el límite, **y son iguales**.

- *Evitable:* un agujero. Se arregla definiendo un punto.
- *De salto:* los laterales son distintos. La tarifa de un estacionamiento por hora.
- *Esencial infinita:* una asíntota.

Para que f(x) = x² + k si x ≤ 1 y 3x − 1 si x > 1 sea continua: 1 + k = 2, k = 1.

## Bolzano
Si una función continua pasa de negativa a positiva, en algún lugar vale cero. Suena obvio y permite probar cosas llamativas: en este momento hay dos puntos **opuestos** del ecuador con exactamente la misma temperatura.

## Un cuadrado que se achica
Dibujá un cuadrado de 16 cm. Uní los puntos medios de los lados: otro cuadrado. Repetí. Sumá los perímetros: 64 + 45,3 + 32 + … ¿Se dispara o se acerca a algo? Es una suma geométrica de razón √2 : 2. Calculá su límite. Compará con la suma de las áreas. ¿Cuántos pasos hacen falta para estar a menos de 1 cm del total?
