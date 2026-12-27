## Nueve cocineros y un huevo

Un huevo tarda diez minutos en cocerse. Con nueve cocineros sigue tardando diez. En cambio, pelar noventa patatas entre nueve va muy rápido. La pregunta del paralelismo es siempre la misma: **¿qué partes del trabajo no dependen de las otras?**

## Dependencias: quién espera a quién

Una paella se puede dibujar como un grafo:

!net Fuego=60,40 Caldo=60,120 Sofrito=180,40 Arroz=290,80 Fuego>Sofrito Caldo>Arroz Sofrito>Arroz 350x160 | El caldo se hace mientras tanto. El arroz tiene que esperar a los dos.

Lo que no está unido por flechas puede ir a la vez. El tiempo total lo marca el camino más largo, no la suma de todo.

## La parte que no se deja repartir

::: Montar un vídeo
? Preparar el proyecto lleva 12 s y no se puede repartir. Procesar las escenas lleva 96 s y sí se puede. ¿Cuánto tarda con 1, con 4 y con 8 procesadores?
Con 1: 12 + 96 = 108 s
Con 4: 12 + 96 : 4 = 12 + 24 = 36 s
Con 8: 12 + 96 : 8 = 12 + 12 = 24 s
= 108 s, 36 s y 24 s
:::

De uno a cuatro procesadores se gana muchísimo. De cuatro a ocho, bastante menos. Y aunque pusiéramos un millón, nunca bajaría de **12 segundos**. Es la ley de Amdahl: manda la parte que no se puede repartir.

!fn 0 16 0 120 2 20 12+96/x@1:16 12@0:16 | El tiempo baja deprisa al principio y después se pega a la línea de los 12 s.

## ¿Cuántas veces más rápido?

La **aceleración** compara el tiempo con uno y con varios: 108 : 36 = 3. Con cuatro procesadores va tres veces más rápido, no cuatro. El que falta se pierde esperando.

```py
for n in [1, 2, 4, 8]:
    t = 12 + 96 / n
    print(n, t, round(108 / t, 1))
---
1 108.0 1.0
2 60.0 1.8
4 36.0 3.0
8 24.0 4.5
```

## Un mismo dato, dos manos

En una cuenta hay 100 €. Dos cajeros leen el saldo a la vez: 100. Uno retira 30 y escribe 70. El otro retira 50 y escribe 50. Han salido 80 € y el saldo dice 50, cuando debería decir 20. Se llama **condición de carrera**.

La solución se parece al pestillo de un baño: mientras uno cambia el dato, el otro espera. Paralelizar bien es también saber cuándo **no** hacerlo.

## Repartir entre ordenadores lejanos

En un sistema distribuido, los que colaboran son equipos distintos unidos por una red. Tu buscador, el correo y los juegos en línea funcionan así.

| Ventaja | Precio que se paga |
| si uno cae, otro sigue | hay que mantener copias iguales |
| el servidor está más cerca | los mensajes tardan en viajar |
| se añade otro equipo y ya | es más difícil encontrar un fallo |

«La nube» no flota: son edificios llenos de servidores, con mucha electricidad y mucha refrigeración. En España hay varios.

También hay proyectos de ciencia en los que miles de personas prestan su ordenador cuando no lo usan, para buscar señales de radio en el espacio o estudiar cómo se pliegan las proteínas.

## Experimento con naipes

Ordenad una baraja de 40 cartas, cronómetro en mano. Primero, una persona sola. Después, cuatro: cada una ordena un palo y al final se juntan. ¿Habéis tardado la cuarta parte? Medid cuánto dura **separar** los palos y **juntar** los montones: esa es vuestra parte no repartible. Calculad la aceleración y predecid qué pasaría con diez personas. Luego comprobadlo: suele haber codazos.
