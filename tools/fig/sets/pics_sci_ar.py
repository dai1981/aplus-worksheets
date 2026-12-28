# -*- coding: utf-8 -*-
"""Argentina (NAP Ciencias Naturales): shared drawings with the words used in Argentina (N: changed parts, voseo),
own drawings: el yacaré, la ballena franca austral, el glaciar Perito Moreno, un gliptodonte, el mate, un molino de campo, los pisos de las yungas,
el satélite SAOCOM. PIC / WEB / CV with keys ar-..."""
import copy, re
import pics_sci, pics_sci_es as ES
from pics_sci import P, E, R, HIT, K
W = [(r"\bpon la bola\b", "poné la bola"), (r"\bPon la bola\b", "Poné la bola"), (r"\bSe valora\b", "Se titula"), (r"\bcon sosa\b", "con hidróxido de sodio"), (r"\bvolumen de sosa\b", "volumen de hidróxido de sodio"), (r"\bpiezas\b", "partes"), (r"\bmuelles\b", "resortes"), (r"\bmuelle\b", "resorte"), (r"\bbombillas\b", "lamparitas"), (r"\bbombilla\b", "lamparita"), (r"\bjudía\b", "semilla de poroto"), (r"\bdeprisa\b", "rápido"), (r"\bdespacio\b", "lento"), (r"\bcolegio\b", "escuela"),
     (r"\bgasóleo y fueloil\b", "gasoil y fueloil"), (r"\bqueroseno\b", "kerosene"), (r"\bcoches\b", "autos"), (r"\bcoche\b", "auto"), (r"\bgrifo\b", "canilla"), (r"\bel ordenador\b", "la computadora"), (r"\baparato digestivo\b", "sistema digestivo"),
     (r"\bAparato\b", "Sistema"), (r"\bcinc\b", "zinc"), (r"\bmatraz\b", "matraz"), (r"\bterremotos\b", "terremotos"), (r"\bfango\b", "barro"), (r"\b230 V\b", "220 V"), (r"\bfina\b", "delgada"), (r"\btienes\b", "tenés"), (r"\brespiras\b", "respirás"), (r"\bandas\b", "caminás"), (r"\btorrente\b", "arroyo de montaña")]
def w(s):
    for a, b in W: s = re.sub(a, b, s); s = re.sub(a.replace(r"\b", r"\b", 1).replace(a[2], a[2].upper(), 1), b[0].upper() + b[1:], s)
    return s
N = """cuerpo Mirate al espejo|head=cabeza~acá están los ojos, las orejas, la nariz y la boca|neck=cuello~te permite girar la cabeza|arm=brazo~va del hombro al codo|shoulder=hombro~de ahí cuelga la mochila|chest=pecho~se agranda cuando tomás aire|tummy=panza~hace ruiditos si tenés hambre|elbow=codo~por ahí se dobla el brazo|hand=mano~agarra, saluda y hace cosquillas|leg=pierna~empuja el piso al caminar|knee=rodilla~por ahí se dobla la pierna|foot=pie~patea la pelota
planta Las partes de una planta|root=raíz~la agarra a la tierra y toma agua|stem=tallo~es como una ruta para el agua|leaf=hoja~prepara el alimento con la luz|flower=flor~después da fruto y semillas
arbol Las partes de un árbol|ro=raíces~lo sostienen cuando hay tormenta|tr=tronco~es un tallo grueso, de madera|br=ramas~sostienen las hojas y algún nido|le=hojas~toman la luz del Sol
ave Un ave|tail=cola~le sirve de timón|leg=pata~se agarra de la rama|bod=plumas~abrigan y no dejan pasar el agua|wing=ala~empuja el aire|head=cabeza~lleva los ojos|beak=pico~su forma muestra qué come
pez Un pez de río|tail=cola~lo empuja hacia adelante|dor=aleta del lomo~evita que se dé vuelta|bod=escamas~protegen la piel|gill=branquias~toman el oxígeno del agua|eye=ojo~siempre está abierto, porque no tiene párpados|mo=boca~por ahí entra el agua que va a las branquias
insecto Un insecto|ant=antenas~huelen y tocan|leg=seis patas~salen todas del tórax|abd=abdomen~tiene los órganos de la digestión|tho=tórax~es la parte del medio|head=cabeza~lleva los ojos y las antenas|wing=alas~sirven para volar
diente Un diente por dentro|en=esmalte~es lo más duro de todo el cuerpo|den=dentina~está abajo del esmalte|pulp=pulpa~tiene nervios y vasos con sangre|gum=encía~sangra si no te cepillás bien
semilla Un poroto por dentro|coat=cáscara~cuida lo que hay adentro|food=reserva de alimento~la usa la planta hasta tener hojas|shoot=tallito~va a crecer hacia la luz|root=raicita~es lo primero que asoma
flor Una flor por dentro|sepal=sépalo~protegía el pimpollo|petal=pétalo~llama la atención de los polinizadores|fil=filamento~sostiene la antera|anther=antera~fabrica el polen|ovary=ovario~se convierte en fruto|ovule=óvulos~se convierten en semillas|style=estilo~une el estigma con el ovario|stigma=estigma~es pegajoso y recibe el polen
circuito Un circuito con una lamparita|wire=cable~es el camino de la corriente|bulb=lamparita~prende si el camino está cerrado|sw=interruptor~abre o cierra el paso|bat=pila~entrega la energía
simbolos Símbolos de los circuitos|cell=pila~raya larga, positivo; raya corta, negativo|batt=batería~son varias pilas juntas|lamp=lamparita~es un círculo con una cruz adentro|so=interruptor abierto~corta el paso de la corriente|motor=motor~gira con la electricidad|buz=zumbador~hace ruido
meteo La estación meteorológica de la escuela|fahne=veleta~muestra de dónde viene el viento|wsack=manga de viento~se pone horizontal si sopla fuerte|therm=termómetro~mide la temperatura del aire|regen=pluviómetro~mide los milímetros de lluvia
esqueleto El esqueleto|skull=cráneo~es un casco para el cerebro|spine=columna vertebral~sostiene el tronco y cuida la médula|ribs=costillas~forman una jaula para el corazón y los pulmones|arm=húmero~une el hombro con el codo|pel=pelvis~sostiene los órganos del abdomen|fem=fémur~es el hueso más largo|shin=tibia~la tocás adelante, debajo de la rodilla
digestivo El sistema digestivo|mouth=boca~tritura y moja la comida con saliva|oes=esófago~empuja la comida hacia el estómago|liver=hígado~fabrica la bilis; la comida no pasa por ahí|stom=estómago~mezcla todo con jugos ácidos|large=intestino grueso~recupera agua|small=intestino delgado~pasa los nutrientes a la sangre|rect=recto~guarda los restos hasta ir al baño
corazon El corazón por dentro|vc=vena cava~trae la sangre del cuerpo|ao=aorta~reparte la sangre con oxígeno|pa=arteria pulmonar~va a los pulmones|ra=aurícula derecha~recibe la sangre del cuerpo|la=aurícula izquierda~recibe la sangre de los pulmones|rv=ventrículo derecho~bombea hasta los pulmones, que están cerca|lv=ventrículo izquierdo~bombea a todo el cuerpo: tiene la pared más gruesa
pulmones El sistema respiratorio|nose=nariz~filtra, entibia y humedece el aire|dia=diafragma~es el músculo que baja al tomar aire|lung=pulmón~se llena de aire|trach=tráquea~es un tubo con anillos|bron=bronquios~se ramifican como un árbol|alv=alvéolos~ahí el oxígeno pasa a la sangre
urinario El sistema urinario|ven=vena renal~se lleva la sangre filtrada|art=arteria renal~trae la sangre para filtrar|kid=riñón~filtra la sangre y forma la orina|ure=uréter~baja la orina hasta la vejiga|bla=vejiga~junta la orina|uret=uretra~lleva la orina afuera
sentidos Los órganos de los sentidos|peau=piel~siente el calor, el frío y lo áspero|yeux=ojos~perciben la luz y los colores|nez=nariz~huele|langue=lengua~reconoce los sabores|oreilles=oídos~escuchan y ayudan a mantener el equilibrio|chev=pelo~no tiene nervios: cortarlo no duele
sombra Teatro de sombras|ray=luz~va en línea recta|scr=pantalla~recibe la sombra|torch=linterna~es la fuente de luz|obj=objeto opaco~tapa la luz|sh=sombra~es el lugar adonde la luz no llega
agua El ciclo del agua|sea=mar~tiene casi toda el agua de la Tierra|gw=acuífero~es agua dulce bajo el suelo, como el Guaraní|run=ríos~llevan el agua de vuelta al mar|eva=evaporación~el agua sube como vapor, que no se ve|con=condensación~el vapor forma gotitas: las nubes|pre=precipitación~cae como lluvia, granizo o nieve
suelo Un pozo en la llanura|lit=hojarasca~son hojas y tallos secos|top=tierra negra con humus~es la más fértil de la pampa|worm=lombriz~hace túneles por donde entra aire|sub=capa clara~tiene menos humus|par=material suelto~viene de la roca o lo trajo el viento|bed=roca madre~está en lo más hondo
bici Las máquinas de una bicicleta|whe=rueda~gira y reduce el rozamiento|bra=palanca del freno~multiplica la fuerza de los dedos|sea=asiento~se regula a tu altura|cha=cadena~lleva el movimiento a la rueda de atrás|rea=piñón~gira con la rueda|fro=plato~lo movés con los pedales
balanza Una balanza de platillos|plat1=platillo del objeto~sostiene lo que querés medir|obj=manzana~es el objeto|plat2=platillo de las pesas~tiene masas conocidas|mas=pesas~dicen cuántos gramos son|fle=brazo~baja del lado que tiene más masa|aig=aguja~en el centro indica equilibrio|soc=base~tiene que estar derecha
compost Una compostera por dentro|cov=tapa de hojas secas~conserva la humedad|kit=restos de cocina~yerba usada, cáscaras y verduras|dry=ramitas y cartón~dejan entrar aire|wor=lombrices~comen y mezclan los restos|com=compost~es un abono oscuro con olor a tierra
vela Una vela prendida|wachs=cera sólida~todavía no se derritió|fluess=cera líquida~sube por el pabilo|huell=borde de la llama~es la zona más caliente|leucht=zona amarilla~brilla por el hollín al rojo|dunk=zona oscura~tiene vapor de cera|docht=pabilo~absorbe la cera derretida
trafo El transformador de un cargador|core=núcleo de hierro~guía el campo magnético|pri=bobina primaria~se conecta a los 220 V del enchufe|sec=bobina secundaria~tiene menos vueltas|in=entrada~viene del enchufe|load=aparato~necesita poca tensión
rio De la cordillera al mar|gla=glaciar~raspa la roca y arrastra bloques|src=río de montaña~baja rápido y lleva piedras|tri=afluente~le suma agua al río principal|pla=río de llanura~va lento, hace curvas y deja arena|del=delta~se forma con sedimentos, como en el Paraná|sea=mar~recibe los granos más finos
potable Del río a la canilla|int=toma de agua~la saca del río o del embalse|coa=coagulación~la suciedad se junta en grumos|set=sedimentación~los grumos se van al fondo|fil=filtración~el agua atraviesa arena|dis=cloración~elimina los microbios|tap=canilla~entrega agua segura
presa Una represa hidroeléctrica|lake=embalse~guarda energía potencial|dam=dique~frena el agua del río|pen=conducto~baja el agua con fuerza|tur=turbina~gira con el agua|gen=generador~convierte el giro en electricidad|riv=río~sigue su camino
sismo Un terremoto por dentro|fault=falla~es la fractura por donde se mueven los bloques|foc=hipocentro~es donde empieza la rotura|epi=epicentro~es el punto de la superficie justo arriba|wave=ondas sísmicas~transportan la energía|house=edificio~se sacude con el suelo
subduccion Bajo los Andes|sea=océano Pacífico~cubre la fosa|pac=placa de Nazca~es densa y se hunde|aus=placa Sudamericana~queda arriba y se pliega|melt=fusión parcial~la provoca el agua que se libera|mag=magma~sube porque es menos denso|vol=volcán~como el Lanín o el Copahue|lock=zona trabada~junta la energía de los grandes terremotos
humedal Un humedal limpia el agua|dirty=agua turbia~llega con barro y nutrientes|reed=juncos y totoras~frenan el agua|root=raíces~toman nutrientes y alojan bacterias útiles|mud=barro~retiene las partículas|clean=agua más limpia~sigue su camino
hidraulica El elevador de una gomería|fl=aceite~transmite la presión para todos lados|sp=émbolo chico~ahí se hace la fuerza|fo=fuerza pequeña~alcanza para empezar|bp=émbolo grande~recibe una fuerza mayor|car=auto~sube de a poco
utero El feto dentro del útero|ute=útero~es un músculo que se agranda|sac=saco amniótico~envuelve al feto|flu=líquido amniótico~amortigua los golpes|pla=placenta~pasa oxígeno y nutrientes, y retira desechos|cord=cordón umbilical~une al feto con la placenta|bab=feto~se desarrolla durante unos nueve meses
termica De la central térmica al enchufe|coal=combustible~acá casi siempre es gas natural|boil=caldera~produce vapor|turb=turbina~el vapor la hace girar|gen=generador~convierte el giro en electricidad|pyl=línea de alta tensión~lleva la energía lejos|tow=torre de enfriamiento~baja la temperatura del agua
aerogenerador Un molino eólico por dentro|blade=palas~captan la energía del viento|hub=buje~une las palas|gear=caja multiplicadora~convierte un giro lento en uno rápido|shaft=eje~transmite el giro|gen=generador~transforma el movimiento en electricidad|tow=torre~pone las palas donde sopla más fuerte|cab=cable~lleva la energía a la red
petroleo La torre de una refinería|gas=gases~salen arriba; ahí están el propano y el butano|pet=nafta~hierve a temperatura baja|ker=kerosene~lo usan los aviones|die=gasoil~mueve camiones y tractores|lub=lubricantes~cuidan los motores|bit=asfalto~queda abajo y sirve para las rutas|cru=petróleo caliente~entra por abajo"""
O = {}
for ln in N.split("\n"):
    h, *q = ln.split("|"); k, t = h.split(" ", 1); O[k] = (t, {a.split("=", 1)[0]: tuple(a.split("=", 1)[1].split("~")) for a in q})
PIC = {}
for k, v in ES.PIC.items():
    n = k[3:]
    if n in ("dehesa", "teide", "cueva", "molino", "termosolar", "bosque", "charca", "costa", "ciclon"): continue
    t, d = O.pop(n, (None, {})); bad = set(d) - {q[0] for q in v[2]}
    if bad or (d and {q[0] for q in v[2] if q[1]} - set(d)): raise SystemExit("ar-%s %s %s" % (n, bad, {q[0] for q in v[2] if q[1]} - set(d)))
    PIC["ar-" + n] = (t or w(v[0]), v[1], [(q[0],) + (d[q[0]] if q[0] in d else (w(q[1]), w(q[2]))) + tuple(q[3:]) for q in v[2]]) + tuple(v[3:])
if O: raise SystemExit("ar names: %s" % list(O))
SKY, SEA, SOIL, GR = "#eaf4fb", "#7fb8e6", "#a9835a", "#5f9a55"
line = lambda d, c=K, z=2.4: P(d, "none", z, c)
PIC["ar-yacare"] = ("El yacaré en los Esteros del Iberá", R(0, 0, 360, 96, SKY, 0) + R(0, 96, 360, 144, "#8fc3c0", 0) + "".join(line("M%d,96v-40m-6,6l6,-10l6,10" % x, "#6f9a3e", 3) for x in (18, 34, 334, 348)), [
 ("cola", "cola", "la mueve de lado a lado para nadar", P("M226,118Q290,104 346,150Q300,150 226,158Z", "#6d8a4a"), 310, 176),
 ("cuerpo", "escamas", "son duras y evitan que pierda agua", P("M106,112Q170,86 232,116V162Q170,178 106,158Z", "#7f9c56"), 170, 142),
 ("placas", "crestas del lomo", "toman el calor del Sol como un panel", "".join(P("M%d,%dl9,-13l9,13Z" % (x, y), "#55703a", 1.8) for x, y in ((114, 108), (136, 101), (158, 98), (180, 99), (202, 105), (224, 113), (246, 116), (268, 122))), 222, 72),
 ("patas", "patas", "la hembra las usa para tapar el nido", line("M130,160q-14,14 -26,26M214,162q8,16 20,24", "#55703a", 11) + HIT(118, 176, 18, 16) + HIT(224, 178, 18, 16), 166, 204),
 ("hocico", "hocico", "tiene unos 70 dientes que se reponen", P("M106,120Q60,126 14,138Q10,150 22,154Q70,158 106,156Z", "#8fab64") + line("M20,147Q64,146 100,142", K, 2) + "".join(P("M%d,147l4,7l4,-7Z" % x, "#fff", 1.2) for x in (30, 46, 62, 78)), 50, 178),
 ("ojos", "ojos y narinas arriba", "respira y vigila con el cuerpo bajo el agua", E(96, 114, 10, 8, "#f2c84b") + E(96, 114, 2.4, 6, K, 0) + E(24, 134, 5, 4, "#55703a", 1.6) + HIT(96, 114, 16, 12), 92, 86)])
PIC["ar-ballena"] = ("La ballena franca austral, en Península Valdés", R(0, 0, 360, 80, SKY, 0) + R(0, 80, 360, 160, "#6fa8d0", 0), [
 ("soplo", "soplo en V", "es aire tibio y vapor: así se la reconoce", line("M118,70Q104,46 84,30M118,70Q132,46 152,30", "#bcd9ec", 9) + HIT(118, 48, 34, 20), 196, 30),
 ("cuerpo", "cuerpo", "debajo de la piel tiene grasa que la abriga", P("M52,132Q66,74 150,72Q250,76 300,128Q246,186 150,186Q74,186 52,132Z", "#3c4652"), 218, 122),
 ("callo", "callosidades", "forman un dibujo único, como una huella digital", "".join(E(x, y, a, 5, "#f1ead8", 1.4) for x, y, a in ((78, 88, 9), (98, 80, 8), (62, 106, 7), (84, 104, 5))) + HIT(82, 94, 22, 14), 46, 66),
 ("barbas", "barbas", "filtran el krill y otros animales chiquitos", P("M54,130Q92,108 134,142Q104,162 66,154Z", "#d9cda4") + line("M70,126v26M82,122v34M94,122v36M106,126v30M118,132v22", "#8a7c4f", 2), 62, 178),
 ("aleta", "aleta pectoral", "le sirve para doblar", P("M154,164Q150,206 188,222Q206,206 190,170Z", "#2c343d"), 236, 216),
 ("cola", "cola", "sube y baja para empujar", P("M290,120Q318,104 324,74Q336,92 352,92Q352,130 300,140Z", "#2c343d"), 322, 160)])
PIC["ar-glaciar"] = ("El glaciar Perito Moreno, en Santa Cruz", R(0, 0, 360, 240, SKY, 0), [
 ("campo", "zona de acumulación", "ahí la nieve se aplasta y se hace hielo", P("M150,78L196,26L222,48L256,14L300,56L330,40L360,70V100H150Z", "#ffffff"), 254, 74),
 ("lengua", "lengua de hielo", "baja despacio, como una miel muy espesa", P("M156,92H360V138L236,178H112Z", "#d4ecf8"), 264, 124),
 ("grietas", "grietas", "se abren cuando el hielo se estira", line("M176,110l-12,16M206,104l-14,20M236,132l-14,18M200,146l-12,16M284,106l-14,16M160,150l-10,14", "#4f9ccc", 4) + HIT(182, 134, 26, 26), 148, 112),
 ("frente", "frente", "es una pared de decenas de metros", P("M112,178H236L230,206H98Z", "#a9d6ee") + line("M126,182l-4,20M146,182l-2,22M168,182v22M190,182v22M212,182l2,22", "#6fb0d8", 2), 170, 172),
 ("tempano", "témpanos", "son bloques que se desprenden y flotan", "".join(P("M%d,214l8,-20l14,-4l12,24Z" % x, "#e6f4fb", 2) for x in (20, 58)), 52, 180),
 ("lago", "lago Argentino", "recibe el agua del deshielo", R(0, 206, 360, 34, "#5f9fcc") + "".join(P("M%d,214l8,-20l14,-4l12,24Z" % x, "#e6f4fb", 2) for x in (20, 58)), 250, 228),
 ("roca", "roca raspada", "el hielo la pule al pasar", P("M0,206V96L60,70L112,120L156,92L112,178L98,206Z", "#9a8b7c"), 56, 132)])
_t = PIC["ar-glaciar"]; PIC["ar-glaciar"] = (_t[0], _t[1], [_t[2][i] for i in (0, 1, 2, 6, 3, 5, 4)])
PIC["ar-gliptodonte"] = ("Un gliptodonte: el gigante de la llanura", R(0, 0, 360, 196, "#f3ecd8", 0) + R(0, 196, 360, 44, "#b9c27a", 0), [
 ("cola", "cola", "algunas especies la usaban para golpear", P("M262,150Q312,146 346,178Q306,190 254,180Z", "#a9845c") + line("M280,150v32M300,154v30M320,162v22", "#7a5c3c", 2.4), 318, 134),
 ("patas", "patas", "eran cortas y aguantaban más de una tonelada", "".join(R(x, 168, 34, 40, "#b8926a", 2.4, 6) for x in (112, 214)), 180, 226),
 ("capa", "caparazón", "está hecho de más de mil placas de hueso", P("M86,176Q88,52 184,50Q276,54 276,176Z", "#c9a878"), 184, 30),
 ("placa", "placas", "son lo que más se encuentra en los arroyos", "".join(E(x, y, 11, 10, "#e3caa0", 1.8, "#7a5c3c") for x, y in ((150, 84), (178, 76), (206, 84), (130, 108), (158, 106), (186, 102), (214, 108), (240, 116), (118, 136), (146, 132), (174, 130), (202, 132), (230, 140), (256, 146))), 300, 84),
 ("cabeza", "cabeza", "tenía muelas para triturar pasto", P("M92,132Q54,122 38,146Q34,172 62,178L96,176Z", "#b8926a") + E(62, 144, 4, 4, K, 0) + line("M42,164Q54,168 64,164", K, 2), 44, 110)])
PIC["ar-mate"] = ("El viaje del calor en una ronda de mate", R(0, 0, 360, 200, "#fbf5e8", 0) + R(0, 200, 360, 40, "#c79a66", 0), [
 ("llama", "hornalla", "entrega calor quemando gas", "".join(P("M%d,200q-10,-12 2,-26q2,8 8,10q4,8 0,16Z" % x, "#4f9ae0", 2) for x in (54, 78, 102)), 44, 222),
 ("pava", "pava de metal", "conduce rápido el calor hacia el agua", P("M34,172Q30,112 80,108Q130,112 126,172Z", "#b9c2c9") + line("M52,112Q80,64 108,112", K, 5) + P("M124,130L156,112L160,122L126,152Z", "#b9c2c9"), 46, 78),
 ("conv", "corrientes de agua", "la caliente sube y la fría baja: convección", line("M80,164V126m-7,8l7,-8l7,8", "#d2402f", 4) + line("M52,130V160m-6,-8l6,8l6,-8M108,130V160m-6,-8l6,8l6,-8", "#3f7ec0", 4), 150, 222),
 ("termo", "termo", "su doble pared con vacío frena el calor", R(212, 66, 44, 134, "#3f7a5a", 2.4, 8) + R(222, 50, 24, 18, "#2f4a3c", 2.4, 4) + line("M234,84V186", "#dfeee6", 3), 234, 36),
 ("bombilla", "bombilla", "es de metal: por eso puede quemar los labios", line("M322,176L346,96l-14,-6", "#8f9aa3", 6) + HIT(336, 128, 12, 32), 322, 76),
 ("mate", "mate de calabaza", "conduce poco: no quema la mano", P("M286,156H334Q342,196 310,200Q278,196 286,156Z", "#9a6238") + E(310, 156, 24, 7, "#7f9a45"), 296, 222)])
PIC["ar-molino"] = ("Un molino de campo", R(0, 0, 360, 190, SKY, 0) + R(0, 190, 360, 50, SOIL, 0), [
 ("torre", "torre", "lo pone donde el viento sopla mejor", line("M120,190L142,64L164,190M126,158H158M132,124H152M126,158L152,124M158,158L132,124", "#5a6670", 4) + HIT(142, 140, 16, 46), 84, 160),
 ("rueda", "rueda de aspas", "convierte el viento en giro", E(142, 62, 46, 46, "#dfe6ea") + "".join(line("M142,62l%d,%d" % q, "#7d8a94", 5) for q in ((0, -44), (31, -31), (44, 0), (31, 31), (0, 44), (-31, 31), (-44, 0), (-31, -31))) + E(142, 62, 8, 8, "#5a6670"), 56, 34),
 ("cola", "cola", "orienta la rueda contra el viento", line("M188,62H214", "#5a6670", 5) + P("M212,44H258L248,80H212Z", "#c9533e"), 262, 34),
 ("varilla", "varilla", "sube y baja: mueve la bomba", line("M142,110V206", "#c98a3b", 4) + HIT(142, 200, 12, 12), 176, 178),
 ("napa", "napa de agua", "está bajo tierra", P("M0,222Q90,214 180,222T360,222V240H0Z", "#5f9fcc") + R(136, 204, 12, 26, "#8b9194"), 60, 232),
 ("tanque", "tanque australiano", "guarda agua para las vacas", line("M148,184H236V150", "#8b9194", 5) + P("M222,152H346V192H222Z", "#b9c2c9") + E(284, 152, 62, 10, "#7fc0e6"), 292, 212)])
PIC["ar-yungas"] = ("Las yungas del noroeste: cada altura, su bosque", R(0, 0, 360, 240, SKY, 0), [
 ("nieve", "cumbres", "hace demasiado frío para los árboles", P("M176,48L206,10L236,48L222,42L206,52L192,42Z", "#ffffff"), 122, 22),
 ("pastizal", "pastizal de altura", "viven la taruca y el cóndor", P("M140,96L176,48L192,42L206,52L222,42L236,48L274,96Z", "#c9c06a"), 296, 72),
 ("montano", "bosque montano", "crecen el aliso y la queñoa", P("M106,140L140,96H274L308,140Z", "#7fa35a") + "".join(E(x, 124, 9, 11, "#5f8a45", 1.6) for x in (140, 170, 200, 230, 262)), 206, 106),
 ("selva", "selva montana", "tiene laureles, helechos y niebla casi siempre", P("M68,190L106,140H308L346,190Z", "#3f8a4e") + "".join(E(x, 172, 13, 14, "#2f7040", 1.6) for x in (104, 136, 168, 200, 232, 264, 296)), 206, 154),
 ("pede", "selva pedemontana", "pierde hojas en invierno; hay cebil y palo blanco", P("M30,240L68,190H346L360,208V240Z", "#a3b84e") + "".join(E(x, 220, 13, 10, "#8aa03c", 1.6) for x in (76, 112, 148, 184, 220, 256, 292, 328)), 206, 204)])
PIC["ar-satelite"] = ("SAOCOM: un radar argentino en órbita", R(0, 0, 360, 240, "#22304d", 0) + "".join(E(x, y, 1.6, 1.6, "#fff", 0) for x, y in ((24, 24), (330, 30), (300, 14), (344, 84), (18, 96), (60, 14))), [
 ("panel", "paneles solares", "dan energía a todo el satélite", R(30, 60, 90, 28, "#3f6fb8") + line("M52,60v28M75,60v28M98,60v28M30,74h90", "#9fc0ec", 1.8), 74, 48),
 ("cuerpo", "cuerpo", "lleva la computadora y los controles", R(124, 46, 52, 56, "#d9b24a"), 150, 34),
 ("antena", "antena de radar", "mide unos 35 m² y se despliega en el espacio", P("M178,64H326V84H178Z", "#dfe6ea") + line("M215,64v20M252,64v20M289,64v20", "#7d8a94", 2.4), 254, 52),
 ("onda", "microondas", "atraviesan nubes y también sirven de noche", line("M226,92L204,172M256,92V172M286,92L308,172", "#8fd0ff", 3.4) + HIT(256, 132, 34, 26), 118, 134),
 ("tierra", "suelo", "devuelve un eco distinto si está húmedo", P("M0,240V206Q180,150 360,206V240Z", "#6f9a4a"), 180, 214)])
WEB = {
 "ar-pampa": (["Pasto@grass; Cardo@plant", "Vizcacha@rabbit; Tucura@bug; Cuis@mouse", "Zorro gris@fox; Lechucita@owl; Yarará@snake"], "Pasto>Vizcacha Pasto>Cuis Cardo>Tucura Vizcacha>Zorrogris Cuis>Zorrogris Tucura>Lechucita Cuis>Lechucita Cuis>Yarará"),
 "ar-mar": (["Fitoplancton@plankton", "Krill@shrimp; Copépodos@prawn", "Anchoíta@fish; Calamar", "Pingüino@penguin; Merluza@fish", "Orca@whale"], "Fitoplancton>Krill Fitoplancton>Copépodos Copépodos>Anchoíta Krill>Calamar Anchoíta>Merluza Anchoíta>Pingüino Calamar>Merluza Pingüino>Orca Merluza>Orca"),
 "ar-ibera": (["Camalote@leaf; Algas@plankton", "Carpincho@mouse; Caracol@snail; Mojarra@fish", "Caracolero@bird; Dorado@fish", "Yacaré"], "Camalote>Carpincho Algas>Caracol Algas>Mojarra Caracol>Caracolero Mojarra>Dorado Mojarra>Yacaré Carpincho>Yacaré"),
}
CV = {}
for k, c in ES.CV.items():
    c = copy.deepcopy(c)
    for r in c["c"]: r[0], r[3] = w(r[0]), w(r[3])
    c["x"], c["y"] = w(c["x"]), w(c["y"]); CV["ar" + k[2:]] = c
