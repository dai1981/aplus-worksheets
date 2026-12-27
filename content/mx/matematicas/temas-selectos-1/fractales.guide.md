## ¿Cuánto mide la costa del Golfo de México?
Mídela en un mapa con una regla de 100 km. Ahora con una de 10 km: entras en más bahías y sale **más larga**. Con una de 1 m, todavía más. No converge a un número cómodo. Benoît Mandelbrot hizo famosa esta pregunta con la costa de Gran Bretaña. La respuesta: depende de la regla. Lo que sí es estable es **qué tan rápido crece** la medida: su dimensión fractal.

## Construir con una regla repetida
!draw 330 130 ; - 10,65 100,65 G 3 ; - 115.0,65.0 148.3,65.0 165.0,36.1 181.7,65.0 215.0,65.0 O 3 ; - 225.0,65.0 236.1,65.0 241.7,55.4 247.2,65.0 258.3,65.0 263.9,55.4 258.3,45.8 269.4,45.8 275.0,36.1 280.6,45.8 291.7,45.8 286.1,55.4 291.7,65.0 302.8,65.0 308.3,55.4 313.9,65.0 325.0,65.0 B 2 ; t 55 95 "paso 0: 1 pieza" 11 K ; t 165 95 "paso 1: 4" 11 K ; t 275 95 "paso 2: 16" 11 K | Koch: quita el tercio central y levanta un pico

| Fractal | Regla | Copias N | Reducción |
| Cantor | borra el tercio central | 2 | {1/3} |
| Koch | tercio → pico | 4 | {1/3} |
| Sierpiński (triángulo) | quita el triángulo central | 3 | {1/2} |
| Sierpiński (alfombra) | quita el cuadrado central | 8 | {1/3} |

## Infinito encerrado
Copo de Koch, triángulo inicial de lado 1. El perímetro se multiplica por {4/3} cada vez: 3, 4, 5.33, 7.11… crece sin límite. El área, en cambio, nunca se sale de un círculo que lo rodea: es finita, {8/5} de la del triángulo original. Perímetro infinito, área finita: no se contradicen.

En Cantor se borran {1/3} + {2/9} + {4/27} + … = 1. ¡Quitas longitud 1 de un segmento de longitud 1 y todavía quedan **infinitos** puntos!

## Dimensión que no es entera
Prueba con lo conocido: si reduces un cuadrado a {1/3}, necesitas 9 copias. 9 = 3², dimensión 2. Un cubo: 27 = 3³. Generaliza: **N = sᴰ**, así que D = {log N//log s}.

::: Sierpiński
? 3 copias a mitad de tamaño
D = log 3 ÷ log 2.
= 1.585: más que una línea, menos que una superficie
:::

Koch: log 4 ÷ log 3 ≈ 1.262. Cantor: 0.631. Una costa muy recortada anda por 1.25; una suave, cerca de 1.

## Triángulo de Pascal pintado
Colorea los números impares del triángulo de Pascal en 16 renglones. Aparece Sierpiński. También sale con un dado: marca tres vértices, elige un punto, sortea un vértice y avanza **la mitad** del camino hacia él; repite mil veces. Del azar surge el orden.

## Mandelbrot: una cuenta de un renglón
Empieza en z = 0 y repite z → z² + c.

| c | Órbita | ¿Pertenece? |
| 1 | 0, 1, 2, 5, 26… | no, escapa |
| −1 | 0, −1, 0, −1… | sí |
| −2 | 0, −2, 2, 2… | sí |
| 0.25 | se acerca a 0.5 | sí |
| 0.3 | crece lento y escapa | no |

Los c pueden ser también complejos: puntos del plano. Si la órbita pasa de distancia 2, ya no vuelve. Pinta de negro los que se quedan, y aparece un contorno con copias de sí mismo a cualquier escala. Para cada c hay además un conjunto de **Julia**.

## Fractales de verdad… casi
Brócoli romanesco, helechos, rayos, ríos, bronquios. Tus pulmones empacan una superficie del tamaño de una cancha de bádminton dentro del pecho gracias a la ramificación. Pero en la naturaleza la autosemejanza se detiene tras unos cuantos niveles; en matemáticas, nunca. Algunas antenas de celular usan formas fractales para captar varias frecuencias en poco espacio.

## Mide una costa o un río
Impriman un mapa del litoral de Veracruz, Tabasco o Campeche, o de un río. Con un compás abierto 4 cm, recorran la línea y cuenten pasos. Repitan con 2, 1 y 0.5 cm. Hagan una tabla: abertura, pasos, longitud. ¿Por cuánto se multiplica el número de pasos al reducir a la mitad? D ≈ log(ese factor) ÷ log 2. Comparen su D con la de otro equipo y expliquen cuál trazo es más “arrugado”.
