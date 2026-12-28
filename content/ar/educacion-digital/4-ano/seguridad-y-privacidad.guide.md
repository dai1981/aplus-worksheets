## Un hospital, un sábado, tres problemas
A las 9, alguien publica una lista con pacientes y diagnósticos. A las 11, un cambio de un dígito modifica la dosis de una receta. A las 15, el sistema no responde y no se puede ver ningún turno. Son tres incidentes y **ninguno se parece al otro**. En seguridad tienen nombre.

| Principio | Pregunta | Lo que falló |
| confidencialidad | ¿quién lo ve? | la lista publicada |
| integridad | ¿está intacto? | la dosis |
| disponibilidad | ¿anda cuando hace falta? | los turnos |

¿Cuál es el peor? En un diario, tal vez la integridad. En una guardia, la disponibilidad. Decidirlo **antes** es parte del trabajo.

## Se pisan entre ellos
Un sistema con seis contraseñas es muy confidencial y nadie lo puede usar a las tres de la mañana. La enfermera termina pegando la clave en el monitor. Una medida que la gente esquiva protege menos que una más simple.

## ¿Quién sos? ¿Qué podés hacer?
**Autenticar**: demostrar quién sos. **Autorizar**: qué te dejan hacer. En la escuela, el preceptor y vos entran al mismo sistema, pero solo uno puede cargar faltas.

Principio del **menor privilegio**: cada uno, solo los permisos que necesita. Si roban la cuenta del kiosquero, no se llevan los legajos.

## Dos pasos, dos cosas distintas
!gate AND | Entrás solo si A (tu clave) **y** B (tu celular) son correctos.

| Factor | Ejemplo | Se pierde |
| lo que sabés | clave, PIN | si la contás |
| lo que tenés | celular, llave | si te lo roban |
| lo que sos | huella, cara | nunca, y no se cambia |

Clave **más** pregunta secreta no son dos pasos: las dos son cosas que sabés.

::: ¿Cuánto mejora?
? Supongamos que 1 de cada 50 personas deja filtrar su clave en un año y 1 de cada 200 pierde el celular en manos de un ladrón. Si fueran hechos independientes, ¿qué probabilidad hay de que pasen los dos?
1/50 · 1/200 = 1/10000.
= 200 veces menos que con la clave sola. Si el mismo ladrón mira tu PIN y después te arrebata el teléfono, no son independientes: por eso se bloquea la SIM también.
:::

## Calcular el riesgo
Riesgo = probabilidad · daño. Hacé una lista, puntuá del 1 al 5 y multiplicá.

| Situación | Prob. | Daño | Riesgo |
| me roban el celular | 3 | 4 | 12 |
| se rompe el disco | 2 | 5 | 10 |
| cae un rayo | 1 | 5 | 5 |

Se empieza por el número más grande, no por el que da más miedo.

## Qué hacer si pasa
!tree ¿Perdiste_plata?(¿Salió_de_tu_cuenta?(Banco,Fiscalía),¿Hay_amenaza?(Adulto,Bloquear)) yn | Sí, a la izquierda. En todos los casos, antes de borrar: capturas.

**Celular robado**: bloqueá la línea y el equipo llamando a tu compañía (el número de serie, **IMEI**, se ve marcando *#06#: anotalo hoy). Cerrá las sesiones desde otra computadora. Avisá al banco. Denunciá.

## «No tengo nada que esconder»
Cerrás la puerta del baño y no estás haciendo nada malo. Privacidad no es esconder: es **decidir** quién sabe qué. Además, en tu celular están los datos de los demás.

## El plan de tu casa
Hagan la tabla de riesgos de una familia: aparatos, cuentas, fotos, trámites. Elijan los tres números más altos y escriban una medida para cada uno, con responsable y fecha. Tiene que ser algo que la persona **menos** hábil de la casa pueda cumplir. Revísenla en un mes.
