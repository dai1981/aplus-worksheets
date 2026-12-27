# -*- coding: utf-8 -*-
"""México (Saberes y Pensamiento Científico, Nueva Escuela Mexicana; Ciencias Naturales del MCCEMS): shared drawings with the words used in Mexico (N: changed parts),
own drawings: la milpa, el ajolote, el nopal, un cenote, las placas de México, una chinampa, un papalote, la selva, el Gran Telescopio Milimétrico, el Popocatépetl,
el árbol de la mariposa monarca, la nixtamalización, el filtro de arena. PIC / WEB / CV with keys mx-..."""
import copy, re
import pics_sci, pics_sci_es as ES, pics_sci_it as IT
from pics_sci import P, E, R, T as TX, HIT, K
W = [(r"\bmuelle\b", "resorte"), (r"\bmuelles\b", "resortes"), (r"\bbombillas\b", "focos"), (r"\bbombilla\b", "foco"), (r"\bjudía\b", "frijol"), (r"\bdeprisa\b", "rápido"), (r"\bdespacio\b", "lento"), (r"\borgánulos\b", "organelos"), (r"\bembalse\b", "embalse"), (r"\bcolegio\b", "escuela"),
     (r"\bgasóleo y fueloil\b", "diésel y combustóleo"), (r"\bqueroseno\b", "turbosina"), (r"\bcinc\b", "zinc"), (r"\bmechero\b", "mechero"), (r"\bpalas\b", "aspas"), (r"\baerogenerador\b", "aerogenerador"), (r"\bcristalino\b", "cristalino"), (r"\bel ordenador\b", "la computadora"), (r"\bSe valora\b", "Se titula"), (r"\bcon sosa\b", "con hidróxido de sodio"), (r"\bcorteza electrónica\b", "nube de electrones"), (r"\bCobrear\b", "Recubrir de cobre"), (r"\bparénquima\b", "parénquima"),
     (r"\bintensidad\b", "corriente"), (r"\bcoches\b", "autos"), (r"\bcoche\b", "auto"), (r"\bmatraz\b", "matraz"), (r"\bcolector\b", "conmutador"), (r"\bterremotos\b", "sismos"), (r"\bterremoto\b", "sismo"), (r" · ", " × "), (r"\bsaca fotos\b", "toma fotos"), (r"\bdos focos\b(?= ?$)", "dos fuentes de luz"), (r"\brotura\b", "ruptura")]
def w(s):
    for a, b in W: s = re.sub(a, b, s); s = re.sub(a.capitalize() if a[0] != "\\" else a.replace(r"\b", r"\b", 1), b, s)
    return s
N = """cuerpo Tu cuerpo por fuera|head=cabeza~aquí están tus ojos, oídos, nariz y boca|neck=cuello~te deja voltear a los lados|arm=brazo~lo levantas para saludar|shoulder=hombro~ahí cuelgas la mochila|chest=pecho~se infla cuando respiras hondo|tummy=panza~gruñe cuando tienes hambre|elbow=codo~sirve para doblar el brazo|hand=mano~sirve para agarrar y tocar|leg=pierna~se estira para dar un paso|knee=rodilla~se dobla al sentarte|foot=pie~se apoya en el suelo cuando caminas
planta Las partes de una planta|root=raíz~toma agua y minerales de la tierra|stem=tallo~lleva el agua hasta las hojas|leaf=hoja~fabrica alimento con la luz|flower=flor~se convierte en fruto con semillas
arbol Las partes de un árbol|ro=raíces~lo sostienen cuando hay viento|tr=tronco~es un tallo duro, de madera|br=ramas~sostienen hojas, flores y nidos|le=hojas~toman la luz del Sol
ave Un ave|tail=cola~funciona como timón|leg=pata~se agarra de las ramas|bod=plumas~abrigan el cuerpo|wing=ala~empuja el aire para volar|head=cabeza~lleva los ojos a los lados|beak=pico~su forma dice qué come
pez Un pez|tail=cola~lo impulsa hacia adelante|dor=aleta del lomo~evita que se voltee|bod=escamas~cubren y protegen la piel|gill=branquias~toman el oxígeno del agua|eye=ojo~está a un lado de la cabeza|mo=boca~deja entrar el agua
insecto Un insecto|ant=antenas~huelen y tocan|leg=seis patas~salen todas del tórax|abd=abdomen~es la parte de atrás|tho=tórax~sostiene patas y alas|head=cabeza~lleva las antenas y los ojos|wing=alas~sirven para volar
diente Un diente por dentro|en=esmalte~es la parte más dura del cuerpo|den=dentina~está debajo del esmalte|pulp=pulpa~tiene nervios y vasos sanguíneos|gum=encía~se inflama si no te cepillas
semilla Un frijol por dentro|coat=cáscara~protege la semilla|food=cotiledones~guardan alimento para empezar a crecer|shoot=tallito~saldrá de la tierra buscando la luz|root=raicita~es lo primero que sale
flor Una flor por dentro|sepal=sépalo~cubría el botón|petal=pétalo~atrae a colibríes, abejas y murciélagos|fil=filamento~levanta la antera|anther=antera~produce el polen|ovary=ovario~se transforma en fruto|ovule=óvulos~se transforman en semillas|style=estilo~conecta el estigma con el ovario|stigma=estigma~ahí se pega el polen
circuito Un circuito con un foco|wire=cable~es el camino de la corriente|bulb=foco~enciende si el camino está cerrado|sw=interruptor~abre y cierra el paso|bat=pila~da la energía
simbolos Símbolos de los circuitos|cell=pila~raya larga: positivo; raya corta: negativo|batt=batería~son varias pilas unidas|lamp=foco~es un círculo con una equis|so=interruptor abierto~no deja pasar la corriente|motor=motor~gira con la electricidad|buz=zumbador~produce un sonido
meteo La estación del tiempo de la escuela|fahne=veleta~señala de dónde viene el viento|wsack=manga de viento~se infla cuando sopla fuerte|therm=termómetro~mide la temperatura del aire|regen=pluviómetro~mide cuánta lluvia cayó
esqueleto El esqueleto|skull=cráneo~es el casco del cerebro|spine=columna vertebral~sostiene la espalda y protege la médula|ribs=costillas~rodean el corazón y los pulmones|arm=húmero~va del hombro al codo|pel=pelvis~sostiene los órganos del vientre|fem=fémur~es el hueso más largo del cuerpo|shin=tibia~se siente al frente de la pierna, bajo la rodilla
digestivo El sistema digestivo|mouth=boca~muele la comida y la moja con saliva|oes=esófago~lleva la comida al estómago|liver=hígado~hace la bilis; la comida no pasa por él|stom=estómago~revuelve la comida con jugos ácidos|large=intestino grueso~recupera agua|small=intestino delgado~pasa los nutrientes a la sangre|rect=recto~guarda los desechos hasta ir al baño
corazon El corazón por dentro|vc=vena cava~regresa la sangre del cuerpo|ao=aorta~sale con sangre oxigenada hacia todo el cuerpo|pa=arteria pulmonar~va hacia los pulmones|ra=aurícula derecha~recibe la sangre que viene del cuerpo|la=aurícula izquierda~recibe la sangre que viene de los pulmones|rv=ventrículo derecho~bombea hacia los pulmones|lv=ventrículo izquierdo~tiene la pared más gruesa: bombea a todo el cuerpo
pulmones El sistema respiratorio|nose=nariz~limpia, calienta y humedece el aire|dia=diafragma~baja para que entre aire|lung=pulmón~se llena de aire|trach=tráquea~es el tubo por donde baja el aire|bron=bronquios~se dividen como ramas|alv=alvéolos~pasan el oxígeno a la sangre
urinario El sistema urinario|ven=vena renal~se lleva la sangre ya limpia|art=arteria renal~trae la sangre por limpiar|kid=riñón~filtra la sangre y forma la orina|ure=uréter~conduce la orina hacia la vejiga|bla=vejiga~guarda la orina|uret=uretra~saca la orina del cuerpo
sentidos Los órganos de los sentidos|peau=piel~siente frío, calor, suave y rasposo|yeux=ojos~ven formas y colores|nez=nariz~percibe los olores|langue=lengua~distingue sabores|oreilles=oídos~escuchan y ayudan al equilibrio|chev=cabello~no siente: por eso no duele cortarlo
sombra Así se forma una sombra|ray=luz~viaja en línea recta|scr=pared~ahí se ve la sombra|torch=linterna~es la fuente de luz|obj=objeto opaco~detiene la luz|sh=sombra~es la parte a la que no llega luz
agua El ciclo del agua|sea=mar~guarda casi toda el agua del planeta|gw=acuífero~es agua guardada bajo la tierra|run=ríos y arroyos~regresan el agua al mar|eva=evaporación~sube al aire como vapor invisible|con=condensación~el vapor se vuelve gotitas: nubes|pre=precipitación~cae como lluvia, granizo o nieve
suelo Un corte del suelo|lit=hojarasca~son hojas que acaban de caer|top=tierra negra con humus~es la más fértil|worm=lombriz~hace túneles por donde entra aire|sub=subsuelo claro~tiene poco humus|par=roca rota~se deshace poco a poco|bed=roca madre~de ella se formó el suelo
bici Máquinas simples en una bici|whe=rueda~gira y reduce la fricción|bra=palanca del freno~multiplica la fuerza de tu mano|sea=asiento~se sube o se baja a tu altura|cha=cadena~pasa el movimiento a la rueda de atrás|rea=engrane chico~gira junto con la rueda|fro=engrane grande~lo mueves con las piernas
balanza Una balanza de dos platos|plat1=plato del objeto~sostiene lo que vas a medir|obj=manzana~es el objeto|plat2=plato de las pesas~sostiene las masas conocidas|mas=pesas~dicen cuántos gramos hay|fle=brazo~se inclina hacia lo más pesado|aig=aguja~al centro significa equilibrio|soc=base~debe quedar bien derecha
compost Una composta por dentro|cov=tapa de hojas~conserva la humedad|kit=restos de cocina~cáscaras y sobras de fruta|dry=restos secos~dejan que entre aire|wor=lombrices~se comen los restos|com=composta~es abono listo, oscuro y con olor a tierra
vela Una vela encendida|wachs=cera sólida~todavía no se derrite|fluess=cera líquida~sube por el pabilo|huell=orilla de la llama~es la zona más caliente|leucht=zona amarilla~brilla por el hollín al rojo|dunk=zona oscura~tiene vapor de cera|docht=pabilo~absorbe la cera líquida
trafo El transformador de un cargador|core=núcleo de hierro~conduce el campo magnético|pri=bobina primaria~se conecta al contacto de 127 V|sec=bobina secundaria~tiene menos vueltas|in=entrada~viene del contacto|load=aparato~necesita poco voltaje
rio De la montaña al mar|gla=glaciar~desgasta la roca|src=río de montaña~baja rápido y arrastra piedras|tri=afluente~se une al río principal|pla=río en la planicie~va lento y deja arena|del=delta~se forma con sedimentos, como en el Grijalva-Usumacinta|sea=mar~recibe los granos más finos
potable De la presa a la llave|int=toma de agua~saca agua de la presa|coa=coagulación~junta la suciedad en grumos|set=sedimentación~los grumos se van al fondo|fil=filtración~el agua pasa por arena|dis=cloración~acaba con los microbios|tap=llave~entrega el agua en casa
presa Una central hidroeléctrica|lake=embalse~guarda energía potencial|dam=cortina~detiene el agua del río|pen=tubería~baja el agua con fuerza|tur=turbina~gira con el empuje del agua|gen=generador~convierte el giro en electricidad|riv=río~sigue su camino después de la central
ciclon Un huracán visto desde arriba|band=bandas de lluvia~dan vueltas alrededor del centro|wall=pared del ojo~tiene los vientos más fuertes|eye=ojo~es una zona de calma engañosa|coast=costa~recibe viento, lluvia y marejada
sismo Un sismo por dentro|fault=falla~es la grieta por donde resbalan los bloques|foc=hipocentro~es donde empieza la ruptura|epi=epicentro~está en la superficie, justo encima|wave=ondas sísmicas~llevan la energía|house=edificio~se mueve con el suelo
hidraulica Un gato hidráulico de taller|fl=aceite~transmite la presión igual a todos lados|sp=émbolo chico~lo empuja la persona|fo=fuerza pequeña~basta para empezar|bp=émbolo grande~recibe una fuerza mayor|car=auto~sube poco a poco
utero El feto dentro del útero|ute=útero~es un músculo que crece durante el embarazo|sac=saco amniótico~envuelve al feto|flu=líquido amniótico~amortigua los golpes|pla=placenta~intercambia oxígeno, nutrientes y desechos|cord=cordón umbilical~une al feto con la placenta|bab=feto~se desarrolla cerca de nueve meses
termica De la termoeléctrica a tu contacto|coal=combustible~guarda energía química|boil=caldera~hace vapor|turb=turbina~el vapor la hace girar|gen=generador~convierte el giro en electricidad|pyl=línea de alta tensión~lleva la energía a las ciudades|tow=torre de enfriamiento~baja la temperatura del agua
petroleo La torre de destilación|gas=gas LP~sale por arriba|pet=gasolina~hierve a temperatura baja|ker=turbosina~la usan los aviones|die=diésel~mueve camiones y tractores|lub=aceites~lubrican motores|bit=chapopote~queda abajo y sirve para pavimentar|cru=petróleo caliente~entra por la parte baja"""
O = {}
for ln in N.split("\n"):
    h, *q = ln.split("|"); k, t = h.split(" ", 1); O[k] = (t, {a.split("=", 1)[0]: tuple(a.split("=", 1)[1].split("~")) for a in q})
PIC = {}
for k, v in ES.PIC.items():
    n = k[3:]
    if n in ("dehesa", "teide", "cueva", "molino", "termosolar", "bosque", "charca", "costa"): continue
    t, d = O.pop(n, (None, {})); bad = set(d) - {q[0] for q in v[2]}
    if bad or (d and {q[0] for q in v[2] if q[1]} - set(d)): raise SystemExit("mx-%s %s" % (n, bad))
    PIC["mx-" + n] = (t or w(v[0]), v[1], [(q[0],) + (d[q[0]] if q[0] in d else (w(q[1]), w(q[2]))) + tuple(q[3:]) for q in v[2]]) + tuple(v[3:])
if O: raise SystemExit("mx names: %s" % list(O))
G = IT.PIC["it-geotermia"]
_g = {"cal": ("rocas calientes", "están a varios cientos de grados"), "ser": ("yacimiento", "guarda agua muy caliente a presión"), "poz": ("pozo", "saca el vapor"), "tur": ("turbina", "gira con el vapor"), "gen": ("generador", "convierte el giro en electricidad"), "tor": ("torre de enfriamiento", "condensa el vapor usado")}
PIC["mx-geotermia"] = ("La geotermia: Cerro Prieto, Baja California", G[1], [(q[0],) + _g[q[0]] + tuple(q[3:]) for q in G[2]]) + tuple(G[3:])
SKY, SEA, SOIL, GR = "#eaf4fb", "#7fb8e6", "#a9835a", "#5f9a55"
line = lambda d, c=K, z=2.4: P(d, "none", z, c)
# la milpa
def corn(x): return line("M%d,190V54" % x, "#4f8a3a", 6) + "".join(line("M%d,%dq%d,-26 %d,-10" % (x, y, 22 * s, 46 * s), "#6aa84a", 5) for y, s in ((160, 1), (138, -1), (112, 1), (90, -1))) + line("M%d,54l-8,-18M%d,54V32M%d,54l8,-18" % (x, x, x), "#c9a14a", 3)
PIC["mx-milpa"] = ("La milpa: plantas que se ayudan", R(0, 0, 360, 190, SKY, 0) + R(0, 190, 360, 50, SOIL, 0), [
 ("maiz", "maíz", "sirve de poste al frijol", corn(96) + corn(236), 236, 18),
 ("elote", "elote", "es la mazorca tierna con granos", P("M98,118q18,-26 22,-2q-2,20 -20,22Z", "#f2c84b") + P("M98,140q-2,-18 6,-24q6,14 -4,24Z", "#7cb45a", 1.8) + P("M238,118q18,-26 22,-2q-2,20 -20,22Z", "#f2c84b") + HIT(110, 124, 18, 20), 148, 108),
 ("frijol", "frijol", "se enreda en el maíz y nutre el suelo con nitrógeno", line("M150,190Q120,176 96,170Q84,156 96,146Q108,134 96,124Q84,114 96,104Q106,94 96,84", "#2f7a5a", 3.4) + "".join(E(x, y, 9, 6, "#3f9a6a", 1.6) for x, y in ((82, 158), (112, 142), (82, 116), (112, 96))) + HIT(84, 136, 16, 50), 46, 136),
 ("calabaza", "calabaza", "tapa la tierra: guarda humedad y frena la mala hierba", line("M150,192Q190,176 330,194", "#4f8a3a", 4) + E(182, 180, 24, 14, "#6aa84a") + E(300, 180, 26, 14, "#6aa84a") + E(268, 192, 26, 18, "#e8953a") + line("M268,176V208M256,178Q250,192 256,206M280,178Q286,192 280,206", "#b8641e", 1.8), 316, 222),
 ("chile", "chile", "da picor y aleja a algunos insectos", line("M36,190V152M36,166l-14,-12M36,162l14,-12", "#4f8a3a", 3.6) + P("M22,156q-6,10 2,20q6,-10 2,-20Z", "#d23b2f", 1.8) + P("M48,152q-6,10 2,20q6,-10 2,-20Z", "#d23b2f", 1.8) + HIT(36, 168, 22, 24), 36, 206)])
PIC["mx-ajolote"] = ("El ajolote de Xochimilco", R(0, 0, 360, 240, "#bfe0ea", 0) + R(0, 214, 360, 26, "#8a7a5a", 0) + line("M20,214q10,-40 -4,-70M338,214q-12,-50 6,-90", "#4f8a5a", 5), [
 ("cola", "cola con aleta", "le sirve para nadar", P("M196,132Q270,96 334,130Q280,170 196,162Z", "#e2a9b4"), 290, 92),
 ("cuerpo", "piel húmeda", "también deja pasar oxígeno", P("M96,124Q150,104 214,128Q230,146 210,164Q150,180 96,166Z", "#efc0c8"), 164, 112),
 ("patas", "patas", "pueden crecer otra vez si las pierde", "".join(line("M%d,164l%d,26m-6,4l6,-4l8,4" % (x, s), "#d99aa6", 6) for x, s in ((124, -8), (196, 8))) + HIT(160, 184, 56, 16), 160, 204),
 ("branquias", "branquias externas", "toman el oxígeno del agua", "".join(line(d, "#c2456a", 5) for d in ("M104,122Q112,96 134,84", "M96,118Q96,92 112,72", "M100,166Q114,188 134,194")) + HIT(116, 96, 22, 22), 152, 66),
 ("cabeza", "cabeza ancha", "lleva los ojos, sin párpados", E(72, 146, 42, 32, "#efc0c8") + E(52, 134, 4, 4, K, 0) + E(86, 134, 4, 4, K, 0) + line("M48,156Q70,168 94,156", K, 2.4), 52, 104)])
def pad(x, y, a, b, r): return E(x, y, a, b, "#7bb661", 2.4, K, r) + "".join(line("M%s,%sl5,-5m-5,0l5,5" % (x + dx, y + dy), "#f6f1d8", 1.6) for dx, dy in ((-10, -14), (6, -4), (-8, 10), (8, 18)))
PIC["mx-nopal"] = ("El nopal, experto en guardar agua", R(0, 0, 360, 190, "#fdf3dc", 0) + R(0, 190, 360, 50, "#d9b27a", 0), [
 ("raiz", "raíces", "se extienden cerca de la superficie para atrapar la lluvia", line("M176,190Q120,200 60,200M180,190Q240,202 306,200M178,190q-20,18 -52,24M182,190q20,18 52,24", "#8b6a45", 4), 60, 220),
 ("penca", "pencas", "son tallos: guardan agua y hacen fotosíntesis", pad(178, 154, 34, 42, 0) + pad(134, 98, 28, 38, -30) + pad(222, 98, 28, 38, 30), 178, 154),
 ("espina", "espinas", "son hojas transformadas: pierden poca agua", "".join(line("M%d,%dl%d,%d" % q, K, 2) for q in ((108, 74, -14, -8), (104, 92, -16, 0), (250, 76, 14, -8), (254, 94, 16, 0), (144, 150, -14, 4), (212, 150, 14, 4))) + HIT(94, 84, 16, 20) + HIT(264, 86, 16, 20), 52, 84),
 ("tuna", "tunas", "son los frutos, con muchas semillas", "".join(E(x, y, 10, 14, "#c8324f", 2, K, r) for x, y, r in ((112, 56, -30), (132, 50, -14), (246, 56, 30))) + HIT(122, 52, 24, 18), 78, 34),
 ("flor", "flor", "se abre de día y la visitan abejas", P("M212,60q-10,-22 4,-26q4,8 6,-6q10,2 8,10q12,-2 8,12q-8,14 -26,10Z", "#f2c84b"), 222, 18)])
PIC["mx-cenote"] = ("Un cenote de Yucatán", R(0, 0, 360, 44, SKY, 0) + R(0, 44, 360, 196, "#e8dfc6", 0), [
 ("caliza", "roca caliza", "se disuelve con el agua de lluvia, un poco ácida", line("M8,70H70M20,100H76M290,70H352M284,104H346M14,150H60M302,150H350", "#c5b794", 2.4) + HIT(40, 112, 34, 46), 44, 126),
 ("abertura", "abertura", "quedó cuando se cayó el techo", P("M130,44Q122,64 104,84H256Q238,64 230,44Z", SKY), 180, 60),
 ("raiz", "raíces de álamo", "bajan hasta alcanzar el agua", line("M140,44Q150,80 142,128M150,44Q162,90 156,132M222,44Q214,80 220,130", "#8b6a45", 4) + E(144, 30, 34, 16, "#5f9a55") + HIT(146, 100, 14, 32), 92, 24),
 ("dulce", "agua dulce", "flota arriba porque es menos densa", P("M88,128H272Q284,152 276,170H84Q76,152 88,128Z", "#8fd0e6"), 180, 152),
 ("salada", "agua salada", "entra del mar y queda abajo", P("M84,170H276Q270,204 238,214H122Q90,204 84,170Z", "#4f8fc0"), 180, 194),
 ("rio", "río subterráneo", "une unos cenotes con otros", P("M272,176Q310,182 360,180V204Q310,206 262,200Z", "#6fb0d8"), 316, 222)])
PIC["mx-placas"] = ("México, sobre cinco placas (esquema)", R(0, 0, 360, 240, SEA, 0), [
 ("norte", "placa de Norteamérica", "sostiene casi todo el país", P("M60,0Q92,60 118,104Q160,150 226,164L300,190Q330,150 360,146V0Z", "#e9dcb4") + line("M150,60Q190,96 184,128M250,60Q240,120 262,150Q290,140 300,120", "#cdbb87", 2), 226, 80),
 ("pacifico", "placa del Pacífico", "se lleva a Baja California hacia el noroeste", P("M0,0H60Q92,60 118,104L96,128Q40,140 0,150Z", "#a9cfe8") + P("M34,10L62,62L88,112L78,112L46,62L24,14Z", "#e9dcb4", 1.8), 62, 126),
 ("rivera", "placa de Rivera", "es pequeña, frente a Jalisco", P("M118,104Q134,124 152,136L128,158L96,128Z", "#8ab5d4"), 80, 164),
 ("cocos", "placa de Cocos", "se hunde bajo la costa del sur: causa muchos sismos", P("M128,158L152,136Q190,156 226,164L286,186L240,240H70Z", "#8ec3a0"), 176, 200),
 ("caribe", "placa del Caribe", "toca a Chiapas por el sureste", P("M286,186L300,190Q330,150 360,146V240H240Z", "#d8a6a0"), 302, 214)])
PIC["mx-chinampa"] = ("Una chinampa de Xochimilco", R(0, 0, 360, 128, SKY, 0) + R(0, 128, 360, 112, "#7fb3c4", 0), [
 ("ahuejote", "ahuejotes", "sus raíces sujetan la orilla", "".join(P("M%d,120Q%d,60 %d,20Q%d,60 %d,120Z" % (x - 14, x - 16, x, x + 16, x + 14), "#5f9a55") + line("M%d,120V200" % x, "#8b6a45", 4) + line("M%d,150l-12,30M%d,150l12,34" % (x, x), "#8b6a45", 2.6) for x in (70, 290)), 70, 10),
 ("cultivo", "cultivo", "lechuga, flores y romeritos todo el año", "".join(E(x, 112, 15, 11, "#7cb45a", 2) for x in (112, 148, 184, 220, 254)), 184, 88),
 ("tierra", "tierra y lodo", "se fertiliza con el lodo del canal", P("M84,120H276V164H84Z", "#7a5a3c"), 180, 142),
 ("capas", "capas de plantas", "son carrizos y raíces apilados", P("M84,164H276L268,212H92Z", "#b79a5e") + line("M94,178H270M98,194H266", "#8a7040", 2), 180, 190),
 ("canal", "canal", "riega la chinampa y es casa del ajolote", line("M8,140q12,-6 24,0M308,140q12,-6 24,0M330,170q10,-6 22,0M8,176q12,-6 24,0", "#dff1f6", 3) + HIT(20, 190, 20, 40) + HIT(336, 190, 20, 40), 326, 226)])
PIC["mx-papalote"] = ("Fuerzas en un papalote", R(0, 0, 360, 200, SKY, 0) + R(0, 200, 360, 40, "#a7cf8a", 0), [
 ("viento", "viento", "empuja contra la tela", "".join(line("M%d,%dh46m-10,-8l10,8l-10,8" % (x, y), "#5aa0d6", 4) for x, y in ((24, 60), (14, 92), (30, 124))), 52, 36),
 ("sust", "fuerza hacia arriba", "sostiene al papalote en el aire", line("M196,60V18m-10,12l10,-12l10,12", "#2f8a4a", 6), 256, 24),
 ("tela", "papalote", "se inclina para desviar el aire hacia abajo", P("M160,44L214,70L230,132L150,104Z", "#e8953a") + line("M160,44L230,132M214,70L150,104", K, 2), 292, 104),
 ("peso", "peso", "lo jala hacia abajo", line("M206,120V172m-10,-12l10,12l10,-12", "#c2352b", 6), 240, 176),
 ("hilo", "hilo", "jala hacia quien lo sostiene", line("M186,96Q150,150 96,186", "#7a5a3c", 3) + E(90, 178, 8, 8, "#e6b38a") + line("M90,186V214M90,194l8,-8M90,214l-8,14M90,214l8,14", K, 3), 134, 214)])
PIC["mx-selva"] = ("Los pisos de la selva Lacandona", R(0, 0, 360, 240, "#e3f1e0", 0) + R(0, 212, 360, 28, "#7a5a3c", 0), [
 ("emerg", "árboles gigantes", "como la ceiba, sobresalen de los demás", R(66, 60, 14, 152, "#8b6a45") + E(73, 40, 58, 24, "#4f8a46"), 73, 40),
 ("dosel", "dosel", "es el techo de hojas: ahí viven los monos y tucanes", "".join(R(x - 5, 110, 10, 102, "#8b6a45", 2) + E(x, 100, 40, 24, "#5f9a55") for x in (164, 226, 296)), 230, 64),
 ("soto", "sotobosque", "tiene poca luz y palmas de hojas anchas", "".join(line("M%d,212V176" % x, "#5f7a3c", 4) + "".join(line("M%d,176q%d,-20 %d,-4" % (x, d, 2 * d), "#4f8a46", 4) for d in (-14, 14, -8, 8)) for x in (120, 194, 262, 326)), 194, 150),
 ("bromelia", "bromelias y orquídeas", "crecen sobre las ramas sin robarles alimento", "".join(line("M%d,%dl-8,-14M%d,%dv-18M%d,%dl8,-14" % (x, y, x, y, x, y), "#d2456a", 4) for x, y in ((142, 88), (318, 90))) + HIT(142, 78, 14, 14), 132, 126),
 ("suelo", "suelo", "guarda pocos nutrientes: se reciclan muy rápido", R(0, 210, 360, 30, "#7a5a3c", 0) + "".join(E(x, 214, 8, 3, "#b7793a", 1) for x in range(20, 350, 34)), 180, 228)])
PIC["mx-gtm"] = ("El Gran Telescopio Milimétrico, en Puebla", R(0, 0, 360, 240, "#26324d", 0) + "".join(E(x, y, 1.6, 1.6, "#fff", 0) for x, y in ((30, 30), (90, 18), (330, 28), (300, 70), (24, 90), (344, 110))), [
 ("ondas", "ondas de radio", "llegan de nubes frías y galaxias lejanas", "".join(line("M%d,14L%d,64" % (x + 36, x), "#9fd0ff", 3) for x in (120, 160, 200, 240)), 284, 26),
 ("plato", "antena de 50 m", "refleja las ondas y las concentra", P("M92,90Q176,170 268,76Q236,170 178,172Q116,168 92,90Z", "#e8edf2"), 70, 128),
 ("sec", "reflector secundario", "regresa las ondas hacia el receptor", line("M140,128L172,66M218,122L180,66", "#cdd6de", 3) + E(176, 66, 14, 6, "#cdd6de"), 176, 50),
 ("base", "base giratoria", "apunta la antena a cualquier parte del cielo", P("M146,172H212L226,204H132Z", "#aeb8c2"), 180, 190),
 ("cerro", "volcán Sierra Negra", "está a unos 4 600 m, con aire muy seco", P("M0,240L60,212H300L360,240Z", "#6b5a4a"), 180, 226)])
PIC["mx-popo"] = ("El Popocatépetl, un volcán activo", R(0, 0, 360, 240, SKY, 0), [
 ("ceniza", "columna de ceniza", "el viento la lleva a pueblos y ciudades", "".join(E(x, y, a, b, "#b9b4b0", 1.8, "#8a8480") for x, y, a, b in ((182, 50, 20, 15), (206, 36, 26, 16), (240, 26, 32, 16), (284, 24, 32, 14))), 284, 58),
 ("glaciar", "nieve y hielo", "casi han desaparecido por el calor", P("M150,92L178,62H190L222,96L204,104L190,94L176,106L162,96Z", "#ffffff"), 108, 78),
 ("cono", "cono", "tiene capas de ceniza y lava", P("M20,214L150,92L162,96L176,106L190,94L204,104L222,96L340,214Z", "#8d7b72"), 180, 150),
 ("bosque", "bosque de pino", "cubre las faldas bajas", "".join(P("M%d,214l10,-26l10,26Z" % x, "#3f7a4a", 1.8) for x in (30, 52, 74, 266, 288, 310)), 56, 180),
 ("semaforo", "semáforo de alerta", "avisa a la gente: verde, amarillo o rojo", R(166, 172, 30, 58, "#3a3f45", 2.4, 6) + E(181, 184, 7, 7, "#d23b2f", 1.4) + E(181, 201, 7, 7, "#f2c84b", 1.4) + E(181, 218, 7, 7, "#3f9a4a", 1.4), 250, 228)])
def mon(x, y, s=1): return "<g transform='translate(%s %s) scale(%s)'>%s</g>" % (x, y, s, P("M0,0Q-16,-20 -20,-4Q-20,8 0,2Q-14,14 -6,20Q2,18 0,4Q2,18 8,20Q14,14 0,2Q20,8 20,-4Q16,-20 0,0Z", "#e8842a", 2))
PIC["mx-monarca"] = ("El viaje de la mariposa monarca", R(0, 0, 360, 240, "#dcebf4", 0) + P("M60,0H330L306,60L270,96L262,120L230,132L236,168L262,196L250,214L210,190L160,160L120,112L84,74Z", "#e9dcb4"), [
 ("norte", "Canadá y Estados Unidos", "ahí nacen varias generaciones en verano", HIT(196, 30, 70, 26) + mon(150, 34, .8) + mon(200, 26, .8) + mon(246, 38, .8), 200, 62),
 ("ruta", "ruta de otoño", "miles de kilómetros en unos dos meses", line("M206,74Q180,110 192,150m-12,-10l12,12l8,-14", "#c2452b", 6), 128, 128),
 ("santuario", "santuarios", "pasan el invierno en Michoacán y el Estado de México", mon(204, 172) + HIT(204, 172, 24, 20), 108, 186),
 ("oyamel", "bosque de oyamel", "las protege del frío y de la lluvia", "".join(P("M%d,234l14,-40l14,40Z" % x, "#3f7a4a", 2) for x in (268, 294, 320)), 300, 180)])
PIC["mx-nixtamal"] = ("Del maíz a la masa: la nixtamalización", R(0, 0, 360, 240, "#fdf6e6", 0), [
 ("olla", "olla", "calienta el maíz sin que hierva mucho tiempo", P("M88,84H240Q252,150 224,186H104Q76,150 88,84Z", "#b8643a"), 274, 128),
 ("agua", "agua con cal", "es básica: ablanda el maíz y le da calcio", P("M96,92H232Q236,112 234,124H94Q92,108 96,92Z", "#eef3e2"), 164, 70),
 ("grano", "granos de maíz", "sueltan su cáscara dura", "".join(P("M%d,%dq8,-12 16,0q-2,14 -8,16q-6,-2 -8,-16Z" % (x, y), "#f2c84b", 1.8) for x, y in ((108, 134), (136, 142), (164, 134), (192, 142), (122, 160), (150, 164), (178, 160))) + HIT(160, 152, 56, 18), 160, 200),
 ("fuego", "fuego", "da calor para que la reacción sea más rápida", "".join(P("M%d,234q-12,-18 4,-34q2,12 10,14q4,10 -2,20Z" % x, "#f08a24", 2) for x in (120, 156, 192)), 66, 222),
 ("vapor", "vapor", "es agua que pasa a gas", "".join(line("M%d,56q-8,-12 0,-22q8,-10 0,-22" % x, "#9fb4c4", 4) for x in (116, 214)), 262, 34)])
PIC["mx-filtro"] = ("Un filtro casero", R(0, 0, 360, 240, "#f3f7fa", 0), [
 ("turbia", "agua turbia", "trae tierra y hojas", P("M130,20H230V66H130Z", "#a98a5a"), 180, 44),
 ("arena", "arena fina", "detiene los granitos más pequeños", R(130, 66, 100, 36, "#e6cf9a"), 180, 84),
 ("carbon", "carbón activado", "atrapa olores y algunos colores", R(130, 102, 100, 30, "#3a3f45"), 292, 118),
 ("grava", "grava", "deja pasar el agua y sostiene lo demás", P("M130,132H230L196,176H164Z", "#b7b2aa") + "".join(E(x, y, 9, 7, "#8d8a84", 1.6) for x, y in ((150, 142), (172, 144), (194, 142), (214, 140), (172, 160), (190, 160))), 268, 156),
 ("clara", "agua más clara", "todavía no es potable: falta matar microbios", P("M140,196H220L214,232H146Z", "#bfe0f2") + line("M180,178v14", "#5aa0d6", 5), 284, 214)])
for _k, _q in (("mx-balanza", {"plat1": (62, 118), "plat2": (296, 118)}), ("mx-biogas", {"mix": (64, 48), "out": (300, 164)})):
    p = PIC[_k]; PIC[_k] = (p[0], p[1], [(q[:4] + _q[q[0]]) if q[0] in _q else q for q in p[2]]) + tuple(p[3:])
WEB = {
 "mx-bosque": (["Encino@tree; Zacate@grass", "Ardilla@squirrel; Conejo@rabbit; Chapulín@bug", "Coyote@fox; Víbora@snake; Tecolote@owl"], "Encino>Ardilla Zacate>Conejo Zacate>Chapulín Ardilla>Coyote Conejo>Coyote Conejo>Víbora Ardilla>Tecolote Chapulín>Víbora"),
 "mx-arrecife": (["Fitoplancton@plankton; Algas@kelp", "Zooplancton@shrimp; Pez loro@fish", "Sardina@fish; Mero@fish", "Tiburón@shark; Pelícano@bird"], "Fitoplancton>Zooplancton Algas>Pezloro Zooplancton>Sardina Pezloro>Mero Sardina>Mero Sardina>Pelícano Mero>Tiburón"),
 "mx-canal": (["Algas@plankton; Hojas caídas@leaf", "Caracol@snail; Acocil@shrimp; Renacuajo@frog", "Ajolote; Charal@fish", "Garza@bird"], "Algas>Caracol Hojascaídas>Acocil Algas>Renacuajo Caracol>Ajolote Acocil>Ajolote Renacuajo>Charal Charal>Garza Ajolote>Garza"),
}
CV = {}
for k, c in ES.CV.items():
    c = copy.deepcopy(c)
    for r in c["c"]: r[0], r[3] = w(r[0]), w(r[3])
    c["x"], c["y"] = w(c["x"]), w(c["y"]); CV["mx" + k[2:]] = c
