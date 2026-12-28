## Tres números para un dron
Un dron está 40 m al este, 30 al norte y 120 hacia arriba del punto de despegue: (40; 30; 120). ¿A qué distancia? √(1600 + 900 + 14.400) = **130 m**. Es Pitágoras dos veces: primero en el piso, 50, y después con la altura.

## Producto escalar: todo sigue igual
u · v = u₁v₁ + u₂v₂ + u₃v₃. Da un número. Cero significa perpendiculares. Con u = (1; 2; −2) y v = (4; 1; 3): 4 + 2 − 6 = 0.

El ángulo entre las diagonales de un cubo: (1; 1; 1) y (−1; 1; 1). cos α = 1 : 3. α ≈ **70,5°**. No es 90 ni 60, como suele apostarse.

## Producto vectorial: algo nuevo
En el espacio, dos vectores tienen una dirección perpendicular a ambos. u × v la calcula. Se arma con tres determinantes:

::: (2; 1; 0) × (1; 3; 4)
? Tapo una columna por vez.
Primera: 1 · 4 − 0 · 3 = 4
Segunda, con signo cambiado: −(2 · 4 − 0 · 1) = −8
Tercera: 2 · 3 − 1 · 1 = 5
= (4; −8; 5)
:::

Control: (4; −8; 5) · (2; 1; 0) = 0 y (4; −8; 5) · (1; 3; 4) = 0. **Hacelo siempre**: detecta casi cualquier error. El signo de la segunda componente es el que más se olvida. <!--wrong-->

| Producto | Resultado | Sirve para |
| escalar | número | ángulos, perpendicularidad |
| vectorial | vector | áreas, normales |
| mixto | número | volúmenes, coplanares |

v × u = −(u × v): el sentido sigue la *regla de la mano derecha*.

## Áreas
|u × v| es el área del paralelogramo; la mitad, la del triángulo. Para A(1; 0; 0), B(0; 2; 0), C(0; 0; 3): AB × AC = (6; 3; 2), módulo 7. Área 3,5.

## Volúmenes y puntos en un mismo plano
El producto mixto es el determinante de los tres vectores. Su valor absoluto, el volumen de la caja inclinada que forman. El tetraedro ocupa **un sexto**. Si da 0, los tres están en un plano: la mesa no se tambalea.

## ¿Dependientes?
Tres vectores son linealmente independientes si ninguno se obtiene con los otros dos. En el espacio: determinante distinto de cero. Cuatro vectores de tres coordenadas son **siempre** dependientes.

## Llave y tuerca
Al apretar una tuerca, la fuerza está en un plano y el avance es perpendicular. El *momento* es r × F. Por eso una llave larga ayuda y empujar hacia el centro no sirve de nada: vectores paralelos, producto cero.

Con tres sorbetes y plastilina armá los ejes x, y, z. Con otros, representá (2; 1; 0) y (1; 3; 0). ¿Hacia dónde apunta su producto? Usá la mano derecha: índice, mayor, pulgar. Cambiá el orden. Después, modelá un tetraedro y calculá su volumen con coordenadas y con {1/3} · base · altura. ¿Coinciden?
