## Detective de funciones
Te muestran una huella: f(x) = 2x. ¿Quién la dejó al derivarse? x². O x² + 5. O x² − 100. Todas dejan la misma huella, porque las constantes no tienen pendiente. Integrar es encontrar a **toda la familia** de sospechosas: x² + C.

!fn -3 3 -4 9 1 1 x^2 x^2+3 x^2-3 | Misma pendiente en cada vertical, distinta altura

C no es un adorno: son infinitas curvas paralelas en sentido vertical.

## Invertir la potencia
Derivar: baja el exponente y réstale 1. Integrar: **súmale 1 y divide entre el nuevo**. En orden contrario, como quitarte los zapatos antes que los calcetines.

| f | ∫ f dx |
| 5 | 5x + C |
| x³ | {x⁴//4} + C |
| {1//x²} = x⁻² | −x⁻¹ + C |
| √x = x^(1/2) | {2/3}x^(3/2) + C |
| {1/x} | ln\|x\| + C |

El caso n = −1 no entra en la regla: dividirías entre 0.

## Operador lineal
∫ respeta sumas y constantes: ∫ (6x² − 4x) dx = 6∫x² dx − 4∫x dx. Pero **no** respeta productos: ∫ x · x dx = {x³//3}, mientras que ({x²//2})({x²//2}) = {x⁴//4}. Antes de integrar un producto de polinomios, multiplica.

::: Encontrar C
? La velocidad de una canica es v(t) = 3 + 4t (cm/s). A los 2 s estaba en 20 cm. ¿Posición?
s(t) = 3t + 2t² + C.
s(2) = 6 + 8 + C = 20 → C = 6.
= s(t) = 2t² + 3t + 6
:::

La derivada te da el **ritmo**; para conocer la cantidad falta un dato: dónde estaba.

## De la aceleración a la altura
Lanzas una pelota hacia arriba a 12 m/s desde 1.5 m. a = −10. Integra: v = −10t + 12. Integra: h = −5t² + 12t + 1.5. Dos integraciones, dos constantes, dos datos iniciales. Aquí nace la fórmula que en física te dieron hecha.

## Arregla antes de integrar
- {x³ + 2x//x} = x² + 2 → {x³//3} + 2x + C.
- (x + 3)² = x² + 6x + 9 → {x³//3} + 3x² + 9x + C.
- {4//x³} = 4x⁻³ → −2x⁻² + C.

## Tres preguntas para pensar
1. Si f y g se pueden integrar, ¿f + g también? Sí.
2. Si f + g se puede, ¿cada una también? No siempre: una rareza puede cancelar a la otra.
3. Si dos funciones tienen la misma derivada en un intervalo, ¿son iguales? Difieren a lo más en una constante.

## El control de calidad más fácil del mundo
Deriva tu respuesta. ¿Recuperas f? Correcto. Diez segundos. Con esto descubres el divisor olvidado, el signo cambiado y el exponente sin sumar.

Errores frecuentes: ∫ 5 dx = 0 (derivaste) y ∫ x² dx = 2x (también derivaste).

## Costos
Costo marginal 0.6q + 8 pesos por pieza, costo fijo 500: C(q) = 0.3q² + 8q + 500. La constante de integración tiene nombre: es la **renta** que pagas aunque no produzcas nada.

## Familia en acetatos
Dibujen y = {x²//2} en acetato o papel transparente y deslícenlo hacia arriba y abajo sobre una cuadrícula: verifiquen con regla que en x = 1, 2 y −1 la pendiente no cambia. Luego cada equipo escribe una derivada y un punto en una tarjeta; otro halla la única curva que pasa por él y la dibuja en GeoGebra. Compliquen el reto dando la segunda derivada: ¿cuántos datos hay que agregar ahora?
