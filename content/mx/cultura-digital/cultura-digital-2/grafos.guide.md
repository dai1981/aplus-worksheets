## Puntos y rayas que sirven para todo
¿Qué tienen en común el Metro, una familia, los caminos de la sierra y tus contactos? Cosas y **relaciones** entre cosas. Si quitas todo lo demás, queda un grafo.

!pic mxd-metro | El plano no respeta distancias ni curvas. No importa: lo que cuenta es qué se conecta con qué.

| Situación | Vértice | Arista |
| Metro | estación | tramo |
| amistades | persona | amistad |
| carreteras | ciudad | camino |
| torneo | equipo | partido |

## Grado
Son las aristas que tocan un vértice. En el dibujo, Bellas Artes tiene grado 3.

::: Revisa tu dibujo
? Un grafo tiene 5 vértices con grados 2, 3, 3, 2 y 2. ¿Cuántas aristas tiene?
2 + 3 + 3 + 2 + 2 = 12.
Cada arista se contó dos veces: 12 ÷ 2 = 6.
= 6. Si la suma saliera impar, contaste mal.
:::

## Saludos de mano
Diez personas se saludan todas una vez. Cada una da 9 saludos: 10 × 9 = 90, pero cada saludo se contó doble. Son **45**.

```py
for n in (3, 5, 10, 18):
    print(n, "equipos:", n * (n - 1) // 2, "partidos")
---
3 equipos: 3 partidos
5 equipos: 10 partidos
10 equipos: 45 partidos
18 equipos: 153 partidos
```

La Liga MX tiene 18 equipos: con una vuelta, 153 partidos, 17 por equipo.

## Recorrer por capas
Para hallar el camino con **menos paradas**: visita a todos los vecinos, luego a los vecinos de los vecinos. Es la búsqueda en anchura.

!net Q=40,40 A=140,40 B=140,130 C=240,40 D=240,130 E=330,85 Q-A Q-B A-C B-D C-E D-E A-D 370x170 | Desde Q: primero A y B; después C y D; al final E.

::: Desde Q hasta E
? ¿Cuántas aristas tiene el camino más corto? ¿Cuántos hay de ese largo?
E está en la tercera capa: 3 aristas.
Q–A–C–E, Q–A–D–E y Q–B–D–E.
= 3 aristas, y tres caminos distintos.
:::

## Con pesos: menos paradas no es menos tiempo
Si las aristas dicen minutos, un camino de cuatro tramos cortos puede ganarle a uno de dos largos. Así deciden las aplicaciones de mapas: el tráfico cambia los pesos y la ruta cambia contigo.

## Caminar sin repetir
¿Puedes dibujar una figura sin despegar el lápiz ni repetir raya? Euler lo resolvió en 1736: se puede si hay **cero o dos** vértices de grado impar.

!draw 320 150 ; - 60,120 60,50 K 3 ; - 60,50 140,50 K 3 ; - 140,50 140,120 K 3 ; - 140,120 60,120 K 3 ; - 60,50 100,12 K 3 ; - 100,12 140,50 K 3 ; - 60,120 140,50 K 3 ; - 60,50 140,120 K 3 ; - 210,120 210,50 K 3 ; - 210,50 290,50 K 3 ; - 290,50 290,120 K 3 ; - 290,120 210,120 K 3 ; - 210,120 290,50 K 3 ; - 210,50 290,120 K 3 | La casita sí se puede; el cuadrado con sus diagonales, no. Cuenta los grados y verás por qué.

En la casita, empieza en una esquina de abajo y terminarás en la otra.

## Ojo con esto
- Dos dibujos distintos pueden ser **el mismo** grafo.
- Una línea que cruza a otra no crea un vértice.
- “Seguir” a alguien tiene dirección: se dibuja con flecha. “Ser amigos”, no.

## Tu colonia en un grafo
Elige ocho lugares por los que pasas. Dibuja los que se conectan a pie y escribe los minutos. Halla el camino más corto entre tu casa y la escuela, y uno que evite una arista “cerrada por obras”. ¿Qué lugar, si desapareciera, dejaría a otros incomunicados? Ese vértice es crítico.
