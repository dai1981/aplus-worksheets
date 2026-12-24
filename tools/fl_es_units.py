# -*- coding: utf-8 -*-
"""Spanish for English speakers: unit specifications (shared by the US and UK courses)."""
import fl_es as S
import fl_es2 as T
import fl_es3 as X

UNITS = {}


def U(slug, title, short, dom, kb, ks, std, think, ex, mist, faq, sets):
    UNITS[slug] = dict(slug=slug, title=title, short=short, dom=dom, kb=kb, ks=ks, std=std, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


cm = S.conj_maker
B = S.b

# ------------------------------------------------------------------ basics
U("greetings-and-introductions", "Greetings and Introductions", "Greetings", "Basics", "Hola, me llamo …",
  "Say hello and goodbye, give your name, age and where you are from, and use polite words.",
  "greet people, introduce yourself and others, and use polite phrases",
  ["Greetings depend on the time of day: <b>buenos días</b> (morning), <b>buenas tardes</b> (afternoon), <b>buenas noches</b> (evening and night).",
   "To give your name say <b>Me llamo …</b>; for your age use <b>tener</b>: <b>Tengo doce años</b> (literally “I have twelve years”).",
   "Questions start and end with question marks: <b>¿Cómo te llamas?</b>"],
  [("How do you say “I am thirteen years old”?", ["Age uses tener, not ser", "tengo + trece + años"], "<b>Tengo trece años.</b>")],
  ["Saying <b>Soy trece años</b>; age uses <b>tener</b>.", "Forgetting the upside-down question mark <b>¿</b> at the start of a question."],
  [("What is the difference between “¿Qué tal?” and “¿Cómo estás?”", "Both ask how someone is. ¿Qué tal? is a little more casual."),
   ("Do I use tú or usted?", "Use tú with friends, family and children; use usted with adults you don’t know well, such as a teacher or a shop assistant.")],
  lambda: [("Phrases", [(T.greet_makers()[0], 1)]), ("What do you say?", [(T.greet_makers()[1], 1), (T.greet_makers()[0], 1)]),
           ("Name, age and origin", [(T.greet_makers()[0], 2), (T.tener_maker(), 1)]), ("Polite phrases", [(T.greet_makers()[0], 1), (T.greet_makers()[1], 1)]),
           ("Mixed review", [(T.greet_makers()[0], 2), (T.greet_makers()[1], 1), (T.number_maker(1, 20), 1)])])

U("numbers-0-to-100", "Numbers 0 to 100", "Numbers 0–100", "Basics", "Veintiuno, treinta y dos",
  "Count, read and write numbers from 0 to 100 and do simple sums in Spanish.", "count and use numbers from 0 to 100",
  ["0–15 must be learned: cero, uno, dos … quince. 16–29 are written as one word: <b>dieciséis</b>, <b>veintidós</b>.",
   "From 31 on, use <b>y</b>: <b>treinta y uno</b>, <b>cuarenta y cinco</b>. 100 is <b>cien</b>.",
   "Watch the pairs that look alike: <b>seis / siete</b>, <b>sesenta / setenta</b>, <b>doce / dos</b>."],
  [("Write 47 in Spanish.", ["40 = cuarenta", "7 = siete", "join with y"], "<b>cuarenta y siete</b>")],
  ["Writing <b>veinte y dos</b> instead of <b>veintidós</b>.", "Mixing up <b>sesenta</b> (60) and <b>setenta</b> (70)."],
  [("Why does veintidós have an accent?", "The stress falls on the last syllable and the word ends in -s, so it needs a written accent."),
   ("Is it cien or ciento?", "Exactly 100 is cien. From 101 it is ciento: ciento uno, ciento veinte.")],
  lambda: [("0 to 20", [(T.number_maker(0, 20), 1)]), ("21 to 50", [(T.number_maker(21, 50), 1)]), ("51 to 100", [(T.number_maker(51, 100), 1)]),
           ("Sums", [(T.sum_maker(50), 1)]), ("Mixed review", [(T.number_maker(0, 100), 2), (T.sum_maker(60), 1)])])

U("days-months-and-dates", "Days, Months and Dates", "Days and dates", "Basics", "el cinco de mayo",
  "Name the days and months, put them in order, link months to seasons and say dates.", "use days of the week, months, seasons and dates",
  ["Days and months are not capitalized in Spanish: <b>lunes</b>, <b>enero</b>.",
   "Dates follow the pattern <b>el + number + de + month</b>: <b>el doce de octubre</b>. The first can be <b>el uno</b> or <b>el primero</b>.",
   "“On Monday” is <b>el lunes</b>; “on Mondays” is <b>los lunes</b> (no word for “on”)."],
  [("Say “March 3”.", ["el + tres", "de + marzo"], "<b>el tres de marzo</b>")],
  ["Writing <b>Lunes</b> or <b>Marzo</b> with a capital letter.", "Saying <b>en lunes</b> for “on Monday”; just say <b>el lunes</b>."],
  [("How do I ask for the date?", "¿Qué día es hoy? or ¿A qué fecha estamos? Answer: Hoy es el … de …"),
   ("Are the seasons the same in South America?", "No. South of the equator the seasons are reversed: December is summer in Chile and Argentina.")],
  lambda: [("Days of the week", [(T.day_maker(), 1)]), ("Months", [(T.month_maker(), 1)]), ("Dates", [(T.date_maker(), 1)]),
           ("Days and months", [(T.day_maker(), 1), (T.month_maker(), 1)]), ("Mixed review", [(T.day_maker(), 1), (T.month_maker(), 1), (T.date_maker(), 1)])])

U("telling-the-time", "Telling the Time", "Telling the time", "Basics", "Son las tres y cuarto",
  "Say and understand clock times: on the hour, quarter past, half past, quarter to and minutes.", "tell the time and say when things happen",
  ["Use <b>Es la una</b> for one o’clock and <b>Son las …</b> for all other hours.",
   "Past the hour: <b>y cuarto</b> (15), <b>y media</b> (30), <b>y diez</b> (10).",
   "After half past, go to the next hour and subtract: 7:50 = <b>Son las ocho menos diez</b>."],
  [("Say 4:45.", ["After half past, go to the next hour: five", "five minus a quarter"], "<b>Son las cinco menos cuarto.</b>")],
  ["Saying <b>Son la una</b>; one o’clock is singular: <b>Es la una</b>.", "Saying <b>las cuatro y cuarenta y cinco</b> in speech; use <b>las cinco menos cuarto</b>."],
  [("How do I say “at three o’clock”?", "a las tres. ¿A qué hora …? means “at what time …?”"),
   ("Do Spanish speakers use the 24-hour clock?", "Yes, for timetables and official times: el tren sale a las dieciocho y treinta.")],
  lambda: [("O’clock and half past", [(T.time_maker(), 1)]), ("Quarters", [(T.time_maker(), 1)]), ("Five-minute times", [(T.time_maker(False), 1)]),
           ("Reading times", [(T.time_maker(False), 1)]), ("Mixed review", [(T.time_maker(), 1), (T.time_maker(False), 1)])])

U("nouns-gender-and-articles", "Nouns, Gender and Articles", "Gender and articles", "Basics", "el libro, la mesa",
  "Every noun is masculine or feminine. Choose el, la, un or una and learn the main patterns.", "use masculine and feminine nouns with definite and indefinite articles",
  ["Most nouns ending in <b>-o</b> are masculine (<b>el libro</b>) and most ending in <b>-a</b> are feminine (<b>la mesa</b>).",
   "Nouns ending in <b>-ción, -sión, -dad, -tad</b> are feminine; many ending in <b>-ma</b> are masculine (<b>el problema</b>).",
   "Learn each noun with its article: <b>el</b> / <b>un</b> (masculine), <b>la</b> / <b>una</b> (feminine)."],
  [("Which article: ____ ciudad?", ["-dad nouns are feminine"], "<b>la ciudad</b>")],
  ["Saying <b>la día</b>; día is masculine: <b>el día</b>.", "Saying <b>el mano</b>; mano is feminine: <b>la mano</b>."],
  [("Why is it el agua if agua is feminine?", "Feminine nouns starting with a stressed a- take el in the singular to make them easier to say: el agua fría, las aguas."),
   ("Do I need the article in Spanish when English has none?", "Often yes: Me gusta el chocolate (I like chocolate).")],
  lambda: [("el or la?", [(S.article_maker("def"), 1)]), ("un or una?", [(S.article_maker("indef"), 1)]), ("Masculine or feminine?", [(S.gender_maker(), 1)]),
           ("Articles", [(S.article_maker("def"), 1), (S.article_maker("indef"), 1)]), ("Mixed review", [(S.gender_maker(), 1), (S.article_maker("def"), 1), (S.article_maker("indef"), 1)])])

U("plurals-and-adjective-agreement", "Plurals and Adjective Agreement", "Plurals and adjectives", "Basics", "las casas blancas",
  "Make nouns plural and make adjectives agree with the noun in gender and number.", "form plurals and make adjectives agree",
  ["Add <b>-s</b> after a vowel (<b>libro → libros</b>) and <b>-es</b> after a consonant (<b>ciudad → ciudades</b>); <b>-z</b> becomes <b>-ces</b>.",
   "Adjectives usually go after the noun and agree with it: <b>un chico alto</b>, <b>una chica alta</b>, <b>unos chicos altos</b>.",
   "Adjectives ending in <b>-e</b> or a consonant don’t change for gender: <b>una casa grande</b>, <b>un libro azul</b>."],
  [("Complete: Las faldas son ____ (rojo).", ["faldas is feminine plural", "rojo → roja → rojas"], "<b>rojas</b>")],
  ["Forgetting to make the adjective plural: <b>las casas blanca</b>.", "Writing <b>lápizs</b>; -z changes to -ces: <b>lápices</b>."],
  [("Where do adjectives go?", "Usually after the noun: un coche rojo. A few common ones such as bueno, malo and grande can go before it."),
   ("What happens to the accent in plurals?", "Words ending in -ión lose the accent: la canción → las canciones.")],
  lambda: [("Plural nouns", [(S.plural_maker(), 1)]), ("Adjectives: gender", [(S.adj_agree_maker(), 1)]), ("Adjectives: number", [(S.adj_agree_maker(), 1)]),
           ("Nouns and adjectives", [(S.plural_maker(), 1), (S.adj_agree_maker(), 1)]), ("Mixed review", [(S.plural_maker(), 1), (S.adj_agree_maker(), 2)])])

U("subject-pronouns-and-ser", "Subject Pronouns and Ser", "Pronouns and ser", "Present tense", "yo soy, tú eres, él es",
  "Learn the subject pronouns and the present tense of ser (to be) to describe people and say where they are from.", "use subject pronouns and the verb ser",
  ["Subject pronouns: <b>yo</b>, <b>tú</b>, <b>él / ella / usted</b>, <b>nosotros</b>, <b>ellos / ellas / ustedes</b> (and <b>vosotros</b> in Spain).",
   "Ser: <b>soy, eres, es, somos, (sois,) son</b>. Use it for identity, origin, nationality, profession and personality.",
   "Spanish often drops the pronoun because the verb ending shows the person: <b>Soy de Chile</b>."],
  [("Complete: Mis padres ____ de Lima.", ["mis padres = ellos", "ser → son"], "<b>son</b>")],
  ["Using <b>es</b> with yo: <b>Yo es</b> → <b>Yo soy</b>.", "Adding “un” before a profession: <b>Soy un médico</b> → <b>Soy médico</b>."],
  [("What is usted?", "The polite “you”. It uses the él / ella form of the verb: Usted es muy amable."),
   ("Do I always need yo, tú …?", "No. The ending already shows the person; use the pronoun for emphasis or contrast.")],
  lambda: [("Forms of ser", [(cm(["ser"], ["pres"], mode="ask"), 1)]), ("Ser in sentences", [(cm(["ser"], ["pres"]), 1)]),
           ("Which subject?", [(S.person_id_maker(["ser", "tener", "hablar", "vivir"], ["pres"]), 1)]),
           ("Ser in context", [(T.ser_estar_maker(), 1), (cm(["ser"], ["pres"]), 1)]), ("Mixed review", [(cm(["ser"], ["pres"]), 1), (S.person_id_maker(["ser", "hablar"], ["pres"]), 1)])])

U("regular-ar-verbs-present", "Regular -ar Verbs in the Present", "-ar verbs", "Present tense", "hablo, hablas, habla",
  "Conjugate regular -ar verbs in the present tense: take off -ar and add -o, -as, -a, -amos, -an.", "conjugate regular -ar verbs in the present tense",
  ["Remove <b>-ar</b> to find the stem: <b>habl-</b>.",
   "Add the endings: <b>-o, -as, -a, -amos, (-áis,) -an</b>: <b>hablo, hablas, habla, hablamos, hablan</b>.",
   "The present also means “am …ing” and “do”: <b>Estudio</b> = I study / I am studying."],
  [("Complete: Nosotros ____ (bailar) en la fiesta.", ["stem: bail-", "nosotros: -amos"], "<b>bailamos</b>")],
  ["Keeping the -ar: <b>Yo hablar</b> → <b>Yo hablo</b>.", "Using the yo ending for él: <b>Ana hablo</b> → <b>Ana habla</b>."],
  [("How do I make a sentence negative?", "Put no before the verb: No hablo francés."),
   ("How do I ask a question?", "Use question marks and rising intonation: ¿Hablas inglés? The word order can stay the same.")],
  lambda: [("Forms", [(cm(S.REGULAR_AR, ["pres"], mode="ask"), 1)]), ("In sentences", [(cm(S.REGULAR_AR, ["pres"]), 1)]),
           ("Which subject?", [(S.person_id_maker(S.REGULAR_AR, ["pres"]), 1)]), ("Translate", [(X.translate_maker(("pres",)), 1)]),
           ("Mixed review", [(cm(S.REGULAR_AR, ["pres"]), 2), (S.person_id_maker(S.REGULAR_AR, ["pres"]), 1)])])

U("regular-er-and-ir-verbs-present", "Regular -er and -ir Verbs in the Present", "-er and -ir verbs", "Present tense", "como, vivimos",
  "Conjugate regular -er and -ir verbs in the present: they share endings except for nosotros (and vosotros).", "conjugate regular -er and -ir verbs in the present tense",
  ["-er endings: <b>-o, -es, -e, -emos, (-éis,) -en</b>: <b>como, comes, come, comemos, comen</b>.",
   "-ir endings are the same except <b>-imos</b> (and <b>-ís</b>): <b>vivimos</b>.",
   "Compare with -ar: -ar verbs use <b>a</b> (hablas), -er and -ir verbs use <b>e</b> (comes, vives)."],
  [("Complete: Nosotros ____ (escribir) una carta.", ["-ir verb", "nosotros: -imos"], "<b>escribimos</b>")],
  ["Using -ar endings: <b>comas</b> → <b>comes</b>.", "Writing <b>vivemos</b>; -ir verbs take <b>-imos</b>: <b>vivimos</b>."],
  [("Is leer regular in the present?", "Yes: leo, lees, lee, leemos, leen. It changes only in the preterite (leyó)."),
   ("Which -er and -ir verbs are most common?", "comer, beber, leer, aprender, correr, vender, vivir, escribir, abrir, recibir, compartir.")],
  lambda: [("-er verbs", [(cm(S.REGULAR_ER, ["pres"], mode="ask"), 1), (cm(S.REGULAR_ER, ["pres"]), 1)]), ("-ir verbs", [(cm(S.REGULAR_IR, ["pres"]), 1)]),
           ("-ar, -er or -ir", [(cm(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR, ["pres"]), 1)]),
           ("Which subject?", [(S.person_id_maker(S.REGULAR_ER + S.REGULAR_IR, ["pres"]), 1)]),
           ("Mixed review", [(cm(S.REGULAR_ER + S.REGULAR_IR, ["pres"]), 2), (X.translate_maker(("pres",)), 1)])])

U("tener-and-tener-expressions", "Tener and Tener Expressions", "Tener", "Present tense", "Tengo hambre",
  "Use tener (to have) and its expressions: age, hunger, thirst, cold, heat, fear, hurry … and tener que.", "use tener for possession, age, feelings and obligation",
  ["Tener is irregular: <b>tengo, tienes, tiene, tenemos, (tenéis,) tienen</b>.",
   "Many English “to be” phrases use tener: <b>tengo hambre</b> (I am hungry), <b>tienes razón</b> (you are right), <b>tiene doce años</b>.",
   "<b>Tener que</b> + infinitive = to have to: <b>Tengo que estudiar</b>."],
  [("Say “We are cold.”", ["to be cold = tener frío", "nosotros → tenemos"], "<b>Tenemos frío.</b>")],
  ["Saying <b>Estoy hambre</b> or <b>Soy hambre</b>; use <b>Tengo hambre</b>.", "Forgetting <b>que</b>: <b>Tengo estudiar</b> → <b>Tengo que estudiar</b>."],
  [("Is it “Tengo mucho frío” or “Estoy muy frío”?", "Tengo mucho frío. Estoy frío would describe your body temperature to the touch."),
   ("How do I say “there is / there are”?", "Hay: Hay un parque. It never changes for plural: Hay dos parques.")],
  lambda: [("Forms of tener", [(cm(["tener"], ["pres"], mode="ask"), 1), (cm(["tener"], ["pres"]), 1)]), ("Expressions", [(T.tener_maker(), 1)]),
           ("Tener in sentences", [(cm(["tener"], ["pres"]), 1), (T.tener_maker(), 1)]), ("Age and feelings", [(T.tener_maker(), 1)]),
           ("Mixed review", [(T.tener_maker(), 2), (cm(["tener"], ["pres"]), 1)])])

U("ser-and-estar", "Ser and Estar", "Ser and estar", "Grammar", "Es alto, está cansado",
  "Both mean “to be”. Use ser for what something is and estar for where it is and how it is right now.", "choose between ser and estar",
  ["<b>Ser</b>: description, origin, profession, personality, time and date, material, where an event takes place.",
   "<b>Estar</b>: location, temporary states and feelings, the result of an action, and the progressive (<b>estoy estudiando</b>).",
   "Estar: <b>estoy, estás, está, estamos, (estáis,) están</b>."],
  [("Complete: Madrid ____ en España.", ["location of a place", "estar"], "<b>está</b>")],
  ["Using ser for location: <b>Madrid es en España</b> → <b>está</b>.", "Using estar for a profession: <b>Está médico</b> → <b>Es médico</b>."],
  [("Why is it “La fiesta es en mi casa” with ser?", "For events (parties, concerts, exams), “where it takes place” uses ser."),
   ("Can an adjective change meaning?", "Yes: ser aburrido (to be boring) / estar aburrido (to be bored); ser listo (clever) / estar listo (ready).")],
  lambda: [("Forms of estar", [(cm(["estar"], ["pres"], mode="ask"), 1), (cm(["estar"], ["pres"]), 1)]), ("Ser or estar?", [(T.ser_estar_maker(), 1)]),
           ("Why ser or estar?", [(T.ser_estar_maker(True), 1)]), ("Ser or estar? 2", [(T.ser_estar_maker(), 1)]),
           ("Mixed review", [(T.ser_estar_maker(), 2), (T.ser_estar_maker(True), 1)])])

U("gustar-and-similar-verbs", "Gustar and Similar Verbs", "Gustar", "Grammar", "Me gustan los perros",
  "Say what you and others like: gustar agrees with the thing that is liked, and the person is me, te, le, nos, les.", "express likes and dislikes with gustar, encantar and interesar",
  ["Gustar works like “to please”: <b>Me gusta el fútbol</b> = soccer pleases me.",
   "Use <b>gusta</b> with one thing or an infinitive and <b>gustan</b> with plural things: <b>Me gustan los gatos</b>.",
   "The person: <b>me, te, le, nos, (os,) les</b>. Add <b>a</b> + name for clarity: <b>A Ana le gusta bailar</b>. Encantar and interesar work the same way."],
  [("Complete: A mis padres ____ gusta viajar.", ["mis padres = they", "pronoun les"], "<b>les</b>")],
  ["Saying <b>Yo gusto el chocolate</b> → <b>Me gusta el chocolate</b>.", "Using gusta with a plural: <b>Me gusta los perros</b> → <b>Me gustan</b>."],
  [("How do I say I don’t like something?", "Put no before the pronoun: No me gusta el pescado."),
   ("How do I say “I love”?", "Me encanta / me encantan (for things and activities). For people you love, use querer: Quiero a mi familia.")],
  lambda: [("gusta or gustan?", [(T.gustar_maker("verb"), 1)]), ("me, te, le, nos, les", [(T.gustar_maker("pron"), 1)]),
           ("Encantar and interesar", [(T.gustar_maker("verb", ("encantar", "interesar", "molestar")), 1)]), ("Translate", [(T.gustar_translate_maker(), 1)]),
           ("Mixed review", [(T.gustar_maker("verb", ("gustar", "encantar")), 1), (T.gustar_maker("pron"), 1), (T.gustar_translate_maker(), 1)])])

U("question-words", "Question Words", "Question words", "Grammar", "¿Dónde vives?",
  "Ask questions with qué, quién, dónde, cuándo, cómo, cuánto, por qué and cuál. Question words always have an accent.", "ask questions with question words",
  ["Question words carry a written accent: <b>¿Qué?</b> <b>¿Dónde?</b> <b>¿Cuándo?</b>",
   "<b>Cuánto</b> agrees: <b>¿Cuántos años?</b> <b>¿Cuántas hermanas?</b>",
   "<b>¿Por qué?</b> (why) is two words; the answer <b>porque</b> (because) is one."],
  [("Answer: “Vivo en Quito.” What is the question?", ["The answer gives a place"], "<b>¿Dónde vives?</b>")],
  ["Writing <b>porque</b> in a question; questions use <b>por qué</b>.", "Using <b>qué</b> with ser to ask “which”: <b>¿Cuál es tu color favorito?</b>"],
  [("When do I use qué and when cuál?", "Before a noun use qué (¿Qué libro?). Before es / son to ask “which one / what is”, use cuál (¿Cuál es tu número?)."),
   ("What is the difference between dónde and adónde?", "Dónde = where (location); adónde = where to (with movement verbs like ir).")],
  lambda: [("Question words", [(T.qword_maker(), 1)]), ("Meanings", [(T.qword_maker(), 1)]), ("Asking for details", [(T.qword_maker(), 1)]),
           ("Questions and answers", [(T.qword_maker(), 1), (T.greet_makers()[1], 1)]), ("Mixed review", [(T.qword_maker(), 2), (T.greet_makers()[0], 1)])])

U("ir-and-ir-a-infinitive", "Ir and the Near Future", "Ir a + infinitive", "Present tense", "Voy a estudiar",
  "Use ir (to go) and ir a + infinitive to talk about plans: Voy a viajar.", "use ir and ir a + infinitive for future plans",
  ["Ir: <b>voy, vas, va, vamos, (vais,) van</b>.",
   "<b>a + el = al</b>: <b>Voy al cine</b> (but <b>a la playa</b>).",
   "Near future: <b>ir a</b> + infinitive: <b>Vamos a comer</b> = We are going to eat."],
  [("Complete: Mañana yo ____ estudiar.", ["yo → voy", "add a before the infinitive"], "<b>voy a</b>")],
  ["Forgetting <b>a</b>: <b>Voy estudiar</b> → <b>Voy a estudiar</b>.", "Writing <b>a el</b>; it contracts to <b>al</b>."],
  [("Is “ir a” as common as the future tense?", "In conversation it is even more common: Voy a llamar a mi abuela."),
   ("How do I say “Let’s go”?", "¡Vamos! or ¡Vámonos!")],
  lambda: [("Forms of ir", [(cm(["ir"], ["pres"], mode="ask"), 1), (cm(["ir"], ["pres"]), 1)]), ("Near future", [(T.ir_a_maker(), 1)]),
           ("Ir in sentences", [(cm(["ir"], ["pres"]), 1), (T.ir_a_maker(), 1)]), ("Translate plans", [(X.translate_maker(("ira",)), 1)]),
           ("Mixed review", [(T.ir_a_maker(), 2), (X.translate_maker(("ira",)), 1)])])

U("stem-changing-verbs", "Stem-Changing Verbs", "Stem-changing verbs", "Present tense", "quiero, puedo, pido",
  "In the present, many verbs change e → ie, o → ue or e → i in the stressed stem (all forms except nosotros and vosotros).", "conjugate stem-changing verbs in the present",
  ["<b>e → ie</b>: querer → <b>quiero</b>, pensar → <b>pienso</b>, empezar → <b>empiezo</b>.",
   "<b>o → ue</b>: dormir → <b>duermo</b>, volver → <b>vuelvo</b>; jugar is u → ue: <b>juego</b>.",
   "<b>e → i</b> (-ir verbs): pedir → <b>pido</b>, servir → <b>sirvo</b>. Nosotros keeps the stem: <b>queremos, dormimos, pedimos</b>."],
  [("Complete: Nosotros ____ (dormir) ocho horas.", ["nosotros does not change the stem"], "<b>dormimos</b>")],
  ["Changing the nosotros form: <b>duermimos</b> → <b>dormimos</b>.", "Forgetting the change: <b>Yo jugo</b> → <b>Yo juego</b>."],
  [("How do I know a verb changes?", "Dictionaries and textbooks show it: pensar (ie), dormir (ue), pedir (i). Learn it with the verb."),
   ("Do they change in every tense?", "No. In the present the change happens only in stressed syllables; -ir verbs also change in some preterite forms (pidió, durmió).")],
  lambda: [("e → ie", [(cm(S.STEM_IE, ["pres"]), 1)]), ("o → ue", [(cm(S.STEM_UE, ["pres"]), 1)]), ("e → i", [(cm(S.STEM_I, ["pres"]), 1)]),
           ("All forms", [(cm(S.STEM_IE + S.STEM_UE + S.STEM_I, ["pres"], mode="ask"), 1)]),
           ("Mixed review", [(cm(S.STEM_IE + S.STEM_UE + S.STEM_I, ["pres"]), 2), (S.person_id_maker(S.STEM_IE + S.STEM_UE, ["pres"]), 1)])])

U("irregular-yo-verbs", "Irregular Yo Verbs", "Irregular yo forms", "Present tense", "hago, pongo, salgo",
  "Some verbs are irregular only in the yo form (hago, pongo, salgo, conozco, sé); others are irregular in more forms (tener, venir, decir).", "use verbs with irregular yo forms in the present",
  ["“-go” verbs: <b>hacer → hago</b>, <b>poner → pongo</b>, <b>salir → salgo</b>, <b>traer → traigo</b>; tener, venir, decir also change their stem: <b>tienes, vienes, dices</b>.",
   "“-zco” verbs: <b>conocer → conozco</b>, <b>conducir → conduzco</b>.",
   "Others: <b>saber → sé</b>, <b>ver → veo</b>, <b>dar → doy</b>; the other forms are regular."],
  [("Complete: Yo ____ (salir) con amigos.", ["salir is a -go verb"], "<b>salgo</b>")],
  ["Writing <b>yo hace</b> or <b>yo haco</b> → <b>hago</b>.", "Writing <b>sabo</b> → <b>sé</b>."],
  [("Are the other forms of hacer regular?", "Yes: haces, hace, hacemos, hacen."),
   ("Why does sé have an accent?", "To tell it apart from the pronoun se.")],
  lambda: [("Yo forms", [(cm(S.YO_IRR, ["pres"], mode="ask"), 1)]), ("In sentences", [(cm(S.YO_IRR, ["pres"]), 1)]),
           ("Tener, venir, decir", [(cm(["tener", "venir", "decir"], ["pres"]), 1)]), ("Saber or conocer?", [(X.saber_conocer_maker(), 1)]),
           ("Mixed review", [(cm(S.YO_IRR, ["pres"]), 2), (X.saber_conocer_maker(), 1)])])

U("possessive-adjectives", "Possessive Adjectives", "Possessives", "Grammar", "mi casa, nuestros amigos",
  "Say whose something is: mi, tu, su, nuestro … agree with the thing owned, not with the owner.", "use possessive adjectives",
  ["<b>mi / mis</b> (my), <b>tu / tus</b> (your), <b>su / sus</b> (his, her, its, your formal, their).",
   "<b>nuestro</b> (our) has four forms: <b>nuestro, nuestra, nuestros, nuestras</b> (and <b>vuestro</b> in Spain).",
   "They agree with the noun: <b>mis hermanos</b> (one owner, many brothers), <b>su casa</b> (their house)."],
  [("Complete with “our”: ____ casa es grande.", ["casa is feminine singular"], "<b>Nuestra</b>")],
  ["Matching the owner: “their house” is <b>su casa</b>, not <b>sus casa</b>.", "Using <b>nuestro</b> with a feminine noun: <b>nuestro ciudad</b> → <b>nuestra ciudad</b>."],
  [("How do I make su clear?", "Use de: la casa de ella, la casa de ustedes."),
   ("Does tu (your) have an accent?", "No. Tú with an accent is the pronoun “you”; tu without one is “your”.")],
  lambda: [("my, your, his, her", [(T.possessive_maker(), 1)]), ("our and their", [(T.possessive_maker(), 1)]), ("Singular and plural", [(T.possessive_maker(), 1)]),
           ("this and that", [(T.demonstrative_maker(), 1)]), ("Mixed review", [(T.possessive_maker(), 2), (T.demonstrative_maker(), 1)])])

U("demonstratives", "Demonstratives: Este, Ese, Aquel", "Demonstratives", "Grammar", "este libro, esa casa",
  "Point at things: este (this), ese (that), aquel (that over there), agreeing with the noun.", "use demonstrative adjectives",
  ["<b>este, esta, estos, estas</b> = this / these (near me).", "<b>ese, esa, esos, esas</b> = that / those (near you).",
   "<b>aquel, aquella, aquellos, aquellas</b> = that / those over there (far from both)."],
  [("Complete with “those”: ____ zapatos son caros.", ["zapatos: masculine plural"], "<b>Esos</b>")],
  ["Writing <b>estes</b>; the plural of este is <b>estos</b>.", "Using <b>esta</b> with a masculine noun: <b>esta libro</b> → <b>este libro</b>."],
  [("What is esto?", "A neuter pronoun for an idea or unknown thing: ¿Qué es esto? (What is this?)"),
   ("Do demonstratives need accents?", "Not any more. The old pronoun forms éste, ése are now written without an accent.")],
  lambda: [("this and these", [(T.demonstrative_maker(), 1)]), ("that and those", [(T.demonstrative_maker(), 1)]), ("over there", [(T.demonstrative_maker(), 1)]),
           ("Possessives too", [(T.possessive_maker(), 1)]), ("Mixed review", [(T.demonstrative_maker(), 2), (T.possessive_maker(), 1)])])

U("reflexive-verbs-and-daily-routine", "Reflexive Verbs and Daily Routine", "Reflexive verbs", "Grammar", "Me levanto a las siete",
  "Describe your daily routine with reflexive verbs: me levanto, te duchas, se acuesta.", "use reflexive verbs to describe a daily routine",
  ["Reflexive verbs have a pronoun that matches the subject: <b>me, te, se, nos, (os,) se</b>.",
   "The pronoun goes before the conjugated verb: <b>Me ducho</b>; with an infinitive it can be attached: <b>Voy a ducharme</b>.",
   "Many are stem-changing: <b>despertarse → me despierto</b>, <b>acostarse → me acuesto</b>, <b>vestirse → me visto</b>."],
  [("Complete: Mis hermanos ____ (acostarse) a las diez.", ["ellos → se", "o → ue: acuestan"], "<b>se acuestan</b>")],
  ["Forgetting the pronoun: <b>Levanto a las siete</b> → <b>Me levanto</b>.", "Using se with yo: <b>Yo se levanto</b> → <b>Yo me levanto</b>."],
  [("Why is it “me lavo los dientes” and not “mis dientes”?", "With body parts, Spanish uses the article: the reflexive pronoun already shows whose."),
   ("What is the difference between lavar and lavarse?", "Lavo el coche (I wash the car); me lavo (I wash myself).")],
  lambda: [("Present", [(X.refl_maker(("pres",)), 1)]), ("Routine phrases", [(S_pairs_routine(), 1)]), ("Past and future", [(X.refl_maker(("pret", "fut")), 1)]),
           ("All tenses", [(X.refl_maker(("pres", "pret", "imp", "fut")), 1)]), ("Mixed review", [(X.refl_maker(("pres",)), 1), (S_pairs_routine(), 1)])])


def S_pairs_routine():
    from fl_core import pairs_maker
    return pairs_maker([(S.rg(a), e) for a, e in X.ROUTINE], "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")


U("present-progressive", "The Present Progressive", "Present progressive", "Grammar", "Estoy estudiando",
  "Say what is happening right now with estar + gerund (-ando / -iendo).", "use the present progressive",
  ["Form: <b>estar</b> (present) + gerund: <b>estoy hablando</b>, <b>estamos comiendo</b>.",
   "Gerunds: <b>-ar → -ando</b>, <b>-er / -ir → -iendo</b>. Irregular: <b>leyendo, durmiendo, pidiendo, diciendo, oyendo</b>.",
   "Use it only for actions in progress now; for plans use the present or <b>ir a</b>."],
  [("Complete: Ahora mismo ella ____ (leer).", ["estar → está", "leer → leyendo"], "<b>está leyendo</b>")],
  ["Using ser: <b>Soy estudiando</b> → <b>Estoy estudiando</b>.", "Writing <b>leiendo</b> → <b>leyendo</b>."],
  [("Is the progressive used for the future like in English?", "No. “I am leaving tomorrow” is Salgo mañana or Voy a salir mañana."),
   ("Can I use other verbs with the gerund?", "Yes: seguir and continuar: Sigo estudiando (I keep studying).")],
  lambda: [("Gerunds", [(X.gerund_maker(), 1)]), ("Estar + gerund", [(cm(S.REGULAR_AR + S.REGULAR_ER, ["prog"]), 1)]),
           ("Irregular gerunds", [(cm(["leer", "dormir", "pedir", "decir", "oír", "servir", "seguir", "traer", "construir", "venir"], ["prog"]), 1)]),
           ("Which tense?", [(S.tense_id_maker(S.REGULAR_AR + S.REGULAR_ER, ["prog", "pres", "perf"]), 1)]), ("Mixed review", [(cm(list(S.FR), ["prog"]), 1), (X.gerund_maker(), 1)])])

U("direct-object-pronouns", "Direct Object Pronouns", "Direct objects", "Grammar", "Lo compro",
  "Replace the direct object with lo, la, los or las to avoid repeating it.", "use direct object pronouns",
  ["Third person: <b>lo</b> (him, it — masculine), <b>la</b> (her, it — feminine), <b>los</b>, <b>las</b> (them).",
   "Also <b>me, te, nos, (os)</b>: <b>Me llamas</b> (you call me).",
   "The pronoun goes before the conjugated verb: <b>Lo compro</b>; or attached to an infinitive: <b>Voy a comprarlo</b>."],
  [("Replace: Busco las llaves. → ____ busco.", ["las llaves: feminine plural"], "<b>Las</b>")],
  ["Putting the pronoun after the verb: <b>Compro lo</b> → <b>Lo compro</b>.", "Choosing by the English “it” only: “it” can be <b>lo</b> or <b>la</b>."],
  [("What is the personal a?", "When the direct object is a person, Spanish puts a before it: Veo a María → La veo."),
   ("Is it lo or le for “him”?", "Lo is standard everywhere; in parts of Spain le is also used for a male person (leísmo).")],
  lambda: [("lo, la, los, las", [(X.do_maker(), 1)]), ("People and things", [(X.do_maker(), 1)]), ("Replace the object", [(X.do_maker(), 1)]),
           ("Indirect objects", [(X.io_maker(), 1)]), ("Mixed review", [(X.do_maker(), 2), (X.io_maker(), 1)])])

U("indirect-object-pronouns", "Indirect Object Pronouns", "Indirect objects", "Grammar", "Le doy un regalo",
  "Say to whom or for whom: me, te, le, nos, les. Spanish often keeps both the pronoun and a + person.", "use indirect object pronouns",
  ["Indirect objects answer “to whom / for whom?”: <b>me, te, le, nos, (os,) les</b>.",
   "Spanish usually repeats the person: <b>Le escribo una carta a mi abuela</b>.",
   "With gustar-type verbs the person is always an indirect object: <b>Le gusta</b>."],
  [("Complete: Yo ____ doy un regalo a mis padres.", ["a mis padres = to them", "les"], "<b>les</b>")],
  ["Using lo / la for “to him / to her”: <b>La doy un regalo</b> → <b>Le doy</b>.", "Using le with a plural: <b>Le doy … a mis padres</b> → <b>Les</b>."],
  [("Why say both le and a mi madre?", "It is normal Spanish: the pronoun is almost always there, and a + person makes it clear."),
   ("Where does it go with commands?", "It is attached to affirmative commands: Dime (tell me), Escríbele (write to him/her).")],
  lambda: [("me, te, le, nos, les", [(X.io_maker(), 1)]), ("To whom?", [(X.io_maker(), 1)]), ("Gustar pronouns", [(T.gustar_maker("pron"), 1)]),
           ("Direct or indirect?", [(X.do_maker(), 1), (X.io_maker(), 1)]), ("Mixed review", [(X.io_maker(), 2), (T.gustar_maker("pron"), 1)])])

U("comparatives-and-superlatives", "Comparatives and Superlatives", "Comparisons", "Grammar", "más alto que, el mejor",
  "Compare with más … que, menos … que and tan … como, and use the irregular forms mejor, peor, mayor, menor.", "make comparisons and use superlatives",
  ["More / less: <b>más</b> / <b>menos</b> + adjective + <b>que</b>: <b>Ana es más alta que Pedro</b>.",
   "As … as: <b>tan</b> + adjective + <b>como</b>.",
   "Irregular: <b>mejor</b> (better), <b>peor</b> (worse), <b>mayor</b> (older), <b>menor</b> (younger). Superlative: <b>el / la más … de</b>."],
  [("Complete (“the tallest in the class”): Lucía es ____ la clase.", ["la chica más alta", "use de, not en"], "<b>la chica más alta de</b>")],
  ["Saying <b>más bueno</b> → <b>mejor</b>.", "Using <b>en</b> in superlatives: <b>el más alto en la clase</b> → <b>de la clase</b>."],
  [("Can I say “más mayor”?", "No: mayor already means “older”."),
   ("How do I say “I have as many books as you”?", "Use tanto, which agrees: Tengo tantos libros como tú.")],
  lambda: [("más / menos / tan", [(X.compar_maker(), 1)]), ("Comparisons", [(X.compar_maker(), 1)]), ("mejor, peor, mayor, menor", [(S_bank(X.IRR_CMP), 1)]),
           ("Superlatives", [(X.superl_maker(), 1)]), ("Mixed review", [(X.compar_maker(), 1), (X.superl_maker(), 1), (S_bank(X.IRR_CMP), 1)])])


def S_bank(rows):
    from fl_core import bank_maker
    return bank_maker([("Complete (“%s”): %s" % (en, B(s)), a, w, "“%s” = %s: %s." % (en, B(a), B(s.replace("____", a)))) for s, a, w, en in rows])


U("preterite-regular-verbs", "The Preterite: Regular Verbs", "Preterite: regular", "Past tenses", "hablé, comiste, vivió",
  "Talk about finished actions in the past with the preterite: -é, -aste, -ó … and -í, -iste, -ió ….", "form and use the preterite of regular verbs",
  ["-ar: <b>-é, -aste, -ó, -amos, (-asteis,) -aron</b>: <b>hablé, hablaste, habló</b>.",
   "-er / -ir: <b>-í, -iste, -ió, -imos, (-isteis,) -ieron</b>: <b>comí, viviste, salió</b>.",
   "Spelling in the yo form: <b>-car → -qué</b> (busqué), <b>-gar → -gué</b> (llegué), <b>-zar → -cé</b> (empecé)."],
  [("Complete: Ayer yo ____ (llegar) tarde.", ["yo: -é", "-gar → -gué"], "<b>llegué</b>")],
  ["Forgetting the accent: <b>hablo</b> (I speak) vs <b>habló</b> (he spoke).", "Writing <b>buscé</b> → <b>busqué</b>."],
  [("How do I know it is past and not present for nosotros?", "-ar and -ir nosotros forms are the same (hablamos, vivimos); the time word tells you: ayer, la semana pasada."),
   ("Which time words go with the preterite?", "ayer, anoche, la semana pasada, el año pasado, hace dos días, en 2010.")],
  lambda: [("-ar verbs", [(cm(S.REGULAR_AR, ["pret"]), 1)]), ("-er and -ir verbs", [(cm(S.REGULAR_ER + S.REGULAR_IR, ["pret"]), 1)]),
           ("Spelling changes", [(cm(S.PRET_SPELL, ["pret"]), 1)]), ("Present or preterite?", [(S.tense_id_maker(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR, ["pres", "pret"]), 1)]),
           ("Mixed review", [(cm(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR + S.PRET_SPELL, ["pret"]), 2), (X.translate_maker(("pret",)), 1)])])

U("preterite-irregular-verbs", "The Preterite: Irregular Verbs", "Preterite: irregular", "Past tenses", "fui, tuve, hice",
  "Learn the irregular preterites: ser / ir (fui), tener (tuve), hacer (hice), estar, poder, poner, venir, decir and more.", "use irregular verbs in the preterite",
  ["<b>Ser</b> and <b>ir</b> share the same forms: <b>fui, fuiste, fue, fuimos, (fuisteis,) fueron</b>.",
   "Irregular stems take endings without accents: <b>tuv-</b>, <b>estuv-</b>, <b>hic-</b> (hizo), <b>pus-</b>, <b>vin-</b>, <b>quis-</b>, <b>sup-</b> + <b>-e, -iste, -o, -imos, -ieron</b>.",
   "J-stems drop the i in ellos: <b>dijeron</b>, <b>trajeron</b>. -ir stem changers change in él and ellos: <b>pidió, durmieron</b>."],
  [("Complete: El sábado mis amigos ____ (ir) a la playa.", ["ir → fueron"], "<b>fueron</b>")],
  ["Adding accents to irregular forms: <b>tuvé</b> → <b>tuve</b>.", "Writing <b>dijieron</b> → <b>dijeron</b>."],
  [("How do I know if fue means “was” or “went”?", "From the context: Fue a Madrid (he went); Fue fantástico (it was)."),
   ("Why is hizo written with z?", "To keep the sound of the c in hic- before o.")],
  lambda: [("ser and ir", [(cm(["ser", "ir"], ["pret"]), 1)]), ("tener, estar, hacer", [(cm(["tener", "estar", "hacer", "poner", "venir"], ["pret"]), 1)]),
           ("Other irregulars", [(cm(["venir", "decir", "traer", "querer", "saber", "conducir", "dar", "ver"], ["pret"]), 1)]),
           ("Stem and spelling changes", [(cm(["pedir", "dormir", "servir", "seguir", "preferir", "leer", "oír", "construir", "creer"], ["pret"]), 1)]),
           ("Mixed review", [(cm(S.PRET_IRR, ["pret"], mode="ask"), 1), (cm(S.PRET_IRR, ["pret"]), 1)])])

U("the-imperfect", "The Imperfect", "Imperfect", "Past tenses", "jugaba, vivía, era",
  "Describe how things used to be and what was happening: -aba, -ía; only ser, ir and ver are irregular.", "form and use the imperfect",
  ["-ar: <b>-aba, -abas, -aba, -ábamos, (-abais,) -aban</b>; -er / -ir: <b>-ía, -ías, -ía, -íamos, (-íais,) -ían</b>.",
   "Only three irregulars: <b>ser → era</b>, <b>ir → iba</b>, <b>ver → veía</b>.",
   "Use it for habits (“used to”), descriptions, background and actions in progress in the past."],
  [("Complete: De niño, yo ____ (vivir) en Lima.", ["habit / background", "vivir → vivía"], "<b>vivía</b>")],
  ["Forgetting the accent on -ía: <b>vivia</b> → <b>vivía</b>.", "Using the preterite for a past habit: <b>Siempre jugué</b> → <b>Siempre jugaba</b>."],
  [("Is yo the same as él in the imperfect?", "Yes (hablaba, comía). Add the subject if it is unclear."),
   ("How do I say “used to”?", "With the imperfect: Jugaba al fútbol = I used to play soccer.")],
  lambda: [("-ar verbs", [(cm(S.REGULAR_AR, ["imp"]), 1)]), ("-er and -ir verbs", [(cm(S.REGULAR_ER + S.REGULAR_IR + S.STEM_UE, ["imp"]), 1)]),
           ("ser, ir, ver", [(cm(["ser", "ir", "ver"], ["imp"]), 1)]), ("Which tense?", [(S.tense_id_maker(S.REGULAR_AR + S.REGULAR_ER + ["ser", "ir"], ["imp", "pret", "pres"]), 1)]),
           ("Mixed review", [(cm(list(S.FR), ["imp"]), 2), (S.tense_id_maker(S.REGULAR_AR + S.REGULAR_IR, ["imp", "pret"]), 1)])])

U("preterite-or-imperfect", "Preterite or Imperfect?", "Preterite vs imperfect", "Past tenses", "Leía cuando sonó",
  "Choose the right past tense: the preterite for finished events, the imperfect for habits, descriptions and background.", "choose between the preterite and the imperfect",
  ["<b>Preterite</b>: a completed action, an event at a specific time, a sequence of events, a counted number of times.",
   "<b>Imperfect</b>: habits, descriptions (weather, age, feelings), time, and actions in progress.",
   "Together: <b>Leía (in progress) cuando sonó (interruption) el teléfono.</b>"],
  [("Complete: Mientras yo ____ (leer), sonó el teléfono.", ["action in progress", "imperfect"], "<b>leía</b>")],
  ["Using the imperfect for a one-off event: <b>Ayer iba al cine</b> → <b>Ayer fui</b>.", "Using the preterite for background description: <b>Hizo sol</b> vs <b>Hacía sol</b> when setting a scene."],
  [("Are there time words that help?", "Preterite: ayer, anoche, de repente, un día, en 1999. Imperfect: siempre, a menudo, de niño, mientras, todos los días."),
   ("Can both be correct?", "Sometimes, with a change of meaning: Conocí a Ana (I met Ana) / Conocía a Ana (I knew Ana).")],
  lambda: [("Choose the tense", [(X.pret_imp_maker(), 1)]), ("Why this tense?", [(X.pret_imp_maker(True), 1)]), ("Interrupted actions", [(X.pret_imp_maker(), 1)]),
           ("Past forms", [(cm(S.REGULAR_AR + S.REGULAR_ER + ["ser", "ir", "tener", "hacer"], ["pret", "imp"]), 1)]),
           ("Mixed review", [(X.pret_imp_maker(), 2), (X.pret_imp_maker(True), 1)])])

U("affirmative-commands", "Affirmative Commands", "Commands", "Commands and subjunctive", "¡Habla! ¡Ven aquí!",
  "Tell people what to do: tú commands (habla, come), the eight irregular ones (di, haz, ve, pon, sal, sé, ten, ven) and usted commands.", "give affirmative commands",
  ["Tú: use the él / ella form of the present: <b>habla</b>, <b>come</b>, <b>escribe</b>.",
   "Eight irregular tú commands: <b>di, haz, ve, pon, sal, sé, ten, ven</b>.",
   "Usted / ustedes: use the present subjunctive: <b>hable / hablen</b>, <b>coma / coman</b>, <b>venga / vengan</b>."],
  [("Tell a friend to come here: ____ aquí.", ["venir has an irregular tú command"], "<b>Ven</b>")],
  ["Using the tú present form: <b>Hablas más despacio</b> → <b>Habla</b>.", "Regularizing: <b>Hace los deberes</b> → <b>Haz</b>."],
  [("Where do pronouns go?", "They attach to affirmative commands: Dímelo, Levántate (and an accent keeps the stress)."),
   ("Does ve mean “go” or “see”?", "As a command, ve is “go” (ir). In the present tense, ve is “he / she sees” (ver).")],
  lambda: [("Tú commands", [(X.cmd_maker(("tu",)), 1)]), ("Irregular tú commands", [(X.cmd_maker(("tu",), irregular=True), 1)]),
           ("Usted commands", [(X.cmd_maker(("ud",)), 1)]), ("Ustedes commands", [(X.cmd_maker(("ustedes",)), 1)]),
           ("Mixed review", [(X.cmd_maker(("tu", "ud", "ustedes")), 1)])])

U("negative-commands", "Negative Commands", "Negative commands", "Commands and subjunctive", "No hables, no comas",
  "Tell people what not to do: no + present subjunctive (no hables, no vengas).", "give negative commands",
  ["Negative tú commands use the present subjunctive: <b>no hables</b>, <b>no comas</b>, <b>no escribas</b>.",
   "To form it, take the yo form, drop -o and switch the vowel: <b>tengo → no tengas</b>, <b>hago → no hagas</b>.",
   "Usted: <b>no hable</b>; ustedes: <b>no hablen</b>. Pronouns go before the verb: <b>No lo hagas</b>."],
  [("Tell a friend not to close the door: ____ la puerta.", ["cerrar → cierro → no cierres"], "<b>No cierres</b>")],
  ["Using the affirmative form: <b>No habla</b> → <b>No hables</b>.", "Using the indicative: <b>No vienes</b> → <b>No vengas</b>."],
  [("Are there irregular negative commands?", "Only the irregular subjunctives: no vayas (ir), no seas (ser), no des (dar), no estés (estar), no sepas (saber)."),
   ("Is the negative tú command the same as the subjunctive?", "Yes: no + the tú form of the present subjunctive.")],
  lambda: [("No + tú", [(X.cmd_maker(("tu_neg",)), 1)]), ("Irregular stems", [(X.cmd_maker(("tu_neg",), irregular=True), 1)]),
           ("Affirmative or negative", [(X.cmd_maker(("tu", "tu_neg")), 1)]), ("Usted and ustedes", [(X.cmd_maker(("ud_neg", "ustedes_neg")), 1)]),
           ("Mixed review", [(X.cmd_maker(("tu", "tu_neg", "ud_neg")), 1)])])

U("por-and-para", "Por and Para", "Por and para", "Grammar", "para ti, por la mañana",
  "Both can mean “for”. Para looks ahead (purpose, destination, deadline, recipient); por looks at causes and means.", "choose between por and para",
  ["<b>Para</b>: purpose (para aprender), destination (para Madrid), deadline (para el lunes), recipient (para ti), opinion (para mí).",
   "<b>Por</b>: cause (por la lluvia), exchange (por diez dólares), through / along (por el parque), means (por teléfono), part of the day, duration, “per”.",
   "Fixed phrases: <b>por favor, por fin, por ejemplo, por eso</b>."],
  [("Complete: Gracias ____ tu ayuda.", ["reason / thanks"], "<b>por</b>")],
  ["Using por for purpose: <b>Estudio por aprobar</b> → <b>para aprobar</b>.", "Using para for an exchange: <b>Pagué diez dólares para la camiseta</b> → <b>por</b>."],
  [("Is there a quick test?", "If you can say “in order to” or point to a goal, use para. If it is a cause, a way or an exchange, use por."),
   ("Which one is in the passive?", "Por: El libro fue escrito por Cervantes.")],
  lambda: [("por or para?", [(X.por_para_maker(), 1)]), ("Why por or para?", [(X.por_para_maker(True), 1)]), ("More practice", [(X.por_para_maker(), 1)]),
           ("Meanings", [(X.por_para_maker(True), 1)]), ("Mixed review", [(X.por_para_maker(), 2), (X.por_para_maker(True), 1)])])

U("saber-and-conocer", "Saber and Conocer", "Saber and conocer", "Grammar", "Sé nadar, conozco Madrid",
  "Both mean “to know”: saber for facts and skills, conocer for people, places and things you are familiar with.", "choose between saber and conocer",
  ["<b>Saber</b>: facts and information (<b>sé la respuesta</b>) and how to do something (<b>sé nadar</b>).",
   "<b>Conocer</b>: people, places, works you are familiar with: <b>Conozco a Ana</b>, <b>Conozco Madrid</b>.",
   "Yo forms are irregular: <b>sé</b>, <b>conozco</b>. Use the personal <b>a</b> before people."],
  [("Complete: Yo no ____ nadar.", ["a skill → saber", "yo → sé"], "<b>sé</b>")],
  ["Using conocer for a skill: <b>Conozco nadar</b> → <b>Sé nadar</b>.", "Writing <b>sabo</b> or <b>conoco</b> → <b>sé</b>, <b>conozco</b>."],
  [("What does conocer mean in the preterite?", "To meet for the first time: Conocí a mi mejor amigo en 2020."),
   ("How do I say “I know that …”?", "Sé que …: Sé que es verdad.")],
  lambda: [("saber or conocer?", [(X.saber_conocer_maker(), 1)]), ("Forms", [(cm(["saber", "conocer"], ["pres"], mode="ask"), 1)]),
           ("In sentences", [(X.saber_conocer_maker(), 1)]), ("Past forms", [(cm(["saber", "conocer"], ["pret", "imp"]), 1)]),
           ("Mixed review", [(X.saber_conocer_maker(), 2), (cm(["saber", "conocer"], ["pres"]), 1)])])

U("numbers-100-and-above", "Numbers 100 and Above", "Large numbers", "Basics", "ciento cincuenta, dos mil",
  "Read and write numbers from 100 to a million: cien / ciento, quinientos, mil, and years.", "use numbers above 100, prices and years",
  ["<b>cien</b> = 100, <b>ciento</b> + number = 101–199: <b>ciento veinte</b>.",
   "Hundreds agree with feminine nouns: <b>doscientas personas</b>. Learn <b>quinientos</b> (500), <b>setecientos</b> (700), <b>novecientos</b> (900).",
   "<b>mil</b> (1,000) does not take “un”: <b>mil</b>, <b>dos mil</b>. Years are read as numbers: 2026 = <b>dos mil veintiséis</b>."],
  [("Write 750.", ["700 = setecientos", "50 = cincuenta"], "<b>setecientos cincuenta</b>")],
  ["Writing <b>cinco cientos</b> → <b>quinientos</b>.", "Saying <b>un mil</b> → <b>mil</b>."],
  [("How do I say a million?", "un millón; two million = dos millones. Before a noun add de: un millón de personas."),
   ("Is there an “and” after hundreds?", "No: ciento veinte (one hundred and twenty), not ciento y veinte.")],
  lambda: [("100 to 999", [(T.number_maker(100, 999), 1)]), ("Hundreds", [(T.number_maker(100, 999), 1)]), ("1,000 and above", [(T.number_maker(1000, 9999), 1)]),
           ("Years and big numbers", [(T.number_maker(1900, 2100), 1), (T.number_maker(10000, 999999), 1)]),
           ("Mixed review", [(T.number_maker(100, 999), 1), (T.number_maker(1000, 999999), 1)])])

# ------------------------------------------------------------------ future, conditional, perfect, subjunctive
U("the-future-tense", "The Future Tense", "Future", "Future and conditional", "hablaré, tendré",
  "Talk about the future: add -é, -ás, -á, -emos, -án to the whole infinitive; a few verbs have irregular stems.", "form and use the future tense",
  ["Endings on the infinitive: <b>hablaré, comerás, vivirá, iremos, serán</b>.",
   "Irregular stems: <b>tendr-</b> (tener), <b>har-</b> (hacer), <b>dir-</b> (decir), <b>podr-</b>, <b>pondr-</b>, <b>saldr-</b>, <b>vendr-</b>, <b>sabr-</b>, <b>querr-</b>.",
   "All forms except nosotros have an accent."],
  [("Complete: El año que viene yo ____ (tener) dieciséis años.", ["tener → tendr-", "yo: -é"], "<b>tendré</b>")],
  ["Writing <b>teneré</b> → <b>tendré</b>.", "Forgetting the accent: <b>hablara</b> is a different tense; the future is <b>hablará</b>."],
  [("Is ir a + infinitive the same?", "Both talk about the future; ir a is more common in speech, the future tense in writing and for predictions."),
   ("Can the future express probability?", "Yes: ¿Dónde estará Ana? (Where can Ana be?) — Estará en casa (She is probably at home).")],
  lambda: [("Regular verbs", [(cm(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR, ["fut"]), 1)]),
           ("Irregular stems", [(cm(["tener", "hacer", "decir", "poner", "salir", "venir", "saber", "querer"], ["fut"]), 1)]),
           ("Forms", [(cm(list(S.FR), ["fut"], mode="ask"), 1)]), ("Translate", [(X.translate_maker(("fut",)), 1)]),
           ("Mixed review", [(cm(list(S.FR), ["fut"]), 2), (S.tense_id_maker(S.REGULAR_AR + S.REGULAR_ER, ["fut", "cond", "pres"]), 1)])])

U("the-conditional", "The Conditional", "Conditional", "Future and conditional", "Me gustaría viajar",
  "Say what would happen: add -ía, -ías, -ía, -íamos, -ían to the infinitive (same irregular stems as the future).", "form and use the conditional",
  ["Endings on the infinitive: <b>hablaría, comerías, viviría</b>.",
   "Same irregular stems as the future: <b>tendría, haría, diría, podría, saldría, vendría</b>.",
   "Use it for polite requests (<b>¿Podrías ayudarme?</b>), wishes (<b>me gustaría</b>) and with si + imperfect subjunctive."],
  [("Complete: Con más dinero, nosotros ____ (viajar) más.", ["viajar + -íamos"], "<b>viajaríamos</b>")],
  ["Mixing up the conditional and the imperfect: <b>comía</b> (I was eating) vs <b>comería</b> (I would eat).", "Writing <b>teneria</b> → <b>tendría</b>."],
  [("How do I say “I would like”?", "Me gustaría + infinitive, or quisiera."),
   ("What is the difference between debería and debo?", "Debería (I should) is softer advice; debo (I must) is stronger.")],
  lambda: [("Regular verbs", [(cm(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR, ["cond"]), 1)]),
           ("Irregular stems", [(cm(["tener", "hacer", "decir", "poner", "salir", "venir", "saber", "querer"], ["cond"]), 1)]),
           ("Future or conditional?", [(S.tense_id_maker(list(S.FR), ["fut", "cond"]), 1)]), ("Si clauses", [(X.si_maker("2"), 1)]),
           ("Mixed review", [(cm(list(S.FR), ["cond"]), 2), (S.tense_id_maker(S.REGULAR_ER + S.REGULAR_IR, ["cond", "imp"]), 1)])])

U("the-present-perfect", "The Present Perfect", "Present perfect", "Past tenses", "He comido, has visto",
  "Say what has happened: haber (he, has, ha, hemos, han) + past participle (-ado / -ido).", "form and use the present perfect",
  ["Form: <b>he, has, ha, hemos, (habéis,) han</b> + participle: <b>he hablado</b>, <b>hemos comido</b>.",
   "Irregular participles: <b>hecho, dicho, escrito, visto, puesto, vuelto, abierto, roto</b>.",
   "Use it for actions in a time period that is not finished (<b>hoy, esta semana, ya, nunca</b>)."],
  [("Complete: Esta semana yo ____ (escribir) tres cartas.", ["haber → he", "escribir → escrito"], "<b>he escrito</b>")],
  ["Using tener: <b>Tengo comido</b> → <b>He comido</b>.", "Regularizing: <b>He hacido</b> → <b>He hecho</b>."],
  [("Does the participle agree?", "No, after haber it never changes: Ellas han llegado."),
   ("Is it used the same in Latin America?", "Latin America often prefers the preterite for recent actions (¿Comiste?); Spain uses the present perfect more (¿Has comido?).")],
  lambda: [("Participles", [(X.participle_maker(), 1)]), ("Regular verbs", [(cm(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR, ["perf"]), 1)]),
           ("Irregular participles", [(cm(S.PP_IRR, ["perf"]), 1)]), ("Which tense?", [(S.tense_id_maker(S.REGULAR_AR + S.REGULAR_IR, ["perf", "pret", "prog"]), 1)]),
           ("Mixed review", [(cm(list(S.FR), ["perf"]), 2), (X.participle_maker(True), 1)])])

U("the-pluperfect", "The Pluperfect", "Pluperfect", "Past tenses", "Ya había salido",
  "Say what had already happened before another past event: había + past participle.", "form and use the pluperfect",
  ["Form: <b>había, habías, había, habíamos, (habíais,) habían</b> + participle.",
   "Use it for the earlier of two past actions: <b>Cuando llegué, la clase ya había empezado</b>.",
   "The same irregular participles: <b>hecho, dicho, visto, puesto, escrito, vuelto, abierto, roto</b>."],
  [("Complete: Cuando llegamos, ellos ya ____ (salir).", ["earlier action", "habían + salido"], "<b>habían salido</b>")],
  ["Using the preterite of haber: <b>hubo salido</b> → <b>había salido</b>.", "Mixing it with the present perfect: <b>han salido</b> is “have left”."],
  [("What word often goes with it?", "ya (already) and todavía no (not yet)."),
   ("Is it used in speech?", "Yes, very often in stories: Nunca había visto el mar.")],
  lambda: [("Forms", [(cm(S.REGULAR_AR + S.REGULAR_ER + S.REGULAR_IR, ["plup"]), 1)]), ("Irregular participles", [(cm(S.PP_IRR, ["plup"]), 1)]),
           ("Perfect or pluperfect?", [(S.tense_id_maker(list(S.FR), ["perf", "plup"]), 1)]), ("Participles", [(X.participle_maker(True), 1)]),
           ("Mixed review", [(cm(list(S.FR), ["plup"]), 2), (cm(list(S.FR), ["perf"]), 1)])])

U("present-subjunctive-forms", "The Present Subjunctive: Forms", "Subjunctive forms", "Commands and subjunctive", "que hable, que tenga",
  "Form the present subjunctive: take the yo form, drop -o and add the opposite vowel endings (-e for -ar, -a for -er / -ir).", "form the present subjunctive",
  ["-ar verbs take <b>e</b>: <b>hable, hables, hable, hablemos, hablen</b>.",
   "-er / -ir verbs take <b>a</b>: <b>coma, viva</b>. Irregular yo forms carry over: <b>tengo → tenga</b>, <b>hago → haga</b>.",
   "Six irregulars: <b>ser (sea), ir (vaya), estar (esté), dar (dé), saber (sepa), haber (haya)</b>."],
  [("What is the subjunctive of salir for yo?", ["yo: salgo", "drop -o, add -a"], "<b>salga</b>")],
  ["Using the indicative vowel: <b>que hablas</b> → <b>que hables</b>.", "Forgetting the yo stem: <b>que tena</b> → <b>que tenga</b>."],
  [("What is the subjunctive for?", "Wishes, emotions, doubt, advice, and expressions like es importante que. See the next units."),
   ("Do spelling changes happen?", "Yes, to keep the sound: buscar → busque, llegar → llegue, empezar → empiece.")],
  lambda: [("Regular verbs", [(X.subj_form_maker(), 1)]), ("Irregular yo stems", [(cm(S.YO_IRR, ["subj"], mode="ask"), 1)]),
           ("The six irregulars", [(cm(["ser", "ir", "estar", "dar", "saber"], ["subj"], mode="ask"), 1)]), ("In sentences", [(X.subj_maker(with_ind=False), 1)]),
           ("Mixed review", [(X.subj_form_maker(), 1), (X.subj_maker(with_ind=False), 1)])])

U("subjunctive-wishes-and-emotions", "The Subjunctive: Wishes, Emotions and Doubt", "Subjunctive triggers", "Commands and subjunctive", "Quiero que vengas",
  "Use the subjunctive after que when the main verb expresses a wish, an emotion, a doubt or a judgment, and the indicative after certainty.", "use the subjunctive after wishes, emotions, doubt and impersonal expressions",
  ["Wishes and requests: <b>quiero que, espero que, prefiero que, ojalá que</b> + subjunctive.",
   "Emotions and judgments: <b>me alegra que, es importante que, es una pena que</b>; doubt: <b>dudo que, no creo que</b>.",
   "Certainty takes the indicative: <b>creo que, sé que, es verdad que</b>. With the same subject, use an infinitive: <b>Quiero ir</b>."],
  [("Complete: Espero que tú ____ (venir) a la fiesta.", ["hope → subjunctive", "venir → vengas"], "<b>vengas</b>")],
  ["Using the subjunctive after creo que: <b>Creo que sea</b> → <b>Creo que es</b>.", "Using que with the same subject: <b>Quiero que yo vaya</b> → <b>Quiero ir</b>."],
  [("Why does “no creo que” take the subjunctive?", "It expresses doubt; creo que expresses belief, so it takes the indicative."),
   ("What about cuando?", "Cuando + subjunctive for the future: Cuando llegues, llámame. For habits it takes the indicative: Cuando llego, como.")],
  lambda: [("Wishes", [(X.subj_maker(with_ind=False), 1)]), ("Indicative or subjunctive?", [(X.subj_maker(), 1)]), ("Emotions and doubt", [(X.subj_maker(), 1)]),
           ("More triggers", [(X.subj_maker(), 1)]), ("Mixed review", [(X.subj_maker(), 2), (X.subj_form_maker(), 1)])])

U("double-object-pronouns", "Double Object Pronouns", "Double objects", "Grammar", "Se lo doy",
  "Use two pronouns together: indirect before direct (me lo, te la), and le / les become se before lo, la, los, las.", "use indirect and direct object pronouns together",
  ["Order: indirect + direct + verb: <b>Me lo das</b> (you give it to me).",
   "<b>le / les</b> become <b>se</b> before lo, la, los, las: <b>Se lo doy</b> (not le lo).",
   "With infinitives and affirmative commands they attach: <b>Voy a dártelo</b>, <b>Dímelo</b>."],
  [("Replace: Le doy el libro a Ana. → ____ doy.", ["le → se before lo", "el libro → lo"], "<b>Se lo</b>")],
  ["Saying <b>le lo</b> → <b>se lo</b>.", "Putting the direct pronoun first: <b>Lo me das</b> → <b>Me lo das</b>."],
  [("How do I know who se refers to?", "Add a + person: Se lo doy a ella."),
   ("Why are there accents in dámelo?", "Adding pronouns makes the word longer; the accent keeps the stress on the same syllable.")],
  lambda: [("Two pronouns", [(X.double_maker(), 1)]), ("se lo, se la", [(X.double_maker(), 1)]), ("Direct objects", [(X.do_maker(), 1)]),
           ("Indirect objects", [(X.io_maker(), 1)]), ("Mixed review", [(X.double_maker(), 2), (X.io_maker(), 1)])])

U("si-clauses", "Si Clauses: Real and Unreal Conditions", "Si clauses", "Future and conditional", "Si tuviera dinero, viajaría",
  "Make conditional sentences: si + present, future (likely) and si + imperfect subjunctive, conditional (unlikely or imaginary).", "use real and unreal conditional sentences",
  ["Likely: <b>si + present, future</b>: <b>Si tengo tiempo, iré al cine</b>.",
   "Unlikely or imaginary: <b>si + imperfect subjunctive, conditional</b>: <b>Si tuviera tiempo, iría al cine</b>.",
   "Never use the future or the present subjunctive after <b>si</b>."],
  [("Complete: Si ganara la lotería, ____ (comprar) una casa.", ["unreal condition", "conditional: compraría"], "<b>compraría</b>")],
  ["Using the future after si: <b>Si tendré</b> → <b>Si tengo</b>.", "Using the conditional after si: <b>Si tendría</b> → <b>Si tuviera</b>."],
  [("Can the si clause come second?", "Yes: Iré al cine si tengo tiempo. The comma is used only when si comes first."),
   ("How is the imperfect subjunctive formed?", "From the ellos preterite: tuvieron → tuviera, fueron → fuera, hablaron → hablara.")],
  lambda: [("Real conditions", [(X.si_maker("1"), 1)]), ("Unreal conditions", [(X.si_maker("2"), 1)]), ("Imperfect subjunctive", [(X.imp_subj_maker(), 1)]),
           ("Both types", [(X.si_maker("1"), 1), (X.si_maker("2"), 1)]), ("Mixed review", [(X.si_maker("2"), 1), (X.imp_subj_maker(), 1), (X.si_maker("1"), 1)])])

U("the-imperfect-subjunctive", "The Imperfect Subjunctive", "Imperfect subjunctive", "Commands and subjunctive", "Quería que vinieras",
  "After a trigger in the past (quería que, era importante que) and after si for unreal conditions, use the imperfect subjunctive: -ra endings.", "form and use the imperfect subjunctive",
  ["Start from the ellos preterite, drop <b>-ron</b>, add <b>-ra, -ras, -ra, -ramos, -ran</b>: <b>hablaron → hablara</b>, <b>tuvieron → tuviera</b>.",
   "The nosotros form has an accent: <b>habláramos, tuviéramos</b>.",
   "Use it when the trigger is past or conditional: <b>Quería que vinieras</b>, <b>Me gustaría que estudiaras</b>."],
  [("Complete: Mis padres querían que yo ____ (estudiar) más.", ["past trigger", "estudiaron → estudiara"], "<b>estudiara</b>")],
  ["Using the present subjunctive after a past trigger: <b>Quería que vengas</b> → <b>vinieras</b>.", "Building it from the infinitive: <b>tenera</b> → <b>tuviera</b>."],
  [("What about the -se forms?", "Hablase, tuviese are equally correct and common in Spain; this unit uses the -ra forms."),
   ("Is quisiera polite?", "Yes: Quisiera un café is a polite “I would like a coffee”.")],
  lambda: [("Forms", [(cm(list(S.FR), ["subj_imp"], mode="ask"), 1)]), ("After past triggers", [(X.imp_subj_maker(), 1)]), ("Si clauses", [(X.si_maker("2"), 1)]),
           ("In sentences", [(X.imp_subj_maker(), 1)]), ("Mixed review", [(X.imp_subj_maker(), 2), (cm(list(S.FR), ["subj_imp"], mode="ask"), 1)])])

U("false-friends", "False Friends", "False friends", "Vocabulary", "embarazada ≠ embarrassed",
  "Words that look like English words but mean something else: embarazada, librería, éxito, carpeta, sensible, actual …", "avoid false friends between Spanish and English",
  ["Many Spanish and English words share Latin roots and mean the same (<b>animal, hospital, posible</b>).",
   "Some look the same but differ: <b>embarazada</b> = pregnant, <b>librería</b> = bookstore, <b>éxito</b> = success.",
   "When a word looks too easy, check the meaning in context."],
  [("What does “Estoy constipado” mean?", ["constipado is a false friend"], "I have a cold.")],
  ["Saying <b>Estoy embarazado</b> for “I am embarrassed” → <b>Tengo vergüenza</b> / <b>Estoy avergonzado</b>.", "Saying <b>librería</b> for “library” → <b>biblioteca</b>."],
  [("Are all similar words false friends?", "No. Most cognates are true friends. Only a small group is misleading — learn them as a list."),
   ("What is the Spanish for “actually”?", "En realidad. Actualmente means “currently”.")],
  lambda: [("Real meanings", [(X.false_friend_maker(), 1)]), ("Saying it right", [(X.false_friend_maker(), 1)]), ("More false friends", [(X.false_friend_maker(), 1)]),
           ("Spot the trap", [(X.false_friend_maker(), 1)]), ("Mixed review", [(X.false_friend_maker(), 1)])])

U("reading-comprehension", "Reading Comprehension", "Reading", "Reading and translation", "Read for key details",
  "Read short texts in Spanish about people’s lives and answer questions about the details.", "understand short written texts and find specific details",
  ["Read the question first, then look for the key word in the text (numbers, places, likes).",
   "Watch for negatives: <b>no tengo</b>, <b>odio</b>, <b>nunca</b>.",
   "Use cognates to help you: <b>música, familia, profesora</b>."],
  [("“Me levanto a las siete.” What time does the person get up?", ["levantarse = to get up", "siete = 7"], "at 7")],
  ["Choosing an answer because a word from the text appears in it; check the whole meaning.", "Missing a negative such as <b>no</b> or <b>odio</b>."],
  [("How do I get better at reading?", "Read a little every day, learn high-frequency words and guess unknown words from context."),
   ("Do I need to understand every word?", "No. Focus on the words the question asks about.")],
  lambda: [("Profiles", [(X.reading_maker(), 1)]), ("Details", [(X.reading_maker(), 1)]), ("Likes and dislikes", [(X.reading_maker(), 1)]),
           ("Past and future", [(X.reading_maker(), 1)]), ("Mixed review", [(X.reading_maker(), 1)])])

U("translation-practice", "Translation Practice", "Translation", "Reading and translation", "Choose the right translation",
  "Choose the Spanish sentence that means the same as the English one: check the person, the tense and the words.", "translate sentences between English and Spanish",
  ["Find the verb first: who does it (person) and when (tense)?",
   "Then check the other words: articles, agreement, prepositions.",
   "Time words help: <b>ayer</b> (yesterday, preterite), <b>mañana</b> (tomorrow, future)."],
  [("Which sentence means “We ate fruit yesterday”?", ["we → nosotros", "yesterday → preterite: comimos"], "<b>Nosotros comimos fruta ayer.</b>")],
  ["Translating word for word: “I am 12” is <b>Tengo doce años</b>, not <b>Soy doce</b>.", "Choosing the right verb but the wrong person."],
  [("Is word order the same as in English?", "Mostly subject–verb–object, but adjectives usually follow the noun and pronouns go before the verb."),
   ("How do I translate “do” in questions?", "Spanish has no helper verb: Do you speak Spanish? = ¿Hablas español?")],
  lambda: [("Present", [(X.translate_maker(("pres",)), 1), (X.translate_back(("pres",)), 1)]), ("Past", [(X.translate_maker(("pret",)), 1), (X.translate_back(("pret",)), 1)]), ("Future", [(X.translate_maker(("fut", "ira")), 1), (X.translate_back(("fut", "ira")), 1)]),
           ("Likes", [(T.gustar_translate_maker(), 1)]), ("Mixed review", [(X.translate_maker(("pres", "pret", "fut", "ira")), 1), (X.translate_back(("pres", "pret", "fut", "ira")), 1)])])

# ------------------------------------------------------------------ vocabulary topics
VOCAB = [("family", "family-and-descriptions", "Family and Descriptions", "Family", "Mi madre es alta y simpática",
          "Talk about your family and describe people: relatives, physical descriptions and personality."),
         ("school", "school-and-subjects", "School and Subjects", "School", "Mi asignatura favorita es …",
          "Talk about school: subjects, classroom objects, the timetable and your opinions."),
         ("food", "food-and-drink", "Food and Drink", "Food and drink", "Tengo hambre: quiero …",
          "Talk about food and drink, meals, ordering in a restaurant and healthy eating."),
         ("home", "house-and-home", "House and Home", "House and home", "Vivo en una casa …",
          "Describe your house and your room, furniture, where things are and household chores."),
         ("town", "town-and-directions", "Town and Directions", "Town", "Sigue todo recto …",
          "Talk about places in town, ask for and give directions, and give your opinion of where you live."),
         ("free-time", "free-time-and-sports", "Free Time and Sports", "Free time", "En mi tiempo libre …",
          "Talk about hobbies, sports and how often you do things."),
         ("clothes", "clothes-and-shopping", "Clothes and Shopping", "Clothes", "¿Cuánto cuesta?",
          "Name clothes and colors, shop for clothes and talk about prices and sizes."),
         ("weather", "weather-and-seasons", "Weather and Seasons", "Weather", "Hace sol, llueve",
          "Describe the weather, the seasons and the climate, and read a forecast."),
         ("body", "the-body-and-health", "The Body and Health", "Body and health", "Me duele la cabeza",
          "Name parts of the body, say what hurts and talk about a healthy lifestyle."),
         ("travel", "holidays-and-travel", "Holidays and Travel", "Holidays", "El verano pasado fui …",
          "Talk about trips, transport, hotels and what you did on vacation."),
         ("jobs", "jobs-and-future-plans", "Jobs and Future Plans", "Jobs", "Quiero ser …",
          "Name jobs and workplaces and talk about your plans for study and work."),
         ("environment", "the-environment", "The Environment", "Environment", "Hay que reciclar",
          "Talk about environmental problems and what we can do to protect the planet."),
         ("technology", "technology-and-media", "Technology and Media", "Technology", "Uso el móvil para …",
          "Talk about phones, the internet, social media, TV and films.")]


def _vocab_unit(theme, slug, title, short, kb, ks):
    def sets():
        m1, m2, odd = S.vocab_makers(theme)
        gt = S.gender_theme_maker(theme)
        return [("Key words", [(m1, 1)]), ("More words", [(m1, 3), (gt, 1)]), ("Useful phrases", [(m2, 3), (m1, 1)]), ("Topic check", [(odd, 1), (gt, 1)]),
                ("Mixed review", [(m1, 2), (m2, 1), (odd, 1)])]
    tname = S.VOC.THEMES[theme][0]
    U(slug, title, short, "Vocabulary", kb, ks, "understand and use vocabulary about %s" % tname,
      ["Learn nouns with their article: it tells you the gender (<b>el</b> / <b>la</b>).",
       "Learn whole phrases you can reuse, not only single words.",
       "Group words by topic and practice them in both directions: Spanish → English and English → Spanish."],
      [("How do you say the topic words?", ["Look at the article", "Say the whole phrase aloud"], "Practice both directions")],
      ["Learning nouns without their article.", "Translating word for word instead of using the set phrase."],
      [("How many words should I learn at a time?", "About 10 a day, reviewed after one day, three days and a week, works well for most learners."),
       ("Why are some words different in Spain and Latin America?", "Spanish is spoken in over 20 countries. The UK pages use Spain Spanish and the US pages Latin American Spanish; both are correct.")],
      sets)


for _t, _s, _ti, _sh, _kb, _ks in VOCAB:
    _vocab_unit(_t, _s, _ti, _sh, _kb, _ks)
