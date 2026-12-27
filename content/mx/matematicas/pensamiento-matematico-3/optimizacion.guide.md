## La caja sin tapa
Cartulina de 30 × 30 cm. Cortas un cuadrado de lado x en cada esquina y doblas. Con x chico, la caja es ancha y bajita; con x grande, alta y flaquita. En algún punto intermedio cabe más.

V(x) = x(30 − 2x)², con x de 0 a 15.

| x | 2 | 4 | 5 | 6 | 8 |
| V | 1 352 | 1 936 | **2 000** | 1 944 | 1 568 |

La derivada lo confirma sin tantear. V = 4x³ − 120x² + 900x. V′ = 12x² − 240x + 900 = 12(x − 5)(x − 15). x = 15 no deja base: V = 0. Queda **x = 5**, 2 000 cm³.

!draw 330 150 ; r 30 15 120 120 G ; r 30 15 20 20 W ; r 130 15 20 20 W ; r 30 115 20 20 W ; r 130 115 20 20 W ; t 90 80 "30 − 2x" 15 W ; t 40 30 "x" 12 K ; > 165,75 200,75 O "" ; p Y 220,65 290,65 310,45 240,45 ; p O 220,65 290,65 290,95 220,95 ; p N 290,65 310,45 310,75 290,95 ; t 212 85 "x" 13 K | Cortar, doblar, medir

## Traducir es lo difícil
1. Dibuja y nombra.
2. ¿Qué quieres hacer grande o chico? Esa es **la función**.
3. ¿Qué está fijo? Esa es **la condición**: úsala para eliminar una letra.
4. ¿Entre qué valores puede moverse x?
5. Deriva, iguala a 0, compara con los bordes.

No derives la condición. No derives con dos letras.

::: Corral junto al río
? 80 m de malla, un lado es el río y no se cerca. ¿Mayor área?
Ancho x (dos veces), largo 80 − 2x.
A = 80x − 2x². A′ = 80 − 4x = 0 → x = 20.
A″ = −4: máximo.
= 20 × 40 = 800 m²
:::

No es un cuadrado: al ahorrar un lado, conviene el doble de largo.

## La lata
Volumen fijo de 355 mL. ¿Qué forma usa menos metal? S = 2πr² + {2V/r}. S′ = 4πr − {2V//r²} = 0 → r³ = {V//2π} → r ≈ 3.84 cm, h ≈ 7.67 = **2r**. Tan alta como ancha. Las latas de refresco son más altas: la mano, el apilado y el grosor distinto de las tapas también cuentan. Un óptimo matemático responde solo a lo que incluiste en el modelo.

## Dinero
Ingreso I(q) = 60q − 0.1q²; costo C(q) = 20q + 1 500. Ganancia G = 40q − 0.1q² − 1 500. G′ = 40 − 0.2q = 0 → q = 200, G = $2 500.

Nota: G′ = 0 equivale a **I′ = C′**. Produce hasta que la pieza siguiente cueste lo mismo que deja.

## No olvides los bordes
Si la máquina solo hace 150 piezas, 200 no se puede. Como G crece hasta 200, lo mejor es 150: un borde, donde G′ **no** es 0.

## ¿Máximo o mínimo? Demuéstralo
Con f″, con el cambio de signo de f′, o comparando con los bordes. Una respuesta sin este paso está incompleta: podrías entregar el peor resultado.

## Camino más rápido
Estás en la arena y quieres llegar a alguien en el agua. Corres más rápido de lo que nadas: conviene correr un poco **de más**. La luz hace lo mismo al pasar del aire al agua; de ahí que un popote se vea quebrado.

## Empaque con menos desperdicio
Elijan un producto con caja o lata. Midan sus dimensiones, calculen volumen y superficie, y busquen con derivadas (o con hoja de cálculo) la forma de igual volumen y menor superficie. ¿Qué porcentaje de material se ahorraría? Den tres razones por las que la empresa quizá no la usa. Construyan en cartulina las dos versiones y escriban una recomendación que considere ambiente, transporte y uso.
