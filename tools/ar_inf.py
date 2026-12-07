# -*- coding: utf-8 -*-
"""
Argentina / Educación Digital（NAP de Educación Digital, Programación y Robótica, Res. CFE 343/18）。
  country `ar`、subject `educacion-digital`（name「Educación Digital」）、grade `1-ano`〜`4-ano`（secundaria）。
  単元は España の es_i1（1.º・2.º ESO）・es_i3（3.º）・es_i4（4.º）をそのまま学年に対応させ（1-eso → 1-ano …）、
  アルゼンチン式に直す：コードと表の中は人名・都市名だけ、ほかの文は ARR → ar_common.apply（voseo・語・1.000）。
  España の法律・機関の表（DAT・SEG・LEY・RES・RED）は patch() でアルゼンチンのものに差し替え、単元の文は OV で上書き。
  python3 ar_inf.py 2-ano [slug|番号]   seed は 270000 + 1000 × n + 番号
"""
import re
import sys
from sci_common import Unit
from ws_common import write_unit
import es_sci
import es_inf
import ar_common as A
import es_i1
import es_i3
import es_i4

UPDATED = "2026-12-07"
URL = "https://siteal.iiep.unesco.org/sites/default/files/sit_accion_files/nap_educacion_digital_programacion_y_robotica.pdf"
GR = {"1-ano": (1, "1-eso", "1.er año", "ciclo básico"), "2-ano": (2, "2-eso", "2.º año", "ciclo básico"), "3-ano": (3, "3-eso", "3.er año", "ciclo básico"), "4-ano": (4, "4-eso", "4.º año", "ciclo orientado")}
MOD = {"1-eso": es_i1, "2-eso": es_i1, "3-eso": es_i3, "4-eso": es_i4}
DOM = {"A": "Resolución de problemas", "B": "Comunicación y producción digital", "C": "Pensamiento computacional, programación y robótica",
       "D": "Entornos digitales de aprendizaje", "E": "Tecnología y sustentabilidad",
       "DA": "Dispositivos, redes e internet", "DB": "Entornos digitales de aprendizaje", "DC": "Seguridad y bienestar digital", "DD": "Ciudadanía digital crítica"}
SLUG = {"redes-de-ordenadores": "redes-de-computadoras"}

NAMES = [("Lucía", "Valentina"), ("Martina", "Catalina"), ("Hugo", "Thiago"), ("Pablo", "Joaquín"), ("Julia", "Lola"), ("Sevilla", "Rosario"), ("Madrid", "Córdoba"),
         ("Valencia", "Mendoza"), ("Barcelona", "Salta"), ("Bilbao", "Neuquén"), ("Málaga", "La Plata")]
ARR = [
    ("si el ordenador se estropea", "si la computadora se rompe"), ("un único ordenador muy grande", "una única computadora muy grande"), ("varios ordenadores", "varias computadoras"),
    ("todos los ordenadores", "todas las computadoras"), ("u ordenadores distintos", "o computadoras distintas"), ("ordenadores distintos", "computadoras distintas"),
    ("ordenadores conectados", "computadoras conectadas"), ("los ordenadores viejos", "las computadoras viejas"), ("deja el ordenador seguro", "deja la computadora segura"),
    ("ordenadores públicos", "computadoras públicas"), ("Un ordenador", "Una computadora"), ("un ordenador", "una computadora"), ("El ordenador", "La computadora"),
    ("el ordenador", "la computadora"), ("del ordenador", "de la computadora"), ("al ordenador", "a la computadora"), ("Los ordenadores", "Las computadoras"), ("los ordenadores", "las computadoras"),
    ("la <b>administración electrónica</b>", "el <b>gobierno digital</b>"),
    ("Un bulo", "Una noticia falsa"), ("un bulo", "una noticia falsa"), ("Los bulos", "Las noticias falsas"), ("los bulos", "las noticias falsas"), ("bulos", "noticias falsas"),
    ("un <b>bulo</b>", "una <b>noticia falsa</b>"), ("bulo", "noticia falsa"),
    ("los <b>ciberanzuelos</b>", "el <b>clickbait</b>"), ("ciberanzuelos", "clickbait"), ("ciberanzuelo", "clickbait"),
    ("los <b>ultrafalsos</b>", "los <b>deepfakes</b>"), ("ultrafalsos", "deepfakes"), ("ultrafalso", "deepfake"),
    ("vídeos", "videos"), ("vídeo", "video"), ("Vídeo", "Video"), ("pódcast", "podcast"), ("Pódcast", "Podcast"),
    ("se estropea", "se rompe"), ("estropeado", "roto"), ("estropear", "romper"),
    ("una casa o un instituto", "una casa o una escuela"), ("en los institutos", "en las escuelas"), ("al alumnado", "a los estudiantes"), ("el alumnado", "los estudiantes"), ("el instituto", "la escuela"), ("del instituto", "de la escuela"),
    ("lengua de signos", "lengua de señas argentina"), ("pulsador", "pulsador"), ("En un pendrive", "En un pendrive"), ("acordad las responsabilidades", "acuerden las responsabilidades"),
    ("Policía Nacional o Guardia Civil", "la Policía o la Fiscalía especializada en cibercrimen"), ("la administración electrónica", "el gobierno digital"), ("administración electrónica", "gobierno digital"),
    ("las administraciones", "los organismos públicos"), ("del municipio y de la comunidad autónoma", "del municipio y de la provincia"), ("La renta y el lugar donde se vive", "Los ingresos familiares y el lugar donde se vive"),
    ("el tablero de un tres en raya", "el tablero de un ta-te-ti"), ("tres en raya", "ta-te-ti"),
    ("en español", "en castellano"), ("Zaragoza", "Tucumán"),
]
# voseo: ar_common._vos は 3 人称の文（«reduce», «Simplifica»）まで変えるので使わず、この表で直す
VOS = [
    ("Escríbelo una vez, úsalo muchas", "Escribilo una vez, usalo muchas"), ("Lee el mensaje de error, sigue las variables", "Leé el mensaje de error, seguí las variables"),
    ("línea a línea y prueba con datos", "línea a línea y probá con datos"), ("Crea una función y llámala", "Creá una función y llamala"),
    ("Comprueba antes de compartir", "Comprobá antes de compartir"), ("Antes de compartir, comprueba:", "Antes de compartir, comprobá:"),
    ("guarda pruebas, denúncialo y cuéntaselo", "guardá pruebas, denuncialo y contáselo"), ("Compártelo", "Compartilo"), ("compártelo", "compartilo"),
    ("Busca la noticia", "Buscá la noticia"), ("elige el tema, escribe un", "elegí el tema, escribí un"), ("produce, edita y <b>publica</b>. <b>Documenta</b> cómo lo has hecho", "producí, editá y <b>publicá</b>. <b>Documentá</b> cómo lo hiciste"),
    ("respeta los <b>derechos de autor</b>: usa materiales", "respetá los <b>derechos de autor</b>: usá materiales"), ("y cita a sus autores", "y citá a sus autores"),
    ("Ordénala antes o usa la búsqueda", "Ordenala antes o usá la búsqueda"), ("define el problema, monta o simula el circuito, prográmalo, pruébalo", "definí el problema, montá o simulá el circuito, programalo, probalo"),
    ("ajústalo y documéntalo", "ajustalo y documentalo"), ("Pruébalo", "Probalo"),
    ("Piensa antes de dar datos personales: lee lo que pide la aplicación, protege tus contraseñas y desconfía", "Pensá antes de dar datos personales: leé lo que pide la aplicación, protegé tus contraseñas y desconfiá"),
    ("pregúntate", "preguntate"), ("Desconfía", "Desconfiá"), ("las pruebas; desconfía", "las pruebas; desconfiá"),
    ("Conoce a los usuarios, haz prototipos, prueba con personas reales y mejora", "Conocé a los usuarios, hacé prototipos, probá con personas reales y mejorá"),
    ("Observa dónde", "Observá dónde"), ("Haz el botón", "Hacé el botón"), ("Vuelve a probar", "Volvé a probar"), ("Respeta al autor, comprueba el hecho", "Respetá al autor, comprobá el hecho"),
    ("Cita las fuentes y usa las obras con permiso; antes de creer algo, comprueba", "Citá las fuentes y usá las obras con permiso; antes de creer algo, comprobá"),
    ("Valora la", "Valorá la"), ("Cifra SOL", "Cifrá SOL"), ("Para cifrar, avanza; para descifrar, retrocede", "Para cifrar, avanzá; para descifrar, retrocedé"),
    ("si detectas un riesgo, denúncialo", "si detectás un riesgo, denuncialo"),
    ("Usa las redes con respeto, cuida el sueño y la atención y denuncia", "Usá las redes con respeto, cuidá el sueño y la atención y denunciá"),
    ("</b>: piensa antes de publicar", "</b>: pensá antes de publicar"), ("Comunícate", "Comunicate"), ("Bloquea, guarda pruebas y denuncia", "Bloqueá, guardá pruebas y denunciá"),
    ("Comprueba la", "Comprobá la"), ("Comprueba si", "Comprobá si"), ("y cita al autor", "y citá al autor"), ("Lee el texto entero y comprueba", "Leé el texto entero y comprobá"),
    ("Mira al menos", "Mirá al menos"), ("Piensa en cómo", "Pensá en cómo"), ("Usa una lista", "Usá una lista"), ("Usa poco texto", "Usá poco texto"), ("Usa for cuando", "Usá for cuando"),
    ("Haz la traza", "Hacé la traza"), ("Calcula y aplica", "Calculá y aplicá"), ("Calcula en binario", "Calculá en binario"), ("Calcula el XOR", "Calculá el XOR"),
    ("que no has pedido", "que no pediste"), ("Para protegerte", "Para protegerte"),
]
VOS_W = [("puedes", "podés"), ("Puedes", "Podés"), ("eres", "sos"), ("tienes", "tenés"), ("sabes", "sabés"), ("quieres", "querés"), ("necesitas", "necesitás")]


def _vos(s, sci=False):
    for a, b in VOS_W:
        s = re.sub(r"(?<![\wáéíóúñ])%s(?![\wáéíóúñ])" % a, b, s)
    return s


A._vos = _vos
CODE_RE = re.compile(r"(<span class='code'>.*?</span>|<table.*?</table>)", re.S)
AR_LEAKS = ["ordenador", "vídeo", "pódcast", "bulo", "ultrafalso", "ciberanzuelo", "RGPD", "LOPDGDD", "AEPD", "INCIBE", "017", "punto limpio", "España", "Guardia Civil", "Policía Nacional",
            "instituto", "alumnado", "signos", "comunidad autónoma", "Unión Europea", "Ley Orgánica", "LSSI", "14 años", "Reglamento", "estropea"]


def _names(t):
    for a, b in NAMES:
        t = t.replace(a, b)
    return t


def conv(s):
    out = []
    for p in CODE_RE.split(s):
        if CODE_RE.fullmatch(p):
            out.append(_names(p))
            continue
        p = _names(p)
        for a, b in ARR + VOS:
            p = p.replace(a, b)
        p = re.sub(r"\b([Dd])e el\b", r"\1el", re.sub(r"\b([Aa]) el\b", r"\1l", p))
        out.append(A.apply(p))
    return "".join(out)


def leaks(s):
    t = re.sub(r"<[^>]*>", " ", CODE_RE.sub(" ", s))
    bad = [w for w in A.leaks(t) if w not in ("castellano",)]
    bad += [w for w in AR_LEAKS if re.search(r"(?<![\wáéíóúñ])" + re.escape(w.strip()), t)]
    return bad


DROPS = {}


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
            b = leaks(t)
            if b:
                DROPS[tuple(b)] = DROPS.get(tuple(b), 0) + 1
                return None
        return it
    if hasattr(mk, "n"):
        f.n = mk.n
    return f


def patch():
    es_i1.RED[1] = ("noticia falsa", "una información inventada que se difunde como si fuera verdadera")
    es_i1.RES[1] = ("punto verde", "un lugar que recibe pilas y aparatos electrónicos para reciclarlos")
    es_i1.RES_TF[0][1] = "Muchos municipios organizan campañas para juntar aparatos electrónicos y reciclarlos."
    es_i3.DAT[0] = ("dato personal", "una información que identifica a una persona, como el nombre o el número de DNI")
    es_i3.DAT[2] = ("Ley 25.326", "la ley argentina de Protección de los Datos Personales")
    es_i3.DAT_TF[0][0] = "La Ley 25.326 protege los datos personales de las personas en la Argentina."
    es_i4.SEG[8] = ("AAIP", "la Agencia de Acceso a la Información Pública, que controla que se cumpla la ley de datos personales")
    es_i4.SEG[9] = ("UFECI", "la Unidad Fiscal Especializada en Ciberdelincuencia, que investiga los delitos en internet")
    es_i4.SEG_G["dónde pedir ayuda"] = ["canal de denuncia de la plataforma", "Línea 102 (derechos de niñas, niños y adolescentes)", "Fiscalía especializada en ciberdelitos (UFECI)",
                                        "Agencia de Acceso a la Información Pública", "un adulto de confianza"]
    es_i4.SEG_TF[0][1] = "Si se filtran datos personales, se puede hacer una denuncia ante la Agencia de Acceso a la Información Pública."
    es_i4.SEG_TF[0][3] = "Los delitos informáticos se pueden denunciar ante la Policía o la Fiscalía."
    es_i4.COM_G["las respuestas ante comportamientos abusivos"][4] = "denunciarlo ante la Policía o la Fiscalía"
    es_i4.COM_TF[0][2] = "El grooming es delito en la Argentina."
    es_i4.LEY[:] = [("Ley 25.326", "la ley de Protección de los Datos Personales"), ("hábeas data", "la acción judicial para conocer, corregir o borrar los datos que tienen sobre vos"),
                    ("Ley 11.723", "la ley de Propiedad Intelectual, que protege las obras y también los programas de computadora"),
                    ("Ley 26.388", "la ley que incorporó los delitos informáticos al Código Penal"), ("Ley 26.904", "la ley que castiga el grooming"),
                    ("Ley Olimpia", "la Ley 27.736, que reconoce la violencia digital contra las mujeres"),
                    ("neutralidad de la red", "el principio de tratar por igual todos los datos que pasan por la red"),
                    ("titular de los datos", "la persona a la que se refieren los datos personales"), ("consentimiento", "la autorización libre e informada para usar los datos"),
                    ("derecho de supresión", "el derecho a pedir que se borren tus datos personales"), ("licencia de software", "el documento que dice cómo se puede usar y distribuir un programa")]
    es_i4.LEY_G["los derechos del titular de los datos"] = ["saber qué datos tiene la empresa", "rectificar los datos erróneos", "actualizar los datos viejos", "pedir que se borren los datos", "retirar el consentimiento"]
    es_i4.LEY_TF[0][:] = ["La Ley 25.326 da al titular el derecho a pedir que se borren sus datos.", "Acceder sin permiso al dispositivo de otra persona es delito en la Argentina.",
                          "El grooming, el contacto de un adulto con un menor por internet con fines sexuales, es delito.",
                          "Los programas de computadora están protegidos por la Ley 11.723.", "Usar programas pirateados vulnera los derechos de autor."]
    es_i4.LEY_TF[1][:] = [("En internet no hay leyes.", "La Ley 25.326, la Ley 11.723 y el Código Penal también se aplican en el entorno digital."),
                          ("La ley de datos personales solo se aplica a las empresas extranjeras.", "Se aplica a quien trata datos personales en la Argentina."),
                          ("Descargar y revender un programa de pago está permitido.", "Vulnera los derechos de autor del programa."),
                          ("Difundir la foto de alguien sin permiso nunca tiene consecuencias.", "Puede vulnerar el derecho a la propia imagen y terminar en un juicio.")]


OV = {
    "ciudadania-en-las-redes-sociales": {"faq": [("¿Qué hago si sufro ciberacoso?", "No respondas con insultos, guardá capturas, bloqueá, denunciá en la plataforma y contáselo a un adulto de confianza. También podés llamar a la Línea 102, que protege los derechos de niñas, niños y adolescentes."),
                                                 ("¿Cómo se sale de la burbuja de filtros?", "Siguiendo fuentes variadas y buscando opiniones distintas, siempre con respeto.")]},
    "datos-personales-y-seguridad": {
        "what": "datos personales y sensibles, Ley 25.326 y consentimiento, condiciones de uso y políticas de privacidad, phishing, contraseñas seguras y verificación en dos pasos",
        "think": ["Los <b>datos personales</b> te identifican: nombre, DNI, dirección, fotos. La <b>Ley 25.326</b> de Protección de los Datos Personales exige <b>consentimiento</b> y explica cómo pueden usarse.",
                  "Las <b>condiciones de uso</b> y la <b>política de privacidad</b> dicen qué datos recoge una aplicación y qué hace con ellos.",
                  "Para protegerte: <b>contraseñas largas</b> y distintas, <b>verificación en dos pasos</b> y cuidado con el <b>phishing</b>, mensajes falsos que piden datos."],
        "faq": [("¿Qué es la Ley 25.326?", "Es la ley argentina de Protección de los Datos Personales. Te da derecho a saber qué datos tienen sobre vos, a corregirlos, actualizarlos y pedir que se borren. La controla la Agencia de Acceso a la Información Pública (AAIP)."),
                ("¿Qué hago si caigo en un phishing?", "Cambiá las contraseñas enseguida, avisá a un adulto y al servicio afectado y activá la verificación en dos pasos. Si te robaron dinero, avisá al banco y hacé la denuncia.")]},
    "autoria-y-calidad-de-la-informacion": {"faq": [("¿Qué es el dominio público?", "Son las obras cuyos derechos ya vencieron y que se pueden usar libremente. En la Argentina, en general, 70 años después de la muerte del autor."),
                                                    ("¿Qué es la desinformación?", "Es información falsa o engañosa difundida a propósito, para confundir o perjudicar.")]},
    "seguridad-y-privacidad": {
        "what": "confidencialidad, integridad y disponibilidad, autenticación y autorización, cifrado, contraseñas, filtraciones de datos, deepfakes, canales de denuncia y dónde pedir ayuda",
        "think": ["Los pilares de la seguridad son la <b>confidencialidad</b> (solo lee quien puede), la <b>integridad</b> (nada se cambió) y la <b>disponibilidad</b> (el sistema funciona).",
                  "La <b>autenticación</b> comprueba quién sos; la <b>autorización</b> decide qué podés hacer. El <b>cifrado</b> y las <b>contraseñas seguras</b> protegen los datos.",
                  "Las tecnologías nuevas traen riesgos nuevos, como los deepfakes. Para pedir ayuda: los canales de las plataformas, la <b>Policía</b> o la <b>Fiscalía</b> y la <b>Agencia de Acceso a la Información Pública</b>."],
        "faq": [("¿Qué hago si se filtran mis datos?", "Cambiá las contraseñas, activá la verificación en dos pasos, revisá tus cuentas y pedile a la empresa que te explique qué datos se vieron afectados. También podés reclamar ante la AAIP."),
                ("¿Cómo se reconoce un deepfake?", "Desconfiá de los videos raros, con voz o cara artificiales, y comprobalos en fuentes confiables.")]},
    "derechos-digitales-y-legislacion": {
        "std": "Aplicar las leyes de protección de datos, de propiedad intelectual y de delitos informáticos a la propia conducta y a la creación y el uso de contenidos.",
        "what": "Ley 25.326 de datos personales y hábeas data, derechos del titular, Ley 11.723 de propiedad intelectual, delitos informáticos, grooming, Ley Olimpia y licencias",
        "kb": "La ley también vale en internet", "ks": "Las leyes argentinas protegen los datos personales, las obras y a las personas en el entorno digital.",
        "think": ["La <b>Ley 25.326</b> protege los datos personales y da derechos al <b>titular</b>: acceder, rectificar, actualizar y pedir que se borren. El <b>hábeas data</b> es la acción judicial para hacerlos valer.",
                  "El Código Penal castiga los <b>delitos informáticos</b> (Ley 26.388) y el <b>grooming</b> (Ley 26.904). La <b>Ley Olimpia</b> reconoce la violencia digital contra las mujeres.",
                  "Las obras y los programas de computadora están protegidos por la <b>Ley 11.723</b> de Propiedad Intelectual."],
        "ex": [("Una aplicación junta la ubicación sin avisar. ¿Qué ley se ocupa de esto?", ["La ubicación es un dato personal.", "Usarla exige informar y pedir consentimiento."], "la Ley 25.326 de Protección de los Datos Personales")],
        "faq": [("¿Qué es la neutralidad de la red?", "Es el principio de que los proveedores de internet deben tratar por igual todos los datos, sin favorecer ni bloquear servicios. En la Argentina la reconoce la Ley 27.078, Argentina Digital."),
                ("¿Qué derechos tiene el titular de los datos?", "Saber qué datos se tratan, corregirlos, actualizarlos, pedir que se borren y retirar el consentimiento. Si no le responden, puede reclamar ante la AAIP o iniciar un hábeas data.")]},
    "redes-de-ordenadores": {"title": "Redes de computadoras", "short": "Redes de computadoras"},
}


def build(grade, u, sort):
    n, eg, gname, ciclo = GR[grade]
    slug = u["slug"]
    u = dict(u)
    u.update(OV.get(slug, {}))
    U_ = Unit(270000 + 1000 * n + sort)
    spec = [(t, [(wrap(m), k) for m, k in parts]) for t, parts in u["sets"](es_inf.K(U_.R))]
    sets = U_.sets(spec)
    for s in sets:
        s["title"] = conv(es_inf.esc(s["title"]))
        for x in s["items"]:
            for t in [x["q"], x["e"]] + x["c"]:
                es_inf.ok_text(t, slug)
    c = lambda t: conv(es_inf.esc(t))
    ex = [es_sci.example(c(q), [c(t) for t in st], c(a)) for q, st, a in u["ex"]]
    body = es_sci.lesson([c(t) for t in u["think"]], ex, [(c(a), c(b)) for a, b in u["mist"]])
    fq = [(c(q), c(a)) for q, a in u["faq"]]
    title, short, kb, ks, std, what = (c(x) for x in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]))
    bad = []
    for s in (title, short, kb, ks, std, what, body) + tuple(a + b for a, b in fq) + tuple(s["title"] for s in sets):
        es_inf.ok_text(s, slug)
        if leaks(s):
            bad.append((leaks(s), re.sub(r"<[^>]*>", " ", s)[:160]))
    assert not bad, (slug, bad)
    assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (slug, len(title), len(kb), len(ks))
    domain = DOM[u["dom"]]
    write_unit("ar", "educacion-digital", grade, {
        "slug": SLUG.get(slug, slug), "title": title, "seo_title": "%s – Educación Digital %s: fichas con respuestas" % (short, gname), "short_title": short, "domain": domain,
        "standard_code": "NAP Educación Digital, Programación y Robótica · secundaria, %s · %s" % (ciclo, domain), "standard_url": URL,
        "standard_text": std + " (síntesis de los NAP de Educación Digital, Programación y Robótica, Res. CFE 343/18, educación secundaria, %s)" % ciclo,
        "meta_desc": "%s en Educación Digital de %s (secundaria, NAP): %s. 100 ejercicios que se corrigen al momento, con explicaciones, y una ficha para imprimir con respuestas." % (short, gname, what),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    patch()
    eg = GR[grade][1]
    for i, u in enumerate(MOD[eg].UNITS(eg)):
        if only and u["slug"] not in only and SLUG.get(u["slug"]) not in only and str(i + 1) not in only:
            continue
        try:
            build(grade, u, i + 1)
            print("wrote", grade, SLUG.get(u["slug"], u["slug"]))
        except AssertionError as e:
            print("FAIL", grade, u["slug"], str(e)[:1500])
    for k, v in sorted(DROPS.items(), key=lambda x: -x[1])[:15]:
        print("drop", v, k)


if __name__ == "__main__":
    import ar_inf
    ar_inf.main()
