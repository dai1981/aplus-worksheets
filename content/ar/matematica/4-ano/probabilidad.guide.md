## Lo que sabés cambia la probabilidad
Tiro un dado y lo tapo. ¿Probabilidad de que sea 6? {1/6}. Te digo: «es par». Ahora quedan 2, 4 y 6. La probabilidad pasa a {1/3}. El dado no cambió: cambió **tu información**. Eso es la probabilidad condicional.

P(A | B) se lee «A sabiendo B». El universo se achica a B.

## Definir y calcular
P(A | B) = P(A ∩ B) : P(B). En una tabla, basta con mirar una sola fila o columna.

| | Aprobó | No aprobó | Total |
| Hizo guías | 42 | 8 | 50 |
| No hizo | 12 | 18 | 30 |
| Total | 54 | 26 | 80 |

- P(aprobó | hizo) = {42/50} = 0,84
- P(hizo | aprobó) = {42/54} ≈ 0,78
- P(aprobó | no hizo) = {12/30} = 0,40

La barra importa: lo que está a la derecha es lo que **se sabe**. Invertirla cambia la respuesta. <!--wrong-->

## ¿Son independientes?
Si P(A | B) = P(A), saber B no aporta nada. Aquí P(aprobó) = {54/80} = 0,675 y P(aprobó | hizo) = 0,84. Son **dependientes**. (Ojo: tampoco esto prueba causa. Quizás hacen las guías quienes ya venían mejor.)

## Probabilidad total
!ptree 1:0.5 2:0.3 3:0.2 ; D:0.02 B:0.98 ; D:0.03 B:0.97 ; D:0.05 B:0.95 | Tres máquinas; D es una pieza defectuosa

::: Bayes, sin fórmula
? Sale una defectuosa. ¿De qué máquina es más probable que venga?
Imagino 1000 piezas: 500, 300 y 200.
Defectuosas: 10, 9 y 10. En total, 29.
Máquina 3: {10/29}
= 34,5 % para la 1 y para la 3; 31 % para la 2
:::

La máquina 3 hace solo el 20 % de las piezas, pero tantas defectuosas como la 1. **Imaginar 1000 casos** evita casi todos los enredos.

## Sin y con reposición
Dos ases de un mazo de 40 con 4 ases: sin reponer, {4/40} · {3/39} = {1/130}. Reponiendo, {1/100}. El segundo factor *es* una probabilidad condicional.

## Dos preguntas que parecen iguales
Una familia tiene dos hijos. a) El mayor es varón: ¿probabilidad de que los dos lo sean? {1/2}. b) Al menos uno es varón: ¿y ahora? VV, VM, MV: **{1/3}**. Escribí el espacio muestral y vas a ver por qué.

## Repetir muchas veces: la binomial
Una jugadora convierte el 80 % de los tiros libres. De 5, ¿probabilidad de exactamente 4? Hay 5 lugares para el error: 5 · 0,8⁴ · 0,2 ≈ 0,41.

## Detector de spam
Suponé que el 40 % de los correos es spam. La palabra «ganaste» aparece en el 30 % del spam y en el 1 % de los demás. Llega uno con «ganaste». Calculá la probabilidad de que sea spam con 1000 correos imaginarios. Da más de 95 %. Así funcionan muchos filtros, combinando palabras. Revisá tu carpeta de spam (sin abrir enlaces) y elegí otra palabra. ¿Qué tan buena detective sería?
