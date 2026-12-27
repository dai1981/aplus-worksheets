## Factorizar tiene un orden
1. ¿Hay factor común? Sácalo.
2. ¿Es una identidad notable?
3. ¿Es de segundo grado? Fórmula.
4. ¿De grado mayor? Ruffini con los divisores del término independiente.
5. ¿Se puede seguir?

::: 2x⁴ − 2x³ − 12x²
? Sigo el orden.
Factor común 2x²: 2x²(x² − x − 6)
Segundo grado: raíces 3 y −2
= 2x²(x − 3)(x + 2)
:::

Quien empieza por Ruffini se mete en un lío innecesario.

Atención al coeficiente principal: 2x² − 5x − 3 tiene raíces 3 y −{1/2}. Factorizado, 2(x − 3)(x + {1/2}) = (x − 3)(2x + 1). Olvidar el **2** es muy común.

## Fracciones con letras
Se simplifican igual que {12/18}: descomponiendo.

{(x² + 5x + 6)//(x² − 9)} = {(x + 2)(x + 3)//((x + 3)(x − 3))} = {(x + 2)//(x − 3)}

Solo se tachan **factores**. En {(x + 2)//(x − 3)} no se pueden tachar las x: serían sumandos. Con números se ve claro: {(5 + 2)//(5 − 3)} es {7/2}, no 2 : (−3).

## Dos funciones casi iguales
{(x² − 9)//(x − 3)} y x + 3 dan lo mismo… salvo en x = 3, donde la primera no existe. Al simplificar, anota los valores **prohibidos**: los que anulan el denominador original.

## Sumar
{2//(x − 1)} + {3//(x + 2)}

El denominador común es (x − 1)(x + 2). Arriba: 2(x + 2) + 3(x − 1) = 5x + 1. Resultado: {(5x + 1)//((x − 1)(x + 2))}.

Si hay una resta, el segundo numerador va entre **paréntesis**. {3/x} − {(x − 2)//x} = {(3 − x + 2)//x} = {(5 − x)//x}.

## Multiplicar y dividir
Factoriza y tacha *antes* de multiplicar:

{(x² − 4)//x} · {x²//(x + 2)} = {(x − 2)(x + 2)x²//(x(x + 2))} = x(x − 2)

## Escribir un polinomio a medida
¿Un polinomio con raíces 1, −2 y 4 que valga 16 en x = 0? P(x) = a(x − 1)(x + 2)(x − 4). P(0) = a · (−1) · 2 · (−4) = 8a. a = **2**.

## Contraseñas repartidas
Tres amigas quieren guardar un secreto (el número 7) de modo que hagan falta **dos** para recuperarlo. Eligen una recta secreta, y = 3x + 7, y cada una recibe un punto: (1, 10), (2, 13), (3, 16). Con un punto no se sabe nada; con dos, se traza la recta y se lee dónde corta el eje Y. Con una parábola harían falta tres. Se llama *esquema de Shamir* y se usa de verdad. Diseña uno para cuatro personas en el que se necesiten tres.
