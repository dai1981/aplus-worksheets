# -*- coding: utf-8 -*-
"""
Argentina / Lengua（NAP de Lengua: primaria primer y segundo ciclo, secundaria ciclo básico y Lengua y Literatura ciclo orientado）。country `ar`、subject `lengua`（name「Lengua」）。
  1〜6-grado・1〜6-ano。単元は España の Lengua（es_ll*）の単元を使う（mx_len と同じやり方）。España だけの単元は使わない。
  voseo：L.conj の 2.ª persona del singular の presente は vos（cantás, tenés, sos）、PERS[1] = vos、imperativo vos（cantá, tené）。vosotros は使わない（ustedes）。
  España の語が残る問題は落とす（語は置き換えない）。置き換えるのは都市名・tarta → torta・本文の PATCH と命令形の voseo（Completa → Completá）だけ。
  python3 ar_len.py [grado [slug|número …]]（引数なしは学年ごとに別のプロセスで全部）  seed は 188000 + 100 × n + número（足りないときは +7 ずつ）
"""
import re
import sys
import es_len_lex as L

_conj = L.conj
VOS = set()
for _v in sorted(set(L.REG) | set(L.IRR)):
    for _t in L.TIEMPOS_S + L.TIEMPOS_C:
        try:
            _f = _conj(_v, _t, 4)
        except Exception:
            _f = None
        if _f:
            VOS.add(_f.split(" ")[0])
            VOS.add(_f)


VOS.update(_v[:-1] + "d" for _v in sorted(set(L.REG) | set(L.IRR)) if len(_v) > 3)


VOS_IRR = {"ser": "sos", "ir": "vas", "haber": "has", "ver": "ves", "dar": "das"}
IMP_IRR = {"ir": "andá", "ser": "sé", "haber": "habé"}


def vos_pres(v):
    if v in VOS_IRR:
        return VOS_IRR[v]
    if v.endswith("ír"):
        return v[:-2] + "ís"
    return v[:-2] + {"ar": "ás", "er": "és", "ir": "ís"}[v[-2:]]


def vos_imp(v):
    if v in IMP_IRR:
        return IMP_IRR[v]
    if v.endswith("ír"):
        return v[:-2] + "í"
    return v[:-2] + {"ar": "á", "er": "é", "ir": "í"}[v[-2:]]


VOSP = {vos_pres(_v) for _v in sorted(set(L.REG) | set(L.IRR))} | {vos_imp(_v) for _v in sorted(set(L.REG) | set(L.IRR))}
VOS -= VOSP
VOS_ALL = VOS | {_conj(_v, "presente", 4) for _v in sorted(set(L.REG) | set(L.IRR))}


def _mxconj(v, t, p):
    if p == 4:
        return None
    if p == 1 and t == "presente":
        return vos_pres(v)
    return _conj(v, t, p)


L.conj = _mxconj
L.PERS[1] = "vos"
L.PERS[4] = "ustedes"

import es_len_gen as G  # noqa: E402
G.L.conj = _mxconj
import es_ll5  # noqa: E402
es_ll5.L.conj = _mxconj
es_ll5._imper = lambda v, p: vos_imp(v) if p == 1 else _conj(v, "presente de subjuntivo", 5)


def _imper_fill(R):
    v = R.choice(es_ll5.VM)
    p = R.choice([1, 5])
    a = es_ll5._imper(v, p)
    wr = [es_ll5._imper(v, 6 - p), _mxconj(v, "presente", p), v, _conj(v, "presente de subjuntivo", 1 if p == 5 else 5), _conj(v, "presente", 2)]
    wr = [x for x in dict.fromkeys(wr) if x and x != a]
    who = "vos" if p == 1 else "ustedes"
    return es_ll5.it("Completa la orden dirigida a %s con el verbo %s: ¡___ ahora!" % (who, es_ll5.gq(v)), a.capitalize(), [x.capitalize() for x in wr[:3]],
                     "El imperativo de %s para %s es %s." % (es_ll5.gq(v), "vos" if p == 1 else "ustedes", es_ll5.gq(a)))


es_ll5.imper_fill = _imper_fill
es_ll5.SUJ[:] = [("vos", 1), ("ustedes", 5), ("Lucía", 2), ("mis primos", 5), ("nosotros", 3)]

import es_ll1, es_ll11  # noqa: E402,F401

EXACT = {"Mi mamá hace una tarta.": "Mi mamá hace una torta.", "una tarta dulce": "una torta dulce", "la tarta": "la torta",
         "La tarta fue hecha por mi abuela.": "La torta fue hecha por mi abuela.", "Mi abuela hizo la tarta.": "Mi abuela hizo la torta.",
         "Se comió toda la tarta.": "Se comió toda la torta."}


def _swap(o):
    if isinstance(o, str):
        return EXACT.get(o, o)
    if isinstance(o, tuple):
        t = tuple(_swap(x) for x in o)
        return t
    if isinstance(o, list):
        o[:] = [_swap(x) for x in o]
    return o


for _m in (es_ll1, es_ll5, es_ll11):
    for _k, _v in list(vars(_m).items()):
        if _k.isupper() and isinstance(_v, list):
            _swap(_v)

from sci_common import Unit  # noqa: E402
from ws_common import write_unit  # noqa: E402
import es_len  # noqa: E402
import es_sci  # noqa: E402
import ar_common as A  # noqa: E402

UPDATED = "2026-12-14"
NAP = {1: "https://www.educ.ar/recursos/132575/nap-educacion-primaria-primer-ciclo", 2: "https://www.educ.ar/recursos/132576/nap-educacion-primaria-segundo-ciclo",
       3: "https://www.educ.ar/recursos/110569/nap-lengua-educacion-secundaria-ciclo-basico", 4: "https://www.educ.ar/recursos/132581/nap-lengua-y-literatura-educacion-secundaria-ciclo-orientado"}
CICLO = {1: "primer ciclo de la educación primaria", 2: "segundo ciclo de la educación primaria", 3: "ciclo básico de la educación secundaria", 4: "ciclo orientado de la educación secundaria"}

GRADES = [
    ("1-grado", 1, "1.er grado", [("1-primaria", s) for s in ("el-abecedario", "las-silabas", "mayusculas-y-punto", "el-nombre-y-el-articulo", "singular-y-plural", "la-oracion", "comprension-lectora")]),
    ("2-grado", 2, "2.º grado", [("2-primaria", s) for s in ("el-orden-alfabetico", "masculino-y-femenino", "el-adjetivo", "el-verbo", "c-qu-g-gu", "la-r-y-la-rr", "sinonimos-y-antonimos", "comprension-lectora")]),
    ("3-grado", 3, "3.er grado", [("3-primaria", s) for s in ("el-sustantivo", "el-adjetivo-y-sus-grados", "los-determinantes", "los-pronombres-personales", "el-verbo-persona-numero-y-tiempo",
                                                            "la-silaba-tonica", "la-b-y-la-v", "tipos-de-oraciones", "prefijos-y-sufijos")]),
    ("4-grado", 4, "4.º grado", [("4-primaria", s) for s in ("sujeto-y-predicado", "tiempos-simples-y-compuestos", "reglas-de-acentuacion", "la-g-y-la-j", "la-h", "adverbios-y-preposiciones",
                                                           "palabras-derivadas-y-compuestas", "el-cuento-y-la-narracion")]),
    ("5-grado", 5, "5.º grado", [("5-primaria", s) for s in ("los-modos-verbales", "los-verbos-irregulares", "diptongo-e-hiato", "la-tilde-diacritica", "la-ll-y-la-y", "los-signos-de-puntuacion",
                                                           "palabras-homofonas", "el-poema-verso-estrofa-y-rima", "los-generos-literarios")]),
    ("6-grado", 6, "6.º grado", [("6-primaria", s) for s in ("los-complementos-del-verbo", "oraciones-copulativas-y-predicativas", "voz-activa-y-pasiva", "las-conjunciones",
                                                           "porque-por-que-porque-y-por-que", "los-recursos-literarios", "los-tipos-de-textos")]),
    ("1-ano", 7, "1.er año", [("1-eso", s) for s in ("las-categorias-gramaticales", "el-sintagma", "formas-no-personales-del-verbo", "el-sujeto-y-sus-tipos", "la-acentuacion",
                                                       "la-formacion-de-palabras", "la-comunicacion-y-las-funciones-del-lenguaje", "las-figuras-literarias")]),
    ("2-ano", 8, "2.º año", [("2-eso", s) for s in ("los-complementos-del-verbo", "oraciones-impersonales-y-pasivas-reflejas", "clasificacion-de-la-oracion-simple", "la-metrica",
                                                      "relaciones-semanticas", "la-tilde-en-casos-especiales", "el-texto-argumentativo", "los-subgeneros-literarios")]),
    ("3-ano", 9, "3.er año", [("3-eso", s) for s in ("las-oraciones-coordinadas", "yuxtaposicion-coordinacion-y-subordinacion", "las-perifrasis-verbales", "la-cohesion-y-los-marcadores")] +
     [("4-eso", "las-subordinadas-sustantivas"), ("4-eso", "las-subordinadas-de-relativo")]),
    ("4-ano", 10, "4.º año", [("4-eso", "las-subordinadas-adverbiales"), ("4-eso", "los-textos-periodisticos"), ("1-bachillerato", "las-propiedades-del-texto"),
                              ("1-bachillerato", "las-formas-del-discurso"), ("1-bachillerato", "la-oracion-compuesta")]),
    ("5-ano", 11, "5.º año", [("1-bachillerato", "los-valores-de-se"), ("1-bachillerato", "los-valores-de-que"), ("2-bachillerato", "las-funciones-de-las-proposiciones"),
                              ("2-bachillerato", "el-significado-y-el-lexico")]),
    ("6-ano", 12, "6.º año", [("2-bachillerato", s) for s in ("el-comentario-de-texto", "los-textos-academicos-y-la-argumentacion", "la-literatura-hispanoamericana")]),
]
BYSLUG = {g[0]: g for g in GRADES}
DOM = {"G": "Reflexión sobre la lengua: gramática", "O": "Reflexión sobre la lengua: ortografía", "V": "Reflexión sobre la lengua: vocabulario",
       "L": "Comprensión lectora", "E": "Textos y comunicación", "C": "Literatura", "H": "Diversidad lingüística"}

# España → Argentina en los textos
PATCH = [("las fresas", "las frutillas"), ("Se venden pisos", "Se venden departamentos"), ("Se vende piso", "Se vende departamento"), ("un piso", "un departamento"), ("coger, elegir", "proteger, elegir"),
         ("¡estudia!, ¡estudiad!", "¡estudiá! (vos), ¡estudien! (ustedes)"), ("vosotros", "ustedes"), ("vosotras", "ustedes"), ("Vosotros", "Ustedes"), ("Vosotras", "Ustedes"),
         ("en España e Hispanoamérica", "en la Argentina y en el mundo hispánico"), ("de España", "de la Argentina"), ("en España", "en la Argentina"), ("España", "la Argentina"),
         ("castellano", "español"), ("Castellano", "Español"), ("la PAU", "los exámenes de ingreso a la universidad"), ("PAU", "examen de ingreso"),
         ("Bachillerato", "secundaria"), ("Primaria", "primaria"), ("ESO", "secundaria")]
IMPV = {"Señala": "Señalá", "Completa": "Completá", "Busca": "Buscá", "Lee": "Leé", "Indica": "Indicá", "Clasifica": "Clasificá", "Identifica": "Identificá", "Elige": "Elegí",
        "Analiza": "Analizá", "Escribe": "Escribí", "Separa": "Separá", "Pasa": "Pasá", "Transforma": "Transformá", "Ordena": "Ordená", "Observa": "Observá", "Recuerda": "Recordá",
        "Fíjate": "Fijate", "Piensa": "Pensá", "Mira": "Mirá", "Subraya": "Subrayá", "Cambia": "Cambiá", "Sustituye": "Reemplazá", "Compara": "Compará", "Relaciona": "Relacioná",
        "Une": "Uní", "Pregúntate": "Preguntate", "Cuenta las": "Contá las", "Escucha": "Escuchá", "Corrige": "Corregí", "Forma": "Formá", "Añade": "Agregá", "Quita": "Sacá"}
_IMPV = re.compile(r"^(\s*(?:<[^>]*>\s*)*)(%s)(?![\wáéíóúñ])" % "|".join(sorted(map(re.escape, IMPV), key=len, reverse=True)))


def imp(s):
    """el imperativo al comienzo del enunciado o del párrafo → voseo"""
    return _IMPV.sub(lambda m: m.group(1) + IMPV[m.group(2)], s)


def nums(s):
    return "".join(t if t.startswith("<") else A._nums(t) for t in re.split(r"(<[^>]*>)", s))


VOSRE = re.compile(r"(?<![\wáéíóúñ])(\w+(?:asteis|isteis|áis|éis))(?![\wáéíóúñ])", re.I)


def p(s):
    s = pv(s)
    s = re.sub(r"\bpisos\b", "departamentos", re.sub(r"\bpiso\b", "departamento", s))
    for a, b in PATCH:
        s = s.replace(a, b)
    return s


CITY = [("Madrid", "Buenos Aires"), ("Sevilla", "Córdoba"), ("Toledo", "Salta"), ("Valencia", "Rosario"), ("Bilbao", "Mendoza"), ("Barcelona", "La Plata"),
        ("Murcia", "Tucumán"), ("Cádiz", "Mar del Plata"), ("Lugo", "Neuquén"), ("Galicia", "Misiones"), ("Cataluña", "Santa Fe"), ("Andalucía", "Corrientes"), ("Asturias", "Chubut")]


def pv(s):
    s = s.replace("¡callad!", "¡callen!")
    for a, b in CITY + [(x.lower(), y.lower()) for x, y in CITY]:
        s = re.sub(r"(?<![\wáéíóúñ])" + a + r"(?![\wáéíóúñ])", b, s)
    s = s.replace("en un piso.", "en un departamento.").replace("tarta", "torta")
    for a, b in (("vosotros", "ustedes"), ("vosotras", "ustedes"), ("Vosotros", "Ustedes"), ("Vosotras", "Ustedes")):
        s = s.replace(a, b)
    return s


def vos(t):
    plain = re.sub(r"<[^>]*>", " ", t).lower()
    for w in re.findall(r"[a-záéíóúüñ]+", plain):
        if w in VOS:
            return w
    m = VOSRE.search(plain)
    return m.group(1) if m else None


# palabras de España que no se usan así en la Argentina: el problema se descarta (no se cambia la palabra: en ortografía o sílabas cambiaría la respuesta)
LEN_LEAKS = ["España", "español de España", "euro", "euros", "€", "céntimo", "céntimos", "vosotros", "vosotras", "zumo", "zumos", "ordenador", "ordenadores", "móvil", "móviles",
             "gafas", "patata", "patatas", "melocotón", "melocotones", "gominola", "gominolas", "tarta", "tartas", "nevera", "frigorífico", "bocadillo", "bocadillos",
             "chaval", "chavales", "piso", "pisos", "aparcar", "aparcamiento", "coger", "cogió", "cojo", "recoger", "folio", "folios", "estuche", "tebeo", "chuche", "chuches",
             "autobús", "autobuses", "fresa", "fresas", "camiseta", "camisetas", "falda", "faldas", "judías", "guisantes", "cacahuete", "cacahuetes", "piscina", "piscinas",
             "jersey", "rotulador", "rotuladores", "gasolina", "mariquita", "zapatilla", "zapatillas", "mola", "chulo",
             "LOMLOE", "PAU", "ESO", "Selectividad", "Canarias", "Granada", "Teide", "Doñana", "Pirineos", "Alhambra", "castellano"]
_LL = [re.compile(r"(?<![\wÁÉÍÓÚáéíóúñÑ])" + re.escape(w) + r"(?![\wáéíóúñ])") for w in LEN_LEAKS]


def mtx(s):
    return nums(imp(p(s)))


def bad(t):
    plain = re.sub(r"<[^>]*>", " ", t)
    for r in _LL:
        m = r.search(plain)
        if m:
            return m.group(0)
    for r in (r"\bos\b", r"\bvuestr"):
        if re.search(r, plain):
            return r
    if re.search(r"\b[Uu]stedes\b", plain):
        for w in re.findall(r"[a-záéíóúüñ]+", plain.lower()):
            if w in VOS_ALL:
                return "ustedes+" + w
    return vos(t)


def item(x):
    if x is None:
        return None
    x = dict(x)
    if "None" in x["q"] + " ".join(x["c"]):
        return None
    x["q"], x["e"] = nums(imp(pv(es_sci.esc(x["q"])))), nums(pv(es_sci.esc(x["e"])))
    x["c"] = [nums(pv(es_sci.esc(c))) for c in x["c"]]
    if x["q"].startswith("¿En qué modo está") and x["c"][x["a"]] == "imperativo":
        return None
    if len({c.strip() for c in x["c"]}) < 4:
        return None
    if bad(x["q"] + " " + " ".join(x["c"]) + " " + x["e"]):
        return None
    return x


def wrap(mk):
    def f():
        try:
            return item(mk())
        except (AttributeError, TypeError, ValueError, KeyError, IndexError):
            return None
    return f


def es_unit(eg, slug):
    for u in es_len.units(eg):
        if u["slug"] == slug:
            return u
    raise KeyError((eg, slug))


def check(t, slug):
    es_sci.ok_text(t, slug)
    w = bad(t)
    assert not w, ("leak", slug, w, re.sub(r"<[^>]*>", " ", t)[:200])


def build(gslug, eg, slug, sort):
    _, n, gname, _ = BYSLUG[gslug]
    u = dict(es_unit(eg, slug))
    keep = lambda *ts: not bad(mtx(" ".join(ts)))       # ejemplos y errores con vosotros: fuera
    u["ex"] = [e for e in u["ex"] if keep(e[0], " ".join(e[1]), e[2])] or u["ex"]
    u["mist"] = [m for m in u["mist"] if keep(*m)] or u["mist"]
    u["faq"] = [f for f in u["faq"] if keep(*f)] or u["faq"]
    for k in range(8):
        try:
            U_ = Unit(188000 + 100 * n + sort + 7 * k)
            spec = u["sets"](es_len.KL(U_.R))
            spec = [(t, [(wrap(mk), c) for mk, c in parts]) for t, parts in spec]
            sets = U_.sets(spec)
            break
        except AssertionError:
            if k == 7:
                raise
    for s in sets:
        s["title"] = mtx(es_sci.esc(s["title"]))
        for x in s["items"]:
            for t in [x["q"], x["e"]] + x["c"]:
                es_sci.ok_text(t, slug)
    ex = [es_sci.example(mtx(es_sci.esc(q)), [mtx(es_sci.esc(t)) for t in st], mtx(es_sci.esc(a))) for q, st, a in u["ex"]]
    body = es_len.lesson([mtx(es_sci.esc(t)) for t in u["think"]], ex, [(mtx(es_sci.esc(a)), mtx(es_sci.esc(b))) for a, b in u["mist"]])
    fq = [(mtx(es_sci.esc(q)), mtx(es_sci.esc(a))) for q, a in u["faq"]]
    title, short, kb, ks, std, what = [mtx(es_sci.nbn(u[k])) for k in ("title", "short", "kb", "ks", "std", "what")]
    for t in (title, short, kb, ks, std, what, body) + tuple(a + " " + b for a, b in fq):
        check(t, slug)
    for t in (title, short, kb, ks, what):
        assert "<" not in t, t
    dom = DOM[u["dom"]]
    c = 1 if n <= 3 else 2 if n <= 6 else 3 if n <= 9 else 4
    area = "Lengua" if c <= 3 else "Lengua y Literatura"
    code = "NAP %s, %s · %s" % (area, {1: "primer ciclo", 2: "segundo ciclo", 3: "ciclo básico", 4: "ciclo orientado"}[c], dom)
    tail = " (resumen de los Núcleos de Aprendizajes Prioritarios de %s, %s, Consejo Federal de Educación)" % (area, CICLO[c])
    url = NAP[c]
    seo = "%s – Lengua %s: fichas con respuestas" % (short, gname)
    meta = "%s en Lengua (%s): %s. 100 ejercicios resueltos en línea con explicaciones y una ficha para imprimir con respuestas." % (short, gname, what)
    write_unit("ar", "lengua", gslug, {
        "slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom, "standard_code": code,
        "standard_url": url, "standard_text": std + tail, "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    if len(sys.argv) == 1:                 # todos los grados, cada uno en su proceso (mismo resultado que uno por uno)
        import subprocess
        for g in GRADES:
            subprocess.run([sys.executable, __file__, g[0]], check=True)
        return
    gs = [sys.argv[1]]
    only = sys.argv[2:]
    for g in gs:
        for i, (eg, s) in enumerate(BYSLUG[g][3]):
            if only and s not in only and str(i + 1) not in only:
                continue
            build(g, eg, s, i + 1)
            print("wrote", g, s)


if __name__ == "__main__":
    main()
