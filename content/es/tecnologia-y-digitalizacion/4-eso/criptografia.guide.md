## Un secreto de dos mil años

Julio César mandaba cartas cambiando cada letra por la que está tres puestos más adelante. A quien no conocía el truco le parecían galimatías. Hoy lo resolvería cualquiera de tu clase, y tu móvil hace algo muchísimo más fuerte cada vez que mandas un mensaje.

## César, con lápiz

Con el alfabeto de 26 letras (sin ñ) y clave 3, la A pasa a D. Al llegar al final se vuelve a empezar: X, Y, Z pasan a A, B, C.

!cells X Y Z A B C / A B C D E F noidx | Clave 3: arriba, el mensaje; abajo, lo que se envía.

En Python, el «volver a empezar» es el resto de dividir entre 26:

```py
def cesar(texto, k):
    r = ""
    for c in texto:
        n = (ord(c) - ord("A") + k) % 26
        r = r + chr(n + ord("A"))
    return r

s = cesar("ZAMORA", 3)
print(s)
print(cesar(s, -3))
---
CDPRUD
ZAMORA
```

Descifrar es cifrar con la clave contraria. ¿Defecto? Solo hay 25 claves útiles.

## Por qué no basta con mezclar letras

Cambiemos cada letra por otra cualquiera, sin orden. Las claves posibles tienen 27 cifras. ¿Imposible? Pues se rompe en un rato: en español, la **E** y la **A** son las letras más frecuentes. Si en un texto largo la Q aparece más que ninguna, probablemente sea una E. Se llama **análisis de frecuencias** y lo describió el sabio Al-Kindi en Bagdad en el siglo IX.

Lección que sigue vigente: muchas claves no garantizan nada si el método deja **huellas**.

## El problema del candado

En la criptografía **simétrica**, la misma clave cierra y abre. Es rapidísima. Pero ¿cómo le pasas la clave a alguien que vive en Lugo sin que nadie la vea por el camino?

La **asimétrica** le da la vuelta. Imagina que repartes candados abiertos por todo el mundo y te guardas la única llave. Cualquiera puede cerrar una caja para ti; solo tú la abres.

| Quiero… | Uso |
| que solo Ana lo lea | la clave pública de Ana |
| leer lo que me mandan | mi clave privada |
| demostrar que lo escribí yo | firmo con mi clave privada |

HTTPS combina las dos: con la asimétrica acuerdan una clave nueva y, después, siguen con la simétrica, que es más veloz.

::: ¿Quién puede leerlo?
? Bruno cifra un mensaje con la clave pública de Ana y lo sube a un foro abierto. ¿Quién puede leerlo? ¿Puede leerlo el propio Bruno otra vez?
Solo lo abre la clave privada de Ana.
Bruno no la tiene, así que tampoco puede descifrarlo.
= Únicamente Ana
:::

## Un hash no es un cifrado

Un **hash** convierte cualquier texto en una huella de tamaño fijo. No hay clave ni vuelta atrás. Las webs bien hechas no guardan tu contraseña, sino su huella; al entrar, calculan la huella de lo que escribes y comparan.

Consecuencia práctica: si al pulsar «he olvidado mi contraseña» te mandan **la tuya**, la guardaban sin proteger. Huye y cámbiala en todas partes.

## Cifrado de extremo a extremo

En las apps que lo usan, el mensaje se cierra en tu móvil y se abre en el de la otra persona. La empresa transporta un sobre que no puede leer. Sí sabe **con quién** hablas y **cuándo**: son los metadatos. Y nada protege de una captura de pantalla hecha por quien lo recibe.

## Concurso de rompecódigos

Cada grupo cifra un párrafo de cien palabras en español: la mitad con César y la otra mitad con una sustitución desordenada. Intercambiad los textos. Para el César, probad claves. Para la sustitución, haced la tabla de frecuencias y buscad palabras cortas: de, la, que. Cronometrad. ¿Cuánto cuesta si el texto tiene solo diez palabras? Explicad por qué.
