## El papel que llega a la Luna
Una hoja mide 0.1 mm de grueso. Dóblala: 0.2. Otra vez: 0.4. Tras 10 dobleces, 10 cm. Tras 42 (si pudieras), 0.1 × 2⁴² mm ≈ 440 000 km: más que la distancia a la Luna. La exponencial empieza modesta y luego arrasa. Nuestra intuición, acostumbrada a sumar, casi siempre se queda corta.

## Sumar contra multiplicar
| t | 0 | 1 | 2 | 3 | 4 |
| lineal +3 | 5 | 8 | 11 | 14 | 17 |
| exponencial ×3 | 5 | 15 | 45 | 135 | 405 |

Prueba para reconocerla: ¿el **cociente** entre valores seguidos es constante? El factor es la base.

Crece 7 % por año: b = 1.07. Disminuye 12 %: b = 0.88. Error típico: escribir 0.12.

## ¿Qué deshace a 2ˣ?
“¿Cuántas veces duplico para llegar a 64?” Seis. Eso es log₂ 64 = 6. **Un logaritmo es un exponente.** Preguntar log₁₀ 1 000 es contar los ceros.

!fn -3 6 -3 6 1 1 2^x log(x)/log(2)@0.13:6 x .A,0,1 .B,1,0 | 2ˣ y log₂ x son reflejos en la diagonal: (0, 1) y (1, 0)

Como son inversas, se intercambian dominio y rango: la exponencial nunca da negativos; el logaritmo nunca los **acepta**.

## Las leyes vienen de los exponentes
| Exponentes | Logaritmos |
| bᵐ · bⁿ = bᵐ⁺ⁿ | log(xy) = log x + log y |
| bᵐ ÷ bⁿ = bᵐ⁻ⁿ | log(x/y) = log x − log y |
| (bᵐ)ᵏ = bᵏᵐ | log(xᵏ) = k log x |

La última baja el exponente: con eso se despeja una incógnita que está arriba.

::: ¿Cuándo se duplica?
? Una población crece 3 % anual. ¿En cuántos años se duplica?
1.03ᵗ = 2.
t · log 1.03 = log 2.
t = 0.30103 ÷ 0.012837.
= Unos 23.4 años (no importa el tamaño inicial)
:::

## El número e
$1 al 100 % anual: una vez, $2. Si se capitaliza cada mes, 2.613. Cada día, 2.7146. Cada segundo, casi 2.71828. No crece sin fin: tiende a **e**. Su encanto: la derivada de eˣ es eˣ. La rapidez de crecimiento es igual a lo que hay. Su logaritmo, ln, aparece por todas partes.

## Vida media
El carbono 14 se reduce a la mitad cada 5 730 años, aproximadamente. Un hueso con 25 % del original: dos vidas medias, unos 11 460 años. ¿Con 30 %? t = 5 730 × {log 0.3//log 0.5} ≈ 9 950 años. No llega a cero nunca, pero deja de poder medirse.

## Escalas logarítmicas
Sirven cuando los datos van de lo minúsculo a lo enorme.
- **pH**: de 7 a 5, cien veces más ácido.
- **Sismos**: cada unidad de magnitud multiplica por 10 la amplitud y por unas 32 la energía. Un sismo de 8 libera cerca de 1 000 veces la energía de uno de 6.
- **Decibeles**: +10 dB son diez veces más intensidad.

En esas escalas, sumar significa multiplicar.

## Errores
- log(a + b) no se separa.
- {log 8//log 2} = 3, pero log 8 − log 2 = log 4. Son cosas distintas.
- 2 · 3ˣ no es 6ˣ.
- El exponente de resultado negativo no hace negativa a la potencia: 2⁻³ = {1/8}.

## Dobleces y dados
Doblen distintos papeles cuantas veces puedan y midan el grosor: ¿se ajusta a 2ⁿ? Después pongan 100 dados (o frijoles marcados) en una caja: agiten y retiren los que muestren 6. Anoten cuántos quedan en cada ronda y grafiquen. ¿Cuál es la base teórica ({5/6})? Calculen con logaritmos la “vida media” en rondas y contrástenla con sus datos.
