## La dama del té
Una señora aseguraba que distinguía, por el sabor, si primero se había servido la leche o el té. En lugar de discutir, el estadístico Ronald Fisher le preparó ocho tazas en desorden: cuatro de cada tipo. Si adivinara, ¿con qué probabilidad acertaría **todas**? Hay C(8, 4) = 70 maneras de escoger cuatro. Una sola es la correcta: {1/70} ≈ 0.014.

Si acierta, tienes dos opciones: ocurrió algo muy raro, o de verdad distingue. Eso es una prueba de hipótesis.

## Como un juicio
| Juicio | Estadística |
| se presume inocencia | H₀: no hay efecto |
| el fiscal presenta pruebas | los datos |
| ¿serían raras si fuera inocente? | valor p |
| estándar fijado de antemano | α, por ejemplo 0.05 |
| “no culpable” no es “inocente” | “no se rechaza H₀” no es “H₀ es cierta” |

Por eso la sospecha va en H₁ y el “no pasa nada” en H₀.

## El valor p, sin malentendidos
Es la probabilidad de ver datos **así de extremos o más**, *si H₀ fuera cierta*. No es:
- la probabilidad de que H₀ sea cierta;
- la probabilidad de haberte equivocado;
- el tamaño del efecto.

## Primero simulando
*Una marca dice que 50 % prefiere su refresco. En una prueba con 20 personas, 14 lo prefirieron.* Simula: 20 volados, cuenta águilas, repite 1 000 veces. En unas 58 de esas mil salen 14 o más. p ≈ 0.058. Con α = 0.05 **no** se rechaza que sea puro azar.

Catorce de veinte suena convincente (70 %) y no alcanza. Con 140 de 200, en cambio, sería contundente: la muestra importa.

::: Con la normal
? Un envase dice 500 g. σ = 10 g. En 25 envases la media fue 496. ¿Hay menos? α = 0.05
H₀: μ = 500; H₁: μ < 500.
z = (496 − 500) ÷ (10 ÷ √25) = −4 ÷ 2 = −2.
P(Z ≤ −2) = 0.0228.
= 0.0228 es menor que 0.05: se rechaza H₀
:::

La media de 25 varía menos que un envase: por eso σ se divide entre **√n**, no entre n.

## Una cola o dos
¿“Menor que”, “mayor que”? Una cola. ¿“Diferente”? Dos colas: duplica p. Decídelo **antes** de ver los datos; escoger después es hacer trampa.

## Dos maneras de equivocarse
| | H₀ cierta | H₀ falsa |
| Rechazo | error tipo I (alarma falsa) | acierto |
| No rechazo | acierto | error tipo II (se me escapó) |

α es la frecuencia de alarmas falsas que aceptas. En un detector de incendios preferirías muchas falsas alarmas; en una condena, casi ninguna.

## Buscar hasta encontrar
Prueba veinte ideas falsas con α = 0.05 y, en promedio, una saldrá “significativa” por azar. Si alguien publica solo esa, engaña. Una comunidad seria pide **repetir** el estudio.

## Significativo no es importante
Con un millón de personas, una diferencia de 0.1 mm puede tener p diminuto y no importar a nadie. Reporta también **cuánto** cambia.

## ¿Reconoces tu agua?
Repliquen a la dama del té: agua de garrafón y de otra marca, en ocho vasos iguales, cuatro y cuatro, sorteados y sin que quien sirve hable. Escriban H₀, H₁ y α antes de empezar. Con ocho vasos solo un acierto total da p menor que 0.05 (con seis aciertos, p ≈ 0.243). Redacten la conclusión en lenguaje de juicio y propongan cuántos vasos usarían para dar una oportunidad más justa a quien distingue “un poco”.
