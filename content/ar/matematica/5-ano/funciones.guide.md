## Una cadena de máquinas
En una casa de cambio, el importe pasa por dos máquinas. f descuenta $500 de comisión fija; g cobra 2 % de impuesto y entrega el 98 %. ¿Da lo mismo el orden? Con $10.000:

- Primero f, después g: (10.000 − 500) · 0,98 = $9.310
- Primero g, después f: 9800 − 500 = $9.300

No da lo mismo. Eso es **componer**: (g ∘ f)(x) = g(f(x)). Se lee de derecha a izquierda, y casi nunca se puede invertir.

## Dominio: las tres alarmas
| Aparece | Exijo |
| un denominador | distinto de 0 |
| una raíz cuadrada | lo de adentro ≥ 0 |
| un logaritmo | lo de adentro > 0 |

::: f(x) = {√(x + 4)//x − 1}
? Raíz: x ≥ −4. Denominador: x distinto de 1.
= [−4; 1) ∪ (1; +∞)
:::

Si hay varias alarmas, tienen que cumplirse **todas**.

## Componer con fórmulas
f(x) = x² + 1, g(x) = 2x − 3. (g ∘ f)(x) = 2(x² + 1) − 3 = 2x² − 1. (f ∘ g)(x) = (2x − 3)² + 1 = 4x² − 12x + 10. Reemplazá *toda* la x por la expresión entera, entre paréntesis. No es un producto. <!--wrong-->

## Inversa: deshacer
y = 3x − 5. Despejo: x = {y + 5//3}. Cambio nombres: f⁻¹(x) = {x + 5//3}. Control: f(4) = 7 y f⁻¹(7) = 4.

f⁻¹ **no es** 1 : f. Es la función que vuelve atrás.

Solo tiene inversa la que no repite valores (inyectiva). x² no la tiene en todos los reales: 9 viene de 3 y de −3. Si la restringís a x ≥ 0, la inversa es √x.

!fn -1 5 -1 5 1 1 x^2@0:2.3 sqrt(x)@0:5 ~x | x² (para x ≥ 0) y √x: un espejo en la recta y = x

## Mover y deformar
| Fórmula | Efecto |
| f(x − 2) | 2 a la derecha |
| f(x) − 2 | 2 hacia abajo |
| 3 · f(x) | se estira en vertical |
| f(3x) | se comprime en horizontal |
| módulo de f(x) | lo negativo se da vuelta hacia arriba |

Lo que está *adentro* actúa sobre la x, y al revés de lo que parece.

## Asíntotas
{2x + 1//x − 3}: vertical en x = 3. Horizontal en y = 2, porque para x enorme el 1 y el −3 casi no pesan: 2x sobre x.

## Biyectivas y claves
Un cifrado necesita una función con inversa: si dos letras se transforman en la misma, nadie puede descifrar. Con letras numeradas del 0 al 26, x → 2x + 5 (resto de dividir por 27) sí tiene inversa; x → 3x + 5, no. ¿Por qué?

## Cifrado compuesto
Inventá dos funciones con inversa, f y g, sobre los números del 0 al 26. Cifrá una palabra con g ∘ f. Para descifrar hay que aplicar las inversas, pero ¿en qué orden? Pensá en ponerse medias y zapatillas, y en sacárselas. Intercambiá mensajes. ¿Cuánto tarda alguien en romperlo contando las letras más frecuentes del castellano?
