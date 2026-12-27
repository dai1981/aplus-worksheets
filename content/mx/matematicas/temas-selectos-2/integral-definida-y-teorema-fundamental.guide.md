## La gráfica de tu consumo
La potencia que usa una casa cambia a cada hora: el refrigerador, la plancha, los focos. El medidor suma todo eso y te cobra **energía**. Potencia (kW) por tiempo (h): kWh. Tu recibo de luz es una integral definida.

## Dos ideas que se deshacen
!flow posición ; velocidad ; aceleración | Hacia la derecha se deriva; hacia la izquierda se integra

Dibuja las tres, alineadas. Donde la posición tiene cima, la velocidad cruza el eje. Donde el área acumulada crece más rápido, la curva de abajo está más alta.

## El mismo teorema en dos versiones
1. La derivada del área acumulada es la función: si A(x) = ∫ de a a x de f, entonces A′ = f.
2. ∫ de a a b de f = F(b) − F(a).

La primera explica; la segunda calcula. Ejemplo de la primera: la derivada de ∫ de 1 a x de √(t³ + 1) dt es √(x³ + 1), **sin integrar nada**.

## |x|, una función con esquina
∫ de −1 a 1 de |x| dx. Geometría: dos triángulos de base 1 y altura 1: {1/2} + {1/2} = 1. Con antiderivada hay que **partir** en 0, porque |x| es −x a la izquierda y x a la derecha.

::: Área entre curvas
? Región entre y = 6x − x² y y = 2x
Cortes: 6x − x² = 2x → x = 0 y x = 4.
Arriba menos abajo: 4x − x².
∫ de 0 a 4: 2x² − {x³//3} = 32 − 21.33.
= {32/3} ≈ 10.67
:::

!fn 0 7 0 12 1 2 6*x-x^2@0:6 2*x@0:6 .A,4,8 | La región está entre la parábola y la recta, de 0 a 4

Prueba un punto en medio para saber cuál va arriba: x = 1 da 5 contra 2. Si las curvas se cruzan otra vez adentro, parte la integral.

## Balance contra área
∫ de 0 a 3 de (x² − 2x) dx = 9 − 9 = 0. ¿Área cero? No: de 0 a 2 está abajo (−{4/3}) y de 2 a 3, arriba ({4/3}). Área total {8/3}. Antes de integrar, **busca los ceros**.

## Valor promedio
La temperatura durante 12 horas fue T(t) = 18 + 2t − {t²//6}. Para el promedio, integra de 0 a 12 y divide entre 12. La integral vale 216 + 144 − 96 = 264, y 264 ÷ 12 = 22 °C. Es la altura del rectángulo con la misma área. No es el promedio de los extremos: T(0) = 18 y T(12) = 18.

## Un volumen con la misma idea
Rebana un cono en monedas. Cada una: π(radio)² × espesor. Suma infinita: ∫. Para un cono de radio r y altura h, el radio a altura x (desde la punta) es {rx/h}; π{r²//h²} · {h³//3} = {1/3}πr²h. Aquí está, por fin, la explicación del **tercio** que en secundaria comprobaste con arena.

## Deslices
- Evaluar F en un solo límite.
- Perder el signo: F(3) − F(−2) lleva paréntesis.
- Usar el teorema cruzando una pared infinita: ∫ de −1 a 1 de {1//x²} no es −2. Una función positiva jamás daría negativo.

## Auditoría eléctrica
Hagan una tabla de los aparatos de una casa: potencia en kW y horario de uso. Dibujen la potencia total contra la hora (una gráfica de escalones), calculen el área del día y multipliquen por el número de días. Comparen con el recibo. ¿Qué aparato aporta más área: el de mayor potencia o el que está encendido más tiempo? Propongan dos cambios y calculen el ahorro anual en kWh.
