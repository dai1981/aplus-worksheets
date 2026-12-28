## Asado para cuarenta
Una persona sola: prender el fuego, hacer las ensaladas, cortar el pan, poner la mesa. Dos horas y media. Con seis personas, ¿veinticinco minutos? No. Las ensaladas, el pan y la mesa se hacen a la vez. Pero la carne tarda lo que tarda, y no se asa más rápido porque la miren entre seis.

## Dos clases de trabajo
**Paralelizable**: tareas que no se necesitan entre sí. **Secuencial**: cada paso espera al anterior.

::: El límite
? 90 minutos de fuego y cocción, 60 minutos repartibles. ¿Cuánto tarda con 1, 2, 3 y 6 personas?
1: 90 + 60 = 150.
2: 90 + 30 = 120.
3: 90 + 20 = 110.
6: 90 + 10 = 100.
= Nunca baja de 90. La aceleración con 6 es 150 : 100 = 1,5, no 6.
:::

!fn 1 12 0 160 1 20 60/x+90@1:12 90@1:12 | Minutos según la cantidad de personas. La curva se pega al piso de los 90: es la **ley de Amdahl**.

Conclusión práctica: antes de sumar gente (o procesadores), achicá la parte secuencial.

## Cuando dos tocan lo mismo
Dos cajeros automáticos leen el saldo de una cuenta con $1000 al mismo tiempo. Los dos ven 1000. Cada uno entrega 800. Los dos escriben 200. Salieron $1600 de una cuenta de $1000.

Es una **condición de carrera**. Se arregla con un **bloqueo**: mientras uno opera, el otro espera. Pero si A espera a B y B espera a A, no se mueve nadie: es un **abrazo mortal**.

## Repartir entre computadoras
!pic ard-crecida | Sensores, radio, centro y sirenas: ninguno hace todo el trabajo.

En las sierras de Córdoba una crecida puede bajar con sol en el balneario. Hay redes de sensores aguas arriba que avisan antes. ¿Por qué distribuidas?

- El dato está **lejos** de quien lo necesita.
- Si un sensor se rompe, los demás siguen.
- Nadie tiene que mirar el río toda la noche.

::: Minutos para salir
? El sensor está a 7,2 km y el agua baja a 4 m/s. La alerta tarda 2 minutos en emitirse.
7200 : 4 = 1800 s, que son 30 minutos.
30 − 2.
= 28 minutos. ¿Alcanzan para despejar la orilla? Eso ya no es informática: es un simulacro.
:::

## Copias que se contradicen
Guardar lo mismo en tres servidores protege. Pero si cambiás tu foto y uno no se entera, por un rato hay **dos versiones**. Por eso a veces tu amiga ve tu foto vieja: el sistema prefirió contestar rápido antes que esperar a ponerse de acuerdo.

¿Y si un sensor dice «crecida» y otros dos dicen que no? Una regla simple: **votación**. Con tres se tolera un mentiroso; con dos, no hay desempate.

## Ciencia repartida
Proyectos como Folding@home usan computadoras de voluntarios para estudiar proteínas. Cada una hace un pedacito. En 2020 juntas superaron a las supercomputadoras más grandes de ese momento.

En tu celular pasa lo mismo en chiquito: ocho núcleos y una placa gráfica con cientos.

## Dos trampas
«Si no sé hacerlo, contrato más.» Coordinar también lleva tiempo; un grupo de diez puede tardar más que uno de cuatro.
«Un sistema distribuido no se cae.» Se cae por el punto que **no** duplicaste.

## Sumar 64 números en grupo
Escriban 64 números en papelitos. Cronometren: una persona suma sola; después 2, 4 y 8, juntando los parciales al final. Grafiquen tiempo contra personas. ¿Dónde deja de mejorar? ¿Qué parte se volvió el cuello de botella?
