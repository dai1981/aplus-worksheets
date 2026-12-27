## Un volcán en el portátil

No se puede provocar un incendio para ver cómo avanza, ni esperar treinta años para saber si una presa aguantará. Pero sí se puede **imaginar con números**. Eso es un modelo; hacerlo funcionar paso a paso es una simulación.

Un mapa es un modelo de una ciudad. No tiene olores ni ruido, y precisamente por eso sirve. Modelar es decidir qué **se queda fuera**.

## Tres ingredientes

| Ingrediente | En un embalse |
| variable de estado | el agua que hay hoy |
| parámetros | lo que entra y lo que se gasta |
| regla | agua de mañana = agua de hoy + entra − sale |

La regla se repite. Un bucle es el motor de la simulación, y cada vuelta es un **paso de tiempo**.

```py
agua = 80
semana = 0
while agua > 50:
    agua = agua + 3 - 8
    semana = semana + 1
print(semana, agua)
---
6 50
```

Pregunta que contesta: ¿cuántas semanas faltan para bajar a 50 hm³? Seis. Cambia el 8 por un 6 (ahorrando agua) y verás que serían diez.

## Cuando crece según lo que hay

En una población, los nacimientos dependen de cuántos hay. Con un 50 % más cada mes:

::: Conejos en una isla
? Se sueltan 40 conejos. Cada mes hay un 50 % más. ¿Cuántos habrá a los tres meses?
Mes 1: 40 · 1,5 = 60
Mes 2: 60 · 1,5 = 90
Mes 3: 90 · 1,5 = 135
= 135 conejos
:::

A los dos años el modelo daría más de seiscientos mil. ¿Hay sitio? No. El modelo falla porque olvida que la hierba se acaba. Mira lo que ocurre si se añade un límite de 500:

!fn 0 14 0 600 2 100 40*1.5**x@0:6.6 500/(1+11.5*2.718**(-0.42*x)) | En verde, sin freno: la curva se escapa. En naranja, con un límite: se dobla y se acerca a 500.

Las dos empiezan casi igual. La diferencia aparece después, y por eso un modelo que acierta al principio puede equivocarse mucho más adelante.

## Meter el azar

Muchos fenómenos no se repiten igual. Entonces se tiran dados… miles de veces.

```py norun
import random
seises = 0
for i in range(6000):
    if random.randint(1, 6) == 6:
        seises = seises + 1
print(seises)
```

Cada ejecución da un número distinto, cerca de 1000. Con 60 tiradas puede salir 4 o 17; con 6000, casi nunca se aleja mucho. Más repeticiones, más confianza. Así se estudian las colas de un hospital o el tráfico de una rotonda.

## ¿Me puedo fiar?

Validar es comparar con la realidad. Si el modelo del embalse dice 62 y la medida es 61, bien. Si dice 62 y la medida es 40, hay que buscar **qué falta**: ¿la evaporación?, ¿una fuga?

Un modelo no es verdadero ni falso: es útil dentro de unos límites. Quien presenta una simulación debería decir siempre tres cosas:

- qué ha simplificado;
- con qué datos la ha comparado;
- hasta cuándo se fía de ella.

Las previsiones del tiempo lo hacen: a dos días afinan mucho, a diez ya hablan de probabilidad.

## Tu simulación, con lápiz

Modela la merienda de tu clase. Hay 60 galletas y 25 personas. En cada minuto, cada persona que aún quiere tira un dado: con 5 o 6 coge una galleta; si ya lleva tres, se retira. Simuladlo de verdad con garbanzos y dados y apuntad cuántas quedan cada minuto. Después programadlo. ¿Coinciden las curvas? Cambiad una regla y predecid **antes** de ejecutar qué ocurrirá.
