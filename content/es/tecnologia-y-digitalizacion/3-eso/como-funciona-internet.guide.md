## Menos de un segundo

Tocas un enlace. Antes de que levantes el dedo ya han pasado muchas cosas, en varios países. Vamos a verlas a cámara lenta.

!time 0=toque en el enlace ; 20=responde el DNS ; 50=conexión abierta ; 90=llega el primer trozo ; 300=página dibujada | Milésimas de segundo en una conexión normal. Los valores son orientativos.

## Internet no es la web

Internet es la **carretera**: cables, antenas, routers y direcciones. La web es uno de los **servicios** que circulan por ella, como el correo, las videollamadas o los juegos. Decir «se ha caído internet» cuando solo falla una página es como decir que han cerrado las carreteras porque una tienda no abre.

La red nació a finales de los sesenta para unir universidades. La web es más joven: la inventó Tim Berners-Lee en 1989, en el laboratorio CERN, para que los físicos compartieran documentos.

## Los que participan

- **Tu dispositivo** es el cliente: pide.
- **El router de casa** es la puerta. Hacia fuera, toda la familia comparte su dirección pública.
- **El proveedor** te une con el resto del mundo.
- **Los puntos de intercambio** juntan las redes de muchas empresas. En España hay en Madrid y en Barcelona, entre otros lugares.
- **El servidor** contesta.

## El fondo del mar

La inmensa mayoría de los datos entre continentes no va por satélite, sino por **cables de fibra óptica** en el fondo del océano. Son poco más gruesos que una manguera. A las costas de Bilbao, de Cádiz y de Canarias llegan varios.

Dentro viaja luz. En el vidrio va a unos 200 000 km por segundo, y eso pone un límite que ninguna compañía puede vender más barato.

::: El retraso mínimo
? Entre Bilbao y la costa este de Estados Unidos hay unos 6600 km de cable. ¿Cuánto tarda, como mínimo, en ir la petición y volver la respuesta?
Ida y vuelta: 2 × 6600 = 13 200 km
La luz recorre 200 km cada milésima de segundo.
13 200 : 200 = 66
= 66 milésimas de segundo
:::

Por eso las grandes webs guardan copias cerca de cada país: no pueden correr más, pero sí acercarse.

## Leer una dirección como un detective

En *https://ayuda.tienda.test/pedidos/123* lo importante está **justo antes de la primera barra sola**, y se lee de derecha a izquierda: test, tienda, ayuda. El dueño es tienda.test.

En *https://tienda.test.ofertas-hoy.test/pedidos* el dueño es… ofertas-hoy.test. Lo demás es decorado para despistar. Quien aprende a leer esto se libra de la mitad de los engaños.

## Dónde se atasca

| Síntoma | Probable culpable |
| no va ninguna web | router o proveedor |
| falla solo una | el servidor de esa web |
| en la cocina va lento | wifi débil: distancia, paredes |
| va mal por la noche | muchos vecinos a la vez |

Una prueba sencilla: si con datos móviles funciona y con wifi no, el problema está dentro de casa.

## Una red sin jefe

Nadie es dueño de internet entero. Varias organizaciones acuerdan las normas y reparten los nombres y las direcciones; los dominios .es los gestiona un organismo público, Red.es. En la Unión Europea, además, los proveedores no pueden frenar una web porque compita con ellos o porque no les pague: es la **neutralidad de la red**.

## Sigue el rastro

En un ordenador abre la consola y escribe *tracert* (Windows) o *traceroute* (macOS y Linux) seguido del nombre de una web. Cada línea es un router del camino con su tiempo. ¿Cuántos saltos hay? ¿En cuál crece de golpe el tiempo? Seguramente ahí se cruza una distancia grande. Prueba con una web de tu ayuntamiento y otra de Australia, y dibuja los dos viajes en un mapa.
