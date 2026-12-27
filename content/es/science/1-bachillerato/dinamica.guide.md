## El tren que no arranca con las vagonetas pegadas
Los maquinistas de antiguos mercancías retrocedían un poco antes de arrancar. ¿Para qué? Para que los enganches quedaran flojos. Así la máquina movía primero un vagón, luego otro... y nunca tenía que vencer el rozamiento **estático** de todos a la vez. Era dinámica aplicada, sin una sola ecuación.

## El método, sin atajos
1. **Aísla** cada cuerpo.
2. Dibuja las fuerzas que **otros** le hacen: peso, normal, tensión, rozamiento.
3. Elige ejes: uno, en la dirección en que se moverá.
4. Escribe ΣF = m·a en cada eje.
5. Resuelve el sistema y **piensa si es razonable**.

## Rozamiento: una desigualdad disfrazada
Mientras no desliza, vale lo justo para impedirlo: Fr ≤ μₑ·N. Solo al deslizar es Fr = μd·N.

::: ¿Se mueve o no?
? Un arcón de 40 kg, μₑ = 0,5, μd = 0,4. Empujas con 150 N. ¿Qué rozamiento hay? ¿Y con 250 N?
N = 40 · 9,8 = 392 N
Máximo estático: 0,5 · 392 = 196 N
Con 150 N: no llega. El rozamiento vale **150 N** y no se mueve.
Con 250 N: desliza. Fr = 0,4 · 392 = 156,8 N
a = (250 − 156,8) : 40 = 2,33
= 150 N en reposo; con 250 N, a = 2,33 m/s².
:::

Contestar «196 N» a la primera pregunta es el error más común del tema.

## Plano inclinado
!draw 340 180 ; f W "M30 160 L310 160 L310 40 Z" ; f L "M162 103 L218 80 L204 48 L149 72 Z" ; > 183,76 183,152 R "" ; > 183,76 158,18 B "" ; > 211,64 268,40 G "" ; t 197 142 "P" 15 ; t 142 24 "N" 15 ; t 276 28 "Fr" 15 ; t 74 154 "α" 14 | Un bloque que baja: el rozamiento va hacia arriba.

Hacia abajo: m·g·sen α − μ·m·g·cos α = m·a → **a = g·(sen α − μ·cos α)**.

El ángulo en que empieza a deslizar cumple **tan α = μₑ**. Así se mide un coeficiente con una tabla y un transportador.

## Cuerpos enlazados
Con una cuerda sin masa, los dos cuerpos tienen la **misma aceleración** y la **misma tensión**.

::: Máquina de Atwood
? De una polea cuelgan 6 kg y 4 kg. Halla la aceleración y la tensión.
Fuerza que desequilibra: (6 − 4) · 9,8 = 19,6 N
Masa que se mueve: 10 kg → a = 1,96 m/s²
Cuerpo de 4 kg: T − 39,2 = 4 · 1,96
T = 47,04
= 1,96 m/s² y 47 N. Comprueba: la tensión está **entre** los dos pesos, 39,2 y 58,8.
:::

## Curvas
La resultante hacia el centro **es** m·v² : R.
- Curva plana: μ·m·g ≥ m·v² : R → v máx. = √(μ·g·R). No depende de la masa: el camión y la moto tienen el mismo límite.
- Peralte sin rozamiento: tan β = v² : (R·g).
- *Loop*: arriba, v mín. = √(g·R).

Con lluvia, μ baja de 0,8 a 0,4 y la velocidad límite cae un 30 %. No la mitad: es una raíz.

La «fuerza centrífuga» solo aparece si mides **desde dentro** del coche, un sistema no inercial. Desde la acera, no existe.

## Momento lineal
p = m·v. Un impulso lo cambia: F·Δt = Δp. Doblar las rodillas al caer multiplica por diez el tiempo y divide por diez la fuerza.

Sin fuerzas externas, **p total se conserva**, siempre. La energía cinética, solo en los choques elásticos.

::: Choque en cadena
? Un vagón de 20 t a 3 m/s se engancha a otro de 10 t parado. ¿Velocidad final? ¿Cuánta energía cinética se pierde?
20 · 3 = 30 · v → v = 2 m/s
Antes: ½ · 20 000 · 9 = 90 000 J
Después: ½ · 30 000 · 4 = 60 000 J
= 2 m/s. Se pierden 30 000 J en deformación, ruido y calor.
:::

Un cohete no «se apoya en el aire»: expulsa gas hacia atrás y se lleva el momento contrario. Funciona mejor en el vacío.

## Satélites en una línea
G·M·m : r² = m·v² : r → v = √(G·M : r). La masa del satélite se cancela. Más alto, **más lento**.

## Errores que se ven venir
- Poner N = m·g en una rampa o cuando alguien tira en diagonal.
- Sumar acción y reacción en el mismo cuerpo.
- Tratar los momentos como números: tienen **signo**.
- Escribir la «fuerza de la inercia» como una fuerza más.

## Mide μ con el móvil
Pon una moneda sobre un libro y levántalo despacio. Mide el ángulo con la aplicación de nivel justo cuando desliza. μₑ = tan α. Repite diez veces con distintas superficies. ¿Cambia si pones tres monedas pegadas? Debería salir igual: explica por qué.
