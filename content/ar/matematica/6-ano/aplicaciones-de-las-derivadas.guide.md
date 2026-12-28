## El análisis completo, una sola vez bien hecho
Estudiar f(x) = {x²//x − 1}. En vez de una lista de recetas, preguntas:

1. **¿Dónde existe?** x distinto de 1.
2. **¿Dónde corta?** Solo en (0; 0).
3. **¿A qué se acerca?** Vertical x = 1; oblicua y = x + 1.
4. **¿Sube o baja?** f′ = {x(x − 2)//(x − 1)²}. Cambia en 0 y 2.
5. **¿Cómo se curva?** f″ = {2//(x − 1)³}: hacia abajo antes de 1, hacia arriba después.

!fn -4 6 -8 12 2 4 x*x/(x-1)@-4:0.88 x*x/(x-1)@1.12:6 ~x+1 .A,0,0 .B,2,4 | A es máximo y B, mínimo. ¡El máximo está más abajo que el mínimo!

No es una contradicción: *relativo* quiere decir «comparado con sus vecinos».

## No olvidar los puntos fuera del dominio
Al hacer la tabla de signos de f′ hay que incluir x = 1, aunque no sea un cero. A sus lados el signo podría cambiar. Saltearlo es un error clásico. <!--wrong-->

## Inflexión
f″ = 0 no basta: tiene que cambiar de signo. x⁴ tiene f″(0) = 0 y es siempre cóncava hacia arriba.

En una epidemia, el punto de inflexión de los casos acumulados es el **pico** de casos diarios: el momento en que el crecimiento empieza a frenar.

## Optimizar con una condición
::: La ventana normanda
? Un rectángulo con un semicírculo arriba. Perímetro total 8 m. ¿Medidas para que entre más luz?
Base 2r, alto h: 2r + 2h + πr = 8, h = 4 − r − {πr//2}
A = 2rh + {πr²//2} = 8r − 2r² − {πr²//2}
A′ = 8 − 4r − πr = 0
= r = 8 : (4 + π) ≈ 1,12 m, y h también 1,12
:::

Que h = r es una sorpresa que solo da el cálculo. A″ = −4 − π < 0: es máximo.

## Rolle y el valor medio
Si f es continua en [a; b], derivable adentro y f(a) = f(b), en algún punto la tangente es horizontal. Versión general: en algún momento la velocidad instantánea **es igual** a la media.

En algunas rutas, dos cámaras miden cuánto tardaste entre ellas. Si el promedio fue 125 en una zona de 110, el teorema garantiza que en algún instante ibas a 125, aunque frenaras al ver la cámara.

## ¿Cuántas soluciones?
x³ + 3x − 5 = 0. Bolzano: hay al menos una entre 1 y 2. Como f′ = 3x² + 3 > 0, siempre crece: **no puede haber dos**. Una herramienta da la existencia y la otra, la unicidad.

## Buscar los coeficientes
f(x) = x³ + ax² + bx tiene un extremo en x = 1 y una inflexión en x = 2. f″(2) = 12 + 2a = 0, a = −6. f′(1) = 3 − 12 + b = 0, b = 9.

## Camino mínimo del guardavidas
Estás en la arena, a 20 m de la orilla. Alguien se ahoga a 30 m mar adentro y 50 m a la derecha. Corrés a 6 m/s y nadás a 1,5. ¿Dónde entrar al agua? Escribí el tiempo en función del punto de entrada x y buscá el mínimo con una planilla o derivando. No es la línea recta, ni entrar justo enfrente. La luz hace lo mismo al pasar del aire al agua: se llama principio de Fermat.
