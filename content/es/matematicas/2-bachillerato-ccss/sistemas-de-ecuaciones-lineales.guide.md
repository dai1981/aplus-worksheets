## Tres finales posibles
| Final de Gauss | Nombre | Qué responder |
| cada fila aporta una incógnita | SCD | los valores |
| una fila 0 = 0 | SCI | todas, con un parámetro |
| una fila «cero igual a 8» | SI | no hay solución |

En los problemas con contexto, además, hay que **interpretar**: ¿son números de personas?, ¿puede haber negativos?

## Un problema de examen, entero
::: Una productora vende tres abonos
? Joven 20 €, general 35 € y premium 60 €. Se vendieron 500 por 16 750 €. Los generales fueron tantos como los otros dos juntos.
j + g + p = 500
20j + 35g + 60p = 16 750
g = j + p, así que g es la mitad: 250
Quedan j + p = 250 y 20j + 60p = 8000
40p = 3000, p = 75, j = 175
= 175 jóvenes, 250 generales y 75 premium
:::

La frase final forma parte de la respuesta: «g = 250» a secas no contesta a nadie.

Prueba a cambiar la recaudación a 17 000 €. Sale p = 81,25 abonos: imposible. Un resultado así **avisa**: o el enunciado está mal o hay un error en tus cuentas.

## Rangos sin misterio
Rango es el número de ecuaciones que **de verdad** dicen algo nuevo. Si A tiene rango 2 y A* tiene rango 3, los términos independientes contradicen a los coeficientes.

Con dos incógnitas son rectas: se cortan, coinciden o son paralelas.

## Discutir con un parámetro
x + y + z = 4; x + 2y + 3z = 7; 2x + 3y + mz = 11.

F₂ − F₁: y + 2z = 3. F₃ − 2F₁: y + (m − 2)z = 3. Resto: (m − 4)z = 0.

- Si m ≠ 4: z = 0, y = 3, x = 1. **SCD**.
- Si m = 4: queda 0 = 0. **SCI**: z = λ, y = 3 − 2λ, x = 1 + λ.

Aquí nunca es incompatible. Haz la cuenta **en cada caso**: no supongas que siempre salen los tres.

El determinante de A también es m − 4. Los dos caminos señalan el mismo valor crítico.

## Dividir entre algo que puede ser 0
De (m − 4)z = 0 a z = 0 hay una división oculta entre m − 4. Es legal solo si m ≠ 4. Escribe esa condición **al lado** del paso.

## Más incógnitas que ecuaciones
Con dos ecuaciones y tres incógnitas no puede haber solución única. O infinitas, o ninguna. Muy útil para no perder el tiempo.

## Soluciones con condiciones
Del SCI anterior (1 + λ, 3 − 2λ, λ): si son cantidades, 3 − 2λ ≥ 0 y λ ≥ 0. Si además son **enteras**, λ solo puede ser 0 o 1: (1, 3, 0) y (2, 1, 1). El contexto convierte infinitas en dos.

## Nunca una cuenta sin probar
Sustituye en las ecuaciones **originales**, no en las transformadas. Una copia equivocada al principio pasa todos los demás controles.

## El problema del cambio
Tienes monedas de 10, 20 y 50 céntimos: 12 monedas que suman 3 €. Escribe el sistema, resuélvelo con un parámetro y halla **todas** las posibilidades. Después inventa un caso parecido que tenga exactamente una solución entera y otro que no tenga ninguna. Cámbialo con alguien de clase.
