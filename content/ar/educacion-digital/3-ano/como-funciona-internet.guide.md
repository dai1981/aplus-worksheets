## Una playa tranquila llamada Las Toninas
En invierno viven unas pocas miles de personas. Debajo de la arena entran cables que traen y llevan buena parte del internet de la Argentina y de países vecinos. No hay cartel que lo haga imaginar. La nube, al final, pasa por una playa del Partido de La Costa.

!pic ard-viaje | Seguí con el dedo el pedido desde La Quiaca. ¿Dónde deja de ser radio y pasa a ser luz?

## Nada de satélites
La mayoría cree que internet viene del cielo. Cerca del 99 % del tráfico entre continentes va por **cables submarinos** del grosor de una manguera, con hilos de vidrio finos como un pelo. El satélite sirve donde el cable no llega: una base antártica, un barco, un paraje de la Puna.

::: ¿Cuánto tarda la luz?
? En la fibra hace unos 200.000 km por segundo. De Buenos Aires a un servidor a 8500 km.
Ida: 8500 : 200000 = 0,0425 s.
Ida y vuelta: 0,085 s.
= 85 milisegundos como **mínimo**. Ninguna compañía lo puede mejorar: es Física.
:::

Por eso las empresas ponen copias cerca: un video famoso probablemente te llega desde un servidor en Buenos Aires o en Córdoba, no desde otro hemisferio. Se llama **CDN**.

## Red de redes
No hay un dueño ni un botón de apagado. Hay miles de redes que acuerdan intercambiar tráfico. En la Argentina, muchas se conectan en puntos de intercambio (**IXP**) que la cámara CABASE armó en decenas de ciudades: gracias a eso, un mensaje de Bariloche a Neuquén no necesita pasar por Buenos Aires.

La **Red Federal de Fibra Óptica**, de ARSAT, llega a localidades donde a ninguna empresa le cerraban los números. Y en muchos pueblos la última parte la pone una **cooperativa** eléctrica o telefónica.

## Qué pasa en un segundo
!flow bird=pedido ; owl=DNS ; snail=routers ; cloud=servidor | Después, la respuesta vuelve en paquetes. No siempre por el mismo camino.

1. Escribís el nombre. Tu equipo mira si lo recuerda.
2. Si no, pregunta al DNS.
3. Pide la página a esa IP.
4. Llega un texto, el **HTML**, que menciona imágenes y estilos.
5. El navegador pide **cada uno** por separado y arma la página.

Una portada de diario puede necesitar más de cien pedidos.

## La dirección, letra por letra
!pic ard-url | El dominio se lee de derecha a izquierda.

`.ar` lo administra **NIC Argentina**. `.gob.ar` solo lo puede usar el Estado y `.edu.ar`, instituciones educativas: es una pista útil para confiar.

## Internet no es la web
Internet es la ruta; la web, uno de los vehículos. También circulan el correo, los juegos, las videollamadas, los sensores de un silo.

## Lo que se cree y no es
«El wifi es internet.» El wifi es los últimos diez metros.
«Con más barritas, más velocidad.» Las barritas miden señal con tu router; si el problema está después, no lo muestran.
«Cerca del router siempre anda.» Una pared de ladrillo macizo, una heladera o una pecera frenan la señal de 5 GHz.

## Rastrear el camino
En una computadora, con ayuda, ejecutá `tracert` (Windows) o `traceroute` (Linux) hacia un sitio argentino y hacia uno lejano. Contá los saltos y anotá los milisegundos. ¿En qué salto se nota que cruzó el mar? Dibujá el recorrido sobre un planisferio.
