# -*- coding: utf-8 -*-
"""German for English speakers: unit specifications (shared by the US and UK courses)."""
import fl_de as S
import fl_de2 as T
import fl_de3 as X
import fl_de4 as D

UNITS = {}


def U(slug, title, short, dom, kb, ks, std, think, ex, mist, faq, sets):
    UNITS[slug] = dict(slug=slug, title=title, short=short, dom=dom, kb=kb, ks=ks, std=std, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


cm = S.conj_maker
ck, sp = D.as_check, D.as_spot
PRES_V = [v for v in S.PLAIN if v not in ("wissen",)]

# ------------------------------------------------------------------ basics
U("greetings-and-introductions", "Greetings and Introductions", "Greetings", "Basics", "Hallo, ich heiße …",
  "Say hello and goodbye, give your name, age and where you are from, and choose between du and Sie.",
  "greet people, introduce yourself and others, and use polite phrases",
  ["Use <b>Guten Morgen</b>, <b>Guten Tag</b> and <b>Guten Abend</b> by time of day; <b>Hallo</b> and <b>Tschüss</b> are informal.",
   "To give your name say <b>Ich heiße …</b>; for your age use <b>sein</b>, like English: <b>Ich bin zwölf Jahre alt</b>.",
   "Use <b>du</b> with friends, family and children, <b>Sie</b> (always with a capital S) with adults you don’t know."],
  [("How do you say “I am from Vienna”?", ["from (a place) = aus", "kommen aus + place"], "<b>Ich komme aus Wien.</b>")],
  ["Saying <b>Gute Nacht</b> to greet someone in the evening; it is only for going to bed. Use <b>Guten Abend</b>.",
   "Saying <b>du</b> to a teacher; use <b>Sie</b> and <b>Frau / Herr</b> + surname."],
  [("What is the difference between “Wie geht’s?” and “Wie geht es Ihnen?”", "Both ask how someone is. Wie geht’s? is informal; Wie geht es Ihnen? is polite (Sie)."),
   ("Why is Sie written with a capital letter?", "Capital Sie is the polite “you”. Small sie means “she” or “they”. In speech you tell them apart from the verb and the situation.")],
  lambda: [("Phrases", [(T.greet_makers()[0], 1)]), ("What do you say?", [(T.greet_makers()[1], 1), (T.greet_makers()[0], 1)]),
           ("Name, age and origin", [(T.greet_makers()[0], 2), (T.haben_exp_maker(), 1)]), ("Du or Sie?", [(T.du_sie_maker(), 2), (T.greet_makers()[1], 1)]),
           ("Mixed review", [(T.greet_makers()[0], 2), (T.greet_makers()[1], 1), (T.du_sie_maker(), 1), (T.number_maker(1, 20), 1)])])

U("numbers-0-to-100", "Numbers 0 to 100", "Numbers 0–100", "Basics", "einundzwanzig, neunundneunzig",
  "Count, read and write numbers from 0 to 100 and do simple sums in German. Remember: ones before tens.", "count and use numbers from 0 to 100",
  ["0–12 must be learned: null, eins, zwei … zwölf. 13–19 add <b>-zehn</b>: <b>dreizehn</b>, but <b>sechzehn</b> and <b>siebzehn</b> lose letters.",
   "From 21, German says the ones first: 21 = <b>einundzwanzig</b> (one-and-twenty), 47 = <b>siebenundvierzig</b>.",
   "The tens end in <b>-zig</b>, except <b>dreißig</b> (30). Numbers are written as one word."],
  [("Write 68 in German.", ["ones first: acht", "+ und + sechzig"], "<b>achtundsechzig</b>")],
  ["Writing 86 as <b>achtzigsechs</b>; the ones come first: <b>sechsundachtzig</b>.", "Reading <b>dreiundfünfzig</b> as 35; it is 53."],
  [("Is it eins or ein?", "Counting and on its own: eins. Before und and in compounds: einundzwanzig, hunderteins. Before a noun: ein Buch."),
   ("How do Germans write large numbers?", "With a dot or a space: 1.000 or 1 000. On these pages large numbers use commas for English readers.")],
  lambda: [("0 to 20", [(T.number_maker(0, 20), 1)]), ("21 to 59", [(T.number_maker(21, 59), 1)]), ("60 to 100", [(T.number_maker(60, 100), 1)]),
           ("Sums", [(T.sum_maker(60), 1)]), ("Mixed review", [(T.number_maker(0, 100), 2), (T.sum_maker(80), 1)])])

U("days-months-and-dates", "Days, Months and Dates", "Days and dates", "Basics", "am dritten Mai",
  "Name the days and months, link months to seasons and say dates with ordinal numbers.", "use days of the week, months, seasons and dates",
  ["Days and months are capitalized because they are nouns: <b>Montag</b>, <b>Januar</b>. All are masculine.",
   "“On” a day is <b>am</b>: <b>am Montag</b>. “In” a month or season is <b>im</b>: <b>im Mai</b>, <b>im Winter</b>.",
   "Dates use ordinals: <b>der dritte Mai</b> (May 3). “On” a date: <b>am dritten Mai</b> (-en after am)."],
  [("Say “on July 7”.", ["on = am", "7 → siebte → after am: siebten"], "<b>am siebten Juli</b>")],
  ["Saying <b>in Montag</b>; with days use <b>am</b>.", "Saying <b>am drei Mai</b>; dates need the ordinal: <b>am dritten Mai</b>."],
  [("How do I ask for the date?", "Der Wievielte ist heute? or Welches Datum ist heute? Answer: Heute ist der zwölfte Juni."),
   ("How are dates written?", "With a dot after the number: 3. Mai = der dritte Mai. The day comes before the month: 3.5. = May 3.")],
  lambda: [("Days of the week", [(T.day_maker(), 1)]), ("Months and seasons", [(T.month_maker(), 1)]), ("Dates", [(T.date_maker(), 1)]),
           ("Days and months", [(T.day_maker(), 1), (T.month_maker(), 1)]), ("Mixed review", [(T.day_maker(), 1), (T.month_maker(), 1), (T.date_maker(), 2)])])

U("telling-the-time", "Telling the Time", "Telling the time", "Basics", "Es ist halb drei = 2:30",
  "Say and understand clock times: on the hour, quarter past, half past, quarter to, minutes and the 24-hour clock.", "tell the time and say when things happen",
  ["Start with <b>Es ist …</b>: <b>Es ist drei Uhr</b>. “At” a time is <b>um</b>: <b>um drei Uhr</b>.",
   "Past the hour use <b>nach</b>, before the hour use <b>vor</b>: <b>Viertel nach drei</b> (3:15), <b>zehn vor vier</b> (3:50).",
   "<b>halb</b> looks forward to the next hour: <b>halb vier</b> = 3:30 (half way to four), not 4:30."],
  [("Say 6:30.", ["halb + the next hour", "half way to seven"], "<b>Es ist halb sieben.</b>")],
  ["Saying <b>halb sechs</b> for 6:30 like English “half six”; it means 5:30.", "Leaving out <b>Uhr</b> on the hour: say <b>Es ist drei Uhr</b>."],
  [("How do I say 3:25?", "fünf vor halb vier (five before half to four) or, especially in timetables, drei Uhr fünfundzwanzig."),
   ("Do Germans use the 24-hour clock?", "Yes, for timetables, opening hours and appointments: Der Zug fährt um achtzehn Uhr dreißig.")],
  lambda: [("O’clock and half past", [(T.time_maker(), 1)]), ("Quarters", [(T.time_maker(), 1)]), ("Minutes", [(T.time_maker(False), 1)]),
           ("The 24-hour clock", [(T.time24_maker(), 1), (T.time_maker(False), 1)]), ("Mixed review", [(T.time_maker(), 1), (T.time_maker(False), 1), (T.time24_maker(), 1)])])

U("nouns-gender-and-articles", "Nouns, Gender and Articles", "Gender and articles", "Basics", "der Tisch, die Lampe, das Buch",
  "Every German noun is masculine, feminine or neuter. Choose der, die, das, ein or eine and learn the main patterns.", "use the three genders with definite and indefinite articles",
  ["<b>der</b> = masculine, <b>die</b> = feminine, <b>das</b> = neuter. All nouns are written with a capital letter.",
   "“A / an” is <b>ein</b> for masculine and neuter, <b>eine</b> for feminine: <b>ein Tisch</b>, <b>ein Buch</b>, <b>eine Lampe</b>.",
   "Endings help: <b>-ung, -heit, -keit, -ion</b> are feminine; <b>-chen, -lein</b> are neuter (<b>das Mädchen</b>). Learn each noun with its article."],
  [("Which article: ____ Zeitung (newspaper)?", ["-ung is always feminine"], "<b>die Zeitung</b> / <b>eine Zeitung</b>")],
  ["Learning nouns without the article: you then cannot choose der, die or das.", "Thinking gender follows meaning: <b>das Mädchen</b> (the girl) is neuter."],
  [("Is there a rule for every noun?", "No. Some endings help, but most nouns must be learned with their article. Learn the article and plural together."),
   ("Why are all nouns capitalized?", "German capitalizes every noun, not only names. It helps you spot nouns in a sentence.")],
  lambda: [("der, die or das?", [(S.article_maker("def"), 1)]), ("ein or eine?", [(S.article_maker("indef"), 1)]), ("What gender?", [(S.gender_maker(), 1)]),
           ("Articles", [(S.article_maker("def"), 1), (S.article_maker("indef"), 1)]), ("Mixed review", [(S.gender_maker(), 1), (S.article_maker("def"), 1), (S.article_maker("indef"), 1), (X.compound_maker(), 1)])])

U("plurals", "Plural Nouns", "Plurals", "Basics", "der Hund → die Hunde",
  "Form German plurals: -e, -er, -(e)n, -s or no ending, often with an umlaut. The plural article is always die.", "form and use the plural of nouns",
  ["The plural article is always <b>die</b>: <b>der Hund → die Hunde</b>, <b>das Buch → die Bücher</b>.",
   "Main patterns: most feminine nouns add <b>-(e)n</b> (<b>Lampe → Lampen</b>); many short masculine nouns add <b>-e</b> (<b>Tisch → Tische</b>); many short neuter nouns add <b>-er</b> with an umlaut (<b>Haus → Häuser</b>).",
   "Nouns in <b>-er, -el, -en, -chen</b> often stay the same (<b>Lehrer → Lehrer</b>); words from other languages add <b>-s</b> (<b>Auto → Autos</b>)."],
  [("What is the plural of die Katze?", ["feminine in -e", "add -n"], "<b>die Katzen</b>")],
  ["Adding English -s to every noun: <b>die Hunds</b>; it is <b>die Hunde</b>.", "Forgetting the umlaut: <b>die Haus</b>er → <b>die Häuser</b>."],
  [("How do I learn plurals?", "Learn them with the noun: der Hund, die Hunde. Dictionaries show it as Hund, -e or Haus, ¨-er."),
   ("Do plural nouns change in the dative?", "Yes, most add -n: mit den Kindern. Nouns ending in -n or -s do not.")],
  lambda: [("Plural forms", [(S.plural_maker(), 1)]), ("Plural forms 2", [(S.plural_maker(), 1)]), ("Singular articles", [(S.article_maker("def"), 1), (S.plural_maker(), 1)]),
           ("Pronouns for nouns", [(T.noun_pronoun_maker(), 1), (S.plural_maker(), 1)]), ("Mixed review", [(S.plural_maker(), 2), (S.gender_maker(), 1)])])

U("numbers-100-and-above", "Numbers 100 and Above", "Large numbers", "Basics", "hundert, tausend, eine Million",
  "Read and write large numbers, prices and years in German.", "use numbers above 100, prices and years",
  ["<b>hundert</b> = 100, <b>zweihundert</b> = 200, <b>tausend</b> = 1,000. Numbers up to a million are written as one word.",
   "After hundreds, the last two digits still say ones before tens: 365 = <b>dreihundertfünfundsechzig</b>.",
   "Years before 2000 are said in hundreds: 1989 = <b>neunzehnhundertneunundachtzig</b>; from 2000: <b>zweitausendfünfundzwanzig</b>."],
  [("Write 742 in German.", ["siebenhundert", "+ zweiundvierzig"], "<b>siebenhundertzweiundvierzig</b>")],
  ["Saying 1998 as <b>eintausendneunhundertachtundneunzig</b>; years use <b>neunzehnhundert…</b>.", "Writing <b>zwei Euros</b>; it is <b>zwei Euro</b>."],
  [("How do Germans write decimals?", "With a comma: 2,50 € = zwei Euro fünfzig. Thousands use a dot or a space: 1.000 or 1 000."),
   ("Is it hundert or einhundert?", "Both are correct: hundert is more common in speech, einhundert is used for clarity, for example on checks.")],
  lambda: [("100 to 999", [(T.number_maker(100, 999), 1)]), ("Thousands", [(T.number_maker(1000, 99999), 1)]), ("Prices", [(T.price_maker(), 1)]),
           ("Years", [(T.year_maker(), 1)]), ("Mixed review", [(T.number_maker(100, 999999), 2), (T.price_maker(), 1), (T.year_maker(), 1)])])

# ------------------------------------------------------------------ present tense
U("personal-pronouns-and-sein", "Personal Pronouns and Sein", "Pronouns and sein", "Present tense", "ich bin, du bist, er ist",
  "Learn the subject pronouns and the verb sein (to be) in the present.", "use subject pronouns and the present tense of sein",
  ["The pronouns are <b>ich, du, er / sie / es, wir, ihr, sie / Sie</b>. <b>ihr</b> is “you” for several friends.",
   "<b>sein</b>: ich bin, du bist, er ist, wir sind, ihr seid, sie / Sie sind.",
   "For things, use the pronoun that matches the gender: <b>der Tisch → er</b>, <b>die Lampe → sie</b>, <b>das Buch → es</b>."],
  [("Complete: Ihr ____ müde.", ["ihr → seid"], "<b>Ihr seid müde.</b>")],
  ["Using <b>es</b> for every thing: <b>der Tisch</b> is <b>er</b>.", "Mixing up <b>seid</b> (ihr) and <b>sind</b> (wir / sie)."],
  [("What is the difference between sie and Sie?", "sie = she or they; Sie (capital) = you, polite. The verb shows she (sie ist) or they / you (sie / Sie sind)."),
   ("When do I use ihr?", "For two or more people you say du to: Ihr seid lustig!")],
  lambda: [("Pronouns", [(T.pronoun_maker(), 1)]), ("sein", [(T.sein_haben_maker("sein"), 1)]), ("Pronouns for things", [(T.noun_pronoun_maker(), 1)]),
           ("sein in sentences", [(T.sein_haben_maker("sein"), 1), (T.sein_subject_maker(), 1)]), ("Mixed review", [(T.pronoun_maker(), 1), (T.sein_subject_maker(), 1), (T.sein_haben_maker("sein"), 2)])])

U("haben-and-haben-expressions", "Haben and Expressions with Haben", "Haben", "Present tense", "Ich habe Hunger",
  "Use haben (to have) in the present and in expressions where English uses “to be”: hungry, thirsty, scared, right.", "use haben and common expressions with haben",
  ["<b>haben</b>: ich habe, du hast, er hat, wir haben, ihr habt, sie / Sie haben.",
   "German says “have hunger”: <b>Ich habe Hunger</b> (I am hungry), <b>Durst</b> (thirsty), <b>Angst</b> (scared), <b>Recht</b> (right).",
   "Age uses <b>sein</b> like English: <b>Ich bin dreizehn</b>. Feeling cold or hot uses the dative: <b>Mir ist kalt</b>."],
  [("Say “We are hungry”.", ["German: have hunger", "wir → haben"], "<b>Wir haben Hunger.</b>")],
  ["Saying <b>Ich bin hungrig</b> in everyday speech; the normal phrase is <b>Ich habe Hunger</b>.", "Saying <b>Ich bin kalt</b> for “I am cold”; say <b>Mir ist kalt</b>."],
  [("Is “Ich bin kalt” wrong?", "It means you are a cold person (unfriendly) or cold to touch. To say you feel cold, use Mir ist kalt."),
   ("What does Lust haben mean?", "To feel like doing or having something: Ich habe Lust auf Pizza. Hast du Lust, ins Kino zu gehen?")],
  lambda: [("haben", [(T.sein_haben_maker("haben"), 1)]), ("haben or sein?", [(T.sein_haben_maker("haben"), 1), (T.sein_haben_maker("sein"), 1)]),
           ("Expressions with haben", [(T.haben_exp_maker(), 1)]), ("Forms of haben", [(cm(["haben"], ["pres"], "ask"), 1), (T.sein_haben_maker("haben"), 1)]),
           ("Mixed review", [(T.haben_exp_maker(), 2), (T.sein_haben_maker("haben"), 1), (T.sein_haben_maker("sein"), 1)])])

U("regular-verbs-present", "Regular Verbs in the Present", "Regular verbs", "Present tense", "ich spiele, du spielst, er spielt",
  "Conjugate regular verbs in the present: take the stem and add -e, -st, -t, -en, -t, -en.", "conjugate regular verbs in the present tense",
  ["Take the infinitive (<b>spielen</b>), remove <b>-en</b> (<b>spiel-</b>) and add the endings: <b>-e, -st, -t, -en, -t, -en</b>.",
   "Stems ending in <b>-t</b> or <b>-d</b> add an extra <b>e</b>: <b>du arbeitest</b>, <b>er findet</b>. Stems ending in <b>-s, -ß, -z</b> only add <b>-t</b> for du: <b>du tanzt</b>.",
   "The German present means both “I play” and “I am playing” and is often used for the future: <b>Morgen spiele ich Tennis</b>."],
  [("Complete: Du ____ (arbeiten) im Garten.", ["stem arbeit- ends in -t", "add -e- before -st"], "<b>Du arbeitest im Garten.</b>")],
  ["Forgetting the extra e: <b>er arbeitt</b>; it is <b>er arbeitet</b>.", "Using “do” in questions: German just puts the verb first: <b>Spielst du?</b>"],
  [("Is there a present continuous in German?", "No. Ich spiele means both “I play” and “I am playing”. Add gerade for “right now”: Ich spiele gerade."),
   ("Why is it “sie spielen” and “wir spielen”?", "The wir and sie / Sie forms are the same as the infinitive for almost all verbs.")],
  lambda: [("Endings", [(cm(S.WEAK, ["pres"], "ask"), 1)]), ("In sentences", [(cm(S.WEAK, ["pres"]), 1)]), ("Which subject?", [(S.person_id_maker(S.WEAK, ["pres"]), 1)]),
           ("Stems in -t, -d, -s", [(cm(["arbeiten", "warten", "öffnen", "tanzen", "reisen", "putzen", "benutzen"], ["pres"]), 1)]),
           ("Mixed review", [(cm(S.WEAK, ["pres"]), 2), (S.person_id_maker(S.WEAK, ["pres"]), 1)])])

U("stem-changing-verbs", "Stem-Changing Verbs", "Stem-changing verbs", "Present tense", "ich fahre, du fährst, er fährt",
  "Some verbs change their vowel in the du and er / sie / es forms: a → ä, e → i, e → ie.", "use stem-changing verbs in the present",
  ["Only <b>du</b> and <b>er / sie / es</b> change; the other forms are regular: <b>ich fahre, du fährst, er fährt, wir fahren</b>.",
   "Three patterns: <b>a → ä</b> (fahren, schlafen, tragen), <b>e → i</b> (essen, geben, helfen, nehmen, sprechen), <b>e → ie</b> (lesen, sehen).",
   "Watch the spelling: <b>du isst</b>, <b>du liest</b> (only -t because the stem ends in -s), <b>du nimmst, er nimmt</b>."],
  [("Complete: Er ____ (lesen) ein Buch.", ["e → ie for er", "lies- + t"], "<b>Er liest ein Buch.</b>")],
  ["Changing the vowel for ihr: <b>ihr fährt</b>; it is <b>ihr fahrt</b>.", "Forgetting the change: <b>er esst</b>; it is <b>er isst</b>."],
  [("How do I know if a verb changes?", "Learn it with its forms. Dictionaries show the er form: fahren (fährt), sehen (sieht)."),
   ("Do these verbs change in other tenses?", "Many are also irregular in the past: fuhr, aß, sah. Learn the principal parts: fahren, fährt, fuhr, ist gefahren.")],
  lambda: [("a → ä", [(cm(["fahren", "laufen", "schlafen", "tragen", "waschen", "fangen", "fallen"], ["pres"]), 1)]),
           ("e → i and e → ie", [(cm(["essen", "geben", "helfen", "nehmen", "sprechen", "treffen", "werfen", "vergessen", "lesen", "sehen"], ["pres"]), 1), (ck(cm(["essen", "geben", "helfen", "nehmen", "sprechen", "treffen", "werfen", "vergessen", "lesen", "sehen"], ["pres"])), 1)]),
           ("Forms", [(cm(S.STEMCH, ["pres"], "ask"), 1)]), ("Which subject?", [(S.person_id_maker(S.STEMCH, ["pres"]), 1)]),
           ("Mixed review", [(cm(S.STEMCH, ["pres"]), 1), (ck(cm(S.STEMCH, ["pres"])), 1), (cm(S.WEAK, ["pres"]), 1)])])

U("word-order-verb-second", "Word Order: The Verb in Second Place", "Verb second", "Grammar", "Heute spiele ich Tennis",
  "In a German main clause the verb is always the second idea. When something else comes first, the subject moves after the verb.", "apply verb-second word order in main clauses",
  ["The conjugated verb is the second element: <b>Ich spiele heute Tennis.</b> → <b>Heute spiele ich Tennis.</b>",
   "Time, manner, place: <b>Ich fahre heute mit dem Bus in die Stadt.</b>",
   "Other verb parts (infinitive, participle, separable prefix) go to the end: <b>Heute habe ich Tennis gespielt.</b>"],
  [("Start with “Am Samstag”: Ich gehe ins Kino.", ["Am Samstag = 1st idea", "verb second: gehe", "then the subject"], "<b>Am Samstag gehe ich ins Kino.</b>")],
  ["Keeping English order: <b>Heute ich spiele Tennis</b>.", "Putting a comma after the first element: <b>Heute, spiele ich</b>."],
  [("Does “second” mean the second word?", "No, the second element. Am nächsten Samstag (three words) is one element, so the verb comes next."),
   ("What about und, aber, oder?", "These join two main clauses and do not count: Ich bin müde, aber ich gehe ins Kino.")],
  lambda: [("Time first", [(T.v2_maker(), 1), (D.v2_rewrite(("pres",)), 1)]), ("Questions and statements", [(T.question_form_maker(), 1), (D.v2_rewrite(("pres",)), 1)]),
           ("Verb second in the perfect", [(D.v2_rewrite(("perf",)), 1), (T.v2_maker(("perf",)), 1), (D.v2_spot(("perf",)), 1)]), ("Separable verbs", [(X.sep_maker(), 1), (T.v2_maker(), 1)]),
           ("Mixed review", [(D.v2_spot(), 2), (D.v2_rewrite(), 1), (T.question_form_maker(), 1)])])

U("negation-nicht-and-kein", "Negation: Nicht and Kein", "Negation", "Grammar", "Ich habe keinen Hund",
  "Make sentences negative with nicht and kein, and answer negative questions with doch.", "make sentences negative with nicht and kein",
  ["<b>kein</b> negates nouns with <b>ein</b> or no article: <b>ein Hund → kein Hund</b>, <b>Zeit → keine Zeit</b>. It takes the same endings as ein.",
   "<b>nicht</b> negates everything else: verbs, adjectives, nouns with der / die / das or a possessive: <b>Das ist nicht mein Buch.</b>",
   "<b>nicht</b> usually goes after the object but before adjectives, places, infinitives and participles: <b>Ich kann nicht kommen.</b>"],
  [("Make negative: Ich habe einen Bruder.", ["einen Bruder → keinen Bruder"], "<b>Ich habe keinen Bruder.</b>")],
  ["Saying <b>Ich habe nicht einen Hund</b>; use <b>keinen Hund</b>.", "Answering <b>Ja</b> to disagree with a negative question; use <b>Doch!</b>"],
  [("What is the difference between nicht and nichts?", "nicht = not; nichts = nothing: Ich sehe nichts (I see nothing)."),
   ("When do I answer doch?", "When someone asks a negative question and the answer is yes: Hast du keine Zeit? – Doch, ich habe Zeit.")],
  lambda: [("nicht or kein?", [(T.neg_maker(), 1)]), ("Forms of kein", [(T.kein_maker(), 1)]), ("Where does nicht go?", [(T.neg_sentence_maker(), 1)]),
           ("Doch!", [(T.doch_maker(), 1), (T.neg_maker(), 1)]), ("Mixed review", [(T.neg_maker(), 2), (T.kein_maker(), 1), (T.neg_sentence_maker(), 1)])])

U("question-words-and-questions", "Question Words and Questions", "Questions", "Grammar", "Wo wohnst du? Spielst du Tennis?",
  "Ask questions with question words (W-Fragen) and yes / no questions with the verb first.", "ask and answer questions",
  ["Question words start with <b>W</b>: <b>wer</b> (who), <b>was</b> (what), <b>wo</b> (where), <b>wann</b> (when), <b>warum</b> (why), <b>wie</b> (how).",
   "After the question word comes the verb: <b>Wo wohnst du?</b> Yes / no questions start with the verb: <b>Wohnst du in Berlin?</b>",
   "<b>wo</b> = where (place), <b>wohin</b> = where to, <b>woher</b> = where from: <b>Woher kommst du?</b>"],
  [("Ask where someone is going.", ["direction → wohin", "verb second"], "<b>Wohin gehst du?</b>")],
  ["Using <b>wo</b> for “who”; who is <b>wer</b>, where is <b>wo</b>.", "Adding “do”: <b>Tust du spielen?</b>; just put the verb first: <b>Spielst du?</b>"],
  [("What is the difference between wie viel and wie viele?", "wie viel for things you can’t count (Wie viel kostet das?), wie viele for plurals (Wie viele Geschwister hast du?)."),
   ("Is wer always “who”?", "Yes in the nominative; the accusative is wen and the dative is wem: Wen siehst du? Wem hilfst du?")],
  lambda: [("Question words", [(T.qword_maker(), 1)]), ("Question and answer", [(T.qmatch_maker(), 1)]), ("Yes / no questions", [(T.question_form_maker(), 1)]),
           ("Where, where to, where from", [(T.qword_maker(), 1), (T.wo_wohin_maker(), 1)]), ("Mixed review", [(T.qword_maker(), 1), (T.qmatch_maker(), 1), (T.question_form_maker(), 1)])])

U("likes-with-gern-and-mogen", "Likes and Dislikes: Gern, Mögen and Möchten", "Likes and opinions", "Grammar", "Ich spiele gern Tennis",
  "Say what you like doing with gern, what you like with mögen, what you would like with möchte, and give opinions.", "express likes, dislikes, preferences and opinions",
  ["Verb + <b>gern</b> = like doing: <b>Ich schwimme gern.</b> <b>nicht gern</b> = don’t like doing.",
   "<b>mögen</b> + noun = like something: <b>Ich mag Pizza.</b> <b>möchte</b> = would like (a wish): <b>Ich möchte ein Eis.</b>",
   "Compare: <b>gern → lieber → am liebsten</b>: <b>Ich lese lieber.</b> (I prefer reading.) <b>Am liebsten schwimme ich.</b>"],
  [("Say “I prefer playing soccer”.", ["prefer = lieber", "spiele lieber Fußball"], "<b>Ich spiele lieber Fußball.</b>")],
  ["Saying <b>Ich mag schwimmen</b> for hobbies; the normal phrase is <b>Ich schwimme gern</b>.", "Mixing up <b>ich mag</b> (I like) and <b>ich möchte</b> (I would like)."],
  [("How do I say I like something with gefallen?", "Das gefällt mir (I like that) — the thing is the subject, the person is in the dative."),
   ("How do I give my opinion?", "Ich finde … (I think …), Meiner Meinung nach … (In my opinion …), Ich finde, dass …")],
  lambda: [("gern, lieber, am liebsten", [(T.gern_maker(), 1)]), ("Opinions", [(T.opinion_maker(), 1)]), ("mögen and möchten", [(T.gern_maker(), 1), (X.modal_maker(("pres",), ("möchten",)), 1)]),
           ("Comparisons", [(T.irr_comp_maker(), 1), (T.gern_maker(), 1)]), ("Mixed review", [(T.gern_maker(), 2), (T.opinion_maker(), 1)])])

U("the-accusative-case", "The Accusative Case", "Accusative", "Cases", "Ich habe einen Hund",
  "Use the accusative for the direct object: der becomes den and ein becomes einen; feminine, neuter and plural stay the same.", "use the accusative case for direct objects",
  ["The subject is nominative, the direct object is accusative: <b>Der Hund</b> (subject) sieht <b>den Mann</b> (object).",
   "Only masculine changes: <b>der → den</b>, <b>ein → einen</b>, <b>kein → keinen</b>. die, das and plural die stay the same.",
   "Because the article shows the role, the word order can change: <b>Den Mann sieht der Hund.</b> still means the dog sees the man."],
  [("Complete: Ich kaufe ____ Rucksack (a backpack).", ["Rucksack is masculine", "object → accusative: einen"], "<b>Ich kaufe einen Rucksack.</b>")],
  ["Changing feminine or neuter articles: <b>Ich sehe den Katze</b>; it is <b>die Katze</b>.", "Using the accusative after <b>sein</b>: <b>Das ist ein Hund</b> (nominative)."],
  [("Which verbs take the accusative?", "Most verbs with a direct object: haben, sehen, kaufen, brauchen, mögen, finden, es gibt …"),
   ("Do nouns change too?", "Usually not. A few masculine nouns add -n: den Jungen, den Elefanten, den Menschen.")],
  lambda: [("den, die or das?", [(T.acc_maker("def"), 1)]), ("einen, eine or ein?", [(T.acc_maker("indef"), 2), (ck(T.acc_maker("indef")), 1)]), ("Subject or object?", [(T.nom_acc_maker(), 2), (T.acc_maker("def"), 1)]),
           ("kein in the accusative", [(T.kein_maker(), 1), (T.es_gibt_maker(), 1)]), ("Mixed review", [(sp(T.acc_maker("def")), 2), (ck(T.acc_maker("indef")), 1), (T.nom_acc_maker(), 1), (T.acc_maker("indef"), 1)])])

# ------------------------------------------------------------------ german 2
U("separable-verbs", "Separable Verbs", "Separable verbs", "Present tense", "Ich stehe um sieben Uhr auf",
  "Separable verbs split in main clauses: the verb comes second and the prefix goes to the end.", "use separable verbs in the present and perfect",
  ["Verbs like <b>aufstehen, anrufen, einkaufen, fernsehen</b> have a stressed prefix that goes to the end: <b>Ich stehe um sieben Uhr auf.</b>",
   "With a modal or in a subordinate clause the verb joins up again: <b>Ich muss früh aufstehen.</b> <b>…, weil ich früh aufstehe.</b>",
   "The participle puts <b>-ge-</b> after the prefix: <b>aufgestanden, angerufen, eingekauft</b>. Inseparable prefixes (be-, ver-, er-) never split."],
  [("Complete: Ich ____ meine Oma ____ (anrufen).", ["rufe second", "an at the end"], "<b>Ich rufe meine Oma an.</b>")],
  ["Keeping the verb together: <b>Ich aufstehe um sieben</b>.", "Writing <b>geaufstanden</b>; ge- goes after the prefix: <b>aufgestanden</b>."],
  [("How do I know if a verb is separable?", "Prefixes like an, auf, aus, ein, mit, zu, ab, fern, vor, zurück separate; be-, ge-, er-, ver-, zer-, emp-, ent- do not."),
   ("Where does the stress go?", "On the separable prefix: AUFstehen, ANrufen. Inseparable verbs are stressed on the stem: verSTEHen.")],
  lambda: [("The prefix goes to the end", [(X.sep_maker("pres"), 1)]), ("Forms", [(cm(S.SEPV, ["pres"]), 1)]), ("Separable or not?", [(X.sep_or_not_maker(), 1), (X.sep_maker("pres"), 1)]),
           ("In the perfect", [(X.sep_maker("perf"), 1), (cm(S.SEPV, ["perf"]), 1)]), ("Mixed review", [(X.sep_maker("pres"), 2), (X.sep_maker("perf"), 1), (X.routine_maker(), 1)])])

U("modal-verbs", "Modal Verbs", "Modal verbs", "Present tense", "Ich kann, ich muss, ich darf",
  "Use können, müssen, dürfen, sollen, wollen and möchten with an infinitive at the end of the clause.", "use modal verbs with an infinitive",
  ["The modal is second, the infinitive goes to the end: <b>Ich kann gut schwimmen.</b>",
   "Modals are irregular in the singular and the ich and er forms have no ending: <b>ich kann, du kannst, er kann</b>; <b>ich muss</b>; <b>ich will</b>.",
   "Meanings: <b>können</b> can, <b>müssen</b> must, <b>dürfen</b> may, <b>sollen</b> should, <b>wollen</b> want to, <b>möchten</b> would like to."],
  [("Say “You (du) must not smoke here.”", ["must not = nicht dürfen", "du darfst"], "<b>Du darfst hier nicht rauchen.</b>")],
  ["Translating “must not” as <b>nicht müssen</b>; that means “don’t have to”. Use <b>nicht dürfen</b>.",
   "Reading <b>ich will</b> as “I will”; it means “I want”. The future uses <b>werden</b>."],
  [("Can I leave out the infinitive?", "Sometimes, when it is clear: Ich muss nach Hause (gehen). Kannst du Deutsch (sprechen)?"),
   ("What is the past of modals?", "konnte, musste, durfte, sollte, wollte, mochte — the umlaut disappears.")],
  lambda: [("Forms", [(X.modal_maker(), 1)]), ("Meanings", [(D.modal_mean(), 2), (X.modal_meaning_maker(), 1)]), ("können and müssen", [(X.modal_maker(("pres",), ("können", "müssen")), 1), (ck(X.modal_maker(("pres",), ("können", "müssen"))), 1)]),
           ("dürfen, sollen, wollen", [(X.modal_maker(("pres",), ("dürfen", "sollen", "wollen", "möchten")), 1), (D.modal_mean(), 1)]),
           ("Mixed review", [(X.modal_maker(), 1), (ck(X.modal_maker()), 1), (D.modal_mean(), 1)])])

U("possessive-determiners", "Possessive Determiners", "Possessives", "Cases", "mein Bruder, meine Schwester",
  "Use mein, dein, sein, ihr, unser, euer, ihr, Ihr with the endings of ein in all cases.", "use possessive determiners with the correct endings",
  ["The stems: <b>mein</b> (my), <b>dein</b> (your), <b>sein</b> (his / its), <b>ihr</b> (her), <b>unser</b> (our), <b>euer</b> (your, plural), <b>ihr</b> (their), <b>Ihr</b> (your, formal).",
   "They take the same endings as <b>ein</b> / <b>kein</b>: <b>mein Hund, meine Katze, mein Buch, meine Bücher</b>; accusative <b>meinen Hund</b>; dative <b>meinem Hund</b>.",
   "<b>sein</b> or <b>ihr</b> depends on the owner: Lena sucht <b>ihren</b> Hund; Jonas sucht <b>seinen</b> Hund."],
  [("Say “I am visiting my uncle.” (besuchen + accusative)", ["Onkel is masculine", "accusative: meinen"], "<b>Ich besuche meinen Onkel.</b>")],
  ["Choosing sein / ihr by the thing, as in French: <b>Lena und seine Hund</b>; the owner decides: <b>ihr Hund</b>.",
   "Forgetting the accusative: <b>Ich suche mein Rucksack</b>; it is <b>meinen Rucksack</b>."],
  [("Why is it euer but eure?", "euer drops its second e when an ending is added: euer Hund, eure Katze, euren Hund."),
   ("How do I say “Lena’s”?", "Add -s without an apostrophe: Lenas Bruder. In speech people also say der Bruder von Lena.")],
  lambda: [("my, your, his, her", [(T.possessive_maker(("nom",)), 1)]), ("Accusative", [(T.possessive_maker(("acc",)), 1)]), ("sein or ihr?", [(T.poss_choice_maker(), 1)]),
           ("Dative", [(T.possessive_maker(("dat",)), 1)]), ("Mixed review", [(ck(T.possessive_maker(("nom", "acc", "dat"))), 1), (T.poss_choice_maker(), 1)])])

U("accusative-prepositions", "Prepositions with the Accusative", "Accusative prepositions", "Cases", "für den Lehrer, ohne meinen Bruder",
  "Use für, durch, gegen, ohne and um, which are always followed by the accusative.", "use prepositions that take the accusative",
  ["<b>für</b> (for), <b>durch</b> (through), <b>gegen</b> (against), <b>ohne</b> (without), <b>um</b> (around, at a time) always take the accusative.",
   "Remember them as <b>DOGFU</b>: durch, ohne, gegen, für, um.",
   "Only masculine shows the change: <b>für den Vater</b>, <b>ohne einen Schirm</b>; <b>für die Mutter</b>, <b>durch das Haus</b>."],
  [("Complete: Das Geschenk ist für ____ Bruder.", ["für + accusative", "Bruder is masculine → den"], "<b>für den Bruder</b>")],
  ["Using the dative after für: <b>für dem Vater</b>.", "Translating “around” with um for movement in all cases: <b>um</b> means around a place or at a time (<b>um acht Uhr</b>)."],
  [("Is there a short form like ins?", "durchs (durch das), fürs (für das) and ums (um das) are used in speech: fürs Wochenende."),
   ("What about bis?", "bis (until) also takes the accusative, but usually comes without an article: bis Montag, bis nächste Woche.")],
  lambda: [("Which case?", [(T.prep_case_maker(("acc",)), 1), (T.prep_maker(("acc",)), 1)]), ("Articles", [(T.prep_maker(("acc",)), 2), (ck(T.prep_maker(("acc",))), 1)]),
           ("Pronouns", [(T.pers_pron_maker(("acc",)), 1)]), ("Accusative review", [(ck(T.prep_maker(("acc",))), 1), (T.acc_maker("def"), 1), (sp(T.prep_maker(("acc",))), 1)]),
           ("Mixed review", [(T.prep_maker(("acc",)), 1), (sp(T.prep_maker(("acc", "dat"))), 1), (T.prep_case_maker(("acc", "dat")), 1)])])

U("dative-case", "The Dative Case", "Dative", "Cases", "Ich gebe dem Lehrer das Buch",
  "Use the dative for the indirect object (the person who receives something) and after dative verbs like helfen and danken.", "use the dative case",
  ["Dative articles: <b>dem</b> (m, n), <b>der</b> (f), <b>den</b> + -n (plural): <b>dem Vater, der Mutter, dem Kind, den Kindern</b>. ein → <b>einem / einer</b>.",
   "The person who receives is dative, the thing is accusative: <b>Ich gebe dem Lehrer (dat) das Buch (acc).</b>",
   "Some verbs always take the dative: <b>helfen, danken, gehören, gefallen, antworten</b>: <b>Ich helfe meiner Mutter.</b>"],
  [("Complete: Ich helfe ____ Freund.", ["helfen + dative", "Freund is masculine → dem"], "<b>Ich helfe dem Freund.</b>")],
  ["Using the accusative after helfen: <b>Ich helfe den Mann</b>; it is <b>dem Mann</b>.", "Forgetting the -n in the dative plural: <b>mit den Kinder</b> → <b>den Kindern</b>."],
  [("How do I find the dative object?", "Ask “to whom?” or “for whom?”: Ich schenke meiner Oma Blumen — to whom? meiner Oma."),
   ("What is the dative of ich and du?", "mir and dir: Kannst du mir helfen? Ich gebe dir das Buch.")],
  lambda: [("dem, der, den", [(T.dat_maker("def"), 1)]), ("einem, einer", [(T.dat_maker("indef"), 1)]), ("Dative pronouns", [(T.pers_pron_maker(("dat",)), 1)]),
           ("Possessives in the dative", [(T.possessive_maker(("dat",)), 1), (ck(T.dat_maker("def")), 1)]),
           ("Mixed review", [(sp(T.dat_maker("def")), 1), (ck(T.dat_maker("indef")), 1), (T.pers_pron_maker(("dat",)), 1)])])

U("dative-prepositions", "Prepositions with the Dative", "Dative prepositions", "Cases", "mit dem Bus, zum Bahnhof",
  "Use aus, bei, mit, nach, seit, von, zu and gegenüber, which are always followed by the dative, and the short forms zum, zur, beim, vom.", "use prepositions that take the dative",
  ["<b>aus</b> (out of, from), <b>bei</b> (at someone’s), <b>mit</b> (with, by), <b>nach</b> (after, to a town / country), <b>seit</b> (since, for), <b>von</b> (from, of), <b>zu</b> (to) take the dative.",
   "Short forms: <b>zu dem = zum</b>, <b>zu der = zur</b>, <b>bei dem = beim</b>, <b>von dem = vom</b>: <b>Ich gehe zur Schule.</b>",
   "Transport uses <b>mit</b>: <b>mit dem Bus, mit dem Zug, mit dem Fahrrad</b>. On foot is <b>zu Fuß</b>."],
  [("Complete: Ich fahre mit ____ Zug.", ["mit + dative", "Zug is masculine → dem"], "<b>mit dem Zug</b>")],
  ["Saying <b>mit den Bus</b>; mit always takes the dative: <b>mit dem Bus</b>.", "Using zu for countries: <b>zu Spanien</b>; use <b>nach Spanien</b>."],
  [("What is the difference between nach and zu?", "nach for towns, countries and nach Hause; zu for people, buildings and places: zum Arzt, zur Schule."),
   ("How do I use seit?", "seit + present = for / since (still true): Ich wohne seit drei Jahren hier (I have lived here for three years).")],
  lambda: [("Which case?", [(T.prep_case_maker(("dat",)), 1), (T.prep_maker(("dat",)), 1)]), ("Articles", [(T.prep_maker(("dat",)), 2), (ck(T.prep_maker(("dat",))), 1)]),
           ("zum, zur, beim, vom", [(T.prep_maker(("dat",), True), 1)]), ("Countries and places", [(T.country_maker(), 1), (ck(T.prep_maker(("dat",))), 1)]),
           ("Mixed review", [(sp(T.prep_maker(("dat",))), 2), (T.prep_maker(("acc", "dat")), 1), (T.prep_case_maker(), 1)])])

U("two-way-prepositions", "Two-Way Prepositions", "Two-way prepositions", "Cases", "Ich gehe ins Kino. Ich bin im Kino.",
  "in, an, auf, über, unter, vor, hinter, neben and zwischen take the accusative for movement (wohin?) and the dative for position (wo?).", "use two-way prepositions with the accusative or dative",
  ["Movement to a place (<b>wohin?</b>) = accusative: <b>Ich lege das Buch auf den Tisch.</b>",
   "Position (<b>wo?</b>) = dative: <b>Das Buch liegt auf dem Tisch.</b>",
   "Verb pairs help: <b>legen / liegen</b>, <b>stellen / stehen</b>, <b>setzen / sitzen</b>, <b>hängen</b>. Short forms: <b>ins</b> (in das), <b>im</b> (in dem), <b>am</b> (an dem)."],
  [("Complete: Ich hänge das Bild an ____ Wand.", ["movement → wohin? → accusative", "Wand is feminine → die"], "<b>an die Wand</b>")],
  ["Using the dative for movement: <b>Ich gehe im Kino</b>; it is <b>ins Kino</b>.", "Using the accusative for position: <b>Ich bin in die Stadt</b> → <b>in der Stadt</b>."],
  [("Is every movement verb followed by the accusative?", "Only movement to a new place. Movement inside a place is dative: Wir laufen im Park (we run around in the park)."),
   ("How do I remember the nine prepositions?", "Picture a box: in, an, auf, über, unter, vor, hinter, neben, zwischen — all describe a position or a direction.")],
  lambda: [("Wo or wohin?", [(T.wo_wohin_maker(), 1)]), ("Position: dative", [(T.two_way_maker("dat"), 1)]), ("Movement: accusative", [(T.two_way_maker("acc"), 1)]),
           ("Short forms", [(ck(T.two_way_maker()), 1), (T.prep_maker(("dat",), True), 1)]), ("Mixed review", [(sp(T.two_way_maker()), 2), (T.two_way_maker(), 1), (T.wo_wohin_maker(), 1)])])

U("personal-pronouns-accusative-and-dative", "Personal Pronouns in the Accusative and Dative", "Object pronouns", "Cases", "Ich sehe ihn. Ich helfe ihm.",
  "Replace objects with pronouns: mich / mir, dich / dir, ihn / ihm, sie / ihr, uns, euch, sie / ihnen.", "use personal pronouns in the accusative and dative",
  ["Accusative: <b>mich, dich, ihn, sie, es, uns, euch, sie / Sie</b>: <b>Ich sehe ihn.</b>",
   "Dative: <b>mir, dir, ihm, ihr, ihm, uns, euch, ihnen / Ihnen</b>: <b>Ich helfe ihm.</b>",
   "The case comes from the verb or preposition: <b>für mich</b> (acc), <b>mit mir</b> (dat), <b>Das gefällt mir</b> (dat)."],
  [("Replace the noun: Ich gebe dem Lehrer das Heft.", ["dem Lehrer → dative masculine → ihm"], "<b>Ich gebe ihm das Heft.</b>")],
  ["Using ihn after a dative verb: <b>Ich helfe ihn</b>; it is <b>ihm</b>.", "Confusing <b>ihr</b> (her, dative) with <b>ihr</b> (you all)."],
  [("When two objects are pronouns, which comes first?", "The accusative pronoun comes first: Ich gebe es ihm."),
   ("What is the polite form?", "Sie (accusative) and Ihnen (dative), always with a capital letter: Wie geht es Ihnen?")],
  lambda: [("Accusative pronouns", [(T.pers_pron_maker(("acc",)), 1)]), ("Dative pronouns", [(T.pers_pron_maker(("dat",)), 1)]),
           ("Accusative or dative?", [(ck(T.pers_pron_maker()), 1)]), ("Pronouns for things", [(T.noun_pronoun_maker(), 1)]),
           ("Mixed review", [(T.pers_pron_maker(), 1), (ck(T.pers_pron_maker()), 1), (T.haben_exp_maker(), 1)])])

U("reflexive-verbs-and-daily-routine", "Reflexive Verbs and Daily Routine", "Reflexive verbs", "Grammar", "Ich ziehe mich an",
  "Use reflexive verbs with mich, dich, sich, uns, euch, sich, and describe your daily routine.", "use reflexive verbs and describe a daily routine",
  ["Reflexive pronouns: <b>mich, dich, sich, uns, euch, sich</b>: <b>Ich wasche mich. Er beeilt sich.</b>",
   "When there is another object, the pronoun is dative: <b>Ich putze mir die Zähne. Du wäschst dir die Hände.</b>",
   "Many reflexive verbs have no reflexive in English: <b>sich beeilen</b> (hurry), <b>sich freuen</b> (be happy), <b>sich interessieren für</b> (be interested in)."],
  [("Complete: Wir ____ ____ auf die Ferien (sich freuen).", ["wir → freuen", "reflexive: uns"], "<b>Wir freuen uns auf die Ferien.</b>")],
  ["Leaving out the pronoun: <b>Ich beeile</b>; it is <b>Ich beeile mich</b>.", "Using mich with another object: <b>Ich putze mich die Zähne</b> → <b>mir</b>."],
  [("Is sich used for all third persons?", "Yes: er, sie, es, sie (plural) and Sie all use sich: Sie freuen sich."),
   ("What does sich treffen mean?", "To meet up: Wir treffen uns um acht. Without sich, treffen means to meet someone: Ich treffe Anna.")],
  lambda: [("Reflexive pronouns", [(X.refl_maker(), 1)]), ("Daily routine", [(X.routine_maker(), 1)]), ("mich or mir?", [(X.refl_dat_maker(), 1), (X.refl_maker(), 1)]),
           ("Routine verbs", [(cm(["aufstehen", "anziehen"], ["pres"]), 1), (X.routine_maker(), 1)]), ("Mixed review", [(X.refl_maker(), 2), (X.refl_dat_maker(), 1), (X.routine_maker(), 1)])])

U("the-imperative", "The Imperative", "Imperative", "Grammar", "Komm her! Kommt her! Kommen Sie her!",
  "Give commands and instructions to one friend (du), several friends (ihr) and adults (Sie).", "give commands with the du, ihr and Sie imperative",
  ["<b>du</b>: the du form without <b>-st</b> and without du: <b>du kommst → Komm!</b> e → i verbs keep the change: <b>Lies! Nimm! Iss!</b>",
   "<b>ihr</b>: the ihr form without ihr: <b>Kommt! Lest!</b> <b>Sie</b>: infinitive + Sie: <b>Kommen Sie! Lesen Sie!</b>",
   "Separable prefixes go to the end: <b>Steh auf! Ruf mich an!</b> <b>sein</b> is irregular: <b>Sei leise! Seid leise! Seien Sie leise!</b>"],
  [("Tell one friend to read the text.", ["lesen → du liest", "drop -st → lies"], "<b>Lies den Text!</b>")],
  ["Keeping du: <b>Komm du her!</b>", "Keeping the umlaut of a → ä verbs: <b>Fähr!</b>; it is <b>Fahr!</b>"],
  [("Can I add -e to the du-command?", "Yes, in careful writing: Komme! Warte! Verbs with stems in -t or -d need it: Warte! Arbeite!"),
   ("How do I make it softer?", "Add bitte or mal: Komm bitte her! Hör mal zu! For adults use Könnten Sie …?")],
  lambda: [("du-commands", [(X.imper_maker(("du",)), 1)]), ("ihr-commands", [(X.imper_maker(("ihr",)), 1)]), ("Sie-commands", [(X.imper_maker(("Sie",)), 1)]),
           ("Separable verbs and sein", [(X.imper_maker(), 1)]), ("Mixed review", [(X.imper_maker(), 2)])])

U("the-perfect-tense-with-haben", "The Perfect Tense with Haben", "Perfect: haben", "Past tenses", "Ich habe Fußball gespielt",
  "Talk about the past with haben + past participle: ge-…-t for regular verbs, ge-…-en for irregular verbs.", "form the perfect tense with haben",
  ["Perfect = <b>haben</b> (second) + participle (at the end): <b>Ich habe Fußball gespielt.</b>",
   "Regular verbs: <b>ge- + stem + -t</b> (<b>gespielt, gekauft, gearbeitet</b>). Irregular verbs: <b>ge- + stem + -en</b>, often with a new vowel (<b>gegessen, getrunken, geschrieben</b>).",
   "No ge- for verbs in <b>-ieren</b> (<b>studiert</b>) and inseparable prefixes (<b>besucht, verstanden, bekommen</b>)."],
  [("Say “I wrote a letter.”", ["haben → habe", "schreiben → geschrieben (irregular)"], "<b>Ich habe einen Brief geschrieben.</b>")],
  ["Putting the participle next to haben: <b>Ich habe gespielt Fußball</b>.", "Making irregular participles regular: <b>gegesst</b> → <b>gegessen</b>."],
  [("Is the perfect the same as the English present perfect?", "No. In speech, Germans use the perfect for most past events: Gestern habe ich Tennis gespielt (Yesterday I played tennis)."),
   ("How do I learn irregular participles?", "Learn the principal parts: trinken, trank, getrunken. Many follow patterns: singen, sang, gesungen.")],
  lambda: [("Regular participles", [(X.pp_maker(("weak",)), 1)]), ("Irregular participles", [(X.pp_maker(("strong", "mixed")), 1)]),
           ("No ge-", [(X.pp_maker(("nonge",)), 1), (X.pp_maker(("weak",)), 1)]), ("In sentences", [(cm(S.HABEN_V, ["perf"]), 1)]),
           ("Mixed review", [(cm(S.HABEN_V, ["perf"]), 2), (X.pp_maker(), 1), (T.v2_maker(("perf",)), 1)])])

U("the-perfect-tense-with-sein", "The Perfect Tense with Sein", "Perfect: sein", "Past tenses", "Ich bin nach Berlin gefahren",
  "Verbs of movement and change of state form the perfect with sein: gehen, fahren, kommen, fliegen, bleiben.", "choose between haben and sein in the perfect",
  ["Verbs of movement from A to B use <b>sein</b>: <b>Ich bin nach Hause gegangen. Wir sind nach Spanien geflogen.</b>",
   "Change of state also uses sein: <b>aufwachen, einschlafen, werden, sterben</b>. <b>sein</b> and <b>bleiben</b> also take sein: <b>Ich bin zu Hause geblieben.</b>",
   "Most other verbs take <b>haben</b>, especially verbs with an accusative object."],
  [("Say “She came home late.”", ["kommen = movement → sein", "sie ist … gekommen"], "<b>Sie ist spät nach Hause gekommen.</b>")],
  ["Using haben with movement verbs: <b>Ich habe nach Berlin gefahren</b>.", "Using sein with all intransitive verbs: <b>Ich bin geschlafen</b> → <b>Ich habe geschlafen</b>."],
  [("Is it “ich bin geschwommen” or “ich habe geschwommen”?", "ich bin geschwommen in standard German (movement). In parts of southern Germany and Austria, sein is used even more."),
   ("Does the participle agree with the subject?", "No. Unlike French, German participles never change: sie ist gegangen, wir sind gegangen.")],
  lambda: [("haben or sein?", [(X.aux_maker(), 1)]), ("Movement verbs", [(cm(S.SEIN_V, ["perf"]), 1)]), ("Participles", [(X.pp_maker(("strong", "sep")), 1)]),
           ("haben and sein in sentences", [(cm(S.SEIN_V + S.HABEN_V[:20], ["perf"]), 1), (X.aux_maker(), 1)]),
           ("Mixed review", [(X.aux_maker(), 2), (cm(S.SEIN_V, ["perf"]), 1), (X.sep_maker("perf"), 1)])])

U("simple-past-of-sein-haben-and-modals", "Simple Past of Sein, Haben and Modals", "War, hatte, konnte", "Past tenses", "Ich war krank. Ich hatte keine Zeit.",
  "In speech, Germans use the simple past (Präteritum) for sein, haben and the modal verbs: war, hatte, konnte, musste, wollte.", "use war, hatte and the simple past of modals",
  ["<b>sein</b>: ich war, du warst, er war, wir waren, ihr wart, sie waren. <b>haben</b>: ich hatte, du hattest, er hatte …",
   "Modals lose the umlaut: <b>konnte, musste, durfte, sollte, wollte, mochte</b>; endings like hatte: <b>du konntest, wir konnten</b>.",
   "So people say <b>Ich war im Kino</b> rather than <b>Ich bin im Kino gewesen</b>, and <b>Ich musste lernen</b> rather than a perfect."],
  [("Say “We had no time.”", ["haben → wir hatten", "no time → keine Zeit"], "<b>Wir hatten keine Zeit.</b>")],
  ["Writing <b>ich habte</b>; it is <b>ich hatte</b>.", "Keeping the umlaut: <b>ich könnte</b> means “I could (would be able to)”; the past is <b>ich konnte</b>."],
  [("Are ich and er the same in the simple past?", "Yes, always: ich war / er war, ich konnte / er konnte."),
   ("What is the difference between wurde and war?", "war = was (sein). wurde = became (werden) and is used for the passive: Das Haus wurde gebaut.")],
  lambda: [("war or hatte?", [(X.prat_basic_maker(), 1)]), ("Forms of sein and haben", [(cm(["sein", "haben"], ["prat"], "ask"), 1)]),
           ("Modals in the past", [(X.modal_maker(("prat",), ("können", "müssen", "dürfen", "sollen", "wollen")), 1)]),
           ("In sentences", [(X.prat_basic_maker(), 1), (cm(["sein", "haben"], ["prat"]), 1)]), ("Mixed review", [(X.prat_basic_maker(), 2), (X.modal_maker(("prat",), ("können", "müssen", "wollen")), 1)])])

U("comparatives-and-superlatives", "Comparatives and Superlatives", "Comparisons", "Grammar", "größer als, am größten",
  "Compare people and things: adjective + -er + als, so … wie, am … -sten, and the irregular gut, gern, viel.", "compare with comparatives and superlatives",
  ["Comparative = adjective + <b>-er</b>, “than” = <b>als</b>: <b>Berlin ist größer als Bonn.</b> Short adjectives often add an umlaut: <b>alt → älter</b>.",
   "Equal: <b>so … wie</b>: <b>Ich bin so groß wie du.</b> Superlative after sein: <b>am … -sten</b>: <b>Er ist am größten.</b>",
   "Irregular: <b>gut, besser, am besten</b>; <b>gern, lieber, am liebsten</b>; <b>viel, mehr, am meisten</b>; <b>hoch, höher, am höchsten</b>."],
  [("Say “My sister is older than me.”", ["alt → älter (umlaut)", "than = als"], "<b>Meine Schwester ist älter als ich.</b>")],
  ["Using <b>mehr</b> like English “more”: <b>mehr interessant</b> → <b>interessanter</b>.", "Using <b>wie</b> after a comparative: <b>größer wie</b> → <b>größer als</b>."],
  [("Do comparatives take endings before a noun?", "Yes: ein größeres Haus, der schnellste Zug. After sein they have no ending."),
   ("When is it -esten?", "After -d, -t, -s, -ß, -z: am ältesten, am heißesten, am kürzesten.")],
  lambda: [("Comparatives", [(T.compar_maker(), 1)]), ("Irregular forms", [(T.irr_comp_maker(), 1)]), ("so … wie", [(T.compar_maker(), 1)]),
           ("Superlatives", [(T.compar_maker(), 1), (T.irr_comp_maker(), 1)]), ("Mixed review", [(T.compar_maker(), 2), (T.irr_comp_maker(), 1)])])

U("subordinate-clauses-weil-dass-wenn", "Subordinate Clauses: Weil, Dass, Wenn", "Subordinate clauses", "Grammar", "…, weil ich müde bin",
  "Join sentences with weil, dass, wenn, obwohl and ob. In the subordinate clause the verb goes to the end.", "build subordinate clauses with the verb at the end",
  ["After <b>weil</b> (because), <b>dass</b> (that), <b>wenn</b> (if / when), <b>obwohl</b> (although) and <b>ob</b> (whether) the verb goes to the end: <b>…, weil ich müde bin.</b>",
   "A comma always separates the two clauses. Separable verbs join up: <b>…, weil ich früh aufstehe.</b> In the perfect, haben / sein is last: <b>…, weil ich gespielt habe.</b>",
   "If the subordinate clause comes first, the main verb comes right after the comma: <b>Wenn es regnet, bleibe ich zu Hause.</b>"],
  [("Join: Ich bleibe zu Hause. Ich bin krank. (weil)", ["weil → verb to the end", "bin is last"], "<b>Ich bleibe zu Hause, weil ich krank bin.</b>")],
  ["Keeping main-clause order: <b>…, weil ich bin müde</b>.", "Forgetting the comma before weil / dass."],
  [("What is the difference between weil and denn?", "Both mean because. weil sends the verb to the end; denn keeps normal word order: …, denn ich bin müde."),
   ("Is dass the same as das?", "No. dass (double s) is the conjunction “that”; das is the article or the pronoun “that / which”.")],
  lambda: [("Choose the conjunction", [(D.sub_conj(), 1)]),
           ("weil and dass", [(D.sub_order(("weil", "dass")), 3), (D.sub_join(("weil",)), 2), (D.sub_conj(("weil", "dass")), 1)]),
           ("wenn, obwohl and ob", [(D.sub_order(("wenn", "obwohl", "ob")), 3), (D.sub_front_maker(("wenn", "obwohl")), 3), (D.sub_join(("obwohl",)), 2)]),
           ("Separable verbs and the perfect", [(D.sub_order(None, True), 3), (D.sub_join(("weil", "obwohl", "wenn"), True), 2), (D.sub_spot(), 2)]),
           ("Mixed review", [(D.sub_spot(), 3), (D.sub_front_maker(), 3), (D.sub_conj(), 2), (D.sub_order(), 2)])])

# ------------------------------------------------------------------ german 3
U("the-simple-past", "The Simple Past (Präteritum)", "Simple past", "Past tenses", "Er ging, sie kam, wir spielten",
  "Read and write stories in the simple past: regular verbs add -te, irregular verbs change their stem.", "form and recognize the simple past of regular and irregular verbs",
  ["Regular: stem + <b>-te</b> + endings: <b>ich spielte, du spieltest, er spielte, wir spielten, ihr spieltet, sie spielten</b>.",
   "Irregular verbs change the stem and have no ending for ich and er: <b>ich ging, er ging, wir gingen</b>; <b>kommen → kam</b>, <b>sehen → sah</b>, <b>finden → fand</b>.",
   "The simple past is used in writing (stories, reports, news); in speech most verbs use the perfect, except sein, haben and modals."],
  [("Write: Wir ____ (gehen) in den Park.", ["gehen → ging (irregular)", "wir → gingen"], "<b>Wir gingen in den Park.</b>")],
  ["Adding -te to irregular verbs: <b>er gehte</b>; it is <b>er ging</b>.", "Adding an ending to ich / er: <b>er ginge</b> is Konjunktiv II, not the past."],
  [("Which verbs are “mixed”?", "bringen (brachte), denken (dachte), kennen (kannte), rennen (rannte), wissen (wusste): -te endings with a changed stem."),
   ("How do I recognize the simple past in a text?", "Look for -te (spielte) or a changed stem without -t (ging, kam, sah). Fairy tales start: Es war einmal …")],
  lambda: [("Regular verbs", [(cm(S.WEAK, ["prat"]), 1)]), ("Irregular verbs", [(cm(S.STRONG, ["prat"]), 1)]), ("Forms", [(cm(S.STRONG + S.MIXED, ["prat"], "ask"), 1)]),
           ("Which tense?", [(S.tense_id_maker(S.PLAIN, ["prat", "pres", "perf"]), 1)]), ("Mixed review", [(cm(S.PLAIN, ["prat"]), 2), (X.prat_basic_maker(), 1)])])

U("the-pluperfect", "The Pluperfect", "Pluperfect", "Past tenses", "Ich hatte schon gegessen",
  "Talk about something that happened before another past event: hatte or war + past participle.", "use the pluperfect for earlier past events",
  ["Pluperfect = <b>hatte</b> / <b>war</b> (simple past of the helper) + participle: <b>Ich hatte schon gegessen.</b>",
   "Verbs that take sein in the perfect take <b>war</b>: <b>Der Zug war schon abgefahren.</b>",
   "It is common after <b>nachdem</b> (after): <b>Nachdem ich gegessen hatte, ging ich ins Bett.</b> In the subordinate clause hatte / war goes last."],
  [("Complete: Als wir ankamen, ____ der Film schon ____ (anfangen).", ["earlier event → pluperfect", "anfangen takes haben → hatte … angefangen"], "<b>hatte … angefangen</b>")],
  ["Using the perfect for the earlier event: <b>Nachdem ich gegessen habe, ging ich …</b>", "Choosing hatte for movement verbs: <b>Der Zug hatte abgefahren</b> → <b>war … abgefahren</b>."],
  [("Is the pluperfect common in speech?", "Less than in English, but it is normal after nachdem and when telling stories."),
   ("What comes after nachdem?", "The pluperfect if the main clause is in the past (Nachdem er gegessen hatte, …); the perfect if the main clause is in the present.")],
  lambda: [("hatte or war?", [(X.pqp_maker(), 1)]), ("Forms", [(cm(S.PLAIN, ["plus"], "ask"), 1)]), ("In sentences", [(cm(S.PLAIN, ["plus"]), 1)]),
           ("Which tense?", [(S.tense_id_maker(S.PLAIN, ["plus", "perf", "prat"]), 1), (X.pqp_maker(), 1)]), ("Mixed review", [(X.pqp_maker(), 2), (cm(S.PLAIN, ["plus"]), 1)])])

U("the-future-tense", "The Future Tense", "Future", "Future and conditional", "Ich werde Arzt werden",
  "Talk about the future with werden + infinitive, or with the present tense and a time word.", "talk about the future with werden and the present tense",
  ["Future = <b>werden</b> (second) + infinitive (at the end): <b>Ich werde morgen lernen.</b>",
   "<b>werden</b>: ich werde, du wirst, er wird, wir werden, ihr werdet, sie werden.",
   "With a time word the present is enough and very common: <b>Morgen fahre ich nach Berlin.</b> The future often expresses a promise or a guess."],
  [("Say “We will travel to Italy.”", ["wir → werden", "infinitive reisen at the end"], "<b>Wir werden nach Italien reisen.</b>")],
  ["Using <b>wollen</b> for “will”: <b>Ich will kommen</b> means I want to come.", "Putting the infinitive next to werden: <b>Ich werde lernen morgen</b>."],
  [("What does werden mean on its own?", "To become: Ich werde Ärztin (I am going to be a doctor). Er wird müde (He is getting tired)."),
   ("Can werden express a guess?", "Yes: Er wird krank sein (He is probably sick).")],
  lambda: [("Forms of werden", [(cm(S.PLAIN, ["fut"], "ask"), 1)]), ("Word order", [(X.fut_maker(), 1)]), ("In sentences", [(cm(S.PLAIN, ["fut"]), 1)]),
           ("Which tense?", [(S.tense_id_maker(S.PLAIN, ["fut", "pres", "perf"]), 1), (X.fut_maker(), 1)]), ("Mixed review", [(X.fut_maker(), 1), (cm(S.PLAIN + S.SEPV, ["fut"]), 2)])])

U("adjective-endings", "Adjective Endings", "Adjective endings", "Cases", "der große Hund, ein großer Hund",
  "Adjectives before a noun take endings that depend on the article, the gender and the case.", "use adjective endings after der-words, ein-words and with no article",
  ["After <b>der / die / das</b> the ending is <b>-e</b> in the nominative (and acc. feminine / neuter) and <b>-en</b> everywhere else: <b>der große Hund, den großen Hund</b>.",
   "After <b>ein / kein / mein</b> the adjective shows the gender when the article doesn’t: <b>ein großer Hund</b> (m), <b>ein großes Haus</b> (n), <b>eine große Katze</b>.",
   "With no article the adjective takes the article’s ending: <b>kalter Kaffee, kaltes Wasser, mit kalter Milch</b>. After sein there is no ending: <b>Der Hund ist groß.</b>"],
  [("Complete: Ich habe einen ____ Bruder (klein).", ["masculine accusative", "after einen → -en"], "<b>einen kleinen Bruder</b>")],
  ["Adding an ending after sein: <b>Das Auto ist neues</b>.", "Using -e after ein for masculine: <b>ein große Hund</b> → <b>ein großer Hund</b>."],
  [("Is there a shortcut?", "In the dative and genitive and in all plurals after an article, the ending is always -en."),
   ("What about teuer and dunkel?", "They drop the e: ein teures Auto, ein dunkles Zimmer.")],
  lambda: [("After der, die, das", [(X.adj_end_maker(("def",)), 1)]), ("After ein and kein", [(X.adj_end_maker(("indef",)), 1)]),
           ("Accusative and dative", [(ck(X.adj_end_maker(("def", "indef"), ("acc", "dat"))), 1)]), ("No article", [(X.adj_end_maker(("none",), ("acc", "dat")), 1)]),
           ("Mixed review", [(sp(X.adj_end_maker(("def", "indef"))), 2), (ck(X.adj_end_maker(("def", "indef"))), 1), (X.adj_end_maker(("none",), ("acc", "dat")), 1)])])

U("the-genitive-case", "The Genitive Case", "Genitive", "Cases", "das Auto meines Vaters",
  "Show possession with the genitive (des / der + -s) and use wegen, trotz, während and statt.", "use the genitive case",
  ["Genitive articles: <b>des</b> (m, n) + <b>-s / -es</b> on the noun, <b>der</b> (f, pl): <b>das Auto des Vaters, die Tasche der Mutter</b>.",
   "With names add <b>-s</b> without an apostrophe: <b>Annas Bruder</b>. In speech, <b>von + dative</b> is common: <b>der Bruder von Anna</b>.",
   "<b>wegen</b> (because of), <b>trotz</b> (despite), <b>während</b> (during) and <b>statt</b> (instead of) take the genitive: <b>wegen des Regens</b>."],
  [("Say “the color of the car”.", ["Auto is neuter → des", "+ -s on the noun"], "<b>die Farbe des Autos</b>")],
  ["Forgetting the -s: <b>des Vater</b> → <b>des Vaters</b>.", "Using an apostrophe with names: <b>Anna’s Bruder</b> → <b>Annas Bruder</b>."],
  [("When is it -es and when -s?", "One-syllable nouns often take -es (des Hauses, des Mannes); longer nouns take -s (des Lehrers, des Computers)."),
   ("Is wegen + dative wrong?", "In speech many people say wegen dem Wetter; in writing and exams use the genitive: wegen des Wetters.")],
  lambda: [("des or der?", [(X.gen_maker(), 1)]), ("Possession", [(X.gen_s_maker(), 1), (ck(X.gen_maker()), 1)]), ("wegen, trotz, während", [(X.gen_prep_maker(), 1)]),
           ("Cases review", [(X.gen_maker(), 1), (ck(T.dat_maker("def")), 1), (T.acc_maker("def"), 1)]), ("Mixed review", [(sp(X.gen_maker()), 2), (X.gen_s_maker(), 1), (ck(X.gen_maker()), 1)])])

U("relative-pronouns", "Relative Clauses", "Relative clauses", "Grammar", "der Mann, der hier wohnt",
  "Join sentences with relative pronouns (der, die, das, den, dem, denen, dessen, deren); the verb goes to the end.", "build relative clauses",
  ["The relative pronoun takes the gender and number of the noun: <b>der Mann, der …</b>; <b>die Frau, die …</b>; <b>das Kind, das …</b>.",
   "Its case comes from its role in the relative clause: <b>der Film, den ich gesehen habe</b> (acc), <b>der Freund, dem ich helfe</b> (dat), <b>die Kinder, denen …</b> (dat pl).",
   "The verb goes to the end, and commas surround the relative clause: <b>Der Film, den ich gesehen habe, war toll.</b>"],
  [("Complete: Die Frau, ____ Auto rot ist, wohnt hier.", ["whose → genitive", "Frau is feminine → deren"], "<b>deren</b>")],
  ["Using the gender of the next noun instead of the noun before: <b>der Mann, die Tochter …</b> → <b>der Mann, dessen Tochter …</b>",
   "Using <b>was</b> or <b>dass</b> as a relative pronoun after a noun: <b>das Buch, das ich lese</b>."],
  [("Can I leave out the relative pronoun like English?", "No. English “the film I saw” must be der Film, den ich gesehen habe."),
   ("When is was used?", "After das, alles, nichts, etwas and a whole clause: Das ist alles, was ich weiß.")],
  lambda: [("Subject or object?", [(X.relative_maker(("nom", "acc")), 1)]), ("Which case?", [(X.rel_case_maker(), 1)]), ("Dative and genitive", [(X.relative_maker(("dat", "gen")), 1), (X.rel_case_maker(), 1)]),
           ("Join the sentences", [(X.relative_order_maker(), 1), (X.relative_maker(), 1)]), ("Mixed review", [(X.relative_maker(), 2), (X.relative_order_maker(), 1), (X.rel_case_maker(), 1)])])

U("konjunktiv-ii-and-wenn-clauses", "Konjunktiv II and Unreal Conditions", "Konjunktiv II", "Future and conditional", "Wenn ich Zeit hätte, würde ich …",
  "Talk about wishes, unreal situations and polite requests with würde, hätte, wäre, könnte.", "use Konjunktiv II for wishes, advice and unreal conditions",
  ["Most verbs use <b>würde + infinitive</b>: <b>Ich würde gern reisen.</b> (I would like to travel.)",
   "sein, haben and modals have their own forms: <b>wäre, hätte, könnte, müsste, dürfte, sollte, wollte, möchte</b>.",
   "Unreal conditions use Konjunktiv II in both parts: <b>Wenn ich reich wäre, würde ich ein Haus kaufen.</b> Polite: <b>Könnten Sie mir helfen?</b>"],
  [("Say “If I had time, I would visit you.”", ["had → hätte", "would visit → würde … besuchen"], "<b>Wenn ich Zeit hätte, würde ich dich besuchen.</b>")],
  ["Using the simple past: <b>Wenn ich Zeit hatte, …</b> means “whenever I had time”.", "Using würde in both parts: <b>Wenn ich Zeit haben würde</b> is heard but <b>hätte</b> is better."],
  [("How do I give advice?", "An deiner Stelle würde ich … (If I were you, I would …) or Du solltest … (You should …)."),
   ("How do I say “would have”?", "hätte / wäre + participle: Ich hätte das gemacht (I would have done that).")],
  lambda: [("Forms", [(X.k2_form_maker(), 1)]), ("würde + infinitive", [(cm(S.PLAIN, ["k2"]), 1)]), ("Polite requests and advice", [(X.k2_use_maker(), 1)]),
           ("Unreal conditions", [(X.k2_if_maker(), 1)]), ("Mixed review", [(X.k2_if_maker(), 1), (X.k2_use_maker(), 1), (X.k2_form_maker(), 1)])])

U("the-passive-voice", "The Passive Voice", "Passive", "Grammar", "Das Haus wird gebaut",
  "Use the passive (werden + past participle) when the action matters more than who does it.", "form and use the passive voice",
  ["Present passive: <b>wird / werden + participle</b>: <b>Das Haus wird gebaut.</b> (is being built)",
   "Simple past: <b>wurde / wurden + participle</b>: <b>Das Fahrrad wurde gestohlen.</b> Perfect: <b>ist … worden</b>: <b>Es ist repariert worden.</b>",
   "The doer is added with <b>von + dative</b>: <b>Das Essen wird von meiner Mutter gekocht.</b>"],
  [("Change to the passive: Der Lehrer korrigiert die Tests.", ["object → subject: die Tests (plural)", "werden + korrigiert", "von + dem Lehrer = vom Lehrer"], "<b>Die Tests werden vom Lehrer korrigiert.</b>")],
  ["Using sein: <b>Das Haus ist gebaut</b> describes a finished state, not the action.", "Writing <b>geworden</b> in the perfect passive; it is <b>worden</b>."],
  [("Is the passive common in German?", "Yes, in news, instructions and science: Hier wird Deutsch gesprochen. Die Kartoffeln werden geschält."),
   ("What is man?", "man (one / people) is an active way to avoid the doer: Man spricht hier Deutsch = Hier wird Deutsch gesprochen.")],
  lambda: [("Present passive", [(X.passive_maker(("pres",)), 1), (D.passive_gap(("pres",)), 1)]), ("Past passive", [(X.passive_maker(("prat",)), 1), (D.passive_gap(("prat",)), 1)]), ("Active to passive", [(X.active_passive_maker(), 1)]),
           ("Perfect passive", [(X.passive_maker(("perf",)), 1), (X.passive_id_maker(), 1)]), ("Mixed review", [(X.passive_maker(("pres", "prat", "perf")), 1), (D.passive_gap(), 1), (X.active_passive_maker(), 1), (X.passive_id_maker(), 1)])])

U("infinitive-with-zu", "Infinitives with Zu and Um … Zu", "Zu + infinitive", "Grammar", "Ich habe keine Lust, zu lernen",
  "Use zu + infinitive after many verbs and expressions, and um … zu for “in order to”.", "use infinitive clauses with zu, um … zu and damit",
  ["After expressions like <b>Lust haben, versuchen, vergessen, anfangen, es ist schwer</b> use <b>zu</b> + infinitive at the end: <b>Es ist schwer, Deutsch zu lernen.</b>",
   "With separable verbs, zu goes inside: <b>aufzustehen, anzurufen</b>. After modals there is no zu: <b>Ich muss lernen.</b>",
   "“In order to” = <b>um … zu</b> (same subject): <b>Ich spare, um ein Rad zu kaufen.</b> With a different subject use <b>damit</b>."],
  [("Complete: Vergiss nicht, mich ____ (anrufen).", ["separable verb", "zu between an and rufen"], "<b>anzurufen</b>")],
  ["Using zu after modal verbs: <b>Ich kann zu schwimmen</b>.", "Using <b>für</b> for “in order to”: <b>für ein Rad zu kaufen</b> → <b>um ein Rad zu kaufen</b>."],
  [("Is there always a comma?", "It is recommended before an infinitive clause with more words: Ich habe vergessen, das Fenster zuzumachen."),
   ("Can I use ohne … zu?", "Yes: Er ging, ohne etwas zu sagen (without saying anything). Also anstatt … zu (instead of).")],
  lambda: [("zu + infinitive", [(X.zu_maker(), 1)]), ("No zu after modal verbs", [(X.zu_maker(), 1), (X.modal_maker(), 1)]), ("um … zu", [(X.umzu_maker(), 1)]),
           ("Join the sentences", [(X.umzu_join_maker(), 1), (X.umzu_maker(), 1)]), ("Mixed review", [(X.zu_maker(), 1), (X.umzu_maker(), 1), (X.modal_maker(), 1), (X.umzu_join_maker(), 1)])])

U("wenn-als-and-wann", "Wenn, Als and Wann", "Wenn, als, wann", "Grammar", "Als ich klein war …",
  "Choose the right word for “when”: als for one time in the past, wenn for every time or the future, wann for questions.", "choose between wenn, als and wann",
  ["<b>als</b> = when, for one event or period in the past: <b>Als ich zehn war, bekam ich einen Hund.</b>",
   "<b>wenn</b> = when / whenever (repeated events) or if: <b>Wenn ich Zeit habe, lese ich.</b>",
   "<b>wann</b> = when in direct and indirect questions: <b>Wann kommst du? Ich weiß nicht, wann er kommt.</b>"],
  [("Complete: ____ wir in Rom waren, regnete es.", ["one trip in the past → als"], "<b>Als</b>")],
  ["Using <b>wenn</b> for one past event: <b>Wenn ich klein war</b> → <b>Als ich klein war</b>.", "Using <b>wann</b> in a statement: <b>Wann es regnet …</b> → <b>Wenn es regnet …</b>"],
  [("Are wenn and als followed by verb-final order?", "Yes, both are subordinating conjunctions: …, als ich ankam. wann in an indirect question also sends the verb to the end."),
   ("What about repeated past events?", "Use wenn (often with immer): Immer wenn es regnete, spielten wir drinnen.")],
  lambda: [("als or wenn?", [(D.waw_fill(), 7), (D.en_when(("als", "wenn")), 3), (D.why_maker(), 5), (D.build_maker(), 5)]),
           ("wann", [(D.wann_fill(), 7), (D.wann_answer(), 3), (D.since_maker(), 5), (D.en_when(("wann",)), 2), (D.wann_fill(("ind",)), 3)]),
           ("Word order", [(D.join_waw(), 6), (D.build_maker(), 5), (D.wann_indirect(), 6), (D.waw_spot(), 3)]),
           ("wenn, als or wann?", [(D.waw_fill(), 5), (D.wann_fill(), 4), (D.en_when(), 4), (D.why_maker(), 3), (D.waw_spot(), 4)]),
           ("Mixed review", [(D.waw_fill(), 4), (D.wann_fill(), 2), (D.since_maker(), 2), (D.build_maker(), 4), (D.wann_indirect(), 3), (D.waw_spot(), 5)])])

U("verbs-with-prepositions-and-da-compounds", "Verbs with Prepositions and Da- / Wo-Compounds", "Verbs + prepositions", "Grammar", "Ich warte auf den Bus. Worauf?",
  "Learn verbs with fixed prepositions (warten auf, sich freuen auf, Angst haben vor) and use darauf / worauf for things.", "use verbs with prepositions and da- / wo-compounds",
  ["Many verbs have a fixed preposition and case: <b>warten auf + acc</b>, <b>denken an + acc</b>, <b>Angst haben vor + dat</b>, <b>träumen von + dat</b>.",
   "For things, replace preposition + pronoun with <b>da(r)-</b>: <b>Ich warte auf den Bus. → Ich warte darauf.</b> Add -r- before a vowel.",
   "Ask about things with <b>wo(r)-</b>: <b>Worauf wartest du?</b> For people keep the preposition + pronoun: <b>Auf wen wartest du? Auf ihn.</b>"],
  [("Ask about the thing: Ich freue mich auf die Ferien.", ["freuen auf + thing", "wo + r + auf"], "<b>Worauf freust du dich?</b>")],
  ["Translating the English preposition: <b>warten für</b> → <b>warten auf</b>.", "Saying <b>auf es</b>; use <b>darauf</b>."],
  [("What is the difference between sich freuen auf and sich freuen über?", "auf = look forward to something in the future; über = be happy about something now or past."),
   ("How do I learn them?", "Learn the verb, preposition and case together: sich interessieren für + Akk.")],
  lambda: [("Which preposition?", [(X.verb_prep_maker(), 1)]), ("Meanings", [(X.vp_meaning_maker(), 1)]), ("Accusative or dative?", [(X.vp_case_maker(), 1), (X.verb_prep_maker(), 1)]),
           ("da- and wo-compounds", [(X.da_wo_maker(), 1)]), ("Mixed review", [(X.verb_prep_maker(), 1), (X.da_wo_maker(), 1), (X.vp_meaning_maker(), 1), (X.vp_case_maker(), 1)])])

U("false-friends", "False Friends", "False friends", "Vocabulary", "bekommen ≠ become",
  "Learn German words that look like English words but mean something else: bekommen, Gift, Chef, also, fast.", "recognize and avoid false friends",
  ["Many German and English words share a history, so they look alike, but some changed meaning: <b>bekommen</b> = to get, not to become.",
   "Check the context: if the English meaning makes no sense, it may be a false friend: <b>Ich habe ein Gift bekommen</b> = I got poison!",
   "Learn the pairs: <b>also</b> = so, <b>fast</b> = almost, <b>Handy</b> = cell phone, <b>Rock</b> = skirt, <b>Rat</b> = advice."],
  [("What does “Er ist fast fertig” mean?", ["fast = almost", "fertig = ready / finished"], "He is almost ready.")],
  ["Using <b>bekommen</b> for “become”; “become” is <b>werden</b>.", "Reading <b>also</b> as “too”; “too” is <b>auch</b>."],
  [("Are there many true friends?", "Yes, hundreds: Haus, Hand, Buch, Garten, Name, Problem. That is why false friends are worth learning."),
   ("What does “eventuell” mean?", "possibly, maybe. “Eventually” is schließlich or irgendwann.")],
  lambda: [("Meanings", [(X.false_friend_maker(), 1)]), ("Say it in German", [(X.false_friend_maker(), 1)]), ("More false friends", [(X.false_friend_maker(), 1)]),
           ("In context", [(X.false_friend_maker(), 1)]), ("Mixed review", [(X.false_friend_maker(), 1)])])

U("reading-comprehension", "Reading Comprehension", "Reading", "Reading and translation", "Read for key details",
  "Read short texts in German and answer questions about the details: age, family, hobbies, school, travel and plans.", "understand short texts about everyday topics",
  ["Read the question first so you know what to look for: a number, a place, a hobby, a time.",
   "Find the key words: <b>wohne in</b> (live in), <b>am liebsten</b> (most of all), <b>nicht</b> (not), <b>letzten Sommer</b> (last summer), <b>später</b> (later).",
   "Watch for negatives and time words that change the meaning: <b>Ich mag … nicht</b>, <b>Ich bin Einzelkind</b>."],
  [("“Ich habe keine Geschwister.” How many brothers and sisters?", ["kein = no"], "None.")],
  ["Choosing a word you recognize without reading the whole sentence.", "Missing a <b>nicht</b> or <b>kein</b> that changes the meaning."],
  [("Do I need to understand every word?", "No. Focus on the words the question asks about."),
   ("How can I read faster?", "Use cognates (Familie, Musik, Sport) and the capital letters of nouns to find the key information quickly.")],
  lambda: [("Profiles", [(X.reading_maker(), 1)]), ("Details", [(X.reading_maker(), 1)]), ("Likes and dislikes", [(X.reading_maker(), 1)]),
           ("Past and future", [(X.reading_maker(), 1)]), ("Mixed review", [(X.reading_maker(), 1)])])

U("translation-practice", "Translation Practice", "Translation", "Reading and translation", "Choose the right translation",
  "Choose the German sentence that means the same as the English one: check the person, the tense and the word order.", "translate sentences between English and German",
  ["Find the verb first: who does it (person) and when (tense)? Then put it in second place.",
   "In the perfect and future, the participle or infinitive goes to the end: <b>Ich habe gestern Tennis gespielt. Ich werde morgen lernen.</b>",
   "Separable prefixes go to the end in the present: <b>Ich rufe meine Oma an.</b>"],
  [("Which sentence means “We watched a movie yesterday”?", ["we → wir haben", "sehen → gesehen at the end"], "<b>Wir haben gestern einen Film gesehen.</b>")],
  ["Translating word for word: “I am 12” is <b>Ich bin zwölf</b>, but “I am hungry” is <b>Ich habe Hunger</b>.", "Keeping English word order after a time word: <b>Gestern ich habe …</b>"],
  [("Is German word order very different?", "Main clauses put the verb second and other verb parts at the end; subordinate clauses put the verb at the end."),
   ("How do I translate “do” in questions?", "German has no helper verb: Do you speak German? = Sprichst du Deutsch?")],
  lambda: [("Present", [(X.translate_maker(("pres",)), 1), (D.translate_back(("pres",)), 1)]), ("Perfect", [(X.translate_maker(("perf",)), 1), (D.translate_back(("perf",)), 1)]), ("Future", [(X.translate_maker(("fut",)), 1), (D.translate_back(("fut",)), 1)]),
           ("Simple past", [(X.translate_maker(("prat",)), 1), (D.translate_back(("prat",)), 1)]), ("Mixed review", [(X.translate_maker(("pres", "perf", "fut", "prat")), 1), (D.translate_back(("pres", "perf", "fut", "prat")), 1)])])

# ------------------------------------------------------------------ vocabulary
VOCAB = [("family", "family-and-descriptions", "Family and Descriptions", "Family", "Meine Mutter ist groß und nett",
          "Talk about your family and describe people: relatives, appearance and personality."),
         ("school", "school-and-subjects", "School and Subjects", "School", "Mein Lieblingsfach ist …",
          "Talk about school: subjects, classroom objects, the timetable and your opinions."),
         ("food", "food-and-drink", "Food and Drink", "Food and drink", "Ich hätte gern …",
          "Talk about food and drink, meals, ordering in a restaurant and healthy eating."),
         ("home", "house-and-home", "House and Home", "House and home", "Ich wohne in einem Haus …",
          "Describe your house and your room, furniture, where things are and household chores."),
         ("town", "town-and-directions", "Town and Directions", "Town", "Gehen Sie geradeaus …",
          "Talk about places in town, ask for and give directions, and give your opinion of where you live."),
         ("free-time", "free-time-and-sports", "Free Time and Sports", "Free time", "In meiner Freizeit …",
          "Talk about hobbies, sports and how often you do things."),
         ("clothes", "clothes-and-shopping", "Clothes and Shopping", "Clothes", "Was kostet die Jacke?",
          "Name clothes and colors, shop for clothes and talk about prices and sizes."),
         ("weather", "weather-and-seasons", "Weather and Seasons", "Weather", "Es ist sonnig, es regnet",
          "Describe the weather, the seasons and the climate, and read a forecast."),
         ("body", "the-body-and-health", "The Body and Health", "Body and health", "Mir tut der Kopf weh",
          "Name parts of the body, say what hurts and talk about a healthy lifestyle."),
         ("travel", "holidays-and-travel", "Holidays and Travel", "Holidays", "Letzten Sommer bin ich …",
          "Talk about trips, transport, hotels and what you did on vacation."),
         ("jobs", "jobs-and-future-plans", "Jobs and Future Plans", "Jobs", "Ich möchte … werden",
          "Name jobs and workplaces and talk about your plans for study and work."),
         ("environment", "the-environment", "The Environment", "Environment", "Man muss Müll trennen",
          "Talk about environmental problems and what we can do to protect the planet."),
         ("technology", "technology-and-media", "Technology and Media", "Technology", "Ich benutze mein Handy …",
          "Talk about phones, the internet, social media, TV and movies.")]


def _vocab_unit(theme, slug, title, short, kb, ks):
    def sets():
        m1, m2, odd = S.vocab_makers(theme)
        gt = S.gender_theme_maker(theme)
        return [("Key words", [(m1, 1)]), ("More words", [(m1, 3), (gt, 1)]), ("Useful phrases", [(m2, 3), (m1, 1)]), ("Topic check", [(odd, 1), (gt, 1)]),
                ("Mixed review", [(m1, 2), (m2, 1), (odd, 1)])]
    tname = S.VOC.THEMES[theme][0]
    U(slug, title, short, "Vocabulary", kb, ks, "understand and use vocabulary about %s" % tname,
      ["Learn nouns with their article and plural: <b>der Tisch, die Tische</b>. The article tells you the gender.",
       "Learn whole phrases you can reuse, not only single words.",
       "Group words by topic and practice them in both directions: German → English and English → German."],
      [("How do you learn topic words?", ["Look at the article", "Say the whole phrase aloud"], "Practice both directions")],
      ["Learning nouns without their article and plural.", "Translating word for word instead of using the set phrase."],
      [("How many words should I learn at a time?", "About 10 a day, reviewed after one day, three days and a week, works well for most learners."),
       ("Is the German on these pages from Germany?", "Yes. Austria and Switzerland use some different words (for example, Jänner for January in Austria), but standard German is understood everywhere.")],
      sets)


for _t, _s, _ti, _sh, _kb, _ks in VOCAB:
    _vocab_unit(_t, _s, _ti, _sh, _kb, _ks)
