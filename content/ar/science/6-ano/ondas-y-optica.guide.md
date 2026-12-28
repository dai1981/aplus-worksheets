## La acústica del Colón
En el Teatro Colón un susurro del escenario llega a la última fila. Cuando lo restauraron, midieron el **tiempo de reverberación** antes y después, y cuidaron desde el relleno de las butacas hasta el barniz. ¿Qué hace el sonido al rebotar tantas veces y por qué a veces se refuerza y a veces se borra?

## La ecuación de onda, leída por partes
y = A · sen (2π · (t : T − x : λ))

| Símbolo | Qué es | De qué depende |
| A | amplitud | energía (crece con A²) |
| f = 1 : T | frecuencia | de la **fuente** |
| v | velocidad | del **medio** |
| λ = v : f | longitud de onda | de los dos |

Al cambiar de medio, **f no cambia**; v y λ, sí.

## Sonido
Nivel en decibeles: β = 10 · log (I : I₀). Sumar dos fuentes iguales: +3 dB. Diez veces más intensidad: +10 dB. Más de 85 dB durante horas daña el oído **sin vuelta**. En un recital, tapones.

**Doppler**: la sirena sube de tono al acercarse. Los radares de lluvia lo usan para saber hacia dónde va el granizo en Mendoza, y los médicos, para medir el flujo de sangre.

## Interferencia y ondas estacionarias
Diferencia de camino = n · λ: se refuerzan. = (n + ½) · λ: se cancelan. Los auriculares con cancelación suman la onda **opuesta**.

En una cuerda fija en los dos extremos: λ = 2L : n, f = n · v : (2L).

!fn 0 10 -3 3 2 1 2.6*sin(0.31416*x)@0:10 1.8*sin(0.62832*x)@0:10 1.2*sin(0.94248*x)@0:10 | Tres primeros armónicos de una cuerda. El charango y el bandoneón pueden dar la misma nota: cambia la mezcla de armónicos, el timbre.

::: Traste 12
? La cuerda de la guitarra mide 65 cm y da 110 Hz. ¿Dónde pisar para 220 Hz?
f es inversa a L.
El doble de f, la mitad de L.
= A 32,5 cm: el traste 12.
:::

## Refracción y reflexión total
n = c : v. n₁ · sen i = n₂ · sen r. Al entrar a un medio **más** lento, el rayo se acerca a la normal.

Ángulo límite: sen L = n₂ : n₁. Solo existe si va de n mayor a menor.

::: Fibra
? Núcleo n = 1,48, revestimiento 1,46. ¿Ángulo límite?
sen L = 1,46 : 1,48 = 0,9865.
= 80,6°. Los rayos que van casi paralelos quedan atrapados kilómetros.
:::

La Red Federal de Fibra Óptica recorre más de 30.000 km del país.

## Lentes con las normas DIN
Luz de izquierda a derecha. Hacia la derecha, positivo. 1 : s′ − 1 : s = 1 : f. Aumento: y′ : y = s′ : s.

!draw 320 170 ; - 10,86 310,86 K 1 ; > 160,146 160,26 B "" ; > 60,86 60,50 O "" ; - 60,50 160,50 R 2 ; - 160,50 290,133 R 2 ; - 60,50 288,130 R 2 ; > 283,86 283,127 O "" ; o 216 86 3 K ; o 104 86 3 K ; t 216 104 "F′" 13 K ; t 104 104 "F" 13 K ; t 44 48 "objeto" 12 K ; t 262 150 "imagen" 12 K | Dos rayos bastan: el paralelo pasa por F′; el que va al centro no se desvía.

::: Proyector
? f = +20 cm, objeto a 25 cm (s = −25). ¿Imagen?
1 : s′ = 1 : 20 − 1 : 25 = 0,05 − 0,04 = 0,01.
s′ = 100 cm. Aumento: 100 : (−25) = −4.
= Real, invertida, cuatro veces mayor. Por eso la diapositiva se pone al revés.
:::

| Defecto | Enfoca | Lente |
| miopía | delante de la retina | divergente (−) |
| hipermetropía | detrás | convergente (+) |
| presbicia | cerca no puede | convergente, para leer |
| astigmatismo | distinto según el eje | cilíndrica |

## Difracción y polarización
Una onda rodea obstáculos del tamaño de su λ. El sonido dobla la esquina; la luz, no, porque su λ es de 0,0005 mm. La **doble rendija** de Young mostró que la luz es onda.

!pic ar-rendijas | Franjas claras: los caminos difieren en un número entero de λ.

Solo las ondas **transversales** se polarizan. Los anteojos polarizados cortan el reflejo de la ruta. El sonido no se puede polarizar.

## Seguridad y sentido común
Ningún láser a los ojos ni a los aviones: es un delito y ciega. Eclipse: solo con filtro certificado.

## Medir el ancho de un pelo
Láser rojo (650 nm) contra una pared a 3 m, pelo delante del haz. Aparecen manchas. a = λ · D : x, con x la distancia del centro al primer oscuro. Si x = 2,4 cm, a = 81 µm. Compará pelos de tres personas distintas.
