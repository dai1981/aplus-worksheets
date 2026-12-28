# -*- coding: utf-8 -*-
"""Argentina / Ciencias Naturales: palabras de España que quedaban en las unidades → español rioplatense (con su género). Idempotente.
   Ejecutar después de ar_run.py sci; luego python3 tools/apply_distractors.py."""
import glob, json, re
B, N = r"(?<![\wáéíóúñÁÉÍÓÚÑ])", r"(?![\wáéíóúñ])"
R = []
def w(a, b): R.extend((re.compile(B + re.escape(x) + N), y) for x, y in ((a, b), (a[0].upper() + a[1:], b[0].upper() + b[1:])))
for a, b in (("bombilla fundida", "lamparita quemada"), ("todas lucen menos", "todas brillan menos"), ("bombillas lucen", "lamparitas brillan"), ("se añaden bombillas", "se agregan lamparitas"), ("bombilla encendida", "lamparita prendida"), ("bombillas LED", "lámparas led"), ("bombillas", "lamparitas"), ("bombilla", "lamparita"),
    ("muelles", "resortes"), ("muelle", "resorte"), ("forma de seta", "forma de hongo"), ("setas", "gírgolas"), ("seta", "gírgola"),
    ("empujar un columpio parado – lo", "empujar una hamaca quieta – la"), ("un columpio parado", "una hamaca quieta"), ("un columpio", "una hamaca"), ("columpio", "hamaca"),
    ("chutar un balón parado – lo", "patear una pelota quieta – la"), ("chutar un balón parado", "patear una pelota quieta"), ("lanzar un balón a canasta", "lanzar una pelota al aro"), ("para chutar un balón lo empujamos", "para patear una pelota la empujamos"), ("chutar a portería", "patear al arco"), ("chutar", "patear"), ("un balón", "una pelota"), ("el balón", "la pelota"), ("balón", "pelota"),
    ("encinas", "algarrobos"), ("la encina", "el algarrobo"), ("encina", "algarrobo"), ("abeto", "alerce"), ("jara", "jarilla"), ("por una concha y pie", "por un caparazón y pie"), ("sin concha externa", "sin caparazón externo"), ("conchas", "caparazones"), ("concha", "caparazón"),
    ("balancín", "subibaja"), ("una judía", "un poroto"), ("judía seca", "poroto seco"), ("judías", "porotos"), ("judía", "poroto"), ("una peonza", "un trompo"), ("peonza", "trompo"), ("una vagoneta", "un carrito"), ("vagoneta", "carrito"),
    ("cloro y sosa", "cloro y soda cáustica"), ("píldoras", "pastillas anticonceptivas"), ("píldora", "pastilla anticonceptiva"), ("guisantes", "arvejas"), ("guisante", "arveja"), ("gambas", "langostinos"), ("gamba", "langostino"), ("césped", "pasto"), ("norias", "vueltas al mundo"), ("noria", "vuelta al mundo"), ("tiovivo", "calesita"),
    ("calefacción que calienta", "estufa que calienta"), ("con la calefacción", "con la estufa"), ("julios", "joules"), ("julio o kWh", "joule o kWh"), ("julio", "joule"), ("kilovatios", "kilowatts"), ("kilovatio", "kilowatt"), ("vatios", "watts"), ("vatio", "watt"), ("ohmios", "ohms"), ("ohmio", "ohm"), ("voltios", "volts"), ("voltio", "volt"),
    ("amperios", "amperes"), ("amperio", "ampere"), ("culombios", "coulombs"), ("culombio", "coulomb"), ("hercios", "hertz"), ("hercio", "hertz"), ("decibelios", "decibeles"), ("decibelio", "decibel"), ("protoctistas", "protistas"), ("protoctista", "protista"),
    ("botella de cristal", "botella de vidrio blanco"), ("brik de leche", "envase larga vida"), ("brik", "envase larga vida"), ("tarro", "frasco"), ("tarros", "frascos"), ("lejía", "lavandina"), ("mantequilla", "manteca"), ("el grifo abierto", "la canilla abierta"), ("el canilla abierto", "la canilla abierta"), ("grifo", "canilla"), ("coche", "auto"), ("resfriado", "resfrío"), ("cinc", "zinc"), ("en una valoración", "en una titulación"), ("indicadores, valoración", "indicadores, titulación"),
    ("gasolinas", "naftas"), ("gasolina", "nafta"), ("tuberías", "cañerías"), ("carreteras", "rutas"), ("carretera", "ruta"), ("escayola", "yeso para techos"), ("pulsar", "apretar"), ("ajustar se cambian", "balancear se cambian"), ("ajustar una ecuación", "balancear una ecuación"), ("ecuación ajustada", "ecuación balanceada"), ("ecuaciones ajustadas", "ecuaciones balanceadas"),
    ("empujás o tiras", "empujás o tirás"), ("respuesta: tiras.", "respuesta: tirás."), ("Respuesta: Tiras.", "Respuesta: Tirás."), ("cómo te sientes", "cómo te sentís"), ("si te alejas al", "si te alejás al"), ("alejas el objeto", "alejás el objeto"), ("llevas una bolsa", "llevás una bolsa"), ("abres un cajón", "abrís un cajón"), ("hacia ti", "hacia vos"),
    ("notas el calor", "notás el calor"), ("subes una carga", "subís una carga"), ("y retiras la mano", "y sacás la mano"), ("carrito de la compra", "carrito del súper"),
    ("el plástico al amarillo, el papel al azul y el vidrio al verde", "el plástico, el papel, el vidrio y las latas van limpios y secos al contenedor verde, y la basura, al negro"),
    ("la hierba", "el pasto"), ("de el pasto", "del pasto"), ("hierba", "pasto"), ("frasco de cristal", "frasco de mermelada vacío"), ("cristal esmerilado", "vidrio esmerilado"), ("dentro de tu cuerpo", "adentro de tu cuerpo"),
    ("mezclás", "mezclas"), ("suelo y reducí la vegetación", "suelo y reduce la vegetación"), ("doble y completá", "doble y completa"), ("es falsa. Medí", "es falsa. Mide"), ("Copiá fragmentos de ADN", "Copia fragmentos de ADN"), ("es falsa. Usá reflexión", "es falsa. Usa reflexión"), ("Medí la superficie productiva", "Mide la superficie productiva"),
    ("elegí según una condición", "elige según una condición"), ("y elegí el método para separarlas", "y elige el método para separarlas"), ("calculá y aplica", "calcula y aplica"), ("Calculá y aplica", "Calcula y aplica"), ("si evaporas", "si evaporás"), ("cómo recuperas", "cómo recuperás"), ("Cómo recuperas", "Cómo recuperás"), ("no sabrás cuál influyó", "no vas a saber cuál influyó"),
    ("observá, pregunta, prueba y concluye", "observá, preguntá, probá y concluí"), ("ir andando en", "ir caminando en"),
    ("pulsas el interruptor", "apretás la tecla"), ("oyes el trueno", "oís el trueno"), ("Ves un rayo y oyes", "Ves un rayo y oís"),
    ("En el hemisferio norte la Tierra está más cerca del Sol en enero", "La distancia cambia muy poco: en enero la Tierra está algo más cerca, y a la vez es invierno en el Norte"),
    ("solsticio de invierno en el hemisferio norte", "solsticio de verano en el hemisferio sur"), ("solsticio de verano en el hemisferio norte", "solsticio de invierno en el hemisferio sur"), ("equinoccio de otoño en el hemisferio norte", "equinoccio de primavera en el hemisferio sur"), ("equinoccio de primavera en el hemisferio norte", "equinoccio de otoño en el hemisferio sur"),
    ("Pardinus es el epíteto de la especie", "La segunda palabra, onca, es el epíteto de la especie"), ("Respuesta: Lynx", "Respuesta: Panthera"), ("en una ETAP", "en una planta potabilizadora"), ("en una depuradora (EDAR)", "en una planta depuradora"), ("Allí, en diciembre", "Acá, en diciembre"), ("Estudias si", "Estudiás si"),
    ("una gráfica", "un gráfico"), ("la gráfica", "el gráfico"), ("las gráficas", "los gráficos"), ("de el gráfico", "del gráfico"), ("a el gráfico", "al gráfico"), ("gráficas", "gráficos"), ("gráfica", "gráfico"),
    ("Si sigues calentando", "Si seguís calentando"), ("Se divide entre", "Se divide por"), ("Nombra CO", "Nombrá CO"), ("Disuelves", "Disolvés"), ("Quemas", "Quemás"), ("dividida entre", "dividida por"), ("es la distancia entre el tiempo", "es la distancia dividida por el tiempo"),
    ("Quercus ilex", "Prosopis alba"), ("Quercus", "Prosopis"), ("pelota quieta: lo", "pelota quieta: la"), ("hamaca quieta: lo", "hamaca quieta: la"), ("quieta – lo", "quieta – la"),
    ("la serpiente anda", "la serpiente camina"), ("factura eléctrica", "factura de luz")): w(a, b)
ALT = {"cuerpo blando protegido por un caparazón y pie musculoso": ["seis patas y tres partes del cuerpo", "ocho patas y cuerpo en dos partes"], "dejar la canilla abierta mientras te enjabonas": ["llenar la bañadera hasta el borde", "regar el patio al mediodía"],
       "obtención de cloro y soda cáustica a partir de salmuera": ["obtención de aluminio a partir de bauxita", "obtención de hidrógeno a partir de agua"], "vuelta al mundo que gira en la feria": ["calesita que gira en la plaza", "paletas del ventilador"]}
def main():
    nf = 0
    for f in sorted(glob.glob("content/ar/science/*/*.json")):
        s0 = open(f, encoding="utf-8").read(); d = json.loads(s0)
        def t(x):
            for r, b in R: x = r.sub(b, x)
            return x
        def walk(o, k=None):
            if k in ("slug", "country", "subject", "grade", "standard_url", "pdf_url", "updated"): return o
            if isinstance(o, dict): return {a: walk(b, a) for a, b in o.items()}
            if isinstance(o, list): return [walk(b) for b in o]
            return t(o) if isinstance(o, str) else o
        e = walk(d)
        for st in e["sets"]:
            for i in st["items"]:
                seen = set()
                for j, x in enumerate(i["c"]):      # el mismo distractor dos veces → otro
                    if x.lower() in seen and j != i["a"]: i["c"][j] = next((v for v in ALT.get(x, ()) if v not in i["c"]), x)
                    seen.add(i["c"][j].lower())
                if len(set(x.lower() for x in i["c"])) < 4: print("DUP", f, i["q"], i["c"])
        if e != d:
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=1 if s0.startswith("{\n ") else None) + ("\n" if s0.endswith("\n") else "")); nf += 1
    print("changed", nf)
main()
