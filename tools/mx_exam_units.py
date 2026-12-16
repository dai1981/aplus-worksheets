# -*- coding: utf-8 -*-
"""Unidades del EXANI-II para mx_exam.py: U(slug, dom, title, short, kb, ks, std, what, src[, tab]).
src: [(tipo, curso, slug)]  m = gen_mx_matematicas_<curso>_<slug>, s = es_sci, l = es_len, e = en_mx_<grade>, x = es_exam_own (peso)."""
from es_exam_units import U, s, l, e, x  # noqa: E741


def m(k, *slugs):
    return [("m", k, s_) for s_ in slugs]


B1, B2 = "1-bachillerato", "2-bachillerato"
AR, AL, GT, EP = "Pensamiento aritmético", "Pensamiento algebraico", "Pensamiento geométrico y trigonométrico", "Pensamiento estadístico y probabilístico"

PENSAMIENTO_MATEMATICO = [
    U("fracciones-porcentajes-y-proporcionalidad", AR, "Fracciones, porcentajes y proporcionalidad", "Fracciones y porcentajes",
      "Porcentaje: parte = tasa × total ÷ 100.",
      "Operaciones con fracciones y decimales, jerarquía de operaciones, porcentajes, aumentos y descuentos, proporcionalidad y reparto.",
      "El sustentante resuelve problemas con fracciones, decimales, porcentajes, razones y proporciones.",
      "fracciones, decimales, jerarquía, porcentajes, regla de tres, reparto proporcional",
      m("1s", "operaciones-con-fracciones-y-decimales", "porcentajes", "proporcionalidad") + m("3s", "jerarquia-de-operaciones", "reparto-proporcional") +
      m("2s", "proporcionalidad-directa-e-inversa") + m("pm2", "proporcionalidad-y-porcentajes")),
    U("numeros-reales-potencias-y-divisibilidad", AR, "Números reales, potencias y divisibilidad", "Números reales",
      "aᵐ · aⁿ = aᵐ⁺ⁿ y (aᵐ)ⁿ = aᵐⁿ.",
      "Números con signo, potencias y raíces, notación científica, números primos, MCD y mcm, números racionales e irracionales.",
      "El sustentante opera con números reales, potencias y raíces y resuelve problemas de divisibilidad.",
      "números con signo, potencias, raíces, notación científica, primos, MCD, mcm",
      m("1s", "operaciones-con-numeros-con-signo") + m("2s", "potencias-y-raiz-cuadrada", "notacion-cientifica") +
      m("pm2", "numeros-reales", "divisibilidad-y-numeros-primos", "mcd-y-mcm")),
    U("expresiones-algebraicas", AL, "Expresiones algebraicas y productos notables", "Expresiones algebraicas",
      "(a + b)² = a² + 2ab + b².",
      "Lenguaje algebraico, operaciones con polinomios, productos notables y factorización.",
      "El sustentante traduce enunciados al lenguaje algebraico, opera con polinomios y factoriza expresiones.",
      "lenguaje algebraico, polinomios, productos notables, factorización",
      m("1s", "lenguaje-algebraico") + m("2s", "operaciones-con-polinomios") + m("3s", "productos-notables-y-factorizacion") +
      m("pm2", "lenguaje-algebraico-y-productos-notables", "lenguaje-natural-y-lenguaje-matematico")),
    U("ecuaciones-lineales-y-sistemas", AL, "Ecuaciones lineales, sistemas y desigualdades", "Ecuaciones lineales",
      "Lo que haces de un lado del igual, hazlo del otro.",
      "Ecuaciones de primer grado, problemas con ecuaciones, sistemas de dos y tres ecuaciones lineales y desigualdades.",
      "El sustentante plantea y resuelve ecuaciones lineales, sistemas de ecuaciones y desigualdades.",
      "ecuaciones lineales, problemas, sistemas 2 × 2 y 3 × 3, desigualdades",
      m("1s", "ecuaciones-lineales", "problemas-con-ecuaciones") + m("2s", "sistemas-de-ecuaciones", "desigualdades") +
      m("pm2", "sistemas-de-ecuaciones-lineales", "modelacion-algebraica")),
    U("ecuaciones-cuadraticas-y-funciones", AL, "Ecuaciones cuadráticas y funciones", "Cuadráticas y funciones",
      "x = (−b ± √(b² − 4ac)) ÷ 2a.",
      "Ecuaciones cuadráticas y sus problemas, funciones lineales, cuadráticas y polinomiales, variación y lectura de gráficas.",
      "El sustentante resuelve ecuaciones cuadráticas y reconoce las propiedades de funciones lineales y cuadráticas.",
      "ecuaciones cuadráticas, fórmula general, funciones lineales y cuadráticas, gráficas",
      m("3s", "ecuaciones-cuadraticas", "problemas-con-ecuaciones-cuadraticas", "variacion-lineal-cuadratica-e-inversa", "interpretacion-de-graficas") +
      m("2s", "funciones-lineales") + m("pm2", "funciones-lineales-cuadraticas-y-polinomiales")),
    U("sucesiones-y-patrones", AL, "Sucesiones y patrones", "Sucesiones",
      "Aritmética: aₙ = a₁ + (n − 1) d.",
      "Sucesiones aritméticas y cuadráticas, término general, patrones numéricos y figurativos, sucesiones y series.",
      "El sustentante encuentra la regla de una sucesión y calcula términos y sumas.",
      "sucesiones aritméticas, cuadráticas, término general, series",
      m("1s", "sucesiones-aritmeticas") + m("3s", "sucesiones-cuadraticas") + m("ts2", "sucesiones-y-series")),
    U("angulos-areas-y-volumenes", GT, "Ángulos, áreas y volúmenes", "Áreas y volúmenes",
      "Prisma o cilindro: V = área de la base × altura.",
      "Ángulos, triángulos y cuadriláteros, polígonos, perímetros y áreas, círculo y volumen de prismas, pirámides, cilindros, conos y esferas.",
      "El sustentante calcula ángulos, perímetros, áreas y volúmenes de figuras y cuerpos geométricos.",
      "ángulos, triángulos, polígonos, áreas, círculo, volúmenes",
      m("2s", "angulos-entre-rectas", "triangulos-y-cuadrilateros") + m("1s", "perimetro-y-area-del-circulo") +
      m("3s", "perimetro-y-area-de-figuras-compuestas", "volumen-de-prismas-piramides-y-cilindros", "esfera-cono-y-cilindro") + m("pm2", "areas")),
    U("semejanza-pitagoras-y-trigonometria", GT, "Semejanza, Pitágoras y trigonometría", "Pitágoras y trigonometría",
      "c² = a² + b²; sen A = opuesto ÷ hipotenusa.",
      "Congruencia y semejanza de triángulos, teorema de Pitágoras, razones trigonométricas y leyes de senos y cosenos.",
      "El sustentante usa la semejanza, el teorema de Pitágoras y la trigonometría para calcular lados y ángulos.",
      "semejanza, Pitágoras, seno, coseno, tangente, leyes de senos y cosenos",
      m("3s", "congruencia-y-semejanza-de-triangulos", "teorema-de-pitagoras", "razones-trigonometricas") +
      m("pm2", "pitagoras-congruencia-y-semejanza") + m("ts1", "geometria-y-razones-trigonometricas", "leyes-de-senos-y-cosenos")),
    U("geometria-analitica", GT, "Geometría analítica", "Geometría analítica",
      "Pendiente: m = (y₂ − y₁) ÷ (x₂ − x₁).",
      "Distancia y punto medio, pendiente y ecuación de la recta, rectas paralelas y perpendiculares, circunferencia y parábola.",
      "El sustentante escribe e interpreta ecuaciones de rectas, circunferencias y parábolas en el plano cartesiano.",
      "distancia, punto medio, pendiente, recta, circunferencia, parábola",
      m("pm2", "geometria-analitica") + m("ts1", "rectas-y-sistemas-de-ecuaciones", "circunferencia", "parabola")),
    U("estadistica", EP, "Estadística descriptiva", "Estadística",
      "Media: suma de los datos ÷ número de datos.",
      "Tablas y gráficas, histogramas, media, mediana, moda, rango, varianza y desviación estándar, correlación.",
      "El sustentante organiza e interpreta datos y calcula medidas de tendencia central y de dispersión.",
      "tablas, gráficas, media, mediana, moda, dispersión, correlación",
      m("2s", "media-mediana-moda-y-rango", "histogramas-y-graficas-de-linea") + m("3s", "medidas-de-dispersion") +
      m("pm1", "medidas-de-tendencia-central-y-dispersion", "graficas-estadisticas", "correlacion-y-recta-de-ajuste")),
    U("probabilidad-y-conteo", EP, "Probabilidad y técnicas de conteo", "Probabilidad y conteo",
      "P(A) = casos favorables ÷ casos posibles.",
      "Principio multiplicativo, permutaciones y combinaciones, probabilidad clásica y frecuencial, eventos independientes y probabilidad condicional.",
      "El sustentante cuenta los casos posibles y calcula probabilidades de eventos simples, compuestos y condicionales.",
      "conteo, permutaciones, combinaciones, probabilidad, eventos independientes, condicional",
      m("pm1", "tecnicas-de-conteo", "probabilidad-teorica", "probabilidad-condicional-y-teorema-de-bayes", "probabilidad-frecuencial") +
      m("2s", "probabilidad-de-eventos") + m("3s", "eventos-independientes-y-juegos-justos")),
]

CA = "Cálculo diferencial", "Cálculo integral"

CALCULO = [
    U("funciones-y-limites", CA[0], "Funciones, límites y continuidad", "Límites y continuidad",
      "0/0: factoriza y simplifica antes de sustituir.",
      "Dominio y gráficas de funciones, límites laterales y al infinito, indeterminaciones, asíntotas y continuidad.",
      "El sustentante analiza funciones, calcula límites y decide si una función es continua.",
      "funciones, límites, indeterminaciones, asíntotas, continuidad",
      m("pm3", "analisis-grafico-de-funciones", "limites", "continuidad", "modelacion-con-funciones")),
    U("la-derivada", CA[0], "La derivada y sus reglas", "La derivada",
      "(xⁿ)′ = n xⁿ⁻¹.",
      "Razón de cambio, definición de derivada, recta tangente, reglas de derivación, regla de la cadena.",
      "El sustentante interpreta la derivada como razón de cambio y deriva funciones con las reglas de derivación.",
      "razón de cambio, derivada, recta tangente, reglas de derivación",
      m("pm3", "la-derivada", "reglas-de-derivacion", "recta-tangente", "razon-de-cambio-instantanea", "origen-del-calculo")),
    U("aplicaciones-de-la-derivada", CA[0], "Aplicaciones de la derivada", "Aplicaciones de la derivada",
      "Máximo o mínimo: f′(x) = 0.",
      "Crecimiento y decrecimiento, máximos y mínimos, concavidad, optimización y funciones exponenciales, logarítmicas y trigonométricas.",
      "El sustentante usa la derivada para estudiar funciones y resolver problemas de optimización.",
      "crecimiento, máximos y mínimos, concavidad, optimización",
      m("pm3", "analisis-de-funciones-con-derivadas", "optimizacion", "funciones-exponenciales-y-logaritmicas", "funciones-trigonometricas")),
    U("la-integral", CA[1], "La integral indefinida y definida", "La integral",
      "∫ xⁿ dx = xⁿ⁺¹ ÷ (n + 1) + C.",
      "Antiderivadas, integrales inmediatas, sumas de Riemann, integral definida, teorema fundamental del cálculo y áreas.",
      "El sustentante calcula integrales indefinidas y definidas y las usa para calcular áreas.",
      "antiderivadas, integrales, Riemann, teorema fundamental, áreas",
      m("ts2", "integral-indefinida", "integral-definida-y-teorema-fundamental", "sumas-de-riemann") + m("pm3", "teorema-fundamental-del-calculo")),
    U("ecuaciones-diferenciales-y-metodos-numericos", CA[1], "Ecuaciones diferenciales y métodos numéricos", "Ecuaciones diferenciales",
      "y′ = k y tiene solución y = C eᵏˣ.",
      "Modelos de crecimiento y decaimiento, ecuaciones diferenciales sencillas, métodos numéricos y sistemas dinámicos.",
      "El sustentante modela fenómenos con ecuaciones diferenciales sencillas y aproxima soluciones.",
      "crecimiento, decaimiento, ecuaciones diferenciales, métodos numéricos",
      m("ts2", "ecuaciones-diferenciales", "metodos-numericos", "composicion-y-sistemas-dinamicos") + m("pm3", "modelacion-con-ecuaciones-diferenciales")),
]

LE, CO = "Comprensión del texto", "Análisis de textos"

COMPRENSION_LECTORA = [
    U("tema-e-idea-principal", LE, "Tema, idea principal y resumen", "Idea principal",
      "La idea principal resume todo el texto, no un detalle.",
      "Tema, idea principal e ideas secundarias, resumen, propiedades del texto (adecuación, coherencia, cohesión) y tipos de texto.",
      "El sustentante identifica el tema, la idea principal y las ideas secundarias de un texto.",
      "tema, idea principal, ideas secundarias, resumen, coherencia",
      l(B2, "el-comentario-de-texto") + l(B1, "las-propiedades-del-texto") + l("6-primaria", "los-tipos-de-textos") + x(60, "l_texto")),
    U("estructura-y-tipos-de-texto", CO, "Estructura y tipos de texto", "Tipos de texto",
      "Narración, descripción, exposición, argumentación y diálogo.",
      "Formas del discurso, estructura del texto, textos periodísticos, funciones del lenguaje y marcadores del discurso.",
      "El sustentante reconoce el tipo de texto, su estructura y la función de los marcadores que lo organizan.",
      "formas del discurso, estructura, textos periodísticos, funciones del lenguaje",
      l(B1, "las-formas-del-discurso") + l("4-eso", "los-textos-periodisticos") + l("1-eso", "la-comunicacion-y-las-funciones-del-lenguaje") +
      l("3-eso", "la-cohesion-y-los-marcadores") + x(60, "l_texto")),
    U("argumentacion-e-inferencias", CO, "Argumentación e intención del autor", "Argumentación",
      "Tesis + argumentos + conclusión.",
      "Tesis y argumentos, tipos de argumentos, hechos y opiniones, intención del autor, estructuras deductiva e inductiva.",
      "El sustentante distingue la tesis de los argumentos y reconoce la intención del autor.",
      "tesis, argumentos, hechos y opiniones, intención del autor",
      l(B2, "los-textos-academicos-y-la-argumentacion") + l("2-eso", "el-texto-argumentativo") + l(B1, "las-formas-del-discurso") + x(60, "l_texto")),
    U("vocabulario-en-contexto", LE, "Vocabulario en contexto y lenguaje figurado", "Vocabulario en contexto",
      "El contexto decide cuál significado tiene una palabra.",
      "Sinónimos y antónimos, polisemia, denotación y connotación, figuras retóricas y sentido figurado.",
      "El sustentante deduce el significado de palabras y expresiones por el contexto.",
      "sinónimos, antónimos, polisemia, connotación, figuras retóricas",
      l(B2, "el-significado-y-el-lexico") + l("2-eso", "relaciones-semanticas") + l("1-eso", "las-figuras-literarias") + l("6-primaria", "los-recursos-literarios") +
      x(60, "l_lex")),
]

OR, GR_, SE_ = "Ortografía", "Gramática", "Semántica y cohesión"

REDACCION_INDIRECTA = [
    U("acentuacion", OR, "Acentuación", "Acentuación",
      "Aguda con tilde si termina en n, s o vocal.",
      "Sílaba tónica, palabras agudas, graves, esdrújulas y sobresdrújulas, diptongo e hiato, tilde diacrítica.",
      "El sustentante coloca la tilde de acuerdo con las reglas de acentuación.",
      "sílaba tónica, agudas, graves, esdrújulas, hiato, tilde diacrítica",
      l("4-primaria", "reglas-de-acentuacion") + l("5-primaria", "diptongo-e-hiato", "la-tilde-diacritica") + l("1-eso", "la-acentuacion") +
      l("2-eso", "la-tilde-en-casos-especiales") + l("3-primaria", "la-silaba-tonica") +
      x(45, "l_classify", "l_tonic_syl", "l_why_tilde") + x(60, "l_acc_clase", "l_acc_tilde", "l_acc_silabas", "l_acc_tonica")),
    U("ortografia-y-puntuacion", OR, "Ortografía de letras y puntuación", "Ortografía y puntuación",
      "Coma, punto y coma, dos puntos: cada signo tiene su uso.",
      "Uso de b y v, g y j, h, ll y y, homófonos, porque, por que, porqué y por qué, y signos de puntuación.",
      "El sustentante escribe las palabras con la letra correcta y usa bien los signos de puntuación.",
      "b y v, g y j, h, ll y y, homófonos, porque, puntuación",
      l("3-primaria", "la-b-y-la-v") + l("4-primaria", "la-g-y-la-j", "la-h") + l("5-primaria", "la-ll-y-la-y", "palabras-homofonas", "los-signos-de-puntuacion") +
      l("6-primaria", "porque-por-que-porque-y-por-que")),
    U("categorias-gramaticales-y-concordancia", GR_, "Categorías gramaticales, verbos y concordancia", "Categorías gramaticales",
      "El verbo concuerda con el sujeto en número y persona.",
      "Sustantivo, adjetivo, determinantes, pronombres, verbo, adverbio, preposición y conjunción; modos y tiempos verbales, perífrasis y concordancia.",
      "El sustentante reconoce las categorías gramaticales y usa los verbos y la concordancia correctamente.",
      "categorías gramaticales, modos y tiempos, perífrasis, concordancia",
      l("1-eso", "las-categorias-gramaticales", "formas-no-personales-del-verbo") + l("5-primaria", "los-modos-verbales", "los-verbos-irregulares") +
      l("4-primaria", "tiempos-simples-y-compuestos") + l("3-eso", "las-perifrasis-verbales") + l("6-primaria", "las-conjunciones")),
    U("la-oracion", GR_, "La oración simple y compuesta", "La oración",
      "Sujeto + predicado; la subordinada cumple una función.",
      "Sujeto y predicado, complementos del verbo, oraciones impersonales y pasivas, voz activa y pasiva, coordinación y subordinación.",
      "El sustentante analiza oraciones simples y compuestas y reconoce la relación entre sus partes.",
      "sujeto, predicado, complementos, voz pasiva, coordinación, subordinación",
      l("4-primaria", "sujeto-y-predicado") + l("2-eso", "los-complementos-del-verbo", "clasificacion-de-la-oracion-simple", "oraciones-impersonales-y-pasivas-reflejas") +
      l("6-primaria", "voz-activa-y-pasiva") + l("3-eso", "yuxtaposicion-coordinacion-y-subordinacion", "las-oraciones-coordinadas") +
      l("4-eso", "las-subordinadas-sustantivas", "las-subordinadas-de-relativo", "las-subordinadas-adverbiales")),
    U("conectores-y-cohesion", SE_, "Conectores, cohesión y precisión léxica", "Conectores y cohesión",
      "Sin embargo: contraste; por lo tanto: consecuencia.",
      "Marcadores y conectores, cohesión y coherencia, formación de palabras, prefijos y sufijos, sinónimos y precisión léxica.",
      "El sustentante elige el conector y la palabra precisos para que un texto sea claro y coherente.",
      "conectores, cohesión, coherencia, formación de palabras, precisión léxica",
      l("3-eso", "la-cohesion-y-los-marcadores") + l("1-eso", "la-formacion-de-palabras") + l("3-primaria", "prefijos-y-sufijos") +
      l("4-primaria", "palabras-derivadas-y-compuestas") + l(B1, "las-propiedades-del-texto") + x(45, "l_texto", "l_lex")),
]

B3, B2m, B1m, S3 = "3-bachillerato", "2-bachillerato", "1-bachillerato", "3-secundaria"
GRm, VOm, CLm, EXm = "Gramática", "Vocabulario", "Comprensión lectora", "Expresión escrita"

INGLES = [
    U("tenses-and-conditionals", GRm, "Tiempos verbales y condicionales", "Tiempos y condicionales",
      "If + past perfect → would have + participio.",
      "Repaso de tiempos, future perfect y continuous, condicionales de tipo 0 a 3 y mixtos.",
      "El sustentante usa con precisión los tiempos verbales y las oraciones condicionales del inglés.",
      "tiempos verbales, futuro perfecto, condicionales 0 a 3, mixtos",
      e(B3, "tenses-and-conditionals-for-the-exam") + e(B2m, "review-of-tenses", "conditionals-review", "mixed-conditionals", "future-perfect-and-future-continuous") +
      e(B1m, "third-conditional", "present-perfect-continuous", "past-perfect") + e(S3, "present-perfect", "past-continuous", "first-conditional")),
    U("passive-and-reported-speech", GRm, "Pasiva y estilo indirecto", "Pasiva y estilo indirecto",
      "He said he was tired: el tiempo retrocede un paso.",
      "Pasiva en todos los tiempos, pasiva con verbos de opinión, estilo indirecto, preguntas y órdenes, verbos introductores.",
      "El sustentante transforma oraciones a la pasiva y al estilo indirecto.",
      "pasiva, It is said that, estilo indirecto, reporting verbs",
      e(B3, "passive-with-reporting-verbs", "reported-speech-and-passive-for-the-exam") + e(B2m, "reporting-verbs") +
      e(B1m, "the-passive-in-all-tenses", "reported-speech", "reported-questions-and-commands") + e(S3, "the-passive")),
    U("modals-and-wishes", GRm, "Modales, deseos y preferencias", "Modales y deseos",
      "must have + participio: deducción sobre el pasado.",
      "Modales y modales perfectos, I wish e If only, It’s time, I’d rather y had better, verbos con gerundio o infinitivo.",
      "El sustentante expresa obligación, deducción, deseo y preferencia con los modales y estructuras adecuados.",
      "must, should have, I wish, If only, I’d rather, gerundio e infinitivo",
      e(B2m, "modal-perfects", "i-wish-and-if-only", "its-time-id-rather-and-had-better") + e(B1m, "gerunds-and-infinitives", "question-tags") +
      e(S3, "modal-verbs")),
    U("relative-clauses-and-linking-words", GRm, "Relativos y conectores", "Relativos y conectores",
      "Although + oración; despite + nombre o -ing.",
      "Relativos especificativos y explicativos, participios, conectores de contraste, causa y consecuencia.",
      "El sustentante une ideas con relativos y conectores y elige el conector adecuado en cada contexto.",
      "relativos, participios, although, despite, therefore, so that",
      e(B1m, "participles-and-relative-clauses", "linking-words") + e(B2m, "linking-words-in-essays", "common-mistakes") +
      e(B3, "sentence-structure-and-style", "inversion", "cleft-sentences") + e(S3, "relative-clauses", "reflexive-and-other-pronouns")),
    U("vocabulary-and-word-formation", VOm, "Vocabulario y formación de palabras", "Vocabulario",
      "Prefijos y sufijos cambian el significado y la categoría.",
      "Formación de palabras, phrasal verbs, colocaciones, falsos cognados y vocabulario de temas de actualidad.",
      "El sustentante amplía su vocabulario y deduce el significado de palabras nuevas por su formación y el contexto.",
      "word formation, phrasal verbs, collocations, false friends",
      e(B3, "vocabulary-for-the-exam", "vocabulary-economy-and-work") + e(B2m, "collocations-and-phrasal-verbs", "vocabulary-science-technology-and-society", "vocabulary-globalisation-and-migration") +
      e(B1m, "word-formation", "phrasal-verbs", "confusing-words", "vocabulary-work-and-society", "vocabulary-environment-and-nature")),
    U("reading-comprehension", CLm, "Comprensión lectora en inglés", "Comprensión lectora",
      "Busca en el texto la frase que justifica la respuesta.",
      "Idea principal, información específica, inferencias, significado por el contexto y propósito del texto.",
      "El sustentante comprende textos breves en inglés y localiza en ellos la información que justifica sus respuestas.",
      "idea principal, detalles, inferencias, vocabulario en contexto",
      e(B3, "reading-complex-texts") + e(B2m, "reading-argumentative-texts") + e(B1m, "reading-informative-texts", "reading-articles-and-stories") +
      e(S3, "reading-stories-and-articles")),
    U("communication-and-common-mistakes", EXm, "Comunicación y errores frecuentes", "Comunicación",
      "Elige la respuesta adecuada a la situación.",
      "Diálogos de la vida diaria, registro formal e informal, cartas y correos, y errores frecuentes de los hispanohablantes.",
      "El sustentante elige la expresión adecuada a cada situación y evita los errores típicos de los hispanohablantes.",
      "diálogos, registro, cartas y correos, errores frecuentes",
      e(B3, "mistakes-to-avoid-in-the-exam", "formal-letters-and-argument", "writing-for-the-exam") + e(B2m, "common-mistakes", "formal-and-informal-english") +
      e(B1m, "formal-letters-and-emails", "mediation-what-would-you-say", "confusing-words") + e(S3, "dialogues-directions-phone-and-invitations")),
]

ME, TE, EM, ON, FM = "Mecánica", "Termodinámica", "Electricidad y magnetismo", "Ondas y óptica", "Física moderna"

FISICA = [
    U("cinematica", ME, "Cinemática", "Cinemática",
      "MRUA: v = v₀ + a t y d = v₀ t + ½ a t².",
      "Magnitudes y unidades, vectores, movimiento rectilíneo uniforme y uniformemente acelerado, caída libre, tiro parabólico y movimiento circular.",
      "El sustentante describe el movimiento de los cuerpos y calcula posiciones, velocidades y aceleraciones.",
      "magnitudes, MRU, MRUA, caída libre, tiro parabólico, movimiento circular",
      s(B1, "cinematica-del-punto-material") + s("4-eso", "cinematica") + s("2-eso", "magnitudes-y-unidades", "el-movimiento") + x(45, "f_mec")),
    U("dinamica-trabajo-y-energia", ME, "Dinámica, trabajo y energía", "Dinámica y energía",
      "F = m a; la energía mecánica se conserva sin rozamiento.",
      "Leyes de Newton, fricción, gravitación, trabajo, potencia, energía cinética y potencial, conservación de la energía y momento lineal.",
      "El sustentante aplica las leyes de Newton y la conservación de la energía para resolver problemas de mecánica.",
      "leyes de Newton, fricción, gravitación, trabajo, energía, potencia",
      s(B1, "dinamica", "energia-mecanica-y-trabajo") + s("4-eso", "las-leyes-de-newton", "trabajo-energia-y-potencia") + s(B2, "campo-gravitatorio") +
      x(45, "f_mec", "f_grav")),
    U("fluidos-y-termodinamica", TE, "Fluidos, calor y termodinámica", "Fluidos y calor",
      "Q = m c ΔT; presión = fuerza ÷ área.",
      "Presión, principios de Pascal y Arquímedes, temperatura y calor, calor específico, cambios de estado y teoría cinética.",
      "El sustentante explica la presión en los fluidos y los intercambios de calor y calcula sus magnitudes.",
      "presión, Pascal, Arquímedes, temperatura, calor, cambios de estado",
      s("4-eso", "presion-y-fluidos") + s("2-eso", "calor-y-temperatura", "estados-de-agregacion-y-teoria-cinetica", "la-energia") + s(B1, "gases-y-disoluciones") +
      x(45, "f_mec")),
    U("electricidad-y-magnetismo", EM, "Electricidad y magnetismo", "Electricidad y magnetismo",
      "Ley de Ohm: V = I R; P = V I.",
      "Carga y ley de Coulomb, campo y potencial eléctrico, circuitos y ley de Ohm, campo magnético, inducción electromagnética.",
      "El sustentante resuelve problemas de cargas, circuitos eléctricos y campos magnéticos.",
      "Coulomb, campo eléctrico, ley de Ohm, circuitos, campo magnético, inducción",
      s("3-eso", "la-electricidad") + s(B2, "campo-electrico", "campo-magnetico-e-induccion") + x(45, "f_elec", "f_mag")),
    U("ondas-y-optica", ON, "Ondas, sonido y óptica", "Ondas y óptica",
      "v = λ f; Snell: n₁ sen θ₁ = n₂ sen θ₂.",
      "Movimiento armónico simple, ondas, sonido, efecto Doppler, reflexión, refracción, espejos y lentes.",
      "El sustentante describe las ondas y la luz y aplica las leyes de la reflexión y la refracción.",
      "MAS, ondas, sonido, Doppler, reflexión, refracción, lentes",
      s(B2, "ondas-y-optica") + s("2-eso", "la-luz-y-el-sonido") + x(45, "f_mas", "f_onda", "f_opt", "g_ondas")),
    U("fisica-moderna", FM, "Física moderna", "Física moderna",
      "Fotón: E = h f; E = m c².",
      "Relatividad especial, efecto fotoeléctrico, dualidad onda-partícula, modelo de Bohr, radiactividad, fisión y fusión.",
      "El sustentante aplica los principios de la relatividad, la física cuántica y la física nuclear.",
      "relatividad, fotoeléctrico, Bohr, radiactividad, fisión, fusión",
      s(B2, "fisica-moderna") + x(45, "f_rel", "f_cuant", "f_nuc", "g_mod")),
]

QE, QR, QO = "Estructura de la materia", "Reacciones químicas", "Química orgánica"

QUIMICA = [
    U("materia-y-mezclas", QE, "Materia, mezclas y propiedades", "Materia y mezclas",
      "Mezcla: se separa por métodos físicos.",
      "Propiedades y estados de la materia, sustancias puras y mezclas, métodos de separación, cambios físicos y químicos, disoluciones y concentración.",
      "El sustentante clasifica la materia, elige el método para separar una mezcla y calcula concentraciones.",
      "propiedades, estados, mezclas, separación, cambios, concentración",
      s("2-eso", "la-materia-y-sus-propiedades", "sustancias-puras-y-mezclas", "los-cambios-quimicos") + s(B1, "gases-y-disoluciones") + x(45, "q_sol", "g_quim")),
    U("estructura-atomica", QE, "Estructura atómica y tabla periódica", "Estructura atómica",
      "Z: protones; A: protones + neutrones.",
      "Partículas subatómicas, isótopos, modelos atómicos, configuración electrónica, números cuánticos y propiedades periódicas.",
      "El sustentante describe el átomo, escribe configuraciones electrónicas y explica las propiedades periódicas.",
      "partículas, isótopos, configuración electrónica, tabla periódica, propiedades periódicas",
      s(B2, "modelo-cuantico-y-propiedades-periodicas") + s(B1, "estructura-atomica-y-enlace-quimico") + s("3-eso", "el-atomo-y-la-tabla-periodica") +
      x(45, "q_atom", "g_quim")),
    U("enlace-quimico-y-nomenclatura", QE, "Enlace químico y nomenclatura", "Enlace y nomenclatura",
      "Iónico: metal + no metal; covalente: no metales.",
      "Enlace iónico, covalente y metálico, estructuras de Lewis, geometría y polaridad, fuerzas intermoleculares y nomenclatura inorgánica.",
      "El sustentante predice el tipo de enlace y las propiedades de las sustancias y nombra compuestos inorgánicos.",
      "iónico, covalente, metálico, Lewis, polaridad, nomenclatura",
      s(B2, "enlace-quimico-y-geometria-molecular") + s("3-eso", "enlace-quimico-y-formulacion") + x(45, "q_enlace", "g_enl", "q_atom")),
    U("reacciones-y-estequiometria", QR, "Reacciones químicas y estequiometría", "Estequiometría",
      "1 mol = 6.022 × 10²³ partículas.",
      "Tipos de reacciones, balanceo de ecuaciones, mol, masa molar, cálculos estequiométricos, reactivo limitante y rendimiento.",
      "El sustentante balancea ecuaciones químicas y hace cálculos estequiométricos.",
      "tipos de reacción, balanceo, mol, masa molar, reactivo limitante",
      s("3-eso", "el-mol-y-las-reacciones-quimicas") + s("4-eso", "reacciones-quimicas-y-estequiometria") + s(B1, "estequiometria-y-termoquimica") +
      x(45, "q_termo", "g_quim")),
    U("energia-velocidad-y-equilibrio", QR, "Energía, velocidad y equilibrio químico", "Equilibrio químico",
      "Le Châtelier: el sistema se opone al cambio.",
      "Reacciones exotérmicas y endotérmicas, entalpía, velocidad de reacción, catalizadores, equilibrio químico y principio de Le Châtelier.",
      "El sustentante explica la energía y la velocidad de las reacciones y predice el desplazamiento del equilibrio.",
      "entalpía, velocidad, catalizadores, equilibrio, Le Châtelier",
      s(B2, "cinetica-quimica", "equilibrio-quimico") + x(60, "q_termo", "q_cin", "q_eq", "g_quim")),
    U("acidos-bases-y-redox", QR, "Ácidos, bases y óxido-reducción", "Ácidos, bases y redox",
      "pH = −log [H⁺]; el que se oxida pierde electrones.",
      "Teorías ácido-base, pH y pOH, neutralización, número de oxidación, oxidación y reducción, pilas y electrólisis.",
      "El sustentante calcula el pH, reconoce ácidos y bases e identifica qué especie se oxida y cuál se reduce.",
      "ácidos, bases, pH, neutralización, número de oxidación, redox, pilas",
      s(B2, "acidos-y-bases", "reacciones-redox-y-electroquimica") + x(45, "q_ph", "q_redox", "g_quim")),
    U("quimica-organica", QO, "Química orgánica", "Química orgánica",
      "El grupo funcional decide las propiedades del compuesto.",
      "El carbono, hidrocarburos, grupos funcionales, nomenclatura orgánica, isomería, reacciones orgánicas y polímeros.",
      "El sustentante nombra compuestos orgánicos, reconoce sus grupos funcionales y su isomería.",
      "hidrocarburos, grupos funcionales, nomenclatura, isomería, polímeros",
      s(B1, "quimica-organica") + s("4-eso", "quimica-del-carbono") + x(45, "q_org", "g_org", "g_enl")),
]

BC, BG, BH, BE = "Biología celular", "Genética y evolución", "Biología humana", "Ecología"

BIOLOGIA = [
    U("biomoleculas-y-celula", BC, "Biomoléculas y célula", "Biomoléculas y célula",
      "Mitocondria: respiración; cloroplasto: fotosíntesis.",
      "Agua, carbohidratos, lípidos, proteínas, enzimas y ácidos nucleicos; célula procariota y eucariota, organelos y membrana.",
      "El sustentante relaciona las biomoléculas con su función y cada organelo con lo que hace en la célula.",
      "biomoléculas, enzimas, célula procariota y eucariota, organelos, membrana",
      s(B2, "las-biomoleculas", "la-celula-eucariota") + s("4-eso", "la-celula-y-el-ciclo-celular") + x(45, "b_biom", "g_biom", "b_cel", "g_cel")),
    U("metabolismo-y-division-celular", BC, "Metabolismo y división celular", "Metabolismo y división",
      "Mitosis: 2 células iguales; meiosis: 4 células haploides.",
      "ATP, respiración celular, fermentación, fotosíntesis, ciclo celular, mitosis y meiosis.",
      "El sustentante describe la respiración, la fotosíntesis y la división celular.",
      "ATP, respiración, fermentación, fotosíntesis, mitosis, meiosis",
      s(B2, "el-metabolismo-celular") + s("4-eso", "la-celula-y-el-ciclo-celular") + x(45, "b_met", "g_met", "b_cel")),
    U("genetica", BG, "Genética mendeliana y molecular", "Genética",
      "Aa × Aa → 3 dominantes : 1 recesivo.",
      "Leyes de Mendel, cruzamientos, herencia ligada al sexo, ADN, replicación, transcripción, traducción, mutaciones y biotecnología.",
      "El sustentante resuelve problemas de herencia y explica cómo se expresa la información genética.",
      "Mendel, cruzamientos, ADN, transcripción, traducción, mutaciones",
      s("4-eso", "genetica-mendeliana", "adn-y-biotecnologia") + s(B2, "genetica-molecular") + x(60, "b_mendel", "b_gen", "g_gen")),
    U("evolucion-y-biodiversidad", BG, "Evolución y biodiversidad", "Evolución",
      "Selección natural: sobreviven y se reproducen los más aptos.",
      "Teorías de la evolución, selección natural, especiación, origen de la vida, clasificación de los seres vivos y microorganismos.",
      "El sustentante explica la evolución por selección natural y clasifica a los seres vivos.",
      "Darwin, selección natural, especiación, clasificación, reinos, microorganismos",
      s("4-eso", "la-evolucion") + s(B1, "historia-de-la-tierra-y-de-la-vida", "los-microorganismos-y-formas-acelulares") + x(45, "g_micro", "b_biot")),
    U("cuerpo-humano-y-salud", BH, "Cuerpo humano y salud", "Cuerpo humano",
      "Los aparatos del cuerpo trabajan juntos.",
      "Nutrición, aparatos digestivo, respiratorio, circulatorio y excretor, sistemas nervioso y endocrino, reproducción y salud.",
      "El sustentante describe los sistemas del cuerpo humano y relaciona los hábitos con la salud.",
      "nutrición, digestión, respiración, circulación, sistema nervioso, hormonas, salud",
      s("3-eso", "aparatos-digestivo-y-respiratorio", "aparatos-circulatorio-y-excretor", "sistema-nervioso-y-endocrino", "la-reproduccion-humana", "alimentacion-y-nutricion") +
      s(B1, "fisiologia-e-histologia-animal") + x(60, "g_cuerpo", "b_cuerpo", "b_cuerpo_tf")),
    U("inmunologia-y-microorganismos", BH, "Inmunidad, microorganismos y biotecnología", "Inmunidad",
      "Vacuna: inmunidad activa con memoria.",
      "Bacterias, virus y hongos, enfermedades infecciosas, defensas del cuerpo, anticuerpos, vacunas y sueros, ingeniería genética.",
      "El sustentante explica la respuesta inmunitaria, el papel de los microorganismos y las aplicaciones de la biotecnología.",
      "bacterias, virus, defensas, anticuerpos, vacunas, biotecnología",
      s(B2, "inmunologia", "microbiologia-y-biotecnologia") + s("3-eso", "salud-y-enfermedad") + x(45, "b_inm", "g_inm", "g_micro")),
    U("ecologia", BE, "Ecología y medio ambiente", "Ecología",
      "Productores → consumidores → descomponedores.",
      "Ecosistemas, cadenas y redes tróficas, ciclos biogeoquímicos, relaciones entre especies, poblaciones, impacto ambiental y sustentabilidad.",
      "El sustentante explica cómo funcionan los ecosistemas y evalúa el impacto humano en el ambiente.",
      "ecosistemas, cadenas tróficas, ciclos, poblaciones, impacto ambiental",
      s("4-eso", "ecologia-y-medio-ambiente") + s(B1, "ecologia-y-sostenibilidad") + s(B2, "recursos-naturales-y-sostenibilidad") + x(30, "b_eco") + x(8, "b_eco_calc", "g_eco")),
]


def _tab():
    for us in (FISICA, QUIMICA, BIOLOGIA, COMPRENSION_LECTORA, REDACCION_INDIRECTA):
        for u in us:
            if any(k == "s" or k == "l" for k, _, _ in u["src"]):
                u["tab"] = (0.12, 0.14)


_tab()

UNITS = {"pensamiento-matematico": PENSAMIENTO_MATEMATICO, "comprension-lectora": COMPRENSION_LECTORA, "redaccion-indirecta": REDACCION_INDIRECTA,
         "ingles": INGLES, "calculo": CALCULO, "fisica": FISICA, "quimica": QUIMICA, "biologia": BIOLOGIA}
