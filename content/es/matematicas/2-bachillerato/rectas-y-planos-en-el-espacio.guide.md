## Qué necesita cada uno
| Objeto | Determinado por |
| recta | un punto y un director |
| plano | un punto y dos directores |
| plano | un punto y un **normal** |
| plano | tres puntos no alineados |
| plano | una recta y un punto exterior |

Todo problema empieza igual: «¿qué me dan y qué me falta?». Para un plano, casi siempre lo más corto es buscar el **normal**.

## La recta como corte de planos
r: x + y − z = 2, 2x − y + z = 1. Dos maneras de pasar a paramétricas:

1. Resolver el sistema con un parámetro. Sumando, 3x = 3, x = 1. y = 1 + z. Con z = λ: (1, 1 + λ, λ).
2. Director = n₁ × n₂ = (1, 1, −1) × (2, −1, 1) = (0, −3, −3), proporcional a (0, 1, 1). Y un punto, con z = 0: (1, 1, 0).

Las dos coinciden. Un director se puede **simplificar**; un punto, no.

## Planos con condiciones
::: Contiene a r: (1, 0, 2) + λ(2, 1, −1) y es paralelo a s de dirección (0, 1, 3)
? Tengo punto y dos directores.
n = (2, 1, −1) × (0, 1, 3) = (4, −6, 2)
Simplifico: (2, −3, 1)
2(x − 1) − 3(y − 0) + 1(z − 2) = 0
= 2x − 3y + z − 4 = 0
:::

Comprueba con otro punto de r, (3, 1, 1): 6 − 3 + 1 − 4 = 0. Bien.

Casos frecuentes:

- Plano perpendicular a una recta: el director **es** el normal.
- Plano que contiene a r y es perpendicular a π: directores, el de r y el normal de π.
- Recta perpendicular a π: su director es el normal de π.

## Qué falta en una ecuación
z = 3 es un plano horizontal, no una recta. x + y = 4 en el espacio también es un **plano**, vertical: z puede ser cualquiera. En dos dimensiones era una recta. Cuidado con el cambio.

## Forma continua con un cero
{(x − 1)//2} = {(y + 3)//0} = {z/5} se acepta como escritura: significa que y = −3 siempre. No se está dividiendo entre 0, es una notación. Y el punto es (1, **−3**, 0): cambia el signo.

## Proyectar un punto
Proyección de P(3, 4, 5) sobre z = 1: (3, 4, 1). Sobre un plano cualquiera:

1. Recta perpendicular al plano por P.
2. Corte de la recta y el plano. Ese es el punto.

Para el **simétrico**, un paso más: 2M − P.

## Una recta que corta a otras dos
Buscar la recta que pasa por P y corta a r y a s: haz el plano que contiene a P y a r, y el que contiene a P y a s. Su intersección es la solución. Dos planos sencillos en vez de un sistema monstruoso.

## Un tejado
Una casa de 8 m × 10 m tiene paredes de 3 m y un caballete a 5 m de altura en el centro. Coloca unos ejes, escribe los puntos del tejado, la ecuación de sus **dos** planos y la recta donde se cortan. ¿Qué ángulo forman? ¿Cuántos metros cuadrados de teja hacen falta? Dibújalo en GeoGebra 3D.
