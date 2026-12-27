# -*- coding: utf-8 -*-
"""México / Ciencias: palabras de España que quedaban en las unidades → español de México (con su género). Idempotente.
   Ejecutar después de mx_sci.py; luego python3 tools/apply_distractors.py."""
import glob, json, re, sys
B, N = r"(?<![\wáéíóúñÁÉÍÓÚÑ])", r"(?![\wáéíóúñ])"
def cap(a, b): return [(a, b), (a[0].upper() + a[1:], b[0].upper() + b[1:])]
R = []
def w(a, b): R.extend((re.compile(B + re.escape(x) + (N if x[-1].isalnum() else "")), y) for x, y in cap(a, b))
# --- género: rozamiento → fricción (f); bombilla → foco (m); judía, encina, vagoneta
for a, b in (("sin rozamiento", "sin fricción"), ("del rozamiento", "de la fricción"), ("al rozamiento", "a la fricción"), ("el rozamiento", "la fricción"), ("un rozamiento", "una fricción"), ("rozamiento estático", "fricción estática"),
             ("rozamiento dinámico", "fricción dinámica"), ("fricción estático", "fricción estática"), ("fricción dinámico", "fricción dinámica"), ("fricción nulo", "fricción nula"), ("rozamiento", "fricción"), ("poco fricción y en la arena mucho", "poca fricción y en la arena mucha"), ("poco fricción", "poca fricción"), ("mucho fricción", "mucha fricción"), ("fricción es conservativo", "fricción es conservativa"), ("fricción no es conservativo", "fricción no es conservativa"),
             ("la bombilla", "el foco"), ("de el foco", "del foco"), ("a el foco", "al foco"), ("una bombilla", "un foco"), ("las bombillas", "los focos"), ("unas bombillas", "unos focos"), ("cada bombilla", "cada foco"), ("bombillas", "focos"), ("bombilla", "foco"),
             ("foco fundida", "foco fundido"), ("foco encendida", "foco encendido"), ("foco apagada", "foco apagado"), ("apaga todas", "apaga todos"), ("no apaga las demás", "no apaga los demás"), ("van una detrás de otra", "van uno detrás de otro"), ("se añaden focos, todas lucen menos", "se agregan focos, todos brillan menos"),
             ("los focos lucen", "los focos brillan"), ("foco luce", "foco brilla"), ("todas lucen", "todos brillan"),
             ("una judía seca", "un frijol seco"), ("judía seca", "frijol seco"), ("una judía", "un frijol"), ("la judía", "el frijol"), ("judías", "frijoles"), ("judía", "frijol"),
             ("Quercus ilex", "Quercus rugosa"), ("la encina", "el encino"), ("una encina", "un encino"), ("encinas", "encinos"), ("encina", "encino"), ("una vagoneta", "un carrito"), ("la vagoneta", "el carrito"), ("vagoneta", "carrito"),
             ("las setas", "los hongos"), ("los hongos son hongos", "las setas son hongos"), ("los hongos, como los hongos,", "los hongos, como el champiñón,"), ("protoctistas", "protistas"), ("ecuaciones ajustadas", "ecuaciones balanceadas"), ("ecuación ajustada", "ecuación balanceada"), ("ecuación química ajustada", "ecuación química balanceada"), ("ajustan ecuaciones", "balancean ecuaciones"), ("ajustan reacciones", "balancean reacciones"), ("para ajustar se", "para balancear se"), ("química, ajuste,", "química, balanceo,"), ("número másico", "número de masa"), ("se calificación", "se nota"), ("calificación", "nota"), ("hercios", "hertz"), ("hercio", "hertz"), ("la factura eléctrica se mide", "el consumo del recibo se mide"), ("la recibo de luz se mide", "el consumo del recibo se mide"), ("los recibos eléctricas", "los recibos de luz"), ("las facturas eléctricas", "los recibos de luz"), ("la factura se paga", "el recibo se paga"), ("sin él seguiría", "sin ella seguiría"), ("las facturas", "los recibos"), ("facturas eléctricas", "recibos de luz"), ("preservativos", "condones"), ("preservativo", "condón"), ("píldora", "pastilla anticonceptiva"), ("Pardinus es el epíteto", "Rufus es el epíteto"), ("resfriado", "catarro"),
             ("En Atapuerca hay fósiles humanos de hace más de 800 000 años", "En el Valle de México hay restos humanos de hace unos 12 700 años, como los de la Mujer del Peñón"), ("En Atapuerca hay fósiles humanos de hace más de 800\u00a0000 años", "En el Valle de México hay restos humanos de hace unos 12\u00a0700 años, como los de la Mujer del Peñón"), ("¿Qué es Atapuerca?", "¿Quién fue la Mujer del Peñón?"), ("Un yacimiento de Burgos con fósiles de Homo antecessor y otros homínidos.", "Una mujer que vivió hace unos 12\u00a0700 años. Su esqueleto se halló en el Peñón de los Baños, Ciudad de México, y es de los más antiguos fechados en América."), ("evolución humana, Atapuerca", "evolución humana, Mujer del Peñón"), ("protoctista", "protista"), ("se pone marrón", "se pone café"), ("marrones", "cafés"), ("marrón", "café"),
             # --- palabras
             ("muelles", "resortes"), ("muelle", "resorte"), ("legumbres", "leguminosas"), ("legumbre", "leguminosa"), ("guisantes", "chícharos"), ("guisante", "chícharo"), ("pipa de girasol", "semilla de girasol"), ("lejía", "cloro para limpiar"),
             ("balancín", "sube y baja"), ("noria", "rueda de la fortuna"), ("tiovivo", "carrusel"), ("cubito de hielo", "cubo de hielo"), ("cubitos de hielo", "cubos de hielo"), ("cubo de playa", "cubeta de playa"), ("cinc", "zinc"), ("en una valoración", "en una titulación"), ("valoración ácido", "titulación ácido"),
             ("julios", "joules"), ("vatios", "watts"), ("vatio", "watt"), ("kilovatios", "kilowatts"), ("kilovatio", "kilowatt"), ("voltios", "volts"), ("voltio", "volt"), ("amperios", "amperes"), ("amperio", "ampere"), ("culombios", "coulombs"), ("culombio", "coulomb"), ("ohmios", "ohms"), ("ohmio", "ohm"), ("julio", "joule"),
             ("carrito de la compra", "carrito del súper"), ("carro de la compra", "carrito del súper"), ("chutar a portería", "tirar a gol"), ("chutar", "patear"), ("pulsar un timbre", "tocar un timbre"), ("pulsar", "presionar"), ("brik de leche", "envase de yogur"), ("brik", "envase"), ("tarro de cristal", "vaso de vidrio"), ("tarro de vidrio", "frasco de vidrio"),
             ("tarro", "frasco"), ("tapón de plástico", "tapa de plástico"), ("tapón de hojalata", "tapa de hojalata"), ("champiñón", "champiñón"), ("saltamontes", "chapulín"), ("sapo partero", "sapo de caña"), ("coche antiguo", "auto antiguo"), ("un coche", "un auto"), ("carro antiguo", "auto antiguo"), ("cigüeña", "garza"), ("abeto", "oyamel"), ("andan, vuelan", "caminan, vuelan"),
             ("al residuo del cuerpo", "al resto del cuerpo"), ("Calificaciones el calor", "Sientes el calor"), ("corriente de un enchufe", "corriente de un contacto"), ("enchufe", "contacto eléctrico"), ("contenedor amarillo", "bote de plásticos y metales"), ("contenedor azul", "bote de papel y cartón"), ("contenedor verde", "bote de vidrio"),
             ("la dieta mediterránea es variada y rica en vegetales y aceite de oliva", "la dieta de la milpa es variada: maíz, frijol, calabaza, chile y quelites"), ("la dieta mediterránea usa aceite de oliva", "la dieta de la milpa combina maíz y frijol"), ("la dieta mediterránea", "la dieta de la milpa"), ("dieta mediterránea", "dieta de la milpa"), ("la dieta de la milpa se basa en frutas, verduras, leguminosas, cereales integrales, pescado y aceite de oliva", "la dieta de la milpa se basa en maíz, frijol, calabaza, chile, quelites y otras verduras y frutas"), ("decibelios", "decibeles"), ("decibelio", "decibel"),
             ("calefacción que calienta", "calefactor que calienta"), ("tirando hacia abajo", "jalando hacia abajo"), ("tirar de una cuerda", "jalar una cuerda"), ("tiran de los huesos", "jalan los huesos"), ("tira del agua", "jala el agua"), ("solo tiran", "solo jalan")):
    w(a, b)
TIR = [(B + "Tirar" + N, "Jalar"), (B + "tirar" + N, "jalar"), (B + "tiras" + N, "jalas"), (B + "Tiras" + N, "Jalas"), (B + "tira" + N, "jala"), (B + "Tira" + N, "Jala")]
V127 = [("a 230 V consume", "a 120 V consume"), ("460 Ω", "240 Ω"), ("115 Ω", "60 Ω"), ("228 Ω", "118 Ω"), ("0.0087 Ω", "0.017 Ω"), ("230 ÷ 2", "120 ÷ 2"), ("0.0013 W", "0.0025 W"), ("69 W", "36 W"), ("767 W", "400 W"), ("230 × 0.3", "120 × 0.3")]
RATIO = [(r"1 AA ÷ 2 Aa ÷ 1 aa", "1 AA : 2 Aa : 1 aa"), (r"(?<![\d.])9 ÷ 3 ÷ 3 ÷ 1", "9:3:3:1"), (r"(?<![\d.])3 ÷ 1(?![\d.])", "3:1"), (r"1 ÷ 2 ÷ 1", "1:2:1"), (r"(?<![\d.])1 ÷ 1(?![\d.])", "1:1")]
def main(only=None):
    nf = 0
    for f in sorted(glob.glob("content/mx/science/*/*.json")):
        s0 = s = open(f, encoding="utf-8").read(); d = json.loads(s); slug = d["slug"]
        def t(x):
            if not isinstance(x, str): return x
            for r, b in R: x = r.sub(b, x)
            if slug == "empujar-y-tirar":
                for a, b in TIR: x = re.sub(a, b, x)
            if slug in ("genetica-mendeliana",):
                for a, b in RATIO: x = re.sub(a, b, x)
            return x
        def walk(o, k=None):
            if k in ("slug", "country", "subject", "grade", "standard_url", "pdf_url", "updated"): return o
            if isinstance(o, dict): return {a: walk(b, a) for a, b in o.items()}
            if isinstance(o, list): return [walk(b) for b in o]
            return t(o)
        e = walk(d)
        if slug == "la-electricidad":
            for st in e["sets"]:
                for i in st["items"]:
                    if "230 V consume" in i["q"]:
                        j = json.dumps(i, ensure_ascii=False)
                        for a, b in V127: j = j.replace(a, b)
                        i.update(json.loads(j.replace('"230 W"', '"120 W"')))
        for st in e["sets"]:
            for i in st["items"]:
                if len(set(i["c"])) < 4: print("DUP", f, i["q"], i["c"])
        if e != d:
            ind = 1 if s.startswith("{\n ") else None
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=ind) + ("\n" if s0.endswith("\n") else "")); nf += 1
    print("changed", nf)
main()
