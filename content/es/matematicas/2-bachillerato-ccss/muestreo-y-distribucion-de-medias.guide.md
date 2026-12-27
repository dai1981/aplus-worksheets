## Probar la sopa
Para saber si una sopa está salada no te la bebes entera: remueves y pruebas una cucharada. **Remover** es lo importante. Una muestra pequeña y bien mezclada vale más que un cubo sacado solo del fondo.

En 1936, una revista estadounidense preguntó a más de dos millones de personas y falló el resultado de las elecciones. Sus listas eran de abonados al teléfono y dueños de coches: gente con más dinero. Tamaño enorme, muestra **sesgada**.

## Tres maneras de remover
| Tipo | Cómo | Cuándo |
| simple | sorteo | hay lista completa |
| sistemático | uno de cada k | lista larga |
| estratificado | cuotas por grupos | grupos distintos |

Preguntar a quien pasa por la puerta no es aleatorio, aunque lo parezca.

::: Estratificado proporcional
? Un pueblo tiene 1200 jóvenes, 3000 adultos y 1800 mayores. Muestra de 200.
Total: 6000. Fracción: 200 : 6000 = {1/30}
Jóvenes: 40; adultos: 100; mayores: 60
= 40 + 100 + 60 = 200
:::

Si salen decimales, redondea y comprueba que la **suma** sigue siendo la pedida.

## La media también varía
Cada muestra da una media distinta. Si apuntas muchas medias, aparece una nueva distribución, más estrecha que la de los datos.

!draw 340 190 ; - 20,165 320,165 K 2 ; c #2f7fc4 3 "M30 163C90 160 110 110 170 110C230 110 250 160 310 163" ; c #d98a1f 3 "M110 163C145 160 150 20 170 20C190 20 195 160 230 163" ; t 76 116 "datos" 15 B ; t 236 46 "medias" 15 R ; t 170 184 "μ" 16 K | Mismo centro, mucha menos dispersión.

- Centro: el mismo, μ.
- Desviación: {σ//√n}, el **error típico**.

Una persona de 2 metros es rara; un grupo de 50 con media de 2 metros, casi imposible.

## La raíz cuesta cara
Para reducir el error a la mitad necesitas **cuatro** veces más datos. Para la décima parte, cien veces más. Por eso las encuestas suelen quedarse entre 1000 y 3000 personas.

## Calcular
El gasto por cliente de una tienda sigue N(34, 9). Se eligen 81 clientes. ¿Probabilidad de que la media supere los 36 €?

Error típico: 9 : 9 = 1. z = 36 − 34 = 2. P = 1 − 0,9772 = **0,0228**.

Y de que **un** cliente gaste más de 36: z = 2 : 9 = 0,22, P ≈ 0,41. No olvides dividir entre √n cuando preguntan por la media.

## Total en vez de media
«¿Superarán entre los 81 los 2800 €?» 2800 : 81 ≈ 34,57. Es una pregunta sobre la **media** disfrazada.

## Teorema central del límite
Los sueldos no siguen una campana. Pero la *media* de 30 o más sueldos elegidos al azar, casi sí. El teorema no pide que la población sea normal: pide **n grande**.

## Proporciones
Si el 60 % recicla y preguntas a 150: p̂ sigue N(0,6; √(0,6 · 0,4 : 150)) = N(0,6; 0,04). Obtener menos de un 52 % ocurriría un 2,3 % de las veces.

## Dados y campanas
Tira un dado 40 veces y dibuja las barras: más o menos planas. Ahora tira cinco dados, calcula la media, y repítelo 40 veces. Dibuja las barras de las medias. ¿Dónde se amontonan? Si puedes, hazlo con una hoja de cálculo y 30 dados. Acabas de **ver** el teorema central del límite.
