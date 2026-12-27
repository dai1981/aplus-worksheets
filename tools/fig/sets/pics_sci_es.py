# -*- coding: utf-8 -*-
"""España (Conocimiento del Medio, Biología y Geología, Física y Química, Bachillerato): drawings that other countries use too, with Spanish names,
own drawings (the dehesa, the vegetation belts of Tenerife, a karst cave, a solar tower plant, a windmill of La Mancha) and Spanish curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib, re
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ del aire", "solar eclipse": "eclipse de Sol", "lunar eclipse": "eclipse de Luna", "right side": "lado derecho", "left side": "lado izquierdo"}
T = """es-cuerpo = body | Tu cuerpo
 head = cabeza ~ lleva los ojos, las orejas, la nariz y la boca
 neck = cuello ~ une la cabeza con el tronco
 arm = brazo ~ va del hombro al codo
 shoulder = hombro ~ deja girar el brazo en todas direcciones
 chest = pecho ~ sube y baja cuando respiras
 tummy = barriga ~ hace ruido cuando tienes hambre
 elbow = codo ~ dobla el brazo por la mitad
 hand = mano ~ agarra y toca
 leg = pierna ~ te sostiene cuando andas
 knee = rodilla ~ dobla la pierna por la mitad
 foot = pie ~ se apoya en el suelo
es-planta = plant | Una planta con flor
 root = raíz ~ sujeta la planta y toma agua del suelo
 stem = tallo ~ sostiene las hojas y la flor
 leaf = hoja ~ recoge la luz
 flower = flor ~ dará las semillas
es-arbol = tree | Un árbol
 ro = raíces ~ sujetan el árbol y toman agua
 tr = tronco ~ es un tallo grueso y leñoso
 br = ramas ~ salen del tronco y llevan las hojas
 le = hojas ~ fabrican el alimento con la luz
es-charca = de-teich | La charca
 ufer = orilla ~ es tierra húmeda donde crece un sauce
 rohr = carrizo ~ esconde los nidos de las aves
 seero = nenúfares ~ tienen las hojas sobre el agua
 tauch = plantas sumergidas ~ protegen los huevos de rana
 frei = agua libre ~ es donde nadan los peces
 schl = fango ~ es el barro del fondo, con gusanos
es-bosque = de-wald | Los pisos del bosque
 bod = suelo ~ guarda lombrices y raíces
 moos = musgos ~ forman una alfombra baja y húmeda
 kraut = hierbas y helechos ~ llegan a la altura de la rodilla
 strauch = arbustos ~ son el avellano y el saúco
 baum = árboles ~ son el roble y el abeto, en lo más alto
es-ave = bird | Un ave
 tail = cola ~ ayuda a girar y a frenar
 leg = pata ~ tiene garras para agarrarse
 bod = plumas ~ cubren el cuerpo y dan calor
 wing = ala ~ empuja el aire para volar
 head = cabeza ~ lleva los ojos
 beak = pico ~ da pistas de lo que come
es-pez = fish | Un pez
 tail = aleta de la cola ~ empuja al pez hacia delante
 dor = aleta del lomo ~ evita que se tumbe
 bod = escamas ~ cubren todo el cuerpo
 gill = branquias ~ toman el oxígeno disuelto en el agua
 eye = ojo ~ no tiene párpado
 mo = boca ~ deja entrar el agua y la comida
es-insecto = insect | Un insecto
 ant = antenas ~ sirven para oler y tocar
 leg = seis patas ~ son siempre tres pares
 abd = abdomen ~ contiene el tubo digestivo
 tho = tórax ~ lleva las patas y las alas
 head = cabeza ~ lleva los ojos y las antenas
 wing = alas ~ sirven para volar
es-diente = tooth | Un diente por dentro
 en = esmalte ~ es la capa blanca y durísima que protege el diente
 den = dentina ~ está debajo del esmalte y es menos dura
 pulp = pulpa ~ tiene nervios: ahí es donde duele
 gum = encía ~ rodea la raíz del diente
es-semilla = seed | Una judía por dentro
 coat = cubierta ~ protege la semilla
 food = reservas ~ alimentan a la planta recién nacida
 shoot = futuro tallo ~ crecerá hacia la luz
 root = futura raíz ~ sale la primera y crece hacia abajo
es-flor = flower | Una flor por dentro
 sepal = sépalo ~ protegía el capullo
 petal = pétalo ~ atrae a los insectos
 fil = filamento ~ sostiene la antera
 anther = antera ~ produce el polen
 ovary = ovario ~ se convierte en fruto
 ovule = óvulos ~ se convierten en semillas
 style = estilo ~ une el estigma con el ovario
 stigma = estigma ~ recibe el polen
es-circuito = sg-circuit | Un circuito sencillo
 wire = cable ~ conduce la corriente
 bulb = bombilla ~ luce cuando pasa la corriente
 sw = interruptor ~ abre o cierra el circuito
 bat = pila ~ aporta la energía
es-simbolos = symbols | Símbolos de los circuitos
 cell = pila ~ tiene una raya larga y otra corta
 batt = batería ~ son varias pilas seguidas
 lamp = bombilla ~ es un círculo con un aspa
 so = interruptor abierto ~ corta el circuito
 motor = motor ~ transforma energía eléctrica en movimiento
 buz = zumbador ~ hace ruido
es-simbolos2 = symbols2 | Símbolos y aparatos de medida
 res = resistencia ~ limita la intensidad
 am = amperímetro ~ se conecta en serie
 vm = voltímetro ~ se conecta en paralelo
 vr = resistencia variable ~ se regula a mano
 ldr = resistencia que depende de la luz ~ cambia de valor al iluminarla
 di = diodo ~ deja pasar la corriente en un solo sentido
es-meteo = de-wetter | La estación meteorológica del colegio
 fahne = veleta ~ indica de dónde viene el viento
 wsack = manga de viento ~ se estira cuando sopla fuerte
 therm = termómetro ~ mide la temperatura a la sombra
 regen = pluviómetro ~ recoge la lluvia
es-esqueleto = skeleton | El esqueleto
 skull = cráneo ~ protege el cerebro
 spine = columna vertebral ~ mantiene el cuerpo derecho
 ribs = costillas ~ protegen el corazón y los pulmones
 arm = húmero ~ es el hueso del brazo
 pel = pelvis ~ une la columna con las piernas
 fem = fémur ~ es el hueso más largo
 shin = tibia ~ está en la parte delantera de la pierna
es-digestivo = digest | El aparato digestivo
 mouth = boca ~ tritura los alimentos y los mezcla con saliva
 oes = esófago ~ empuja el bolo hacia el estómago
 liver = hígado ~ produce la bilis; los alimentos no pasan por él
 stom = estómago ~ mezcla los alimentos con jugos ácidos
 large = intestino grueso ~ recupera agua
 small = intestino delgado ~ deja pasar los nutrientes a la sangre
 rect = recto ~ guarda las heces hasta expulsarlas
es-corazon = heart | El corazón por dentro
 vc = vena cava ~ trae la sangre del cuerpo
 ao = aorta ~ lleva sangre rica en oxígeno al cuerpo
 pa = arteria pulmonar ~ lleva la sangre a los pulmones
 ra = aurícula derecha ~ recibe la sangre del cuerpo
 la = aurícula izquierda ~ recibe la sangre de los pulmones
 rv = ventrículo derecho ~ empuja la sangre hacia los pulmones
 lv = ventrículo izquierdo ~ tiene la pared más gruesa e impulsa la sangre a todo el cuerpo
es-pulmones = lungs | El aparato respiratorio
 nose = nariz ~ filtra, calienta y humedece el aire
 dia = diafragma ~ baja cuando inspiras
 lung = pulmón ~ se llena de aire
 trach = tráquea ~ lleva el aire de la garganta a los bronquios
 bron = bronquios ~ se ramifican dentro de los pulmones
 alv = alvéolos ~ dejan pasar el oxígeno a la sangre
es-urinario = sg-urin | El aparato excretor
 ven = vena renal ~ se lleva la sangre ya filtrada
 art = arteria renal ~ trae sangre con urea
 kid = riñón ~ filtra la sangre y forma la orina
 ure = uréter ~ baja la orina a la vejiga
 bla = vejiga ~ almacena la orina
 uret = uretra ~ expulsa la orina
es-nefrona = ca-nephron | Una nefrona del riñón
 glo = glomérulo ~ es un ovillo de capilares donde se filtra la sangre
 bow = cápsula de Bowman ~ recoge lo filtrado
 pct = túbulo proximal ~ recupera glucosa, sales y casi toda el agua
 loh = asa de Henle ~ ayuda a concentrar la orina
 dct = túbulo distal ~ ajusta las sales
 col = tubo colector ~ lleva la orina a la pelvis renal
es-celula-animal = animalcell-lo | Una célula animal
 cyto = citoplasma ~ rellena la célula
 mem = membrana ~ limita la célula y controla lo que pasa
 nuc = núcleo ~ guarda la información genética
es-celula-vegetal = plantcell-lo | Una célula vegetal
 wall = pared celular ~ da una forma rígida
 cyto = citoplasma ~ queda alrededor de la vacuola
 mem = membrana ~ está pegada a la pared por dentro
 vac = vacuola ~ es una bolsa grande llena de agua
 nuc = núcleo ~ guarda la información genética
 chl = cloroplastos ~ hacen la fotosíntesis
es-celula = animalcell | Una célula animal al microscopio electrónico
 cyto = citosol ~ es el medio donde están los orgánulos
 mem = membrana plasmática ~ controla el paso de sustancias
 nuc = núcleo ~ contiene el ADN
 mit = mitocondrias ~ hacen la respiración celular
 rib = ribosomas ~ fabrican las proteínas
es-microscopio = ca-scope | El microscopio óptico
 arm = brazo ~ sirve para agarrar el microscopio
 eye = ocular ~ es la lente junto al ojo
 obj = objetivos ~ son las lentes junto a la muestra
 foc = tornillo de enfoque ~ hace nítida la imagen
 sta = platina ~ sujeta el portaobjetos
 lig = lámpara ~ ilumina la muestra desde abajo
es-bacteria = bacteria | Una bacteria
 flag = flagelo ~ la mueve
 wall = pared ~ le da forma
 mem = membrana ~ controla el paso de sustancias
 dna = ADN circular ~ está en el citoplasma, sin núcleo
 plas = plásmido ~ es un anillo pequeño de ADN extra
 rib = ribosomas ~ fabrican las proteínas
es-ojo = eye | El ojo por dentro
 vit = humor vítreo ~ rellena el ojo y mantiene su forma
 ret = retina ~ tiene las células sensibles a la luz
 nerve = nervio óptico ~ lleva la señal al cerebro
 cor = córnea ~ es la capa transparente de delante
 iris = iris ~ regula la abertura de la pupila
 pup = pupila ~ es la abertura por donde entra la luz
 lens = cristalino ~ enfoca la imagen
es-oido = ear | El oído
 outer = oreja ~ recoge el sonido
 canal = conducto auditivo ~ lleva el sonido hacia dentro
 drum = tímpano ~ es una membrana que vibra
 bones = huesecillos ~ transmiten la vibración
 coch = caracol ~ convierte la vibración en señal nerviosa
 nerve = nervio auditivo ~ lleva la señal al cerebro
es-neurona = neuron | Una neurona
 den = dendritas ~ reciben mensajes de otras neuronas
 ax = axón ~ conduce el impulso nervioso
 my = vaina de mielina ~ aísla el axón y acelera el impulso
 body = cuerpo celular ~ contiene el núcleo
 end = terminales ~ pasan el mensaje a la célula siguiente
es-hoja = leaf | Una hoja en corte
 cut = cutícula ~ es una capa de cera que evita perder agua
 up = epidermis superior ~ deja pasar la luz
 pal = parénquima en empalizada ~ tiene más cloroplastos que ninguna otra capa
 sp = parénquima lagunar ~ deja circular los gases
 vein = nervio ~ trae savia bruta y se lleva savia elaborada
 gu = células oclusivas ~ abren y cierran el poro
 st = estoma ~ deja entrar el dióxido de carbono
es-tallo = in-dicot | Corte de un tallo joven
 epi = epidermis ~ protege el tallo
 cor = parénquima cortical ~ rellena la zona exterior
 pith = médula ~ ocupa el centro
 phl = floema ~ conduce la savia elaborada
 cam = cámbium ~ se divide y engrosa el tallo
 xyl = xilema ~ conduce la savia bruta
es-volcan = volcano | Un volcán por dentro
 ash = nube de cenizas ~ sube con los gases
 cone = cono ~ está hecho de capas de ceniza y lava frías
 lava = colada de lava ~ baja por la ladera
 vent = chimenea ~ lleva el magma a la superficie
 cham = cámara magmática ~ es el depósito profundo de magma
 crat = cráter ~ es la boca del volcán
es-tierra = earth | El interior de la Tierra
 crust = corteza ~ es la capa rocosa más fina
 man = manto ~ es la capa más gruesa
 out = núcleo externo ~ es líquido y rico en hierro
 in = núcleo interno ~ es sólido y el más caliente
es-agua = water | El ciclo del agua
 sea = mar ~ contiene casi toda el agua de la Tierra
 gw = acuífero ~ se llena por infiltración
 run = escorrentía ~ devuelve el agua al mar por la superficie
 eva = evaporación ~ lleva al aire un vapor que no se ve
 con = condensación ~ forma las gotitas de la nube
 pre = precipitación ~ cae como lluvia, nieve o granizo
es-carbono = carbon | El ciclo del carbono
 tree = fotosíntesis ~ toma dióxido de carbono del aire
 cow = respiración ~ devuelve dióxido de carbono
 fac = combustión ~ libera deprisa el carbono almacenado
 sea = océano ~ absorbe y suelta dióxido de carbono
 dec = descomponedores ~ transforman la materia orgánica muerta
 coal = combustibles fósiles ~ guardan carbono desde hace millones de años
es-atomo = atom | El modelo del átomo
 shell = corteza electrónica ~ es casi todo vacío
 nuc = núcleo ~ concentra casi toda la masa
 pro = protones ~ tienen carga positiva
 neu = neutrones ~ no tienen carga
 ele = electrones ~ tienen carga negativa
es-onda = wave | Una onda
 cr = cresta ~ es el punto más alto
 tr = valle ~ es el punto más bajo
 am = amplitud ~ es la máxima separación del equilibrio
 wl = longitud de onda ~ separa dos crestas seguidas
es-suelo = ca-soil | Un corte del suelo
 lit = hojarasca ~ son hojas caídas hace poco
 top = tierra oscura con humus ~ es la capa más fértil
 worm = lombriz ~ airea y mezcla el suelo
 sub = capa clara ~ está más apretada y tiene poco humus
 par = roca alterada ~ se rompe en bloques
 bed = roca madre ~ aún no se ha alterado
es-bici = ca-bike | Las máquinas de una bicicleta
 whe = rueda ~ gira sobre el suelo
 bra = maneta del freno ~ es una palanca que se aprieta con la mano
 sea = sillín ~ se ajusta a tu altura
 cha = cadena ~ transmite el movimiento a la rueda de atrás
 rea = piñón ~ es el engranaje de la rueda trasera
 fro = plato ~ es el engranaje grande de los pedales
es-puente = ca-bridge | Un puente colgante
 cab = cable principal ~ sostiene todo el tablero
 han = tirantes ~ cuelgan el tablero del cable
 tow = torre ~ es el pilar alto por donde pasa el cable
 dec = tablero ~ lleva los coches y los peatones
 fou = cimientos ~ se apoyan en suelo firme
 anc = anclaje ~ sujeta el extremo del cable en la orilla
es-vela = de-kerze | Una vela encendida
 wachs = cera sólida ~ todavía no se ha fundido
 fluess = cera líquida ~ sube por la mecha
 huell = borde de la llama ~ recibe más oxígeno y es la parte más caliente
 leucht = zona amarilla ~ brilla por las partículas de carbono al rojo
 dunk = zona oscura ~ contiene cera en estado gaseoso
 docht = mecha ~ absorbe la cera líquida
es-utero = sg-plac | El feto dentro del útero
 ute = útero ~ es un músculo que se va agrandando
 sac = saco amniótico ~ envuelve al feto
 flu = líquido amniótico ~ amortigua los golpes
 pla = placenta ~ permite el intercambio entre la madre y el feto
 cord = cordón umbilical ~ une el feto con la placenta
 bab = feto ~ crece durante unos nueve meses
es-femenino = sg-female | El aparato reproductor femenino, de frente
 duct = trompa de Falopio ~ es donde ocurre la fecundación
 ov = ovario ~ suele liberar un óvulo en cada ciclo
 ut = útero ~ acoge al embrión
 cer = cuello del útero ~ es la parte estrecha de abajo
 vag = vagina ~ comunica el útero con el exterior
es-vasos = sg-vessel | La sangre junto a las células
 art = arteria ~ trae la sangre del corazón
 cap = capilares ~ tienen una pared finísima para el intercambio
 vein = vena ~ devuelve la sangre al corazón
 cell = células del órgano ~ gastan oxígeno
 dif = intercambio ~ oxígeno hacia la célula, dióxido de carbono hacia la sangre
es-vellosidad = sg-villus | Una vellosidad del intestino delgado
 epi = pared fina ~ tiene una sola capa de células
 mic = microvellosidades ~ aumentan aún más la superficie
 cap = capilares sanguíneos ~ se llevan la glucosa y los aminoácidos
 lac = vaso linfático ~ se lleva gran parte de las grasas
es-sombra = sg-torch | Fabricar una sombra
 ray = luz ~ viaja en línea recta
 scr = pantalla ~ recibe la sombra
 torch = linterna ~ es la fuente de luz
 obj = objeto opaco ~ no deja pasar la luz
 sh = sombra ~ es la zona de la pantalla sin luz
es-eclipses = in-eclipse | Dos clases de eclipse
 sun = Sol ~ es la fuente de luz
 m1 = Luna en fase nueva ~ pasa entre el Sol y la Tierra
 um = sombra de la Luna ~ solo toca una parte pequeña de la Tierra
 e = Tierra ~ hace una sombra larga en el espacio
 m2 = Luna en fase llena ~ atraviesa la sombra de la Tierra
es-lente = sg-lens | La imagen de una lente convergente
 ax = eje óptico ~ pasa por el centro de la lente
 obj = objeto ~ está antes del foco objeto
 lens = lente convergente ~ acerca los rayos al eje
 ray = rayo paralelo ~ llega paralelo al eje y sale pasando por F′
 f = foco imagen F′ ~ es donde se cruzan los rayos paralelos
 img = imagen ~ es real e invertida
es-aerogenerador = ie-turbine | Un aerogenerador por dentro
 blade = palas ~ captan la energía cinética del viento
 hub = buje ~ une las palas
 gear = multiplicadora ~ convierte un giro lento en uno rápido
 shaft = eje ~ transmite el giro
 gen = generador ~ transforma energía mecánica en eléctrica
 tow = torre ~ sostiene el rotor en alto
 cab = cable ~ lleva la energía eléctrica a la red
es-bombeo = ie-hydro | Una central hidroeléctrica reversible
 up = embalse superior ~ almacena energía potencial
 tun = tubería forzada ~ baja el agua
 tur = turbina-bomba ~ gira con el agua o la sube
 gen = generador ~ transforma energía mecánica en eléctrica
 low = embalse inferior ~ recoge el agua abajo
 line = línea de alta tensión ~ transporta la energía con pocas pérdidas
es-presa = nz-hydro | Una central hidroeléctrica
 lake = embalse ~ almacena energía potencial
 dam = presa ~ retiene el agua
 pen = tubería forzada ~ lleva el agua a la turbina
 tur = turbina ~ gira empujada por el agua
 gen = generador ~ transforma energía mecánica en eléctrica
 riv = río ~ recoge el agua aguas abajo
es-destilacion = sg-distil | Destilación de agua salada
 flask = matraz ~ contiene la mezcla que hierve
 ther = termómetro ~ mide la temperatura del vapor
 cond = refrigerante ~ condensa el vapor
 rec = recipiente ~ recoge el destilado
 heat = mechero Bunsen ~ calienta la mezcla
es-cromato = sg-chroma | Cromatografía de tres tintas
 paper = papel ~ deja subir el líquido
 solv = disolvente ~ arrastra los colorantes
 start = línea de salida ~ se traza con lápiz
 front = frente del disolvente ~ indica hasta dónde ha subido el líquido
 one = sustancia pura ~ da una sola mancha
 mix = mezcla ~ da varias manchas
es-petroleo = sg-frac | La torre de destilación del petróleo
 gas = gases ~ salen por arriba, como el butano
 pet = gasolina ~ hierve a temperatura bastante baja
 ker = queroseno ~ mueve los aviones
 die = gasóleo y fueloil ~ condensan en la parte media
 lub = aceites ~ están hechos de moléculas largas
 bit = asfalto ~ queda abajo y sirve para las carreteras
 cru = petróleo caliente ~ entra por la parte baja de la torre
es-motor = sg-motor | Un motor de corriente continua
 n = polo norte ~ es del imán fijo, en rojo
 s = polo sur ~ es del imán fijo, en azul
 coil = espira ~ gira en el campo magnético
 com = colector ~ invierte la corriente cada media vuelta
 br = escobillas ~ llevan la corriente al colector
 bat = pila ~ aporta el voltaje
es-trafo = sg-trans | El transformador de un cargador
 core = núcleo de hierro ~ conduce el campo magnético
 pri = bobina primaria ~ se conecta a la red, a 230 V
 sec = bobina secundaria ~ tiene aquí menos espiras
 in = entrada ~ viene del enchufe
 load = aparato ~ necesita un voltaje pequeño
es-electroiman = in-emag | Un electroimán
 nail = clavo de hierro ~ es el núcleo y refuerza el campo
 coil = bobina ~ es un cable aislado enrollado
 clip = clips ~ quedan atraídos mientras pasa la corriente
 bat = pila ~ aporta la energía
 sw = interruptor ~ enciende y apaga el imán
es-dinamometro = sg-spring | Un dinamómetro
 spr = muelle ~ se estira con la fuerza
 ptr = marcador ~ señala la medida
 sca = escala ~ está en newtons
 hook = gancho ~ sirve para colgar el objeto
 load = objeto colgado ~ tira con su peso
es-daniell = ca-galv | Una pila Daniell
 zns = sulfato de cinc ~ se enriquece en iones Zn²⁺
 cus = sulfato de cobre ~ pierde iones Cu²⁺
 an = electrodo de cinc ~ es el ánodo: el cinc se oxida
 cat = electrodo de cobre ~ es el cátodo: los iones Cu²⁺ se reducen
 sb = puente salino ~ cierra el circuito con iones
 wir = cable ~ por él van los electrones
es-electrolisis = sg-cellz | Cobrear una cuchara por electrólisis
 sol = sulfato de cobre ~ es el electrolito
 an = ánodo de cobre ~ se va gastando
 cat = cuchara, cátodo ~ se cubre de cobre
 bat = generador ~ obliga a que ocurra la reacción
 ion = iones Cu²⁺ ~ van hacia el polo negativo
es-rutherford = nz-foil | El experimento de Rutherford
 src = fuente radiactiva ~ emite partículas alfa
 foil = lámina de oro ~ es finísima
 st = trayectorias rectas ~ muestran que el átomo está casi vacío
 small = trayectorias algo desviadas ~ pasan cerca de un núcleo
 back = partículas que rebotan ~ llegan casi de frente a un núcleo
 scr = pantalla fluorescente ~ se ilumina donde choca una partícula
es-invernadero = ca-green | El efecto invernadero
 gas = gases de efecto invernadero ~ son sobre todo vapor de agua y dióxido de carbono
 land = superficie terrestre ~ se calienta con el Sol
 ice = hielo y nieve ~ reflejan mucha luz
 sun = luz del Sol ~ atraviesa el aire en gran parte
 ir = radiación infrarroja ~ la emite el suelo caliente
 back = radiación devuelta ~ calienta otra vez el suelo
 out = radiación al espacio ~ se lleva energía
es-mitosis = ca-mitosis | Cuatro fases de la mitosis
 pro = profase ~ los cromosomas se condensan
 met = metafase ~ los cromosomas se alinean en el ecuador
 ana = anafase ~ las cromátidas se separan hacia los polos
 tel = telofase ~ se forman de nuevo dos núcleos
es-mito-cloro = ca-energy | Mitocondria y cloroplasto
 mout = membrana externa ~ envuelve la mitocondria
 min = membrana interna ~ forma crestas y lleva la cadena respiratoria
 mat = matriz ~ es donde ocurre el ciclo de Krebs
 cout = envoltura ~ rodea el cloroplasto
 str = estroma ~ es donde ocurre el ciclo de Calvin
 gra = tilacoides ~ captan la luz con la clorofila
es-anticuerpo = in-antib | Un anticuerpo
 hvy = cadena pesada ~ es la cadena larga; hay dos iguales
 lgt = cadena ligera ~ es la cadena corta
 bind = sitio de unión ~ solo encaja con un antígeno
 ss = puente disulfuro ~ mantiene unidas las cadenas
 ag = antígeno ~ lo lleva el agente infeccioso
es-operon = in-lacop | El operón lac de E. coli
 i = gen regulador ~ lleva la información del represor
 p = promotor ~ es donde se une la ARN polimerasa
 o = operador ~ es donde se une el represor
 rep = represor ~ bloquea el paso si no hay lactosa
 z = gen lacZ ~ codifica la β-galactosidasa
 y = gen lacY ~ codifica la permeasa
 a = gen lacA ~ codifica la transacetilasa
es-rendijas = in-ydse | La doble rendija de Young
 src = fuente ~ ilumina las dos rendijas de forma coherente
 two = dos rendijas ~ actúan como dos focos
 wav = ondas superpuestas ~ se refuerzan o se anulan
 scr = pantalla ~ muestra las franjas
 br = franja brillante ~ la diferencia de caminos es k · λ
 dk = franja oscura ~ la diferencia de caminos es (k + ½) · λ
es-subduccion = nz-slab | Una zona de subducción
 sea = océano ~ cubre la fosa
 pac = placa que se hunde ~ es fría y densa
 aus = placa que cabalga ~ se queda arriba
 melt = fusión parcial ~ la provoca el agua que se libera
 mag = magma ~ sube porque es menos denso
 vol = volcán ~ suele ser explosivo en estas zonas
 lock = zona bloqueada ~ acumula la energía de los grandes terremotos
es-rio = in-river | Del nacimiento a la desembocadura
 gla = glaciar ~ lima la roca y arrastra bloques
 src = torrente ~ excava y se lleva cantos rodados
 tri = afluente ~ se une al río principal
 pla = río en la llanura ~ va lento y deposita arena
 del = delta ~ se forma con sedimentos, como en el Ebro
 sea = mar ~ recibe los granos más finos
es-sismo = ph-lindol | Un terremoto por dentro
 fault = falla ~ es la fractura por la que se mueven los bloques
 foc = hipocentro ~ es el punto donde empieza la rotura
 epi = epicentro ~ está en la superficie, justo encima
 wave = ondas sísmicas ~ llevan la energía en todas direcciones
 house = edificio ~ sufre la sacudida
es-hidraulica = ca-lift | Un elevador hidráulico
 fl = líquido ~ transmite la presión a todos los puntos
 sp = émbolo pequeño ~ se empuja con poca fuerza
 fo = fuerza pequeña ~ la hace la persona
 bp = émbolo grande ~ recibe una fuerza mayor
 car = coche ~ sube despacio
es-potable = ca-treat | Del embalse al grifo
 int = captación ~ toma agua del embalse
 coa = coagulación ~ junta la suciedad fina en copos
 set = decantación ~ deja caer los copos al fondo
 fil = filtración ~ hace pasar el agua por arena
 dis = desinfección ~ mata los microorganismos
 tap = grifo ~ da agua potable
es-humedal = za-wetland | Un humedal limpia el río
 dirty = agua turbia ~ llega con barro y nutrientes
 reed = carrizos ~ frenan el agua
 root = raíces ~ toman nutrientes y alojan bacterias útiles
 mud = fango ~ retiene las partículas
 clean = agua más limpia ~ sigue río abajo
es-biogas = in-biogas | Una planta de biogás
 mix = depósito de mezcla ~ recibe estiércol y agua
 tank = digestor ~ las bacterias trabajan sin aire
 dome = campana ~ sube cuando se llena de gas
 gas = salida del biogás ~ lleva sobre todo metano
 out = salida del digerido ~ sirve de abono
es-costa = ie-shore | Una costa rocosa con marea baja
 lich = líquenes ~ aguantan solo las salpicaduras
 chan = algas de la zona alta ~ pasan muchas horas en seco
 barn = bellotas de mar ~ se cierran cuando baja la marea
 blad = algas con vejigas de aire ~ flotan al subir el agua
 pool = charca de marea ~ conserva agua y animales
 kelp = laminarias ~ casi siempre están bajo el agua
es-compost = in-compost | Una compostera por dentro
 cov = tapa de hojas ~ guarda la humedad
 kit = restos de cocina ~ son húmedos y ricos en nutrientes
 dry = restos secos ~ dejan pasar el aire
 wor = lombrices ~ trituran la materia
 com = compost ~ es el abono oscuro ya terminado
es-estenopeica = in-pinhole | Una cámara oscura
 can = objeto ~ emite o refleja luz
 ray = rayos ~ viajan en línea recta
 box = caja ~ no deja entrar más luz
 hole = agujero ~ deja pasar un rayo de cada punto
 img = imagen ~ sale invertida
es-termica = za-power | De la central térmica al enchufe
 coal = combustible ~ guarda energía química
 boil = caldera ~ convierte el agua en vapor
 turb = turbina ~ gira con el vapor
 gen = generador ~ transforma energía mecánica en eléctrica
 pyl = línea de alta tensión ~ transporta la energía
 tow = torre de refrigeración ~ enfría el agua
es-robot = za-rover | Un robot explorador en Marte
 pan = cámara ~ ve el camino y saca fotos
 ant = antena ~ envía datos a la Tierra
 bat = batería ~ guarda energía para la noche
 arm = brazo ~ lleva las herramientas
 body = cuerpo ~ protege el ordenador
 whe = ruedas ~ tienen un motor cada una
es-ciclon = in-cyclone | Un ciclón tropical visto desde arriba
 band = bandas de lluvia ~ giran alrededor del centro
 wall = pared del ojo ~ tiene los vientos más fuertes
 eye = ojo ~ es la zona central en calma
 coast = costa ~ recibe viento, lluvia y oleaje
es-brisa = in-breeze | La brisa en la playa, de día
 land = arena ~ se calienta deprisa
 sea = mar ~ se calienta despacio
 up = aire caliente ~ sube porque es menos denso
 bre = brisa ~ sopla del mar a la tierra
 top = aire que vuelve ~ se enfría y baja sobre el mar
es-sentidos = fr-sens | Los órganos de los sentidos
 peau = piel ~ nota el calor, el frío, lo suave y lo áspero
 yeux = ojos ~ sirven para ver
 nez = nariz ~ sirve para oler
 langue = lengua ~ reconoce lo dulce, lo salado, lo ácido y lo amargo
 oreilles = oídos ~ sirven para oír
 chev = pelo ~ no siente nada; se puede cortar sin dolor
es-reloj-arena = fr-sablier | Un reloj de arena hecho en clase
 haut = depósito de arriba ~ se vacía poco a poco
 col = cuello ~ es el paso estrecho que regula la velocidad
 filet = hilo de arena ~ cae sin parar
 bas = depósito de abajo ~ se llena mientras tanto
es-balanza = fr-roberval | La balanza de platillos
 plat1 = platillo del objeto ~ sostiene lo que queremos medir
 obj = manzana ~ es el objeto cuya masa buscamos
 plat2 = platillo de las pesas ~ sostiene las pesas
 mas = pesas ~ tienen una masa conocida
 fle = brazo ~ se inclina hacia el lado más pesado
 aig = aguja ~ queda en el centro si las masas son iguales
 soc = base ~ se apoya bien plana en la mesa
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg.replace("x='34'", "x='50'").replace("x='326'", "x='306'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    miss = [a[0] for a in p[3] if a[1] and a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
SKY, SEA, BR, STEEL = "#eaf4fb", "#7fb8e6", "#8b6a45", "#a8b4bd"
_oak = lambda x, y, s: "<g transform='translate(%s %s) scale(%s)'>%s</g>" % (x, y, s, P("M-6,46Q-2,20 -8,2H8Q2,20 8,46Z", BR) + E(0, -14, 42, 26, "#5f8f4e") + E(-22, -6, 22, 16, "#6b9d58", 1.6) + E(24, -8, 22, 16, "#6b9d58", 1.6))
PIC["es-dehesa"] = ("La dehesa en otoño", R(0, 0, 360, 130, SKY, 0) + P("M0,120Q90,96 180,116T360,108V240H0Z", "#cfd38a", 0), [
 ("encina", "encina", "da sombra y bellotas", _oak(86, 100, 1.35), 86, 22),
 ("bellota", "bellotas", "son el fruto que cae en otoño", "".join(P("M%d,%dq6,-3 12,0q0,12 -6,15q-6,-3 -6,-15Z" % (x, y), "#a86f34", 1.8) + P("M%d,%dq7,-7 14,0Z" % (x - 1, y), "#6b4a2f", 1.6) for x, y in ((52, 172), (76, 184), (104, 176))) + HIT(84, 184, 44, 18), 84, 214),
 ("cerdo", "cerdo ibérico", "engorda comiendo bellotas y hierba", P("M190,166Q200,136 246,138Q284,140 288,164Q302,164 304,174Q300,184 284,182Q276,192 262,192V206H252V194H214V206H204V190Q190,184 190,166Z", "#4a4340") + E(284, 164, 2.4, 2.4, "#fff", 0) + P("M272,146l8,-12l6,14Z", "#4a4340") + P("M190,160q-12,-4 -8,-14", "none", 3), 244, 124),
 ("hierba", "pasto", "alimenta también a las vacas y las ovejas", "".join(P("M%d,232q-2,-12 -8,-18M%d,232V210M%d,232q2,-12 8,-18" % (x, x, x), "none", 2.6, "#5d8a3c") for x in range(148, 350, 22)) + HIT(250, 222, 100, 12), 330, 200),
 ("grulla", "grullas", "llegan del norte de Europa para pasar el invierno", "".join(P("M%d,%dq10,-10 20,0q10,-10 20,0" % (x, y), "none", 3, "#5f6f7a") for x, y in ((210, 40), (246, 58), (282, 40))) + HIT(264, 48, 60, 18), 306, 76)])
PIC["es-teide"] = ("La vegetación de Tenerife según la altura", R(0, 0, 360, 240, SKY, 0) + P("M0,214H360V240H0Z", SEA, 0), [
 ("costa", "cardonal y tabaibal", "aguanta la sequía cerca de la costa", P("M20,214L64,176H302L344,214Z", "#d9c58a"), 184, 197),
 ("laurisilva", "laurisilva", "es un bosque siempre verde regado por la niebla", P("M64,176L104,140H262L302,176Z", "#5f9a55"), 184, 160),
 ("pinar", "pinar canario", "recoge agua de las nubes con sus agujas largas", P("M104,140L142,102H226L262,140Z", "#3f7a4a"), 184, 123),
 ("retama", "retamar de cumbre", "vive entre heladas y mucho sol", P("M142,102L164,68H206L226,102Z", "#c9a06a"), 252, 78),
 ("cono", "cono del Teide", "casi no tiene plantas: es roca volcánica", P("M164,68L182,30Q188,26 192,30L206,68Z", "#8d7b72"), 246, 36),
 ("nubes", "mar de nubes", "lo forman los vientos alisios", "".join(E(x, y, 20, 11, "#ffffff", 1.6, "#9fb4c4") for x, y in ((24, 150), (48, 144), (70, 152), (40, 158))), 52, 126)])
PIC["es-cueva"] = ("Una cueva en la roca caliza", R(0, 0, 360, 240, SKY, 0), [
 ("caliza", "roca caliza", "se disuelve poco a poco con el agua ácida", R(0, 36, 360, 204, "#e6dcc3", 0) + P("M0,70H70M20,104H88M290,90H360M280,130H350M0,210H60M300,212H360", "none", 2, "#c5b794") + HIT(36, 140, 34, 40), 44, 176),
 ("lapiaz", "grietas", "dejan entrar el agua de lluvia", P("M0,36H86L92,64L100,36H168L176,72L184,36H262L268,60L276,36H360", SKY, 2.6) + P("M92,64V96M176,72V92M268,60V94", "none", 3, "#5aa0d6") + HIT(92, 70, 10, 30) + HIT(268, 68, 10, 28), 318, 60),
 ("sala", "sala", "es el hueco que ha dejado la roca disuelta", P("M92,206Q74,150 104,112Q180,72 262,110Q292,150 274,206Z", "#5a4f48"), 250, 150),
 ("estal", "estalactita", "cuelga del techo y crece gota a gota", P("M140,96L148,146L157,92ZM206,92L213,136L221,95Z", "#f0e6cc", 2), 184, 118),
 ("esta", "estalagmita", "crece desde el suelo", P("M136,206L148,164L162,206ZM202,206L213,170L226,206Z", "#f0e6cc", 2), 184, 190),
 ("rio", "río subterráneo", "sale al exterior por un manantial", P("M92,206H274L360,226V240H70Z", "#5aa0d6"), 210, 224)])
PIC["es-termosolar"] = ("Una central termosolar de torre", R(0, 0, 360, 200, SKY, 0) + P("M0,200H360V240H0Z", "#e3c796", 0), [
 ("sol", "Sol", "envía la energía", E(40, 40, 22, 22, "#f7cf4d") + P("M40,8V2M40,78V72M8,40H2M78,40H72M17,17L13,13M63,63L67,67M63,17L67,13M17,63L13,67", "none", 3, "#d98a1f"), 92, 26),
 ("espejo", "espejos", "giran para seguir al Sol y reflejan la luz", "".join(P("M%d,%dl22,-16M%d,%dv22" % (x, 186, x + 11, 178), "none", 5, "#5f8fb4") for x in (24, 62, 100)) + HIT(72, 186, 56, 24), 72, 222),
 ("rayo", "luz concentrada", "va de los espejos a lo alto de la torre", P("M36,176L172,48M74,176L172,54M112,176L174,60", "none", 3, "#f0b429") + HIT(120, 104, 16, 22), 96, 92),
 ("torre", "receptor", "se calienta a cientos de grados", P("M172,200L178,70H194L200,200Z", "#c9ced2") + R(172, 40, 28, 32, "#f0894a", 2.4, 3), 226, 36),
 ("sales", "tanque de sales fundidas", "guarda el calor para la noche", R(220, 146, 50, 54, "#d9534a", 2.4, 8), 246, 130),
 ("turb", "turbina y generador", "producen electricidad con el vapor", R(288, 164, 56, 36, "#a8b4bd", 2.4, 6) + E(316, 182, 11, 11, "#fff"), 312, 222)])
PIC["es-molino"] = ("Un molino de viento de La Mancha", R(0, 0, 360, 200, SKY, 0) + P("M0,200Q180,176 360,200V240H0Z", "#d9c07a", 0), [
 ("torre", "torre", "es de piedra encalada", P("M140,206L150,86H226L236,206Z", "#fbf8ef"), 190, 150),
 ("caperuza", "caperuza", "gira para poner las aspas de cara al viento", P("M144,88L188,40L232,88Z", "#6b4a2f"), 252, 44),
 ("aspas", "aspas", "empiezan a girar con el viento", "".join("<g transform='rotate(%d 176 82)'>%s</g>" % (a, P("M176,82V4", "none", 4) + R(164, 6, 24, 54, "#fff6dc", 2)) for a in (25, 115, 205, 295)), 64, 84),
 ("palo", "palo de gobierno", "sirve para empujar la caperuza", P("M226,82L316,200", "none", 7, "#8b6a45"), 306, 150),
 ("muela", "muela", "es la piedra que tritura el grano", E(188, 196, 28, 8, "#a8a29a") + HIT(188, 196, 28, 12), 188, 224)])
# labels that would lie on each other
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("es-eclipses", e=(176, 224), m2=(304, 216))
_at("es-potable", fil=(208, 62), dis=(296, 62))
_at("es-operon", i=(40, 178), o=(170, 178))
_at("es-onda", cr=(38, 28), wl=(136, 14))
WEB = {
 "es-encinar": (["Pasto@grass; Encina@tree", "Conejo@rabbit; Ratón@mouse; Saltamontes", "Lince@cat; Zorro@fox; Mochuelo@owl"], "Pasto>Conejo Pasto>Saltamontes Encina>Ratón Conejo>Lince Conejo>Zorro Ratón>Zorro Ratón>Mochuelo Saltamontes>Mochuelo"),
 "es-mar": (["Fitoplancton@plankton; Posidonia@kelp", "Zooplancton@shrimp; Erizo de mar", "Sardina@fish; Sargo@fish", "Delfín@whale; Gaviota@bird"], "Fitoplancton>Zooplancton Posidonia>Erizodemar Zooplancton>Sardina Erizodemar>Sargo Sardina>Delfín Sardina>Gaviota Sargo>Delfín"),
 "es-rio": (["Algas@plankton; Hojas caídas@leaf", "Renacuajo@frog; Larvas@bug; Cangrejo@crab", "Trucha@fish; Martinete@bird", "Nutria"], "Algas>Renacuajo Hojascaídas>Larvas Hojascaídas>Cangrejo Renacuajo>Trucha Larvas>Trucha Larvas>Martinete Cangrejo>Nutria Trucha>Nutria"),
}
import pics_sci
C = """heating | tiempo → | temperatura | Calentamos hielo sin parar. Pon la bola donde el hielo <b>se funde</b>. ~ Mientras se funde, la temperatura se queda en 0 °C: es el primer tramo plano. | Calentamos hielo sin parar. Pon la bola donde el agua <b>hierve</b>. ~ Mientras hierve, la temperatura se queda en 100 °C: es el segundo tramo plano. | Calentamos hielo sin parar. Pon la bola donde solo hay <b>agua líquida</b>. ~ Entre los dos tramos planos todo es líquido y la temperatura sube.
cooling | tiempo → | temperatura | Se enfría cera líquida. Pon la bola donde <b>se solidifica</b>. ~ Mientras se solidifica, la temperatura no cambia: el tramo es plano. | Se enfría cera líquida. Pon la bola donde <b>todo es sólido</b>. ~ Después del tramo plano la cera ya es sólida y sigue enfriándose.
logistic | tiempo → | número de individuos | Pon la bola donde la población <b>crece más deprisa</b>. ~ Hacia la mitad la curva es más empinada: hay muchos que se reproducen y todavía queda alimento. | Pon la bola donde la población llega al <b>límite del medio</b>. ~ La curva se aplana: hay casi tantas muertes como nacimientos.
exo | avance → | energía | Pon la bola en los <b>reactivos</b>. ~ Los reactivos están a la izquierda, al principio. | Pon la bola en lo más alto, donde se supera la <b>energía de activación</b>. ~ La subida desde los reactivos hasta la cima es la energía de activación. | Pon la bola en los <b>productos</b>. ~ Los productos quedan más abajo que los reactivos: se desprende energía, es exotérmica.
endo | avance → | energía | Pon la bola en los <b>productos</b>. ~ Los productos quedan más arriba que los reactivos: es endotérmica. | Pon la bola en la <b>cima</b> de la barrera de energía. ~ La subida hasta la cima es la energía de activación.
enzyme | temperatura (°C) | actividad de la enzima | Pon la bola en la <b>temperatura óptima</b> de esta enzima humana. ~ La enzima trabaja mejor cerca de la temperatura del cuerpo. | Pon la bola donde la enzima está <b>desnaturalizada</b>. ~ Con mucho calor el centro activo pierde su forma y el sustrato ya no encaja. | Pon la bola donde la enzima va lenta por el <b>frío</b>. ~ Con frío, enzimas y sustratos chocan menos veces. La enzima no está rota.
lightrate | intensidad de luz → | fotosíntesis | Pon la bola donde la <b>luz</b> es el factor limitante. ~ Aquí, más luz da más fotosíntesis. | Pon la bola donde <b>otro factor</b> limita la fotosíntesis. ~ Más luz ya no cambia nada. Falta CO₂ o temperatura.
predprey | tiempo → | número de individuos | En azul, las presas. En rojo, los depredadores. Sobre la curva azul, pon la bola donde hay <b>más presas</b>. ~ Poco después, la curva roja también llega a su máximo. | En azul, las presas. En rojo, los depredadores. Sobre la curva azul, pon la bola donde hay <b>menos presas</b>. ~ Poco después, a los depredadores les falta comida.
equil | tiempo → | concentración | En azul, un reactivo. En rojo, un producto. Pon la bola donde ya hay <b>equilibrio</b>. ~ Las dos curvas son horizontales: las reacciones directa e inversa van a la misma velocidad. | En azul, un reactivo. En rojo, un producto. Pon la bola donde la reacción directa es <b>más rápida</b>. ~ Al principio hay más reactivo: la curva es más empinada.
rate | tiempo → | volumen de gas | Pon la bola donde la reacción es <b>más rápida</b>. ~ Al principio la curva es más empinada: queda mucho reactivo. | Pon la bola donde la reacción ha <b>terminado</b>. ~ La curva es horizontal: se ha agotado el reactivo limitante.
terminal | tiempo → | velocidad | Una paracaidista salta. Pon la bola donde cae por primera vez a <b>velocidad constante</b>. ~ El rozamiento del aire equilibra entonces el peso. | Una paracaidista salta. Pon la bola donde <b>se abre el paracaídas</b>. ~ La velocidad cae de golpe porque aumenta mucho el rozamiento del aire.
action | tiempo (ms) | potencial (mV) | Pon la bola en el <b>potencial de reposo</b>. ~ La membrana está a unos −70 mV. | Pon la bola donde <b>entran</b> iones sodio (despolarización). ~ Se abren los canales de sodio y el potencial sube muy deprisa. | Pon la bola donde <b>salen</b> iones potasio (repolarización). ~ Se abren los canales de potasio y el potencial baja.
glucose | tiempo → | glucosa en sangre | Una persona come. Pon la bola donde hace falta <b>más insulina</b>. ~ Después de comer, la glucosa está en su máximo. La insulina la hace bajar. | Una persona come. Pon la bola donde <b>se recupera el valor normal</b>. ~ La regulación devuelve la glucosa a su valor de partida.
keeling | año | CO₂ en el aire (ppm) | Pon la bola donde el CO₂ llega por primera vez a unas <b>400 ppm</b>. ~ En Mauna Loa se midieron unas 400 ppm hacia 2014-2015. | Pon la bola donde había unas <b>350 ppm</b>. ~ Fue a finales de los años ochenta. En 1960 había unas 317.
bind | número de nucleones → | energía de enlace por nucleón | Pon la bola en los núcleos <b>más estables</b>. ~ El máximo está cerca del hierro. | Pon la bola en los núcleos que liberan energía por <b>fusión</b>. ~ Los núcleos muy ligeros suben por la parte empinada al unirse. | Pon la bola en los núcleos que liberan energía por <b>fisión</b>. ~ Los núcleos muy pesados dan otros medianos, más estables.
titr | volumen de sosa añadido → | pH | Se valora ácido clorhídrico con sosa. Pon la bola en el <b>punto de equivalencia</b>. ~ En mitad del salto de pH, el ácido y la base están en la proporción justa. Aquí el pH es 7. | Se valora ácido clorhídrico con sosa. Pon la bola donde <b>queda mucho ácido</b>. ~ Antes del salto de pH sobra ácido."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["es-" + n] = c
