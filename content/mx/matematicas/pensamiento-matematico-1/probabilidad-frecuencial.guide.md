## Cuando no hay fórmula
¿Con qué probabilidad cae parada una corcholata? No hay simetría que ayude. Queda una salida honesta: **lanzarla muchas veces** y contar.

| Lanzamientos | 10 | 50 | 200 | 1 000 |
| Con el logo arriba | 7 | 29 | 118 | 602 |
| Frecuencia relativa | 0.70 | 0.58 | 0.59 | 0.602 |

La frecuencia relativa brinca al principio y luego se calma alrededor de 0.60.

!trend 0.5 0.1 0.8 10:0.7 20:0.5 50:0.58 100:0.61 200:0.59 1000:0.602 | Ley de los grandes números: el zigzag se aplana

## Lo que la ley promete y lo que no
Promete que la **proporción** se acerca a un valor. No promete que los faltantes se “compensen”. Si llevas 8 águilas de 10, el futuro no producirá soles extra: simplemente los siguientes mil volados harán que esas 8 pesen casi nada.

## ¿Qué tan firme es mi estimación?
Dos equipos lanzan 20 veces la misma corcholata: 0.45 y 0.75. Con 500 veces: 0.58 y 0.61. Regla útil: para reducir a la **mitad** el error típico hay que multiplicar por **cuatro** los ensayos. La precisión sale cara.

## Simular: experimentar sin gastar
*Una jugadora encesta 7 de cada 10 tiros. ¿Con qué frecuencia mete 5 seguidos?* Usa dígitos al azar: 0 a 6, encesta; 7 a 9, falla.

Serie 40518: 4, 0, 5, 1 dentro, 8 fuera → no. Serie 30264 → sí. Repite 100 series y cuenta. Obtendrás algo cercano a 0.17.

::: Predecir con lo estimado
? 14 de 350 focos revisados salieron defectuosos. ¿Cuántos esperas en un lote de 2 000?
14 ÷ 350 = 0.04.
0.04 × 2 000.
= Alrededor de 80 (no “exactamente 80”)
:::

## Diseñar una buena simulación
1. Define qué representa cada dígito, y revisa que las proporciones coincidan.
2. Define **un ensayo completo** (los 5 tiros, no uno).
3. Decide cuándo cuenta como éxito.
4. Repite muchas veces.
5. Reporta el número de repeticiones.

El error más común es contar tiros en lugar de series.

## En hoja de cálculo
=ALEATORIO.ENTRE(1,6) lanza un dado; cópiala en mil celdas. =CONTAR.SI(A1:A1000,6)/1000 da la frecuencia relativa del 6. Cada recálculo es un experimento nuevo.

## Datos de otros también son frecuencias
Cuando Protección Civil dice que en septiembre llovió en 22 de 30 días durante cierto año, da una frecuencia. Pregunta: ¿cuántos años incluye?, ¿las condiciones siguen siendo las mismas? Una frecuencia vieja puede estimar mal un clima que cambia.

## Diana de gis
Dibuja en el piso un cuadrado de 40 cm con un círculo inscrito. Deja caer 200 granos de arroz sin apuntar y cuenta los que quedaron dentro del cuadrado y, de esos, los del círculo. Multiplica la frecuencia relativa por 4. ¿A qué número famoso se parece? Junta los conteos de todo el grupo y observa si mejora. Explica por qué funciona con áreas.
