## Sesenta segundos de ventaja
Desde 1991 funciona en la Ciudad de México un sistema de alerta sísmica, de los primeros del mundo. Los sismos grandes suelen empezar en la costa del Pacífico, a cientos de kilómetros. Los sensores están allá; las bocinas, acá.

!pic mxd-alerta | Las ondas de radio le ganan a las del sismo.

::: La carrera
? Un sismo a 300 km, con ondas fuertes a 4 km/s. El sistema tarda 10 s en detectar y decidir. ¿Cuánto aviso hay?
300 ÷ 4 = 75 s.
75 − 10 = 65 s.
= Cerca de un minuto. El 19 de septiembre de 2017 el epicentro estaba a 120 km y casi no hubo ventaja.
:::

Es un **sistema distribuido**: muchos equipos separados que cooperan. No confía en un solo sensor: varios deben coincidir, para no dar falsas alarmas, y si uno falla, los demás siguen.

## Trabajar a la vez
Tamales para una fiesta: untar, rellenar y envolver se reparte entre seis tías. Cocerlos tarda hora y media con una tía o con veinte.

| Se reparte | No se reparte |
| untar hojas | cocer |
| calificar exámenes | leer un libro en orden |
| pintar cuadros de un video | esperar una respuesta |

## El límite
::: Con más tías
? Preparar: 120 min, repartible. Cocer: 90 min. ¿Cuánto tardan 1, 4 y 12 personas?
1: 120 + 90 = 210.
4: 120 ÷ 4 = 30; 30 + 90 = 120.
12: 120 ÷ 12 = 10; 10 + 90 = 100.
= De 4 a 12 personas solo se ganan 20 minutos. Ni con mil bajarías de 90.
:::

!fn 1 12 0 220 1 40 120/x+90@1:12 | Minutos según el número de personas. La curva se pega a los 90 de la cocción.

```py
for n in (1, 2, 4, 8, 16):
    t = 90 + 120 / n
    print(n, t, "min; aceleración", round(210 / t, 2))
---
1 210.0 min; aceleración 1.0
2 150.0 min; aceleración 1.4
4 120.0 min; aceleración 1.75
8 105.0 min; aceleración 2.0
16 97.5 min; aceleración 2.15
```

Eso se conoce como **ley de Amdahl**: manda la parte que no se puede repartir.

## Estorbarse
Dos cajeros descuentan el mismo boleto de concierto.

> Caja 1 lee: queda 1. /
> Caja 2 lee: queda 1. /
> Caja 1 vende. Caja 2 vende. /
> ==Hay dos personas para un asiento.==

Se arregla con un **candado**: mientras uno lee y escribe, el otro espera. Si abusas de los candados, vuelves a hacer fila.

## Copias por si acaso
::: ¿Cuántas copias?
? Un servidor falla 1 de cada 100 días. Si guardas en tres independientes, ¿qué tan probable es que fallen los tres el mismo día?
{1/100} × {1/100} × {1/100}.
= 1 en un millón. Pero si están en el mismo edificio y se inunda, no son independientes.
:::

Por eso las copias se guardan en **ciudades distintas**.

## Ciencia entre todos
Hay proyectos en los que miles de voluntarios prestan su computadora mientras duermen para buscar medicinas. El observatorio HAWC, en el volcán Sierra Negra de Puebla, reparte sus datos entre centros de varios países.

## Malentendidos
- “Ocho núcleos, ocho veces más rápido.” Solo si todo se reparte y nadie espera.
- “Distribuido y paralelo es igual.” En el paralelo se busca velocidad; en el distribuido, muchas veces, **resistir**.
- “La nube nunca se cae.” Se cae, y arrastra a quien no tenía plan B.

## Sumar en equipo
Repartan 32 números. Primero, una persona los suma. Luego dos, cuatro y ocho; al final alguien junta los resultados. Midan el tiempo y hagan la gráfica. ¿Con cuántas personas dejó de valer la pena? ¿En qué se fue el tiempo: en sumar o en **ponerse de acuerdo**?
