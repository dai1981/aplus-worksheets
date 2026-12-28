## Un mensaje en la playa, a la vista de todos
Querés pasarle algo a Ciro en el recreo y el papel va a pasar por ocho manos. No podés esconderlo. Entonces cambiá el problema: que lo vean, pero que **no lo entiendan**. La criptografía no oculta el mensaje, oculta su sentido.

## César: correr el alfabeto
!cells claro: S O L / clave_2: U* Q* N* noidx | Cada letra avanza dos lugares. Para leerlo, se retrocede dos.

```py
def cesar(t, k):
    r = ""
    for c in t:
        if "A" <= c <= "Z":
            r = r + chr((ord(c) - 65 + k) % 26 + 65)
        else:
            r = r + c
    return r

print(cesar("NOS VEMOS EN LA PLAZA", 3))
print(cesar("QRV YHPRV HQ OD SODCD", -3))
---
QRV YHPRV HQ OD SODCD
NOS VEMOS EN LA PLAZA
```

El `% 26` hace que después de la Z venga la A.

## Romperlo dos veces
**Fuerza bruta**: hay 25 claves útiles. Las probás todas en un minuto.

**Frecuencias**: aunque se cambie cada letra por otra cualquiera (hay más de 10²⁶ maneras), el idioma deja huellas.

!graph 5 15 e:14 a:12 o:9 s:8 n:7 | Porcentaje aproximado de las letras más usadas en castellano.

::: Adivinar la clave
? En un mensaje largo cifrado con César, la letra más repetida es la H. ¿Qué clave probás primero?
La más común del castellano es la E.
De E a H: tres lugares.
= Clave 3. Si no funciona, probá con la A: de A a H son siete.
:::

La lección: un número enorme de claves **no** garantiza nada si el patrón se ve.

## Cambiar la clave en cada letra
**Vigenère** usa una palabra: con clave SOL, la primera letra corre 18, la segunda 14, la tercera 11, y se repite. La E ya no se cifra siempre igual. Tardaron siglos en romperlo.

## Una sola clave o dos
| | Simétrica | Asimétrica |
| claves | una, compartida | pública y privada |
| velocidad | muy rápida | lenta |
| problema | ¿cómo te la paso? | ninguno para pasarla |

!pic ard-publica | La pública es un buzón: cualquiera mete cartas. Solo quien tiene la privada lo abre.

En la práctica se combinan: la asimétrica se usa un instante para acordar una clave simétrica, y con esa se conversa. Eso pasa cada vez que aparece el candado.

## Multiplicar es fácil, desarmar no
```py
p, q = 104729, 1299709
n = p * q
print(n)
---
136117223861
```

Multiplicar dos primos lleva nada. Recuperarlos a partir del producto, con números de 600 cifras, llevaría más que la edad del universo con lo que se conoce hoy.

## Firmar y resumir
Un **hash** convierte cualquier texto en una huella de largo fijo. No tiene vuelta atrás.

```py
import hashlib
print(hashlib.sha256("asado".encode()).hexdigest()[:16])
print(hashlib.sha256("asada".encode()).hexdigest()[:16])
print(hashlib.sha256("asado".encode()).hexdigest()[:16] == hashlib.sha256("asado".encode()).hexdigest()[:16])
```

Un sitio serio guarda el hash de tu contraseña, no la contraseña. Si te la pueden **mandar por correo**, la guardan mal.

La **firma digital** hace lo inverso del buzón: firmás con la privada y cualquiera comprueba con la pública. En la Argentina tiene valor legal desde la Ley 25.506.

## Lo que el cifrado no tapa
De un mensaje cifrado de punta a punta igual se sabe **quién, con quién y a qué hora**. Y si alguien mira tu pantalla por arriba del hombro, no hay matemática que alcance.

## Duelo de mensajes
Cada grupo cifra un refrán de más de 60 letras con el método que quiera y entrega el texto **y** el nombre del método, pero no la clave. Tienen quince minutos para romper el del otro. ¿Cuál resistió más? Escriban qué pista los ayudó. Revisen por qué un buen método no necesita ser secreto.
