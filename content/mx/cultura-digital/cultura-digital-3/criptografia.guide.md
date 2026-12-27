## El telegrama que cambió una guerra
En enero de 1917, Alemania envió a México un mensaje cifrado: proponía una alianza y, a cambio, ayudar a recuperar Texas, Nuevo México y Arizona. Los británicos lo **descifraron**. Semanas después, Estados Unidos entró a la Primera Guerra Mundial. Venustiano Carranza no aceptó. Un cifrado roto pesó más que un ejército.

## César
Cada letra avanza un número fijo.

!cells claro: S O L / clave_2: U* Q* N* noidx | Para descifrar, se regresa 2.

```py
def cesar(texto, k):
    r = ""
    for c in texto:
        r = r + chr((ord(c) - 65 + k) % 26 + 65)
    return r
print(cesar("NOPAL", 4))
print(cesar("RSTEP", -4))
---
RSTEP
NOPAL
```

::: Rómpelo sin la clave
? Interceptas `FDFWXV`. Solo hay 25 claves. Prueba restar 3.
F→C, D→A, F→C, W→T, X→U, V→S.
= CACTUS. Se rompe a mano en minutos.
:::

(Este alfabeto tiene 26 letras; para usar la ñ habría que decidirlo desde el principio.)

## Contar letras
¿Y si cada letra se cambia por otra cualquiera? Hay más de 400 cuatrillones de claves, pero el español se delata: la **e** y la **a** son las más comunes, y casi todo acaba en vocal, n o s. Si en el mensaje abunda la Q, sospecha que es la e.

!graph 5 15 e:14 a:12 o:9 s:8 n:7 | Porcentaje aproximado de las letras más usadas en español.

Un alfabeto secreto no basta: hay que esconder también los **patrones**.

## XOR: el truco de las computadoras
| Bit | Clave | Resultado |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

::: Ida y vuelta
? Cifra 1011 con la clave 0110. Luego vuelve a aplicar la clave.
1011 y 0110: 1101.
1101 y 0110: 1011.
= Regresa el original. La misma operación cierra y abre.
:::

## El problema de la llave
Con clave **simétrica**, ¿cómo se la pasas a alguien que está lejos? Si la mandas por el mismo canal, la roban.

!pic mxd-publica | Clave pública: un buzón. Cualquiera mete cartas; solo el dueño lo abre.

HTTPS usa las dos: la asimétrica, lenta, para ponerse de acuerdo en una clave; la simétrica, rápida, para lo demás.

La **e.firma** del SAT funciona con ese par: firmas con tu clave privada y cualquiera comprueba con la pública. Por eso ese archivo y su contraseña **no se prestan**.

## Hash: huella, no candado
Un sitio serio no guarda tu contraseña, sino su hash. No se puede regresar.

```py
import hashlib
for t in ("nopal", "Nopal"):
    print(hashlib.sha256(t.encode()).hexdigest()[:12])
---
cc011e6543ff
1365e74496de
```

Cambió una mayúscula y no se parece en nada. Si una página te manda **tu** contraseña por correo, la tiene guardada tal cual: mala señal.

## Creencias
- “Cifrar es de delincuentes.” Cifras cada vez que pagas o chateas.
- “Mi método secreto es mejor.” Los buenos se publican y miles intentan romperlos. Lo secreto es solo la clave.
- “Cifrado de extremo a extremo me protege de todo.” No de quien ve tu pantalla.

## Cuarto de cifras
Construyan un disco de César con dos círculos de cartón. Cifren una frase de más de 40 letras y pásenla sin la clave. El otro equipo la rompe **contando letras**, no probando claves. Después cifren solo “SÍ”. ¿Por qué los mensajes muy cortos son más difíciles de romper así?
