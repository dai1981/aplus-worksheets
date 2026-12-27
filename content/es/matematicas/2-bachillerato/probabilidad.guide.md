## Traducir el enunciado
La mitad del problema es escribir bien los datos.

| Frase | Símbolo |
| «el 40 % lee» | P(L) = 0,4 |
| «**de los que** leen, el 30 %…» | P(· \| L) = 0,3 |
| «el 12 % lee **y** va al cine» | P(L ∩ C) = 0,12 |
| «ni lee ni va» | P(L̄ ∩ C̄) |
| «al menos una de las dos» | P(L ∪ C) |

«De los que», «entre los», «si sabemos que» → **condicionada**.

## Morgan ahorra trabajo
P(Ā ∩ B̄) = 1 − P(A ∪ B). «Ni una ni otra» es lo contrario de «alguna». Con P(A) = 0,5, P(B) = 0,3 y P(A ∩ B) = 0,1: unión 0,7, ninguna 0,3.

Solo una de las dos: 0,7 − 0,1 = **0,6**.

## Independencia: demuéstrala
No la supongas porque «suena» independiente. Comprueba P(A ∩ B) = P(A) · P(B). Arriba: 0,5 · 0,3 = 0,15, y no 0,1. **No** son independientes.

Si lo son, también lo son sus contrarios.

## Total y Bayes con mil personas
::: Un test
? Una enfermedad afecta al 2 %. El test detecta el 95 % de los enfermos y da falso positivo en el 4 % de los sanos. Alguien da positivo. ¿Está enfermo?
De 10 000 personas: 200 enfermas y 9800 sanas
Positivos: 190 enfermas y 392 sanas
190 : (190 + 392) = 190 : 582
= Solo un 32,6 %
:::

Con fórmulas: {(0,02 · 0,95)//(0,02 · 0,95 + 0,98 · 0,04)}. El **denominador** es la probabilidad total. Calcúlala primero: casi siempre es el apartado (a), y Bayes, el (b).

Imaginar 10 000 personas en vez de probabilidades hace el resultado evidente: los sanos son tantos que sus pocos errores ganan.

## Urnas
Una urna A tiene 3 rojas y 2 verdes; una B, 1 roja y 4 verdes. Tiro un dado: si sale 1 o 2, A; si no, B. P(roja) = {1/3} · {3/5} + {2/3} · {1/5} = {1/5} + {2/15} = **{1/3}**.

Si sale roja, P(venía de A) = {1/5} : {1/3} = **{3/5}**. Antes de sacar era {1/3}. La bola nos ha dado información.

## Contar cuando haga falta
De 7 chicos y 7 chicas elijo 2. «Dos chicas»: {7/14} · {6/13} = {3/13}. «Una de cada»: 2 · {7/14} · {7/13} = {7/13}. El «2» por los dos órdenes. O con combinaciones: 7 · 7 : C(14, 2) = 49 : 91.

## El fiscal y la lotería
«La probabilidad de que un inocente coincida con el ADN es de una entre un millón; luego es culpable con probabilidad del 99,9999 %.» Falso: confunde P(coincide | inocente) con P(inocente | coincide). En un país de 48 millones, unas 48 personas coincidirían por azar. Se llama **falacia del fiscal** y ha llevado a gente a la cárcel.

## Un filtro de spam
Toma 40 correos (o inventa asuntos) y clasifícalos en deseados y no deseados. Cuenta en cuántos de cada grupo aparece la palabra «gratis». Calcula con Bayes la probabilidad de que un correo con «gratis» sea spam. Añade una segunda palabra suponiendo independencia. ¿Qué correos se equivocan? ¿Es peor dejar pasar un spam o perder un mensaje importante?
