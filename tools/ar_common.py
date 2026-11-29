# -*- coding: utf-8 -*-
"""
Argentina: España の単元をアルゼンチン式に直す部品（ar_run.py から使う）。
  ・数：1 000 以上の区切りは点（12 345 → 12.345、4 けたはそのまま）、小数はコンマ（España と同じ）
  ・お金：€ を $（pesos）にして 1000 倍する（2,50 € → $2.500）。答えの数とお金の数が合わない問題（式に € の付かない数がある）は落とす
  ・voseo（Calcula → Calculá、puedes → podés）、アルゼンチンの語（autobús → colectivo、zumo → jugo …）
  ・España の地名・制度が残る問題は落とす（LEAKS）。本文などに残ると止まる（PRE で直す）
"""
import re
from decimal import Decimal

UPDATED = "2026-11-29"
NB = " "

# ------------------------------------------------------------ 学年
GRADE = {"1-primaria": "1-grado", "2-primaria": "2-grado", "3-primaria": "3-grado", "4-primaria": "4-grado", "5-primaria": "5-grado", "6-primaria": "6-grado",
         "1-eso": "1-ano", "2-eso": "2-ano", "3-eso": "3-ano", "4-eso": "4-ano", "1-bachillerato": "5-ano", "2-bachillerato": "6-ano"}
ORD = {1: "1.er", 2: "2.º", 3: "3.er", 4: "4.º", 5: "5.º", 6: "6.º"}


def gname(g):
    n = int(g[0])
    return "%s %s" % (ORD[n], "grado" if g.endswith("grado") else "año")


def _gr(m):
    n, lvl = int(m.group(1)), m.group(2)
    if lvl == "Primaria":
        return "%s grado" % ORD[n]
    if lvl == "ESO":
        return "%s año" % ORD[n]
    return "%s año" % ORD[n + 4]


# ------------------------------------------------------------ España → Argentina（文の書き換え）
# 先に全体に当てる（事実の文。長いものから）
PRE = [
    ("Ejemplo  En diciembre es verano en Argentina.", "Ejemplo  En diciembre es verano en Argentina."),
    ("¿Qué es un solsticio? El día más largo (junio) o más corto (diciembre) del año en el hemisferio norte.",
     "¿Qué es un solsticio? El día más largo o más corto del año: en el hemisferio sur, el 21 de diciembre es el más largo y el 21 de junio, el más corto."),
    ("¿Qué animal ibérico está en peligro?", "¿Qué animal de la Argentina está en peligro?"),
    ("El lince ibérico, el oso pardo o el urogallo, entre otros.", "El yaguareté, el huemul o el cauquén colorado, entre otros."),
    ("¿Qué ecosistemas hay en España?", "¿Qué ecosistemas hay en la Argentina?"),
    ("Bosques, dehesas, ríos, humedales como Doñana, montañas y costas.", "Selvas, bosques, pastizales, humedales como los Esteros del Iberá, montañas y costas."),
    ("¿Qué es un ecosistema protegido en España?", "¿Qué es un ecosistema protegido en la Argentina?"),
    ("Doñana, Picos de Europa o el Teide, entre otros parques nacionales.", "Iguazú, Nahuel Huapi o Los Glaciares, entre otros parques nacionales."),
    ("Doñana es un parque nacional.", "Iguazú es un parque nacional."), ("los linces de Doñana", "los yaguaretés del Iberá"), (", red trófica, Doñana", ", red trófica, parques nacionales"),
    ("Lynx pardinus (lince ibérico)", "Panthera onca (yaguareté)"), ("Lynx pardinus", "Panthera onca"), ("lince ibérico", "yaguareté"),
    ("Aquila adalberti – águila imperial ibérica", "Vultur gryphus – cóndor andino"), ("Aquila adalberti", "Vultur gryphus"), ("águila imperial ibérica", "cóndor andino"),
    ("fauna ibérica amenazada", "fauna argentina amenazada"), ("fauna ibérica", "fauna argentina"),
    ("día de verano caluroso en Sevilla", "día de verano caluroso en Santiago del Estero"), ("Día de verano caluroso en Sevilla", "Día de verano caluroso en Santiago del Estero"),
    ("delta del Ebro", "delta del Paraná"),
    ("los usos que más agua consumen en España", "los usos que más agua consumen en la Argentina"),
    ("la Norma de Construcción Sismorresistente española", "el reglamento argentino de construcciones sismorresistentes (INPRES-CIRSOC 103)"),
    ("La Norma de Construcción Sismorresistente española", "El reglamento argentino de construcciones sismorresistentes (INPRES-CIRSOC 103)"),
    ("Un taxi cobra 3 € al subir y 1 € por kilómetro. ¿Qué expresión da el precio y para x km?", "Un taxi cobra 3 mil pesos al subir y mil pesos por kilómetro. ¿Qué expresión da el precio y, en miles de pesos, para x km?"),
    ("Un kilo de tomates cuesta 2 €. ¿Qué expresión da el precio y de x kilos?", "Un kilo de tomates cuesta 2 mil pesos. ¿Qué expresión da el precio y, en miles de pesos, de x kilos?"),
    ("Cada entrada cuesta 6 € y hay 2 € de gastos de gestión por la compra. ¿Qué expresión da el precio y de x entradas?", "Cada entrada cuesta 6 mil pesos y hay 2 mil pesos de gastos de gestión por la compra. ¿Qué expresión da el precio y, en miles de pesos, de x entradas?"),
    ("problemas de contaminación y escasez en España", "problemas de contaminación y escasez en la Argentina"),
    ("cadenas y redes tróficas y ecosistemas españoles", "cadenas y redes tróficas y ecosistemas argentinos"),
    ("Este investigador de Alicante describió las secuencias CRISPR en arqueas.", "Este microbiólogo describió las secuencias CRISPR en arqueas."),
    ("En España la desertificación y la sobreexplotación de acuíferos son problemas importantes.", "En la Argentina, la desertificación de las zonas áridas y la sobreexplotación de algunos acuíferos son problemas importantes."),
    ("¿Qué energía predomina en la electricidad de España?", "¿Qué energía predomina en la electricidad de la Argentina?"),
    ("Cada año crece la parte renovable, sobre todo eólica y solar.", "La mayor parte viene de centrales térmicas a gas; le siguen la hidráulica, la nuclear y las renovables (eólica y solar), que crecen cada año."),
    ("con ejemplos españoles", "con ejemplos argentinos"),
    ("¿Qué riesgos geológicos externos hay en España?", "¿Qué riesgos geológicos externos hay en la Argentina?"),
    ("Inundaciones, deslizamientos de laderas y avance de las dunas o erosión de la costa.", "Inundaciones, aludes y deslizamientos en las montañas, avance de los médanos y erosión de la costa."),
    ("Lugares de España", "Lugares de la Argentina"), ("Ciudad Encantada de Cuenca", "Caverna de las Brujas (Mendoza)"), ("valle de Ordesa", "glaciar Perito Moreno"),
    ("dunas de Maspalomas", "médanos de Villa Gesell"), ("acantilados de Barbate", "acantilados de Chapadmalal"),
    ("¿España es líder en trasplantes?", "¿Quién coordina los trasplantes en la Argentina?"),
    ("Sí: la Organización Nacional de Trasplantes es referencia mundial en donación.", "El INCUCAI (Instituto Nacional Central Único Coordinador de Ablación e Implante)."),
    (", evolución humana, Atapuerca.", ", evolución humana."), (" En Atapuerca hay fósiles humanos de hace más de 800 000 años.", " Hay fósiles humanos de hace más de 800 000 años."),
    (" En Atapuerca hay fósiles humanos de hace más de 800\u00a0000 años.", " Hay fósiles humanos de hace más de 800\u00a0000 años."),
    ("¿Por qué Canarias tiene volcanes?", "¿Por qué hay volcanes en los Andes?"), ("Por un punto caliente del manto bajo la placa africana.", "Porque la placa de Nazca se hunde bajo la placa Sudamericana (subducción) y el magma sube."),
    ("cadena alimentaria, ecosistemas de España.", "cadena alimentaria, ecosistemas de la Argentina."),
    ("España produce mucha electricidad con el viento y el Sol.", "La Argentina produce electricidad con el viento de la Patagonia y con el Sol del noroeste."),
    ("En España los siglos se escriben con números romanos", "En la Argentina, los siglos también se escriben con números romanos"),
    ("¿Qué es Atapuerca?", "¿Desde cuándo hay seres humanos en América?"),
    ("Un yacimiento de Burgos con fósiles de Homo antecessor y otros homínidos.", "Desde hace más de 15 000 años: los primeros grupos llegaron desde Asia y luego poblaron todo el continente."),
]

# 語（語の境界で。小文字の語は大文字で始まる形も直す）
WORDS = [("ordenadores", "computadoras"), ("ordenador", "computadora"), ("autobuses", "colectivos"), ("autobús", "colectivo"), ("coches", "autos"), ("coche", "auto"),
         ("zumos", "jugos"), ("zumo", "jugo"), ("patatas", "papas"), ("patata", "papa"), ("móviles", "celulares"), ("móvil", "celular"),
         ("piscinas", "piletas"), ("piscina", "pileta"), ("fresas", "frutillas"), ("fresa", "frutilla"), ("melocotones", "duraznos"), ("melocotón", "durazno"),
         ("judías verdes", "chauchas"), ("judías", "porotos"), ("guisantes", "arvejas"), ("tartas", "tortas"), ("tarta", "torta"), ("chaquetas", "camperas"), ("chaqueta", "campera"),
         ("cacahuetes", "maníes"), ("cacahuete", "maní"), ("neveras", "heladeras"), ("nevera", "heladera"), ("frigoríficos", "refrigeradores"), ("frigorífico", "refrigerador"),
         ("pegatinas", "calcomanías"), ("pegatina", "calcomanía"), ("mariquitas", "vaquitas de San Antonio"), ("mariquita", "vaquita de San Antonio"),
         ("gominolas", "golosinas"), ("gominola", "golosina"), ("chuches", "golosinas"), ("camisetas", "remeras"), ("camiseta", "remera"), ("faldas", "polleras"), ("falda", "pollera"),
         ("huchas", "alcancías"), ("hucha", "alcancía"), ("bocadillos", "sándwiches"), ("bocadillo", "sándwich"), ("gasolina", "nafta"), ("gasóleo", "gasoil"),
         ("fontaneros", "plomeros"), ("fontanero", "plomero"), ("aparcamientos", "estacionamientos"), ("aparcamiento", "estacionamiento"), ("baloncesto", "básquet"),
         ("canicas", "bolitas"), ("canica", "bolita"), ("rotuladores", "marcadores"), ("rotulador", "marcador"), ("magdalenas", "magdalenas"),
         ("jerséis", "pulóveres"), ("jersey", "pulóver"), ("tebeos", "historietas"), ("tebeo", "historieta"), ("chándal", "jogging"),
         ("aguacates", "paltas"), ("aguacate", "palta"), ("albaricoques", "damascos"), ("albaricoque", "damasco"), ("calabacines", "zapallitos"), ("calabacín", "zapallito"),
         ("en rebajas", "en oferta"), ("rebajas", "ofertas"), ("deprisa", "rápido"), ("conducir un coche", "manejar un auto"),
         ("coger", "agarrar"), ("coge", "agarra"), ("cogen", "agarran"), ("cogió", "agarró"),
         ("euros", "pesos"), ("euro", "peso"), ("contenedor amarillo", "contenedor de plásticos y latas"), ("contenedor azul", "contenedor de papel y cartón"),
         ("contenedor verde", "contenedor de vidrio"), ("contenedor marrón", "contenedor de residuos orgánicos"), ("contenedor gris", "contenedor de restos"),
         ("contenedores de colores", "contenedores de reciclaje"), ("punto limpio", "punto verde"), ("chucherías", "golosinas"), ("linces", "zorros"), ("lince", "zorro"), ("costes", "costos"), ("coste", "costo"), ("bizcochos", "bizcochuelos"), ("bizcocho", "bizcochuelo"),
         ("batidos", "licuados"), ("batido", "licuado"), ("balonmano", "handball"), ("palomitas de maíz", "pochoclos"), ("palomitas", "pochoclos"),
         ("billetes de autobús", "boletos de colectivo"), ("billete de autobús", "boleto de colectivo"), ("billetes de tren", "pasajes de tren"), ("billete de tren", "pasaje de tren"),
         ("billete de avión", "pasaje de avión"), ("billetes de avión", "pasajes de avión"), ("Matemáticas II", "Matemática"), ("Matemáticas I", "Matemática")]

# 名詞の性が変わる語（男 → 女、女 → 男）: (古い単数, 古い複数, 新しい単数, 新しい複数, 新しい性)
SWAP = [("refresco", "refrescos", "gaseosa", "gaseosas", "f"), ("grifo", "grifos", "canilla", "canillas", "f"), ("cromo", "cromos", "figurita", "figuritas", "f"), ("folio", "folios", "hoja", "hojas", "f"),
        ("plátano", "plátanos", "banana", "bananas", "f"), ("gafa", "gafas", "anteojo", "anteojos", "m")]
_DET_M2F = {"el": "la", "El": "La", "un": "una", "Un": "Una", "los": "las", "Los": "Las", "unos": "unas", "Unos": "Unas", "del": "de la", "al": "a la",
            "Cuántos": "Cuántas", "cuántos": "cuántas", "muchos": "muchas", "pocos": "pocas", "otros": "otras", "estos": "estas", "esos": "esas", "este": "esta", "ese": "esa",
            "mismo": "misma", "mismos": "mismas", "todos": "todas", "algunos": "algunas", "ningún": "ninguna", "primer": "primera", "último": "última", "nuevo": "nueva", "nuevos": "nuevas"}
_DET_F2M = {"la": "los", "La": "Los", "las": "los", "Las": "Los", "una": "unos", "Una": "Unos", "unas": "unos", "Unas": "Unos", "Cuántas": "Cuántos", "cuántas": "cuántos",
            "estas": "estos", "esas": "esos", "sus": "sus", "mis": "mis", "tus": "tus", "nuevas": "nuevos", "otras": "otros"}
_ADJ = ["frío", "abierto", "cerrado", "usado", "suelto", "repetido", "nuevo", "viejo", "roto", "lleno", "vacío", "pequeño", "goteando", "distinto", "mismo", "iguales", "graduado"]

# voseo（文の最初の命令形、2 人称の動詞）
VOS_IMP = {"Calcula": "Calculá", "Resuelve": "Resolvé", "Escribe": "Escribí", "Halla": "Hallá", "Compara": "Compará", "Redondea": "Redondeá", "Ordena": "Ordená",
           "Simplifica": "Simplificá", "Expresa": "Expresá", "Estima": "Estimá", "Mira": "Mirá", "Usa": "Usá", "Factoriza": "Factorizá", "Completa": "Completá",
           "Multiplica": "Multiplicá", "Desarrolla": "Desarrollá", "Racionaliza": "Racionalizá", "Comprueba": "Comprobá", "Fíjate": "Fijate", "Piensa": "Pensá",
           "Recuerda": "Recordá", "Observa": "Observá", "Elige": "Elegí", "Escoge": "Elegí", "Busca": "Buscá", "Colorea": "Coloreá", "Señala": "Señalá", "Lee": "Leé",
           "Averigua": "Averiguá", "Despeja": "Despejá", "Sustituye": "Reemplazá", "Descompón": "Descomponé", "Haz": "Hacé", "Pon": "Poné", "Encuentra": "Encontrá",
           "Imagina": "Imaginá", "Dibuja": "Dibujá", "Clasifica": "Clasificá", "Identifica": "Identificá", "Relaciona": "Relacioná", "Ajusta": "Ajustá", "Iguala": "Igualá",
           "Convierte": "Convertí", "Recorta": "Recortá", "Agrupa": "Agrupá", "Elimina": "Eliminá", "Anota": "Anotá", "Piensa,": "Pensá,", "Aplica": "Aplicá",
           "Divide": "Dividí", "Une": "Uní", "Integra": "Integrá", "Deriva": "Derivá", "Discute": "Discutí", "Empieza": "Empezá", "Prueba": "Probá", "Cuenta": "Contá",
           "Suma": "Sumá", "Resta": "Restá", "Mide": "Medí", "Repite": "Repetí", "Sigue": "Seguí", "Ten": "Tené", "Opera": "Operá", "Copia": "Copiá", "Toma": "Tomá", "Reparte": "Repartí", "Reduce": "Reducí", "Calcúlalo": "Calculalo", "Piensa en": "Pensá en"}
VOS_SCI_NO = {"Aplica", "Divide", "Une", "Integra", "Deriva", "Agrupa", "Elimina", "Toma", "Opera", "Sigue", "Empieza"}   # 理科では 3 人称の文にもなる
VOS_ONLY_BEFORE_NUM = {"Suma", "Resta"}
VOS_WORD = {"puedes": "podés", "tienes": "tenés", "sabes": "sabés", "quieres": "querés", "necesitas": "necesitás", "divides": "dividís", "obtienes": "obtenés",
            "haces": "hacés", "escribes": "escribís", "eres": "sos", "multiplicas": "multiplicás", "calculas": "calculás", "redondeas": "redondeás", "comparas": "comparás",
            "cuentas": "contás", "mides": "medís", "usas": "usás", "tomas": "tomás", "lanzas": "lanzás", "tiras": "tirás", "sacas": "sacás", "eliges": "elegís",
            "giras": "girás", "mueves": "movés", "añades": "agregás", "quitas": "sacás", "pones": "ponés", "pasas": "pasás", "cambias": "cambiás", "repartes": "repartís",
            "ordenas": "ordenás", "lees": "leés", "sumas": "sumás", "restas": "restás", "elevas": "elevás", "simplificas": "simplificás", "aplicas": "aplicás",
            "olvidas": "olvidás", "confundes": "confundís", "piensas": "pensás", "recuerdas": "recordás", "empiezas": "empezás", "terminas": "terminás", "llegas": "llegás",
            "ves": "ves", "conviertes": "convertís", "despejas": "despejás", "sustituyes": "reemplazás", "derivas": "derivás", "factorizas": "factorizás", "colocas": "colocás",
            "pruebas": "probás", "estimas": "estimás", "mezclas": "mezclás", "calientas": "calentás", "enfrías": "enfriás", "echas": "echás", "dejas": "dejás", "miras": "mirás",
            "pesas": "pesás", "observas": "observás", "comes": "comés", "bebes": "tomás", "respiras": "respirás", "corres": "corrés", "frotas": "frotás", "acercas": "acercás",
            "golpeas": "golpeás", "empujas": "empujás", "tocas": "tocás", "das": "das", "vas": "vas", "estás": "estás", "debes": "debés", "pierdes": "perdés", "pagas": "pagás", "gastas": "gastás", "ahorras": "ahorrás", "compras": "comprás", "cobras": "cobrás", "vendes": "vendés", "recibes": "recibís"}
# sumas / restas / cuentas / pruebas は名詞にもなるので、前に「si / cuando / que / tú」があるときだけ
VOS_AMBIG = {"compras", "sumas", "restas", "cuentas", "pruebas", "pesas", "das", "tiras", "pasas", "echas", "comes", "corres", "miras"}


def _cap(w):
    return w[0].upper() + w[1:]


_WC = {}


def _wp(a):
    p = _WC.get(a)
    if p is None:
        p = _WC[a] = re.compile(r"(?<![\wÁÉÍÓÚáéíóúñÑ])" + re.escape(a) + r"(?![\wáéíóúñ])")
    return p


def _w(s, a, b):
    if a.lower() not in s.lower():
        return s
    s = _wp(a).sub(lambda m: b, s)
    if a[0].islower():
        s = _wp(_cap(a)).sub(lambda m: _cap(b), s)
    return s


def _swap(s, old1, oldp, new1, newp, g):
    if old1 not in s.lower():
        return s
    dets = _DET_M2F if g == "f" else _DET_F2M
    for old, new in ((oldp, newp), (old1, new1)):
        for O, N in ((old, new), (_cap(old), _cap(new))):
            def rep(m):
                pre, det, sp = m.group(1) or "", m.group(2), m.group(3)
                d2 = dets.get(det, det) if det else ""
                post = m.group(5) or ""
                if post:
                    a = post.strip()
                    if g == "f" and a.endswith("o"):
                        post = post[:len(post) - len(a)] + a[:-1] + "a"
                    elif g == "f" and a.endswith("os"):
                        post = post[:len(post) - len(a)] + a[:-2] + "as"
                    elif g == "m" and a.endswith("a"):
                        post = post[:len(post) - len(a)] + a[:-1] + "o"
                    elif g == "m" and a.endswith("as"):
                        post = post[:len(post) - len(a)] + a[:-2] + "os"
                return pre + (d2 + sp if det else "") + N + post
            adj = "|".join(sorted({x for a in _ADJ for x in (a, a + "s", a[:-1] + "a", a[:-1] + "as")}, key=len, reverse=True))
            pat = r"(?<![\wáéíóúñ])()(?:(%s)(\s+))?(%s)(\s+(?:%s))?(?![\wáéíóúñ])" % ("|".join(sorted(map(re.escape, dets), key=len, reverse=True)), re.escape(O), adj)
            s = re.sub(pat, rep, s)
    return s


def _vos(s, sci):
    def imp(m):
        w, rest = m.group(2), m.group(3)
        if w in VOS_ONLY_BEFORE_NUM and not re.match(r"\s+\d|\s*:", rest):
            return m.group(0)
        if w in ("Cuenta", "Prueba", "Toma", "Une", "Opera", "Sigue", "Ten", "Copia", "Lee", "Mira", "Suma", "Resta") and not re.match(r"\s+[a-záéíóúñ0-9¿«(]|\s*:", rest):
            return m.group(0)
        if sci and w in VOS_SCI_NO:
            return m.group(0)
        if w == "Deriva" and rest.startswith(" de"):
            return m.group(0)
        return m.group(1) + VOS_IMP[w] + rest
    keys = "|".join(sorted(map(re.escape, VOS_IMP), key=len, reverse=True))
    s = re.sub(r"(^|[.?!:¿¡»]\s+|^\s*|[«(]\s*)(%s)(\s*$|\s*[:,]|\s+\S)" % keys, imp, s)
    s = re.sub(r"(\b[Yy] |\b[Oo] |, |; |: )(calcula|escribe|simplifica|ordena|redondea|compara|comprueba|expresa|halla|resuelve|completa|mira|usa|multiplica|piensa|elige|averigua|reduce|reparte|recuerda|fíjate|observa|busca)\b",
               lambda m: m.group(1) + VOS_IMP[_cap(m.group(2))].lower(), s)
    s = re.sub(r"(: |; )(opera|suma|resta|multiplica|divide|cuenta|usa|aplica|lee)(?= (?:el|la|los|las|un|una|solo|primero|\d))",
               lambda m: m.group(1) + VOS_IMP[_cap(m.group(2))].lower(), s)

    def word(m):
        pre, w = m.group(1), m.group(2)
        lw = w.lower()
        if lw in VOS_AMBIG and not re.search(r"(\b(si|cuando|que|tú|vos|Si|Cuando|Que)\s+(no\s+|lo\s+|la\s+|los\s+|las\s+|le\s+|te\s+)?)$", pre):
            return m.group(0)
        v = VOS_WORD[lw]
        return pre + (_cap(v) if w[0].isupper() else v)
    keys = "|".join(sorted(VOS_WORD, key=len, reverse=True))
    s = re.sub(r"(^|.{0,25}?)(?<![\wáéíóúñ])(%s|%s)(?![\wáéíóúñ])" % (keys, "|".join(_cap(k) for k in VOS_WORD)), word, s)
    s = re.sub(r"(?<![\wáéíóúñ])tú(?![\wáéíóúñ])", "vos", s)
    s = re.sub(r"(?<![\wáéíóúñ])Tú(?![\wáéíóúñ])", "Vos", s)
    s = re.sub(r"\b(para|a|de|sin|con|por|entre) ti\b", r"\1 vos", s)
    s = s.replace("contigo", "con vos")
    return s


def _nums(s):
    """12 345 → 12.345（España のノーブレークスペース区切り）"""
    return re.sub(r"(?<![\d,.])\d{1,3}(?:[" + NB + r" ]\d{3})+(?![\d,]\d|\d)", lambda m: m.group(0).replace(NB, ".").replace(" ", "."), s)


def node(s, sci=False):
    s = re.sub(r"(\d)\.º de (Primaria|ESO|Bachillerato)", _gr, s)
    s = re.sub(r"\b(?:de|en) Educación Primaria\b", "de la escuela primaria", s)
    s = re.sub(r"\bEducación Primaria\b", "Escuela primaria", s)
    s = re.sub(r"\bde Primaria\b", "de primaria", s)
    s = re.sub(r"\ben Primaria\b", "en la primaria", s)
    s = re.sub(r"\b(la|de la|en la) ESO\b", r"\1 secundaria", s)
    s = re.sub(r"\bConocimiento del Medio\b", "Ciencias Naturales", s)
    for a, b in WORDS:
        s = _w(s, a, b)
    for x in SWAP:
        s = _swap(s, *x)
    s = _vos(s, sci)
    s = _nums(s)
    return s


def apply(s, sci=False):
    if not isinstance(s, str):
        return s
    for a, b in PRE:
        s = s.replace(a, b)
    parts = re.split(r"(<[^>]*>)", s)
    out = []
    for p in parts:
        if p.startswith("<"):
            p = re.sub(r"aria-label='([^']*)'", lambda m: "aria-label='%s'" % node(m.group(1), sci).replace("'", "’"), p)
            out.append(p)
        else:
            out.append(node(p, sci))
    return "".join(out)


# ------------------------------------------------------------ お金（€ → $、1000 倍）
_NUM = r"\d{1,3}(?:[" + NB + r" ]\d{3})+(?:,\d+)?|\d+(?:,\d+)?"
_MONEY = re.compile(r"(%s)[" % _NUM + NB + r" ]?(?:€|euros?\b)")


def _val(t):
    return Decimal(t.replace(NB, "").replace(" ", "").replace(",", "."))


def _fmt(v):
    v = v * 1000
    if v != v.to_integral_value():
        raise ValueError(v)
    n = int(v)
    s = "{:,}".format(abs(n)).replace(",", ".")
    return s


def _plain(s):
    return re.sub(r"<[^>]*>", " ", s)


def money_text(s):
    """テキストの € の数を $ にする（1000 倍）。タグの外だけ"""
    def rep(m):
        return "$" + _fmt(_val(m.group(1)))
    parts = re.split(r"(<[^>]*>)", s)
    return "".join(p if p.startswith("<") else _MONEY.sub(rep, p) for p in parts)


_BARE = re.compile(r"(?<![\d,.$])(%s)(?![\d])(?![" % _NUM + NB + r" ]?(?:%|€|euros?\b|por ciento))")


_UNIT = r"[ \u00a0]?(?:k?m\b|cm|mm|dm|kg|g\b|L\b|mL|h\b|min\b|s\b|d[ií]as?\b|años?\b|horas?\b|veces\b|kilos?\b|°|m²|m³|cm²|cm³)"


def _money_block(s):
    if "€" not in s:
        return s
    vals = {_val(m.group(1)) for m in _MONEY.finditer(_plain(s))}

    def bare(m):
        v = _val(m.group(1))
        after = m.string[m.end():m.end() + 6]
        if v in vals and not re.match(r"[a-zA-Z(]|" + _UNIT, after):
            return _fmt(v)
        return m.group(0)
    parts = re.split(r"(<[^>]*>)", s)
    out = []
    for p in parts:
        if p.startswith("<"):
            out.append(p)
            continue
        segs = re.split(r"(%s[%s ]?(?:€|euros?\b))" % (_NUM, NB), p)
        out.append("".join(_MONEY.sub(lambda m: "$" + _fmt(_val(m.group(1))), x) if i % 2 else _BARE.sub(bare, x) for i, x in enumerate(segs)))
    return "".join(out)


def money_body(s):
    """本文・FAQ：€ の数を $ にし、同じ例題・段落・表の行の中の同じ値の数（式の中の数）も 1000 倍する"""
    if "€" not in s:
        return s
    parts = re.split(r"(<div class='sn-ex'>.*?</div>|<tr>.*?</tr>|<p>.*?</p>)", s, flags=re.S)
    out = "".join(_money_block(p) for p in parts)
    for a, b in MONEY_POST:
        out = out.replace(a, b)
    return out


def money_mil(itm):
    """1000 倍にできない問題（式の係数など）：«15 €» → «15 mil pesos»（数はそのまま）。1 以上 1000 未満、小数は 1 けたまで"""
    allraw = " ".join([itm["q"], itm["e"]] + list(itm["c"]))
    if "€" not in allraw or re.search(r"céntim|\beuros?\b", allraw):
        return None
    for t in [itm["q"], itm["e"]] + list(itm["c"]):
        for tag in re.findall(r"<[^>]*>", t):
            if "€" in tag:
                return None
    for m in _MONEY.finditer(_plain(allraw)):
        v = _val(m.group(1))
        if not (1 <= v < 1000) or (v * 10) != (v * 10).to_integral_value():
            return None

    def rep(m):
        return m.group(1) + " mil pesos"
    out = dict(itm)
    for k in ("q", "e"):
        out[k] = "".join(p if p.startswith("<") else _MONEY.sub(rep, p) for p in re.split(r"(<[^>]*>)", itm[k]))
    out["c"] = ["".join(p if p.startswith("<") else _MONEY.sub(rep, p) for p in re.split(r"(<[^>]*>)", c)) for c in itm["c"]]
    if "€" in " ".join([out["q"], out["e"]] + out["c"]):
        return None
    for k in ("q", "e"):
        out[k] = re.sub(r"(?<![\d,.])\b1 mil pesos", "mil pesos", out[k])
    out["c"] = [re.sub(r"^1 mil pesos", "mil pesos", c) for c in out["c"]]
    return out


def money_item(itm):
    """€ のある問題を $ にする（1000 倍）。
    問題文・選択肢に € の付かない数がお金と同じ値なら落とす。解説の € の付かない数は、お金の値（問題文にふつうの数として出ない）なら 1000 倍、
    割合（35 % → 0,35、1,21）なら直さない、それ以外は落とす。"""
    texts = [itm["q"], itm["e"]] + list(itm["c"])
    allraw = " ".join(texts)
    if "€" not in allraw and not re.search(r"\beuros?\b|céntim", allraw):
        return itm
    if re.search(r"céntim", allraw):
        return None
    for t in texts:
        for tag in re.findall(r"<[^>]*>", t):
            if "€" in tag or "euro" in tag:
                return None
    plain = _plain(allraw)
    core = _plain(" ".join([itm["q"], itm["e"], itm["c"][0]]))
    vals = {_val(m.group(1)) for m in _MONEY.finditer(core)}      # 問題文・解説・正解のお金（誤答の値は入れない）
    pct = {_val(m.group(1)) for m in re.finditer(r"(%s)[%s ]?(?:%%|por ciento)" % (_NUM, NB), plain)}
    if re.search(r"\bIVA\b", plain) and pct - {Decimal(21)} and not re.search(r"\b21[ \u00a0]?%", plain):
        return None                                                # IVA は 21 %（España の 10 %・4 % は使わない）
    qc = _MONEY.sub(" ", _plain(" ".join([itm["q"]] + list(itm["c"]))))
    qbare = set()
    for m in _BARE.finditer(qc):
        v = _val(m.group(1))
        if v in vals:
            return None
        qbare.add(v)

    def ratio(v):
        return any(v * 100 == p or (v - 1) * 100 == p or (1 - v) * 100 == p for p in pct)

    def bare_e(m):
        v = _val(m.group(1))
        after = m.string[m.end():m.end() + 4]
        before = m.string[max(0, m.start() - 2):m.start()]
        if re.match(r"[a-zA-Zα-ω(]", after):                    # 2x、3(…) の係数
            raise ValueError("coef " + m.group(1))
        unit = re.match(r"[ \u00a0]?(?:[a-zA-Zµ°²³])", after)
        if v in vals and v not in qbare and not unit:
            return _fmt(v)
        if v in vals:
            raise ValueError("ambiguous " + m.group(1))
        if v in qbare or v in pct or ratio(v) or v == 1 or (v == 100 and "/" in before):
            return m.group(0)
        raise ValueError("bare " + m.group(1))

    try:
        out = dict(itm)
        out["q"] = money_text(itm["q"])
        out["c"] = [money_text(c) for c in itm["c"]]
        parts = re.split(r"(<[^>]*>)", itm["e"])
        e = []
        for p in parts:
            if p.startswith("<"):
                e.append(p)
                continue
            segs = re.split(r"(%s[%s ]?(?:€|euros?\b))" % (_NUM, NB), p)
            e.append("".join(_MONEY.sub(lambda m: "$" + _fmt(_val(m.group(1))), x) if i % 2 else _BARE.sub(bare_e, x) for i, x in enumerate(segs)))
        out["e"] = "".join(e)
    except ValueError:
        return None
    if "€" in " ".join([out["q"], out["e"]] + out["c"]):
        return None
    return out


# ------------------------------------------------------------ 他国の語
LEAKS = ["España", "español", "española", "españoles", "españolas", "euro", "euros", "€", "céntimo", "céntimos", "LOMLOE", "Real Decreto", "ESO", "Bachillerato", "Primaria",
         "vosotros", "vosotras", "habéis", "tenéis", "sabéis", "podéis", "comunidad autónoma", "comunidades autónomas", "Selectividad", "PAU", "EBAU", "EvAU",
         "Madrid", "Barcelona", "Sevilla", "Valencia", "Bilbao", "Zaragoza", "Málaga", "Granada", "Salamanca", "Toledo", "Cádiz", "Murcia", "Vigo", "Gijón", "Oviedo", "Santander",
         "Pamplona", "Burgos", "Segovia", "Alicante", "La Palma", "Tenerife", "Canarias", "Galicia", "Andalucía", "Asturias", "Cataluña", "Aragón", "Castilla", "Extremadura",
         "Baleares", "Mallorca", "Lleida", "Tarragona", "Huelva", "Lorca", "Biescas", "Lisboa", "Ciudad Real", "Atapuerca",
         "Pirineo", "Pirineos", "Teide", "Doñana", "Ebro", "Tajo", "Duero", "Guadalquivir", "Cantábrico", "Picos de Europa", "Mulhacén", "Aneto", "Moncayo",
         "ibérico", "ibérica", "ibéricos", "ibéricas", "Ibérica", "península", "peninsular", "AEMET", "Renfe", "AVE", "DANA", "Protección Civil", "Hacienda",
         "cromo", "cromos", "grifo", "grifos", "gafas", "ordenador", "móvil", "coche", "zumo", "patata", "autobús", "piscina", "plátano", "tarta", "chaqueta", "nevera",
         "frigorífico", "mariquita", "hucha", "bocadillo", "gasolina", "baloncesto", "chuches", "gominola", "folio", "tebeo", "jersey", "Betis", "Atlético", "Real Madrid",
         "aula de Primaria", "curso escolar", "castellano", "Nerja", "Torcal", "Cuenca", "Ordesa", "Maspalomas", "Barbate", "dehesa", "dehesas", "Homo antecessor"]
LEAK_RE = [r"(llam\w*|teléfono|número)[^.?]{0,30}\b112\b", r"\bos\b", r"\bvuestr", r"\b[Vv]osotr"]


def leaks(s):
    t = " " + _plain(s) + " "
    t = re.sub(r"\b(baraja|barajas|cartas) español(a|as)\b", " ", t)
    out = []
    for w in LEAKS:
        if w[:1].isalnum() and w[-1:].isalnum():
            if re.search(r"(?<![\wáéíóúñÁÉÍÓÚÑ])%s(?![\wáéíóúñ])" % re.escape(w), t):
                out.append(w)
        elif w in t:
            out.append(w)
    for r in LEAK_RE:
        if re.search(r, t):
            out.append(r)
    return out


KMIL = ["(p en euros)"]
MONEY_POST = [("15 % de 80.000 = 12</p>", "15 % de 80.000 = 12.000</p>"), ("80.000 − 12</p>", "80.000 − 12.000</p>")]


def fix_item(itm, sci=False):
    if not itm:
        return itm
    itm = dict(itm)
    for k in ("q", "e"):
        for a, b in PRE:
            itm[k] = itm[k].replace(a, b)
    if any(k in itm["q"] for k in KMIL):     # 式の中の p が euros：「miles de pesos」にして数はそのまま
        itm["q"] = itm["q"].replace("(p en euros)", "(p en miles de pesos)")
        for k in ("q", "e"):
            itm[k] = re.sub(r"(\d(?:[\d,]*\d)?|</span>)[ \u00a0]?€", r"\1 mil pesos", itm[k])
        itm["c"] = [re.sub(r"(\d(?:[\d,]*\d)?|</span>)[ \u00a0]?€", r"\1 mil pesos", c) for c in itm["c"]]
    raw = " ".join([itm["q"], itm["e"]] + list(itm["c"]))
    if re.search(r"\bIVA\b", raw) and re.search(r"IVA[^.?]{0,25}\b(4|10)[ \u00a0]?%", raw):
        return None                                                # IVA は 21 %（España の 10 %・4 % は使わない）
    if "€" in raw:
        for k in ("q", "e"):
            itm[k] = re.sub(r"\bcon un billete de (?=\d)", "con ", itm[k])
            if "moneda" in itm[k]:
                itm[k] = re.sub(r"\b([Cc])uántas monedas\b", r"\1uántos billetes", itm[k])
                itm[k] = re.sub(r"\bmonedas de\b", "billetes de", itm[k])
                itm[k] = re.sub(r"\bmonedas\b", "billetes", itm[k])
        itm["c"] = [re.sub(r"\bmonedas\b", "billetes", c) for c in itm["c"]]
    m_ = money_item(itm)
    if not m_:
        m_ = money_mil(itm)
    if not m_:
        return None
    itm = m_
    itm = dict(itm)
    itm["q"], itm["e"] = apply(itm["q"], sci), apply(itm["e"], sci)
    itm["c"] = [apply(c, sci) for c in itm["c"]]
    if leaks(itm["q"] + " " + " ".join(itm["c"]) + " " + itm["e"]):
        return None
    if len({re.sub(r"\s+", " ", c).strip().lower() for c in itm["c"]}) != 4:
        return None
    itm["_ar"] = 1
    return itm
