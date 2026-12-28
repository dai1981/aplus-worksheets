## ¿A qué velocidad ibas?
Un auto recorre 180 km en 2 horas: promedio 90 km/h. Pero una fotomulta no mira el promedio. Mira **ese instante**. ¿Cómo se define la velocidad en un instante, si en un instante no se avanza nada?

La respuesta: calculá el promedio en intervalos cada vez más chicos y mirá a qué se acerca. Eso es la derivada.

## Construirla con números
f(x) = x² cerca de x = 3.

| h | 1 | 0,1 | 0,01 | 0,001 |
| (f(3 + h) − f(3)) : h | 7 | 6,1 | 6,01 | 6,001 |

Se acerca a **6**. Con letras: {(3 + h)² − 9//h} = {6h + h²//h} = 6 + h, y cuando h tiende a 0, 6. En general, (x²)′ = 2x.

## Geométricamente
!fn -1 4 -3 12 1 3 x^2 6*x-9 .P,3,9 | La tangente en (3; 9) tiene pendiente 6

La secante que pasa por dos puntos se convierte en tangente cuando los puntos se juntan. Ecuación: y − 9 = 6(x − 3).

## Reglas
| Función | Derivada |
| xⁿ | n · xⁿ⁻¹ |
| √x | 1 : (2√x) |
| eˣ | eˣ |
| ln x | 1 : x |
| sen x | cos x |
| cos x | −sen x |

Antes de derivar, reescribí: {3//x²} = 3x⁻², cuya derivada es −6x⁻³.

Un número solo tiene derivada 0. Y (5x)′ = 5.

## Producto, cociente, cadena
(f · g)′ **no** es f′ · g′. <!--wrong--> Probá con x · x: 1 · 1 = 1, pero (x²)′ = 2x. La correcta es f′g + fg′.

::: x² · eˣ
? Derivo el primero, dejo el segundo; y al revés.
2x · eˣ + x² · eˣ
= x(x + 2)eˣ
:::

**Cadena:** de afuera hacia adentro, como una cebolla. (sen 3x)′ = cos 3x · 3. ((x² + 1)⁵)′ = 5(x² + 1)⁴ · 2x. Olvidar la derivada de adentro es, por lejos, el error más frecuente.

## Tangente en un punto
f(x) = x³ − 2x en x = 2. f(2) = 4. f′(x) = 3x² − 2, f′(2) = 10. Recta: y − 4 = 10(x − 2). El punto sale de **f**, la pendiente de **f′**.

## ¿Dónde no hay derivada?
En los picos: |x| en 0 tiene pendiente −1 por un lado y 1 por el otro. En los saltos. En las tangentes verticales. Toda función derivable es continua; al revés, no.

## Derivada de la derivada
Posición → velocidad → **aceleración**. Si s = 5t², v = 10t, a = 10. Cuando un titular dice «la inflación se desaceleró», habla de una segunda derivada: los precios siguen subiendo, pero cada vez a menor ritmo.

## Velocímetro casero
Filmá una bolita que rueda por una rampa junto a una regla. Cuadro por cuadro (30 por segundo) anotá la posición. Calculá la velocidad media entre cuadros vecinos y graficala. ¿Es una recta? Ajustá s = k · t² y derivá. Compará la derivada con tus velocidades medidas. ¿Qué pasa si aumentás la inclinación?
