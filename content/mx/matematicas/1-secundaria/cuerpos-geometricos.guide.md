## Contar sin perderse
Nadie cuenta 18 aristas mirando un dibujo sin equivocarse. Cuenta por **zonas**: en un prisma hexagonal, 6 arriba, 6 abajo y 6 verticales.

!draw 330 130 ; - 100,30 130,18 190,18 220,30 190,42 130,42 100,30 K ; - 100,30 100,100 K ; - 130,42 130,112 K ; - 190,42 190,112 K ; - 220,30 220,100 K ; - 100,100 130,112 190,112 220,100 K ; ~ 130,18 130,88 K ; ~ 190,18 190,88 K ; ~ 100,100 130,88 190,88 220,100 K | Con punteado, lo que queda atrás

La misma idea da las fórmulas: prisma de base n, n + n + n = 3n aristas.

| Base de n lados | Caras | Vértices | Aristas |
| prisma | n + 2 | 2n | 3n |
| pirámide | n + 1 | n + 1 | 2n |

## Euler y su sorpresa
Cubo: 6 + 8 − 12 = 2. Pirámide cuadrada: 5 + 5 − 8 = 2. Prisma triangular: 5 + 6 − 9 = 2. Siempre 2 en los poliedros convexos. Quita una esquina de un cubo de jícama con un corte: caras 7, vértices 10, aristas 15. ¡Otra vez 2!

::: Cuerpo misterioso
? Un prisma tiene 24 aristas. ¿Qué forma tiene su base?
3n = 24.
n = 8.
= Octagonal: 10 caras y 16 vértices
:::

¿Existe un prisma con 20 aristas? No: 20 no es múltiplo de 3. ¿Y una pirámide? Sí, de base decagonal.

## El balón
Un balón clásico tiene 12 pentágonos y 20 hexágonos: 32 caras. Aristas: (12 × 5 + 20 × 6) ÷ 2 = 90, porque cada costura une **dos** piezas. Vértices: 90 + 2 − 32 = 60.

## Cinco y solo cinco
Con caras regulares iguales y las mismas caras en cada vértice solo hay cinco poliedros: tetraedro, cubo, octaedro, dodecaedro e icosaedro. ¿Por qué no hay de hexágonos? Tres hexágonos juntan 360° y quedan planos: no se dobla.

## Cuerpos redondos
Un rectángulo que gira alrededor de un lado genera un cilindro; un triángulo rectángulo, un cono; medio círculo, una esfera. No son poliedros porque su superficie es curva, y la fórmula de Euler no se les aplica tal cual.

## Cortes
Rebana un cubo con un plano. Según la inclinación puedes obtener triángulo, cuadrado, rectángulo, pentágono y hasta **hexágono regular**. Nunca un heptágono: el cubo solo tiene seis caras que cortar.

## Pirámides que no terminan en punta
Muchas pirámides mesoamericanas son basamentos escalonados: troncos de pirámide apilados con un templo arriba. En geometría escolar, *pirámide* exige una cúspide. La misma palabra, dos usos.

## Laboratorio de jabón o jícama
Cada equipo recibe dos cubos del mismo material (cuchillo de plástico y supervisión). Al primero le cortan todas las esquinas, un poco. Antes de contar, **predigan** caras, vértices y aristas: 14, 24 y 36. Comprueben con Euler. Al segundo háganle un corte que muestre un hexágono. Fotografíen o dibujen el resultado y escriban las instrucciones para que otra persona lo repita.
