## Siete puentes y ninguna solución

En 1736 los vecinos de Königsberg se preguntaban si podían dar un paseo cruzando sus siete puentes una sola vez cada uno. Leonhard Euler dibujó cada zona de tierra como un punto y cada puente como una línea. De un vistazo demostró que **era imposible**. Con ese dibujo nacieron los grafos.

A Euler no le importó la forma de las islas. Solo qué está unido con qué.

## Puntos y líneas

!net Faro=50,50 Centro=170,50 Playa=300,50 Monte=170,150 Faro-Centro Centro-Playa Centro-Monte Monte-Playa 350x190 | Cuatro barrios inventados y las líneas de autobús que los unen.

- Los puntos son **vértices**; las líneas, **aristas**.
- El **grado** de un vértice es cuántas aristas llegan a él. Centro tiene grado 3; Faro, grado 1.

Da igual que las líneas se crucen o sean curvas. Dos dibujos distintos pueden ser el mismo grafo.

## La cuenta que siempre cuadra

Suma los grados del dibujo: 1 + 3 + 2 + 2 = 8. Aristas: 4. Justo el doble. No es casualidad: cada arista tiene dos extremos y se cuenta dos veces, una en cada punta.

::: ¿Se puede?
? En un grupo de 5 amigos, cada uno dice que se ha hecho foto con exactamente 3 de los otros. ¿Es posible?
Cada amigo es un vértice de grado 3.
La suma de los grados sería 5 × 3 = 15.
Tendría que ser el doble de un número entero, y 15 es impar.
= Imposible: alguien se equivoca
:::

## El truco de los puentes

Al pasar por un barrio, entras por un puente y sales por otro: se gastan de dos en dos. Por eso un vértice de grado **impar** solo puede ser el principio o el final del paseo. Si hay más de dos vértices impares, no hay paseo que valga. En Königsberg los cuatro eran impares.

Úsalo con los dibujos de «sin levantar el lápiz»: cuenta los vértices impares antes de empezar. Con cero o con dos, se puede.

## Buscar el camino más corto

¿Cuántos autobuses hay que coger de Faro a Playa? El recorrido **en anchura** avanza por capas, como las ondas de una piedra en el agua.

!cells Faro / Centro / Playa Monte noidx | Capa 0, capa 1 y capa 2.

Playa aparece en la capa 2: dos autobuses. Ningún otro camino puede tener menos, porque ya habría salido en una capa anterior.

Ojo: esto cuenta **aristas**, no minutos. Si un tramo dura el triple, hace falta poner pesos y sumar.

## Escribir un grafo en Python

Un diccionario viene de maravilla: cada vértice guarda la lista de sus vecinos.

```py
g = {"Faro": ["Centro"],
     "Centro": ["Faro", "Playa", "Monte"],
     "Playa": ["Centro", "Monte"],
     "Monte": ["Centro", "Playa"]}
for v in g:
    print(v, len(g[v]))
---
Faro 1
Centro 3
Playa 2
Monte 2
```

¿Reconoces los números? Son los grados.

## ¿Dónde está el grafo?

| Situación | Vértices | Aristas |
| red de amistades | personas | ser amigos |
| cadena alimentaria | seres vivos | quién come a quién |
| instalación eléctrica | aparatos | cables |

En la segunda la relación tiene **sentido**: el zorro come conejos, no al revés. Esas aristas se dibujan con flecha y el grafo se llama dirigido.

## Dibuja tu clase

Pide a ocho compañeros que digan con quién han hablado hoy. Dibuja el grafo. Señala el vértice de mayor grado y comprueba la suma de los grados. Después borra a una persona: ¿sigue siendo una sola pieza? Quien al faltar parte el grafo en dos es un **puente** entre grupos, aunque no sea quien tiene más amigos.
