# -*- coding: utf-8 -*-
"""
México / Cultura Digital（MCCEMS, recurso sociocognitivo Cultura Digital I・II・III, progresiones de aprendizaje, SEP 2023）。
  country `mx`、subject `cultura-digital`（name「Cultura Digital」）、grade `cultura-digital-1`〜`-3`（bachillerato, 1.er〜3.er semestre）。
  categorías: CI Ciudadanía digital／CC Comunicación y colaboración／PA Pensamiento algorítmico／CR Creatividad digital
  単元は España の es_i1・es_i3・es_i4 の単元（es_inf_gen の問題）をメキシコ式に直して使う（GRADES の表）。
  直し方：コードと表は人名・都市名だけ、ほかの文は MXR（ordenador → computadora、bulo → noticia falsa、DNI → CURP、INCIBE → 088 など）→ mx_common.mx_text。
  España の法律・機関の表（DAT・SEG・LEY・RES）は patch() でメキシコのものに差し替え、単元の文は OV で上書き。
  python3 mx_inf.py cultura-digital-2 [slug|番号]   seed は 260000 + 1000 × n + 番号
"""
import re
import sys
from sci_common import Unit
from ws_common import write_unit
import es_sci
import es_inf
import mx_common as M
import es_i1
import es_i3
import es_i4

UPDATED = "2026-12-07"
NB = " "
URL = "https://educacionmediasuperior.sep.gob.mx/work/models/sems/Resource/13634/1/images/Progresiones%20de%20aprendizaje%20-%20Cultura%20Digital.pdf"
DOM = {"CI": "Ciudadanía digital", "CC": "Comunicación y colaboración", "PA": "Pensamiento algorítmico", "CR": "Creatividad digital"}
GR = {"cultura-digital-1": (1, "Cultura Digital I"), "cultura-digital-2": (2, "Cultura Digital II"), "cultura-digital-3": (3, "Cultura Digital III")}
GRADES = {
    "cultura-digital-1": [("etica-y-sostenibilidad-digital", "CI"), ("ciudadania-en-las-redes-sociales", "CI"), ("datos-personales-y-seguridad", "CI"), ("ciberseguridad-y-malware", "CI"),
                          ("bienestar-digital-y-comunidades-en-linea", "CI"), ("derechos-digitales-y-legislacion", "CI"), ("uso-critico-de-los-medios-digitales", "CC"),
                          ("autoria-y-calidad-de-la-informacion", "CC"), ("proyectos-colaborativos-y-comunicacion-digital", "CC"), ("almacenamiento-y-compresion-de-datos", "CC"),
                          ("como-funciona-internet", "CC"), ("transmision-de-datos-en-paquetes", "CC")],
    "cultura-digital-2": [(s, "PA") for s in ("tipos-de-datos-entradas-y-salidas", "algoritmos-secuencia-seleccion-y-repeticion", "descomposicion-y-generalizacion", "listas-y-diccionarios",
                                              "funciones-y-reutilizacion", "depuracion-de-programas", "grafos", "recursividad", "busqueda-y-ordenacion", "estructuras-de-datos", "arboles-y-grafos")],
    "cultura-digital-3": [("bases-de-datos-y-hojas-de-calculo", "CR"), ("modelizacion-y-simulacion", "CR"), ("robotica", "CR"), ("inteligencia-artificial", "CR"),
                          ("redes-de-ordenadores", "CR"), ("protocolos-de-red", "CR"), ("paralelismo-y-sistemas-distribuidos", "CR"), ("criptografia", "CR"),
                          ("experiencia-de-usuario", "CR"), ("residuos-electronicos-y-creacion-digital", "CR"), ("seguridad-y-privacidad", "CI"),
                          ("tecnologia-digital-y-sociedad", "CI"), ("tecnologias-digitales-y-mundo-laboral", "CI")],
}
SLUG = {"redes-de-ordenadores": "redes-de-computadoras"}

# --------------------------------------------------------------------------- texto
NAMES = [("Lucía", "Ximena"), ("Martina", "Regina"), ("Hugo", "Emiliano"), ("Pablo", "Jorge"), ("Julia", "Fernanda"), ("Sevilla", "Puebla")]
MXR = [  # (España → México), antes de mx_text
    ("si el ordenador se estropea", "si la computadora se descompone"), ("si el aparato se estropea", "si el aparato se descompone"), ("Si el aparato se estropea", "Si el aparato se descompone"),
    ("se estropea o te lo roban", "se descompone o te lo roban"), ("teclado estropeado", "teclado descompuesto"), ("evita estropear piezas", "evita dañar piezas"), ("Simular evita estropear piezas", "Simular evita dañar piezas"),
    ("un único ordenador muy grande", "una única computadora muy grande"), ("varios ordenadores", "varias computadoras"), ("todos los ordenadores", "todas las computadoras"),
    ("u ordenadores distintos", "o computadoras distintas"), ("ordenadores distintos", "computadoras distintas"), ("ordenadores conectados", "computadoras conectadas"),
    ("los ordenadores viejos", "las computadoras viejas"), ("deja el ordenador seguro", "deja la computadora segura"), ("ordenadores públicos", "computadoras públicas"),
    ("Un ordenador", "Una computadora"), ("un ordenador", "una computadora"), ("El ordenador", "La computadora"), ("el ordenador", "la computadora"), ("del ordenador", "de la computadora"),
    ("al ordenador", "a la computadora"), ("ordenadores", "computadoras"), ("ordenador", "computadora"),
    ("Un bulo", "Una noticia falsa"), ("un bulo", "una noticia falsa"), ("Los bulos", "Las noticias falsas"), ("los bulos", "las noticias falsas"), ("bulos", "noticias falsas"), ("un <b>bulo</b>", "una <b>noticia falsa</b>"), ("bulo", "noticia falsa"),
    ("los <b>ciberanzuelos</b>", "el <b>clickbait</b>"), ("ciberanzuelos", "clickbait"), ("ciberanzuelo", "clickbait"), ("los <b>ultrafalsos</b>", "los <b>deepfakes</b>"), ("ultrafalsos", "deepfakes"), ("ultrafalso", "deepfake"),
    ("vídeos", "videos"), ("vídeo", "video"), ("Vídeo", "Video"), ("pódcast", "podcast"), ("Pódcast", "Podcast"),
    ("número del DNI", "CURP"), ("el DNI", "la CURP"), ("DNI", "CURP"),
    ("una casa o un instituto", "una casa o una escuela"), ("en los institutos", "en las escuelas"), ("al alumnado", "a los estudiantes"), ("el instituto", "la escuela"),
    ("intérprete de lengua de signos", "intérprete de lengua de señas mexicana"), ("lengua de signos", "lengua de señas mexicana"), ("cita previa por aplicación", "citas por aplicación"),
    ("el tablero de un tres en raya", "el tablero del juego del gato"), ("pulsador", "botón"), ("En un pendrive", "En una memoria USB"), ("acordad las responsabilidades", "acuerden las responsabilidades"),
    ("llevar las pilas a un punto limpio", "llevar las pilas a un centro de acopio"), ("a un punto limpio o a un punto de recogida de residuos electrónicos", "a un centro de acopio de residuos electrónicos"),
    ("en un punto limpio o en un punto de recogida de residuos electrónicos", "en un centro de acopio de residuos electrónicos"), ("a un punto limpio", "a un centro de acopio"),
    ("al punto limpio", "al centro de acopio"), ("un punto limpio", "un centro de acopio"), ("punto limpio", "centro de acopio"), (" o se devuelven en la tienda", " o a las campañas de reciclaje"),
    ("Policía Nacional o Guardia Civil", "Policía Cibernética"), ("la administración electrónica", "el gobierno digital"), ("administración electrónica", "gobierno digital"), ("las administraciones", "los gobiernos"),
    ("del municipio y de la comunidad autónoma", "del municipio y del estado"), ("La renta y el lugar donde se vive", "El ingreso familiar y el lugar donde se vive"),
    ("CONTAR.SI(A1:A4;", "CONTAR.SI(A1:A4,"), ("en la tienda", "en la tienda"),
]
CODE_RE = re.compile(r"(<span class='code'>.*?</span>|<table.*?</table>)", re.S)
BIN = re.compile(r"(?<![\d.,])[01]{4,}(?![\d.,])")
MX_LEAKS = ["ordenador", "vídeo", "pódcast", "bulo", "ultrafalso", "ciberanzuelo", "DNI", "RGPD", "LOPDGDD", "AEPD", "INCIBE", "017", "punto limpio", "España", "español",
            "Guardia Civil", "Policía Nacional", "instituto", "alumnado", "signos", "pendrive", "comunidad autónoma", "Unión Europea", "Ley Orgánica", "LSSI", "Propiedad Intelectual", "14 años", "Reglamento"]


def _names(t):
    for a, b in NAMES:
        t = t.replace(a, b)
    return t


def conv(s):
    """España → México fuera del código; dentro del código y de las tablas solo los nombres"""
    out = []
    for p in CODE_RE.split(s):
        if CODE_RE.fullmatch(p):
            out.append(_names(p))
            continue
        for a, b in MXR:
            p = p.replace(a, b)
        keep = {}
        if re.search(r"binari|₂|XOR|complemento|bits", s):
            def mask(m):
                k = "%d" % len(keep)
                keep[k] = m.group(0)
                return k
            p = BIN.sub(mask, p)
        p = M.mx_text(p)
        for k, v in keep.items():
            p = p.replace(k, v)
        out.append(p)
    return "".join(out)


def leaks(s):
    t = re.sub(r"<[^>]*>", " ", CODE_RE.sub(" ", s))
    bad = [w for w in M.LEAKS + MX_LEAKS if re.search(r"(?<![\wáéíóúñ])" + re.escape(w.strip()), t)] + [r for r in M.LEAK_RE if re.search(r, t)]
    return bad


def wrap(mk):
    def f():
        it = mk()
        if it is None:
            return None
        it = dict(it)
        it["q"], it["e"] = conv(es_inf.esc(it["q"])), conv(es_inf.esc(it["e"]))
        it["c"] = [conv(es_inf.esc(c)) for c in it["c"]]
        if len({c.strip().lower() for c in it["c"]}) < 4:
            return None
        for t in [it["q"], it["e"]] + it["c"]:
            if leaks(t):
                return None
        return it
    if hasattr(mk, "n"):
        f.n = mk.n
    return f


# --------------------------------------------------------------------------- tablas de México
def patch():
    es_i1.RED[1] = ("noticia falsa", "una información inventada que se difunde como si fuera verdadera")
    es_i1.RES[2] = ("plan de manejo", "el programa de una empresa para recoger y reciclar sus aparatos al final de su vida útil")
    es_i1.RES_TF[0][1] = "Muchos municipios organizan campañas de acopio de aparatos electrónicos para reciclarlos."
    es_i3.DAT[2] = ("ley de protección de datos personales", "la ley mexicana que regula cómo usan las empresas los datos de las personas")
    es_i3.DAT[0] = ("dato personal", "una información que identifica a una persona, como el nombre o la CURP")
    es_i3.DAT_TF[0][0] = "La ley de protección de datos personales obliga a las empresas a pedir tu consentimiento."
    es_i3.DAT_TF[0][1] = "Antes de aceptar el aviso de privacidad, conviene saber qué datos va a recoger la aplicación."
    es_i3.DAT[5] = ("aviso de privacidad", "el texto que explica qué datos recoge un servicio y para qué los usa")
    es_i4.SEG[8] = ("Policía Cibernética", "la unidad de policía que atiende los delitos en internet")
    es_i4.SEG[9] = ("088", "la línea de la Guardia Nacional para denunciar delitos, también los cometidos en internet")
    es_i4.SEG_G["dónde pedir ayuda"] = ["canal de denuncia de la plataforma", "línea 088 de la Guardia Nacional", "Policía Cibernética", "CONDUSEF (fraudes bancarios)", "un adulto de confianza"]
    es_i4.SEG_TF[0][1] = "Una empresa debe avisar a las personas afectadas cuando sus datos personales se filtran."
    es_i4.SEG_TF[0][3] = "La línea 088 de la Guardia Nacional recibe denuncias de delitos en internet."
    es_i4.COM_G["las respuestas ante comportamientos abusivos"][4] = "denunciarlo ante la Policía Cibernética"
    es_i4.COM_TF[0][2] = "El discurso de odio puede ser delito en México."
    es_i4.LEY[:] = [("ley de protección de datos personales", "la Ley Federal de Protección de Datos Personales en Posesión de los Particulares"),
                    ("derechos ARCO", "los derechos de acceso, rectificación, cancelación y oposición sobre tus datos"),
                    ("Ley Federal del Derecho de Autor", "la ley que protege las obras y a sus creadores, también los programas de computadora"),
                    ("aviso de privacidad", "el documento que explica qué datos recoge una empresa y para qué"),
                    ("Ley Olimpia", "las reformas que castigan difundir contenido íntimo sin consentimiento"),
                    ("neutralidad de la red", "el principio de tratar por igual todos los datos que pasan por la red"),
                    ("titular de los datos", "la persona a la que se refieren los datos personales"), ("consentimiento", "la autorización libre e informada para usar los datos"),
                    ("derecho de cancelación", "el derecho a pedir que se borren tus datos personales"), ("licencia de software", "el documento que dice cómo se puede usar y distribuir un programa")]
    es_i4.LEY_G["los derechos del titular de los datos"] = ["ver qué datos tiene la empresa", "corregir los datos erróneos", "pedir que se borren los datos", "pedir que dejen de usar los datos", "retirar el consentimiento"]
    es_i4.LEY_TF[0][:] = ["Los derechos ARCO permiten pedir que se borren tus datos personales.", "Difundir contenido íntimo de otra persona sin su consentimiento es delito en México.",
                          "Las empresas deben tener un aviso de privacidad que explique para qué usan los datos.", "Los programas de computadora están protegidos por la Ley Federal del Derecho de Autor.",
                          "Usar programas pirateados vulnera los derechos de autor."]
    es_i4.LEY_TF[1][:] = [("En internet no hay leyes.", "Las leyes de protección de datos y de derechos de autor y el Código Penal también se aplican en el entorno digital."),
                          ("La ley de protección de datos solo se aplica a las empresas extranjeras.", "Se aplica a las empresas que tratan datos personales en México."),
                          ("Descargar y revender un programa de pago está permitido.", "Vulnera los derechos de autor del programa."),
                          ("Difundir la foto de alguien sin permiso nunca tiene consecuencias.", "Puede vulnerar los derechos de esa persona y acabar en un juicio.")]


OV = {
    "ciudadania-en-las-redes-sociales": {"faq": [("¿Qué hago si sufro ciberacoso?", "No respondas con insultos, guarda capturas, bloquea, denuncia en la plataforma y cuéntaselo a un adulto de confianza. También puedes denunciarlo ante la Policía Cibernética o en el 088."),
                                                 ("¿Cómo se sale de la burbuja de filtros?", "Siguiendo fuentes variadas y buscando opiniones distintas, siempre con respeto.")]},
    "residuos-electronicos-y-creacion-digital": {"faq": [("¿Dónde se llevan los aparatos electrónicos viejos?", "A los centros de acopio y a las campañas de reciclaje de residuos electrónicos que organizan los municipios y algunas tiendas."),
                                                         ("¿Por qué documentar un producto digital?", "Para que otras personas entiendan cómo se hizo y puedan continuar o mejorar el trabajo.")]},
    "datos-personales-y-seguridad": {
        "what": "datos personales y sensibles, ley de protección de datos y consentimiento, avisos de privacidad, phishing, contraseñas seguras y verificación en dos pasos",
        "think": ["Los <b>datos personales</b> te identifican: nombre, CURP, dirección, fotos. La <b>Ley Federal de Protección de Datos Personales en Posesión de los Particulares</b> exige <b>consentimiento</b> y explica cómo pueden usarse.",
                  "Las <b>condiciones de uso</b> y el <b>aviso de privacidad</b> dicen qué datos recoge una aplicación y qué hace con ellos.",
                  "Para protegerte: <b>contraseñas largas</b> y distintas, <b>verificación en dos pasos</b> y cuidado con el <b>phishing</b>, mensajes falsos que piden datos."],
        "faq": [("¿Qué son los derechos ARCO?", "Son tus derechos de Acceso, Rectificación, Cancelación y Oposición: puedes pedir a una empresa ver, corregir o borrar tus datos personales, o que deje de usarlos."),
                ("¿Qué hago si caigo en un phishing?", "Cambia las contraseñas enseguida, avisa a un adulto y al servicio afectado y activa la verificación en dos pasos. Si te robaron dinero, avisa a tu banco y a la Policía Cibernética.")]},
    "autoria-y-calidad-de-la-informacion": {"faq": [("¿Qué es el dominio público?", "Son las obras cuyos derechos ya han caducado y que se pueden usar libremente. En México, en general, 100 años después de la muerte del autor."),
                                                    ("¿Qué es la desinformación?", "Es información falsa o engañosa difundida a propósito, para confundir o perjudicar.")]},
    "seguridad-y-privacidad": {
        "what": "confidencialidad, integridad y disponibilidad, autenticación y autorización, cifrado, contraseñas, filtraciones de datos, deepfakes, canales de denuncia, Policía Cibernética y 088",
        "think": ["Los pilares de la seguridad son la <b>confidencialidad</b> (solo lee quien puede), la <b>integridad</b> (nada se ha cambiado) y la <b>disponibilidad</b> (el sistema funciona).",
                  "La <b>autenticación</b> comprueba quién eres; la <b>autorización</b> decide qué puedes hacer. El <b>cifrado</b> y las <b>contraseñas seguras</b> protegen los datos.",
                  "Las tecnologías nuevas traen riesgos nuevos, como los deepfakes. Para pedir ayuda: los canales de las plataformas, la <b>Policía Cibernética</b> y la línea <b>088</b> de la Guardia Nacional."],
        "faq": [("¿Qué hago si se filtran mis datos?", "Cambia las contraseñas, activa la verificación en dos pasos, vigila tus cuentas y pide a la empresa que te explique qué datos se vieron afectados."),
                ("¿Cómo se reconoce un deepfake?", "Desconfía de los videos extraños, con voz o cara artificiales, y compruébalos en fuentes confiables.")]},
    "bienestar-digital-y-comunidades-en-linea": {},
    "derechos-digitales-y-legislacion": {
        "std": "Aplicar las leyes de protección de datos, de derechos de autor y del entorno digital a la propia conducta y a la creación y el uso de contenidos.",
        "what": "ley de protección de datos personales, derechos ARCO, aviso de privacidad, Ley Federal del Derecho de Autor, Ley Olimpia, delitos informáticos y licencias",
        "kb": "La ley también vale en internet", "ks": "Las leyes mexicanas protegen los datos personales, las obras y a las personas en el entorno digital.",
        "think": ["La <b>Ley Federal de Protección de Datos Personales en Posesión de los Particulares</b> protege tus datos y te da los <b>derechos ARCO</b>: acceso, rectificación, cancelación y oposición.",
                  "Las empresas deben publicar un <b>aviso de privacidad</b> que explique qué datos recogen y para qué. La <b>Ley Olimpia</b> castiga difundir contenido íntimo sin consentimiento.",
                  "Las obras y los programas de computadora están protegidos por la <b>Ley Federal del Derecho de Autor</b>, y el Código Penal castiga los delitos informáticos."],
        "ex": [("Una aplicación recoge la ubicación sin avisar. ¿Qué ley se ocupa de esto?", ["La ubicación es un dato personal.", "La empresa debe informar en su aviso de privacidad y pedir consentimiento."], "la ley de protección de datos personales")],
        "faq": [("¿Qué es la neutralidad de la red?", "Es el principio de que los proveedores de internet deben tratar por igual todos los datos, sin favorecer ni bloquear servicios."),
                ("¿Qué derechos tiene el titular de los datos?", "Los derechos ARCO: ver qué datos se tratan, corregirlos, pedir que se borren y oponerse a su uso. También puede retirar el consentimiento.")]},
    "redes-de-ordenadores": {"title": "Redes de computadoras", "short": "Redes de computadoras",
                             "std": "Conocer los dispositivos, los medios de transmisión, los protocolos y los servicios de las redes de computadoras y configurar una red doméstica."},
}


def units():
    out = {}
    for g, mod in (("1-eso", es_i1), ("2-eso", es_i1), ("3-eso", es_i3), ("4-eso", es_i4)):
        for u in mod.UNITS(g):
            out[u["slug"]] = u
    return out


def build(grade, slug, dom, sort, U0):
    n, gname = GR[grade]
    u = dict(U0[slug])
    u.update(OV.get(slug, {}))
    U_ = Unit(260000 + 1000 * n + sort)
    spec = [(t, [(wrap(m), k) for m, k in parts]) for t, parts in u["sets"](es_inf.K(U_.R))]
    sets = U_.sets(spec)
    for s in sets:
        s["title"] = conv(es_inf.esc(s["title"]))
        for x in s["items"]:
            for t in [x["q"], x["e"]] + x["c"]:
                es_inf.ok_text(t, slug)
    c = lambda t: conv(es_inf.esc(t))
    ex = [es_sci.example(c(q), [c(t) for t in st], c(a)) for q, st, a in u["ex"]]
    body = es_sci.lesson([c(t) for t in u["think"]], ex, [(c(a), c(b)) for a, b in u["mist"]]).replace("Cómo se piensa", "Cómo se piensa")
    fq = [(c(q), c(a)) for q, a in u["faq"]]
    title, short, kb, ks, std, what = (c(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq) + tuple(s["title"] for s in sets):
        es_inf.ok_text(s, slug)
        assert not leaks(s), (slug, leaks(s), re.sub(r"<[^>]*>", " ", s)[:200])
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (slug, len(title), len(kb), len(ks))
    domain = DOM[dom]
    write_unit("mx", "cultura-digital", grade, {
        "slug": SLUG.get(slug, slug), "title": title, "seo_title": "%s – %s (bachillerato): ejercicios con respuestas" % (short, gname), "short_title": short, "domain": domain,
        "standard_code": "MCCEMS · %s · %s" % (gname, domain), "standard_url": URL,
        "standard_text": std + " (síntesis de las progresiones de aprendizaje de %s, categoría «%s», MCCEMS, SEP 2023)" % (gname, domain),
        "meta_desc": "%s en %s (bachillerato, MCCEMS): %s. 100 ejercicios corregidos al momento, con explicaciones, y una hoja para imprimir con respuestas." % (short, gname, what),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    patch()
    U0 = units()
    for i, (slug, dom) in enumerate(GRADES[grade]):
        if only and slug not in only and SLUG.get(slug) not in only and str(i + 1) not in only:
            continue
        build(grade, slug, dom, i + 1, U0)
        print("wrote", grade, SLUG.get(slug, slug))


if __name__ == "__main__":
    import mx_inf
    mx_inf.main()
