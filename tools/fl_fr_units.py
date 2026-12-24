# -*- coding: utf-8 -*-
"""French for English speakers: unit specifications (shared by the US and UK courses)."""
import fl_fr as S
import fl_fr2 as T
import fl_fr3 as X
from fl_core import bank_maker, pairs_maker

UNITS = {}


def U(slug, title, short, dom, kb, ks, std, think, ex, mist, faq, sets):
    UNITS[slug] = dict(slug=slug, title=title, short=short, dom=dom, kb=kb, ks=ks, std=std, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


cm = S.conj_maker
B = S.b

# ------------------------------------------------------------------ basics
U("greetings-and-introductions", "Greetings and Introductions", "Greetings", "Basics", "Bonjour, je m’appelle …",
  "Say hello and goodbye, give your name, age and where you are from, and choose between tu and vous.",
  "greet people, introduce yourself and others, and use polite phrases",
  ["Use <b>Bonjour</b> during the day and <b>Bonsoir</b> in the evening; <b>Salut</b> is only for friends.",
   "To give your name say <b>Je m’appelle …</b>; for your age use <b>avoir</b>: <b>J’ai douze ans</b> (literally “I have twelve years”).",
   "Use <b>tu</b> with friends and family, <b>vous</b> with adults you don’t know and with more than one person."],
  [("How do you say “I am thirteen years old”?", ["Age uses avoir, not être", "j’ai + treize + ans"], "<b>J’ai treize ans.</b>")],
  ["Saying <b>Je suis treize ans</b>; age uses <b>avoir</b>.", "Saying <b>Salut</b> to a teacher; use <b>Bonjour, madame / monsieur</b>."],
  [("What is the difference between “Ça va ?” and “Comment allez-vous ?”", "Both ask how someone is. Ça va ? is informal; Comment allez-vous ? is polite."),
   ("Why is there a space before ? and ! in French?", "French typography puts a small space before ? ! : and ;. It does not change the meaning.")],
  lambda: [("Phrases", [(T.greet_makers()[0], 1)]), ("What do you say?", [(T.greet_makers()[1], 1), (T.greet_makers()[0], 1)]),
           ("Name, age and origin", [(T.greet_makers()[0], 2), (T.avoir_exp_maker(), 1)]), ("Tu or vous?", [(T.greet_makers()[1], 1), (T.pronoun_maker(), 1)]),
           ("Mixed review", [(T.greet_makers()[0], 2), (T.greet_makers()[1], 1), (T.number_maker(1, 20), 1)])])

U("numbers-0-to-100", "Numbers 0 to 100", "Numbers 0–100", "Basics", "soixante-dix, quatre-vingts",
  "Count, read and write numbers from 0 to 100 and do simple sums in French, including 70–99.", "count and use numbers from 0 to 100",
  ["0–16 must be learned: zéro, un, deux … seize. 17–19 are built: <b>dix-sept</b>, <b>dix-huit</b>, <b>dix-neuf</b>.",
   "21, 31, 41, 51 and 61 use <b>et</b>: <b>vingt et un</b>; the others use a hyphen: <b>vingt-deux</b>.",
   "70–99 are built on 60 and 80: <b>soixante-dix</b> (60 + 10), <b>quatre-vingts</b> (4 × 20), <b>quatre-vingt-dix</b> (80 + 10)."],
  [("Write 76 in French.", ["76 = 60 + 16", "soixante + seize"], "<b>soixante-seize</b>")],
  ["Writing <b>soixante-et-dix</b>; it is <b>soixante-dix</b>.", "Forgetting the <b>-s</b> on <b>quatre-vingts</b> (80); it drops in 81–99: <b>quatre-vingt-un</b>."],
  [("Do all French speakers say soixante-dix?", "In Belgium and Switzerland people say septante (70) and nonante (90); Switzerland also uses huitante (80)."),
   ("Is it cent or cents?", "Exactly 200, 300 … take -s: deux cents. With more after it there is no -s: deux cent un.")],
  lambda: [("0 to 20", [(T.number_maker(0, 20), 1)]), ("21 to 69", [(T.number_maker(21, 69), 1)]), ("70 to 100", [(T.number_maker(70, 100), 1)]),
           ("Sums", [(T.sum_maker(60), 1)]), ("Mixed review", [(T.number_maker(0, 100), 2), (T.sum_maker(80), 1)])])

U("days-months-and-dates", "Days, Months and Dates", "Days and dates", "Basics", "le cinq mai",
  "Name the days and months, put them in order, link months to seasons and say dates.", "use days of the week, months, seasons and dates",
  ["Days and months are not capitalized in French: <b>lundi</b>, <b>janvier</b>.",
   "Dates follow the pattern <b>le + number + month</b>: <b>le douze octobre</b>. The first of the month is <b>le premier</b>.",
   "“On Monday” is <b>lundi</b>; “on Mondays” is <b>le lundi</b>. Seasons: <b>au printemps</b>, <b>en été</b>, <b>en automne</b>, <b>en hiver</b>."],
  [("Say “March 3”.", ["le + trois", "+ mars"], "<b>le trois mars</b>")],
  ["Writing <b>Lundi</b> or <b>Mars</b> with a capital letter.", "Saying <b>le un mai</b>; the first is <b>le premier mai</b>."],
  [("How do I ask for the date?", "On est le combien ? or Quelle est la date aujourd’hui ? Answer: On est le … / C’est le …"),
   ("Why is it au printemps but en été?", "Printemps starts with a consonant, so it takes au; été, automne and hiver start with a vowel sound and take en.")],
  lambda: [("Days of the week", [(T.day_maker(), 1)]), ("Months", [(T.month_maker(), 1)]), ("Dates", [(T.date_maker(), 1)]),
           ("Days and months", [(T.day_maker(), 1), (T.month_maker(), 1)]), ("Mixed review", [(T.day_maker(), 1), (T.month_maker(), 1), (T.date_maker(), 1)])])

U("telling-the-time", "Telling the Time", "Telling the time", "Basics", "Il est trois heures et quart",
  "Say and understand clock times: on the hour, quarter past, half past, quarter to, minutes and the 24-hour clock.", "tell the time and say when things happen",
  ["Start with <b>Il est …</b>: <b>Il est une heure</b>, <b>Il est deux heures</b>.",
   "Past the hour: <b>et quart</b> (15), <b>et demie</b> (30), <b>dix</b> (10): <b>Il est trois heures dix</b>.",
   "After half past, go to the next hour and use <b>moins</b>: 7:50 = <b>Il est huit heures moins dix</b>; 7:45 = <b>huit heures moins le quart</b>."],
  [("Say 4:45.", ["After half past, go to the next hour: five", "five minus a quarter"], "<b>Il est cinq heures moins le quart.</b>")],
  ["Leaving out <b>heures</b>: say <b>Il est trois heures</b>, not <b>Il est trois</b>.", "Saying <b>moins quart</b>; it is <b>moins le quart</b>."],
  [("How do I say “at three o’clock”?", "à trois heures. À quelle heure … ? means “at what time …?”"),
   ("Do French speakers use the 24-hour clock?", "Yes, very often, for timetables and appointments: le train part à dix-huit heures trente.")],
  lambda: [("O’clock and half past", [(T.time_maker(), 1)]), ("Quarters", [(T.time_maker(), 1)]), ("Five-minute times", [(T.time_maker(False), 1)]),
           ("The 24-hour clock", [(T.time24_maker(), 1), (T.time_maker(False), 1)]), ("Mixed review", [(T.time_maker(), 1), (T.time_maker(False), 1), (T.time24_maker(), 1)])])

U("nouns-gender-and-articles", "Nouns, Gender and Articles", "Gender and articles", "Basics", "le livre, la table, l’école",
  "Every noun is masculine or feminine. Choose le, la, l’, un or une and learn the main patterns.", "use masculine and feminine nouns with definite and indefinite articles",
  ["<b>le</b> / <b>un</b> go with masculine nouns, <b>la</b> / <b>une</b> with feminine nouns, <b>les</b> / <b>des</b> with plurals.",
   "Before a vowel or a silent h, <b>le</b> and <b>la</b> become <b>l’</b>: <b>l’école</b>, <b>l’hôtel</b>. The gender is still there: <b>une école</b>, <b>un hôtel</b>.",
   "Patterns help: <b>-tion, -sion, -té, -ette</b> are usually feminine; <b>-age, -ment, -eau</b> are usually masculine. Learn each noun with its article."],
  [("Which article: ____ maison?", ["maison is feminine", "it starts with a consonant"], "<b>la maison</b> / <b>une maison</b>")],
  ["Writing <b>le école</b>; before a vowel use <b>l’école</b>.", "Thinking every noun ending in -e is feminine: <b>le musée</b>, <b>le livre</b>."],
  [("Is gender logical?", "Only for people and some animals. For things it is grammatical, so learn each noun with un / une."),
   ("Do I always need the article?", "Almost always: J’aime le chocolat (I like chocolate). French nouns rarely appear without a determiner.")],
  lambda: [("le, la or l’?", [(S.article_maker("def"), 1)]), ("un or une?", [(S.article_maker("indef"), 1)]), ("Masculine or feminine?", [(S.gender_maker(), 1)]),
           ("Articles", [(S.article_maker("def"), 1), (S.article_maker("indef"), 1)]), ("Mixed review", [(S.gender_maker(), 1), (S.article_maker("def"), 1), (S.article_maker("indef"), 1)])])

U("plurals-and-adjective-agreement", "Plurals and Adjective Agreement", "Plurals and adjectives", "Basics", "les maisons blanches",
  "Make nouns plural and make adjectives agree with the noun in gender and number, and put them in the right place.", "form plurals and make adjectives agree",
  ["Most nouns add a silent <b>-s</b>: <b>livre → livres</b>. <b>-eau</b> adds <b>-x</b> (<b>gâteaux</b>), <b>-al</b> becomes <b>-aux</b> (<b>animaux</b>).",
   "Adjectives add <b>-e</b> for feminine and <b>-s</b> for plural: <b>petit, petite, petits, petites</b>. Some change more: <b>heureux → heureuse</b>, <b>beau → belle</b>.",
   "Most adjectives go after the noun (<b>une robe rouge</b>); short common ones go before (<b>une belle maison</b>, <b>un petit chat</b>)."],
  [("Complete: Les jupes sont ____ (blanc).", ["jupes is feminine plural", "blanc → blanche → blanches"], "<b>blanches</b>")],
  ["Forgetting to make the adjective plural: <b>les maisons blanche</b>.", "Putting color adjectives before the noun: <b>une rouge voiture</b>."],
  [("Which adjectives go before the noun?", "Mostly short, common ones about beauty, age, goodness and size: beau, joli, jeune, vieux, nouveau, bon, mauvais, grand, petit."),
   ("Why do I hear no difference between petit and petits?", "The plural -s is silent; you hear the difference in the article (le / les).")],
  lambda: [("Plural nouns", [(S.plural_maker(), 1)]), ("Adjectives: gender", [(S.adj_agree_maker(), 1)]), ("Adjectives: number", [(S.adj_agree_maker(), 1)]),
           ("Before or after the noun?", [(S.adj_position_maker(), 1)]), ("Mixed review", [(S.plural_maker(), 1), (S.adj_agree_maker(), 2), (S.adj_position_maker(), 1)])])

U("numbers-100-and-above", "Numbers 100 and Above", "Large numbers", "Basics", "deux cents, mille, un million",
  "Read and write large numbers, prices and years in French.", "use numbers above 100, prices and years",
  ["<b>cent</b> = 100, <b>deux cents</b> = 200, but <b>deux cent un</b> = 201 (no -s when another number follows).",
   "<b>mille</b> (1,000) never takes -s: <b>deux mille</b>. <b>un million</b> takes de before a noun: <b>un million d’habitants</b>.",
   "Years are said like normal numbers: 1998 = <b>mille neuf cent quatre-vingt-dix-huit</b>; 2025 = <b>deux mille vingt-cinq</b>."],
  [("Write 380 in French.", ["300 = trois cents", "with 80 after it, cent loses the -s"], "<b>trois cent quatre-vingts</b>")],
  ["Writing <b>deux milles</b>; mille never changes.", "Writing <b>un cent</b>; 100 is just <b>cent</b>."],
  [("How are prices written?", "French uses a comma for decimals and the € sign after the number: 12,50 € = douze euros cinquante."),
   ("Is it 1 000 or 1,000?", "French writes a space: 1 000. On these pages large numbers are shown with commas for English readers.")],
  lambda: [("100 to 999", [(T.number_maker(100, 999), 1)]), ("Thousands", [(T.number_maker(1000, 99999), 1)]), ("Prices", [(T.price_maker(), 1)]),
           ("Years", [(X.year_maker(), 1)]), ("Mixed review", [(T.number_maker(100, 999999), 2), (T.price_maker(), 1), (X.year_maker(), 1)])])

# ------------------------------------------------------------------ present tense
U("subject-pronouns-and-etre", "Subject Pronouns and Être", "Pronouns and être", "Present tense", "je suis, tu es, il est",
  "Learn the subject pronouns and the verb être (to be) in the present.", "use subject pronouns and the present tense of être",
  ["The pronouns are <b>je, tu, il / elle / on, nous, vous, ils / elles</b>. <b>On</b> often means “we” in speech.",
   "<b>être</b>: je suis, tu es, il est, nous sommes, vous êtes, ils sont.",
   "<b>ils</b> is for a group of males or a mixed group; <b>elles</b> only for a group of females."],
  [("Complete: Nous ____ amis.", ["nous → sommes"], "<b>Nous sommes amis.</b>")],
  ["Using <b>ils</b> for a group of girls; use <b>elles</b>.", "Mixing up <b>es</b> (tu) and <b>est</b> (il): they sound the same."],
  [("When do I use on?", "On means “one / people / we”. It takes the il form: On est en retard."),
   ("Is vous only plural?", "No. Vous is also the polite form for one person: Vous êtes professeur ?")],
  lambda: [("Pronouns", [(T.pronoun_maker(), 1)]), ("être", [(T.etre_avoir_maker("être"), 1)]), ("Forms of être", [(cm(["être"], ["pres"], "ask"), 1)]),
           ("être in sentences", [(T.etre_avoir_maker("être"), 1), (cm(["être"], ["pres"]), 1)]), ("Mixed review", [(T.pronoun_maker(), 1), (T.etre_subject_maker(), 2), (T.etre_avoir_maker("être"), 1)])])

U("avoir-and-avoir-expressions", "Avoir and Avoir Expressions", "Avoir", "Present tense", "J’ai faim, j’ai douze ans",
  "Use avoir (to have) in the present and in expressions where English uses “to be”: age, hunger, thirst, fear.", "use avoir and common avoir expressions",
  ["<b>avoir</b>: j’ai, tu as, il a, nous avons, vous avez, ils ont.",
   "Age uses avoir: <b>J’ai quinze ans</b>. So do feelings like <b>avoir faim</b> (be hungry), <b>avoir soif</b>, <b>avoir froid</b>, <b>avoir peur</b>.",
   "<b>je</b> becomes <b>j’</b> before a vowel: <b>j’ai</b>, never <b>je ai</b>."],
  [("How do you say “We are hungry”?", ["hungry → avoir faim", "nous → avons"], "<b>Nous avons faim.</b>")],
  ["Saying <b>Je suis faim</b>; use <b>J’ai faim</b>.", "Confusing <b>ils ont</b> (they have) and <b>ils sont</b> (they are)."],
  [("Does avoir chaud mean the weather is hot?", "No. J’ai chaud means I feel hot. For the weather say il fait chaud."),
   ("How do I say “I need”?", "avoir besoin de: J’ai besoin d’un stylo.")],
  lambda: [("avoir", [(T.etre_avoir_maker("avoir"), 1)]), ("Forms of avoir", [(cm(["avoir"], ["pres"], "ask"), 1), (T.etre_avoir_maker("avoir"), 1)]),
           ("Age", [(T.avoir_exp_maker(), 1)]), ("Expressions", [(T.avoir_exp_maker(), 1)]), ("Mixed review", [(T.etre_avoir_maker("avoir"), 1), (T.avoir_exp_maker(), 1), (T.etre_avoir_maker("être"), 1)])])

U("regular-er-verbs-present", "Regular -er Verbs in the Present", "-er verbs", "Present tense", "je parle, nous parlons",
  "Conjugate regular -er verbs in the present: drop -er and add -e, -es, -e, -ons, -ez, -ent.", "conjugate regular -er verbs in the present tense",
  ["Take the infinitive (<b>parler</b>), drop <b>-er</b> and add <b>-e, -es, -e, -ons, -ez, -ent</b>.",
   "The endings -e, -es, -e and -ent all sound the same: <b>je parle, tu parles, il parle, ils parlent</b>.",
   "Before a vowel, <b>je</b> becomes <b>j’</b>: <b>j’aime</b>, <b>j’habite</b>."],
  [("Complete: Nous ____ (jouer) au foot.", ["nous → -ons", "jou + ons"], "<b>Nous jouons au foot.</b>")],
  ["Pronouncing the <b>-ent</b> of <b>ils parlent</b>; it is silent.", "Writing <b>je aime</b>; it is <b>j’aime</b>."],
  [("How do I translate “I am speaking” or “I do speak”?", "Both are je parle. French has one present tense for all three English forms."),
   ("Is the present used for the future?", "Yes, often with a time word: Je pars demain (I am leaving tomorrow).")],
  lambda: [("je, tu, il", [(cm(S.ER, ["pres"]), 1)]), ("nous, vous, ils", [(cm(S.ER, ["pres"]), 1)]), ("Verb forms", [(cm(S.ER, ["pres"], "ask"), 1)]),
           ("Which subject?", [(S.person_id_maker(S.ER, ["pres"]), 1), (cm(S.ER, ["pres"]), 1)]), ("Mixed review", [(cm(S.ER, ["pres"]), 2), (cm(S.ER, ["pres"], "ask"), 1)])])

U("regular-ir-and-re-verbs-present", "Regular -ir and -re Verbs in the Present", "-ir and -re verbs", "Present tense", "je finis, nous vendons",
  "Conjugate regular -ir verbs (finir) and -re verbs (vendre) in the present.", "conjugate regular -ir and -re verbs in the present tense",
  ["-ir verbs like <b>finir</b>: -is, -is, -it, <b>-issons, -issez, -issent</b>: je finis, nous finissons.",
   "-re verbs like <b>vendre</b>: -s, -s, (nothing), -ons, -ez, -ent: je vends, il vend, nous vendons.",
   "In <b>il vend</b> and <b>il répond</b> there is no ending at all."],
  [("Complete: Ils ____ (choisir) un film.", ["-ir verb, ils → -issent"], "<b>Ils choisissent un film.</b>")],
  ["Writing <b>nous finons</b>; -ir verbs add -iss-: <b>nous finissons</b>.", "Adding -t to -re verbs: <b>il vendt</b>; it is <b>il vend</b>."],
  [("Are all -ir verbs like finir?", "No. Sortir, partir and dormir are different: je sors, nous sortons (no -iss-)."),
   ("How do I say “I am waiting for the bus”?", "J’attends le bus. Attendre already means “wait for”, so there is no pour.")],
  lambda: [("-ir verbs", [(cm(S.IR, ["pres"]), 1)]), ("-re verbs", [(cm(S.RE, ["pres"]), 1)]), ("Verb forms", [(cm(S.IR + S.RE, ["pres"], "ask"), 1)]),
           ("Which subject?", [(S.person_id_maker(S.IR + S.RE, ["pres"]), 1), (cm(S.IR + S.RE, ["pres"]), 1)]),
           ("Mixed review", [(cm(S.IR + S.RE + S.ER, ["pres"]), 2), (cm(S.IR + S.RE, ["pres"], "ask"), 1)])])

SPELL_NOTE = {"manger": "-ger verbs keep the e before -ons: <b>nous mangeons</b>.", "nager": "-ger verbs keep the e before -ons: <b>nous nageons</b>.",
              "voyager": "-ger verbs keep the e before -ons: <b>nous voyageons</b>.", "ranger": "-ger verbs keep the e before -ons: <b>nous rangeons</b>.",
              "protéger": "-ger verbs keep the e before -ons, and é becomes è before a silent ending.",
              "commencer": "-cer verbs use ç before -ons: <b>nous commençons</b>.", "acheter": "e becomes è before a silent ending: <b>j’achète</b>, but <b>nous achetons</b>.",
              "préférer": "é becomes è before a silent ending: <b>je préfère</b>, but <b>nous préférons</b>.",
              "appeler": "-eler verbs double the l before a silent ending: <b>j’appelle</b>, but <b>nous appelons</b>.",
              "payer": "-yer verbs change y to i before a silent ending: <b>je paie</b>.", "envoyer": "-oyer verbs change y to i before a silent ending: <b>j’envoie</b>.",
              "nettoyer": "-oyer verbs change y to i before a silent ending: <b>je nettoie</b>.", "essayer": "-ayer verbs can change y to i: <b>j’essaie</b>."}

U("spelling-change-er-verbs", "Spelling-Change -er Verbs", "Spelling-change verbs", "Present tense", "j’achète, nous mangeons",
  "Some -er verbs change their spelling to keep the sound: manger, commencer, acheter, préférer, appeler, payer.", "conjugate -er verbs with spelling changes",
  ["-ger and -cer verbs keep their soft sound before <b>-ons</b>: <b>nous mangeons</b>, <b>nous commençons</b>.",
   "<b>acheter</b>, <b>préférer</b>: the e / é becomes <b>è</b> when the ending is silent: <b>j’achète, je préfère</b> (but <b>nous achetons</b>).",
   "<b>appeler</b> doubles the l (<b>j’appelle</b>); -yer verbs change y to i (<b>je paie, j’envoie</b>)."],
  [("Complete: Nous ____ (commencer) à huit heures.", ["c before o would sound like k", "c → ç"], "<b>Nous commençons</b>")],
  ["Writing <b>nous mangons</b>; it is <b>nous mangeons</b>.", "Writing <b>j’achete</b> without the accent; it is <b>j’achète</b>."],
  [("Why do the nous and vous forms not change?", "Their endings (-ons, -ez) are pronounced, so the stem keeps the infinitive spelling."),
   ("Is it je paye or je paie?", "Both are correct for payer and essayer; je paie is more common in schoolbooks.")],
  lambda: [("-ger and -cer verbs", [(cm(["manger", "nager", "voyager", "ranger", "commencer"], ["pres"], note=SPELL_NOTE), 1)]),
           ("Accent changes", [(cm(["acheter", "préférer", "protéger"], ["pres"], note=SPELL_NOTE), 1)]),
           ("Double letters and y → i", [(cm(["appeler", "payer", "envoyer", "nettoyer", "essayer"], ["pres"], note=SPELL_NOTE), 1)]),
           ("Verb forms", [(cm(S.ER_SPELL, ["pres"], "ask", note=SPELL_NOTE), 1)]), ("Mixed review", [(cm(S.ER_SPELL, ["pres"], note=SPELL_NOTE), 2), (cm(S.ER, ["pres"]), 1)])])

U("aller-and-the-near-future", "Aller and the Near Future", "Aller + infinitive", "Present tense", "Je vais jouer au foot",
  "Conjugate aller, say where you are going with au, à la, à l’ and aux, and talk about plans with aller + infinitive.", "use aller, à + article and the near future",
  ["<b>aller</b>: je vais, tu vas, il va, nous allons, vous allez, ils vont.",
   "à + le = <b>au</b>, à + les = <b>aux</b>; <b>à la</b> and <b>à l’</b> don’t change: <b>Je vais au cinéma, à la piscine, à l’école</b>.",
   "Near future = <b>aller</b> + infinitive: <b>Demain, je vais jouer au foot</b>."],
  [("How do you say “We are going to watch a movie”?", ["nous → allons", "+ infinitive regarder"], "<b>Nous allons regarder un film.</b>")],
  ["Saying <b>à le cinéma</b>; it is <b>au cinéma</b>.", "Conjugating both verbs: <b>je vais joue</b>; the second verb stays in the infinitive."],
  [("Is the near future different from the future tense?", "Both talk about the future. The near future is more common in speech for plans."),
   ("How do I say “I am going home”?", "Je rentre à la maison or Je vais chez moi.")],
  lambda: [("Forms of aller", [(cm(["aller"], ["pres"], "ask"), 1), (cm(["aller"], ["pres"]), 1)]), ("au, à la, aux", [(T.aller_a_maker(), 1)]),
           ("Near future", [(T.near_future_maker(), 1)]), ("Plans", [(T.near_future_maker(), 1), (cm(S.ER, ["near"]), 1)]),
           ("Mixed review", [(T.aller_a_maker(), 1), (T.near_future_maker(), 2)])])

IRR_P = ["faire", "prendre", "mettre", "venir", "dire", "lire", "écrire", "boire", "voir", "sortir", "partir", "dormir", "apprendre", "comprendre"]
U("faire-and-common-irregular-verbs", "Faire and Common Irregular Verbs", "Irregular verbs", "Present tense", "je fais, je prends, je viens",
  "Learn the present of faire, prendre, mettre, venir, dire, lire, écrire, boire, voir, sortir and other common irregular verbs.", "use common irregular verbs in the present",
  ["<b>faire</b>: je fais, tu fais, il fait, nous faisons, <b>vous faites</b>, ils font. It is used in many expressions: <b>faire du sport</b>.",
   "<b>prendre</b>: je prends, nous prenons, <b>ils prennent</b> (so are apprendre, comprendre). <b>venir</b>: je viens, nous venons, ils viennent.",
   "<b>sortir, partir, dormir</b>: drop the last consonant of the stem in the singular: je sors, je pars, je dors."],
  [("Complete: Vous ____ (faire) du ski ?", ["faire is irregular", "vous → faites"], "<b>Vous faites du ski ?</b>")],
  ["Writing <b>vous faisez</b> or <b>vous disez</b>; it is <b>vous faites</b>, <b>vous dites</b>.", "Writing <b>ils prendent</b>; it is <b>ils prennent</b>."],
  [("How can I learn irregular verbs?", "Learn the je, nous and ils forms: the others follow (tu like je, il like je, vous like nous)."),
   ("What does faire attention mean?", "To pay attention / be careful. Faire has many fixed expressions like this.")],
  lambda: [("faire", [(cm(["faire"], ["pres"]), 1), (pairs_maker(X.FAIRE_EXP, "What does <b>{t}</b> mean?", "How do you say “{g}” in French?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>."), 1)]),
           ("prendre, mettre, venir", [(cm(["prendre", "mettre", "venir", "apprendre", "comprendre"], ["pres"]), 1)]),
           ("dire, lire, écrire, boire, voir", [(cm(["dire", "lire", "écrire", "boire", "voir"], ["pres"]), 1)]),
           ("sortir, partir, dormir", [(cm(["sortir", "partir", "dormir"], ["pres"]), 1), (cm(IRR_P, ["pres"], "ask"), 1)]),
           ("Mixed review", [(cm(IRR_P, ["pres"]), 2), (cm(IRR_P, ["pres"], "ask"), 1)])])

U("modal-verbs", "Modal Verbs: Pouvoir, Vouloir, Devoir", "Modal verbs", "Present tense", "Je peux, je veux, je dois",
  "Use pouvoir (can), vouloir (want) and devoir (must) followed by an infinitive.", "use pouvoir, vouloir and devoir with an infinitive",
  ["<b>pouvoir</b>: je peux, nous pouvons, ils peuvent. <b>vouloir</b>: je veux, nous voulons, ils veulent. <b>devoir</b>: je dois, nous devons, ils doivent.",
   "The next verb stays in the infinitive: <b>Je peux venir</b>, <b>Tu dois travailler</b>.",
   "To be polite, use the conditional: <b>Je voudrais</b> (I would like), <b>Tu pourrais</b> (could you)."],
  [("Complete: Ils ____ (devoir) partir.", ["devoir is irregular", "ils → doivent"], "<b>Ils doivent partir.</b>")],
  ["Conjugating the second verb: <b>Je veux vais</b>; it is <b>Je veux aller</b>.", "Writing <b>ils peuvont</b>; it is <b>ils peuvent</b>."],
  [("How do I say “you must not”?", "Tu ne dois pas + infinitive, or Il ne faut pas + infinitive for a general rule."),
   ("What is the difference between pouvoir and savoir?", "Pouvoir is being able or allowed; savoir + infinitive is knowing how: Je sais nager.")],
  lambda: [("pouvoir", [(X.modal_maker(), 1)]), ("vouloir and devoir", [(X.modal_maker(), 1)]), ("Verb forms", [(cm(["pouvoir", "vouloir", "devoir"], ["pres"], "ask"), 1)]),
           ("Polite forms", [(bank_maker(X.COND_USE_B), 1), (X.modal_maker(), 1)]), ("Mixed review", [(X.modal_maker(), 2), (cm(["pouvoir", "vouloir", "devoir"], ["pres"], "ask"), 1)])])

# ------------------------------------------------------------------ grammar
U("negation", "Negation: Ne … Pas and More", "Negation", "Grammar", "Je ne mange pas de viande",
  "Make sentences negative with ne … pas, ne … jamais, ne … plus, ne … rien and ne … personne.", "make negative sentences",
  ["<b>ne</b> goes before the verb and <b>pas</b> after it: <b>Je ne parle pas allemand</b>. <b>ne</b> becomes <b>n’</b> before a vowel.",
   "Other negatives work the same way: <b>ne … jamais</b> (never), <b>ne … plus</b> (no longer), <b>ne … rien</b> (nothing), <b>ne … personne</b> (nobody).",
   "After a negative, <b>un, une, du, de la, des</b> become <b>de / d’</b>: <b>Je n’ai pas de frère</b>."],
  [("Make it negative: J’ai un chien.", ["ne … pas around ai", "un → de"], "<b>Je n’ai pas de chien.</b>")],
  ["Writing <b>Je ne pas mange</b>; pas goes after the verb.", "Keeping the article: <b>Je n’ai pas un chien</b>; use <b>de</b>."],
  [("Do French people drop ne?", "Yes, in casual speech: Je sais pas. In writing and exams always use ne."),
   ("Where does pas go in the passé composé?", "Around the auxiliary: Je n’ai pas mangé.")],
  lambda: [("ne … pas", [(T.negation_maker(), 1)]), ("jamais and plus", [(T.negation_maker(words=("jamais", "plus")), 1)]),
           ("rien and personne", [(bank_maker(T.NEG_BANK, en=False), 1), (T.negation_maker(words=("pas", "jamais")), 1)]),
           ("Negatives in the past", [(T.negation_maker(("pc",), ("pas", "jamais", "plus")), 1)]),
           ("Mixed review", [(T.negation_maker(("pres", "pc"), ("pas", "jamais", "plus")), 2), (bank_maker(T.NEG_BANK), 1)])])

U("question-words-and-questions", "Question Words and Questions", "Questions", "Grammar", "Où habites-tu ?",
  "Ask questions with intonation, est-ce que and inversion, and use the question words.", "ask and answer questions",
  ["Three ways to ask: <b>Tu aimes le foot ?</b> (rising voice), <b>Est-ce que tu aimes le foot ?</b>, <b>Aimes-tu le foot ?</b> (inversion).",
   "Question words: <b>qui</b> (who), <b>quoi / que</b> (what), <b>où</b> (where), <b>quand</b> (when), <b>comment</b> (how), <b>pourquoi</b> (why), <b>combien</b> (how much / many).",
   "<b>quel</b> agrees with the noun: <b>quel film, quelle heure, quels sports, quelles chaussures</b>."],
  [("Ask “Where do you live?” with inversion.", ["où + verb-pronoun", "habites-tu"], "<b>Où habites-tu ?</b>")],
  ["Forgetting the hyphen in inversion: <b>Parlez vous</b>; it is <b>Parlez-vous</b>.", "Forgetting -t- between two vowels: <b>Aime-il</b>; it is <b>Aime-t-il</b>."],
  [("Which way of asking is best?", "Intonation and est-ce que are normal in speech; inversion is more formal and common in writing."),
   ("What is the difference between que and qu’est-ce que?", "Both mean “what”. Que is followed by inversion (Que fais-tu ?); qu’est-ce que by normal order (Qu’est-ce que tu fais ?).")],
  lambda: [("Question words", [(T.qword_maker(), 1)]), ("What does it mean?", [(T.qword_maker(), 1)]), ("Est-ce que and inversion", [(T.question_form_maker(), 1)]),
           ("Asking questions", [(T.qmatch_maker(), 1), (T.question_form_maker(), 1)]), ("Mixed review", [(T.qword_maker(), 1), (T.qmatch_maker(), 1), (T.question_form_maker(), 1)])])

U("likes-and-opinions", "Likes, Dislikes and Opinions", "Opinions", "Grammar", "J’adore jouer au foot",
  "Say what you like and dislike, give reasons and use the right article and verb form after aimer, adorer and détester.", "give opinions and reasons",
  ["After <b>aimer, adorer, détester, préférer</b>, use the definite article: <b>J’aime le chocolat</b>, <b>Je déteste les maths</b>.",
   "Use an infinitive for activities: <b>J’adore nager</b> (English uses -ing).",
   "Give reasons with <b>parce que / car</b> and <b>c’est + adjective</b>: <b>parce que c’est intéressant</b>."],
  [("Complete: J’aime ____ musique.", ["after aimer use le / la / les", "musique is feminine"], "<b>la musique</b>")],
  ["Saying <b>J’aime de la musique</b>; after aimer use <b>la</b>.", "Saying <b>J’aime nageant</b>; use the infinitive: <b>J’aime nager</b>."],
  [("How do I make my opinions sound better?", "Use a range: j’adore, j’aime bien, ça ne me plaît pas, je ne supporte pas, and add a reason."),
   ("What is the difference between parce que and car?", "Both mean “because”. Car is a little more formal and cannot start a sentence.")],
  lambda: [("Opinion phrases", [(pairs_maker(T.OPINION, "What does <b>{t}</b> mean?", "How do you say “{g}” in French?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>."), 1)]),
           ("Article after aimer", [(T.article_choice_maker(("like",)), 1)]), ("Verb after aimer", [(T.like_inf_maker(), 1)]),
           ("Reasons", [(pairs_maker(T.OPINION, "What does <b>{t}</b> mean?", "How do you say “{g}” in French?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>."), 1),
                        (T.like_inf_maker(), 1)]),
           ("Mixed review", [(T.article_choice_maker(("like",)), 1), (T.like_inf_maker(), 1)])])

U("possessive-adjectives", "Possessive Adjectives", "Possessives", "Grammar", "mon frère, ma sœur, mes amis",
  "Use mon, ma, mes, ton, ta, tes, son, sa, ses, notre, votre, leur and their plurals.", "use possessive adjectives",
  ["The possessive agrees with the thing owned, not the owner: <b>mon père</b>, <b>ma mère</b>, <b>mes parents</b>.",
   "<b>son / sa / ses</b> can mean his or her: <b>sa voiture</b> = his car or her car.",
   "Before a feminine noun starting with a vowel, use <b>mon, ton, son</b>: <b>mon amie</b>, <b>son école</b>."],
  [("Complete with “my”: ____ école est grande.", ["école is feminine but starts with a vowel"], "<b>Mon école est grande.</b>")],
  ["Choosing son / sa by the owner: “her brother” is <b>son frère</b>.", "Saying <b>ma amie</b>; it is <b>mon amie</b>."],
  [("How do I say “their”?", "leur before a singular noun, leurs before a plural noun: leur maison, leurs enfants."),
   ("Is it votre or vos?", "votre before a singular noun, vos before a plural noun.")],
  lambda: [("my, your, his, her", [(T.possessive_maker(), 1)]), ("our, your, their", [(T.possessive_maker(), 1)]), ("Before a vowel", [(T.possessive_maker(), 1)]),
           ("Possessives in sentences", [(T.possessive_maker(), 1)]), ("Mixed review", [(T.possessive_maker(), 1)])])

U("demonstratives", "Demonstratives: Ce, Cet, Cette, Ces", "Demonstratives", "Grammar", "ce livre, cet hôtel, cette robe",
  "Use ce, cet, cette and ces to say this, that, these and those.", "use demonstrative adjectives",
  ["<b>ce</b> + masculine noun, <b>cet</b> + masculine noun starting with a vowel or silent h, <b>cette</b> + feminine noun, <b>ces</b> + plural.",
   "They mean both “this” and “that”. Add <b>-ci</b> (here) or <b>-là</b> (there) to be precise: <b>ce livre-ci</b>, <b>ce livre-là</b>.",
   "<b>ces</b> is the same for masculine and feminine."],
  [("Complete: ____ arbre est vieux.", ["arbre is masculine", "it starts with a vowel"], "<b>Cet arbre</b>")],
  ["Writing <b>ce hôtel</b>; it is <b>cet hôtel</b>.", "Using <b>cette</b> before a masculine noun starting with a vowel."],
  [("What is the difference between ce and c’est?", "Ce + noun means this / that (ce livre). C’est means “it is”."),
   ("How do I say “this one”?", "celui-ci (masculine) or celle-ci (feminine).")],
  lambda: [("ce or cette?", [(T.demonstrative_maker(), 1)]), ("cet and ces", [(T.demonstrative_maker(), 1)]), ("This and these", [(T.demonstrative_maker(), 1)]),
           ("With possessives", [(T.demonstrative_maker(), 1), (T.possessive_maker(), 1)]), ("Mixed review", [(T.demonstrative_maker(), 1)])])

U("partitive-articles", "Partitive Articles: Du, De la, Des", "Partitive articles", "Grammar", "Je mange du pain",
  "Use du, de la, de l’ and des for “some”, de after a negative, and le / la / les after verbs of liking.", "use partitive and definite articles with food and drink",
  ["For an unknown amount (“some”), use <b>du</b> (m), <b>de la</b> (f), <b>de l’</b> (vowel), <b>des</b> (plural): <b>Je bois de l’eau</b>.",
   "After a negative they all become <b>de / d’</b>: <b>Je ne bois pas d’eau</b>.",
   "After aimer, adorer, détester, préférer use <b>le, la, les</b>: <b>J’aime le fromage</b>."],
  [("Complete: Tu veux ____ (soupe) ?", ["soupe is feminine", "an amount → de la"], "<b>Tu veux de la soupe ?</b>")],
  ["Leaving out the article: <b>Je mange pain</b>; say <b>du pain</b>.", "Writing <b>de le</b>; it becomes <b>du</b>."],
  [("Does “some” always need to be translated?", "Yes. English often leaves it out (I eat bread), but French needs du / de la / des."),
   ("What about quantities?", "After a quantity use de: un kilo de pommes, beaucoup de lait.")],
  lambda: [("du, de la, de l’, des", [(T.article_choice_maker(("part",)), 1)]), ("After a negative", [(T.article_choice_maker(("neg",)), 1)]),
           ("After aimer", [(T.article_choice_maker(("like",)), 1)]), ("Which article?", [(T.article_choice_maker(("part", "neg")), 1)]),
           ("Mixed review", [(T.article_choice_maker(), 1)])])

U("prepositions-with-places", "Prepositions with Towns and Countries", "Places", "Grammar", "à Paris, en France, au Canada",
  "Say where you live, where you are going and where you are from with towns and countries.", "use à, en, au, aux and de with places",
  ["Towns take <b>à</b>: <b>J’habite à Lyon</b>.",
   "Feminine countries (most end in -e) take <b>en</b>; masculine take <b>au</b>; plural take <b>aux</b>: <b>en France, au Canada, aux États-Unis</b>.",
   "“From” is <b>de / d’</b> (feminine), <b>du</b> (masculine), <b>des</b> (plural): <b>Je viens du Japon</b>."],
  [("Complete: Il habite ____ Portugal.", ["Portugal is masculine"], "<b>au Portugal</b>")],
  ["Saying <b>en Canada</b>; it is <b>au Canada</b>.", "Saying <b>à France</b>; countries are not like towns: <b>en France</b>."],
  [("Are there exceptions?", "Le Mexique and le Cambodge end in -e but are masculine: au Mexique."),
   ("How do I say “in Quebec”?", "au Québec for the province, à Québec for the city.")],
  lambda: [("Towns", [(T.country_maker(), 1)]), ("Countries", [(T.country_maker(), 1)]), ("Where from?", [(T.country_maker(), 1)]),
           ("Places in town", [(T.aller_a_maker(), 1), (T.country_maker(), 1)]), ("Mixed review", [(T.country_maker(), 2), (T.aller_a_maker(), 1)])])

U("reflexive-verbs-and-daily-routine", "Reflexive Verbs and Daily Routine", "Reflexive verbs", "Grammar", "Je me lève à sept heures",
  "Use reflexive verbs (se lever, se coucher, s’habiller) to describe your daily routine.", "use reflexive verbs to describe a daily routine",
  ["Reflexive verbs have a pronoun that matches the subject: <b>je me, tu te, il se, nous nous, vous vous, ils se</b>.",
   "The pronoun goes before the verb: <b>Je me lève</b>. <b>me, te, se</b> become <b>m’, t’, s’</b> before a vowel: <b>je m’habille</b>.",
   "In the passé composé they take <b>être</b>: <b>Elle s’est levée</b>."],
  [("Complete: Nous ____ (se coucher) à dix heures.", ["nous → nous", "couchons"], "<b>Nous nous couchons</b>")],
  ["Forgetting the pronoun: <b>Je lève à sept heures</b>.", "Using the wrong pronoun: <b>Tu se lèves</b>; it is <b>Tu te lèves</b>."],
  [("Why does French say “I wash myself” for “I wash”?", "Many daily-routine verbs are reflexive in French: se laver, se doucher, se brosser les dents."),
   ("How do I make them negative?", "ne goes before the pronoun: Je ne me lève pas.")],
  lambda: [("Present", [(X.refl_maker(), 1)]), ("Routine phrases", [(pairs_maker(X.ROUTINE, "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>."), 1)]),
           ("Future and imperfect", [(X.refl_maker(("fut", "imp")), 1)]), ("Passé composé", [(X.refl_maker(("pc",)), 1)]),
           ("Mixed review", [(X.refl_maker(("pres", "pc")), 2), (pairs_maker(X.ROUTINE, "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>."), 1)])])

U("direct-object-pronouns", "Direct Object Pronouns", "Direct objects", "Grammar", "Je le regarde",
  "Replace direct objects with le, la, l’ and les and put them before the verb.", "use direct object pronouns",
  ["<b>le</b> (him / it, m), <b>la</b> (her / it, f), <b>les</b> (them); <b>le / la</b> become <b>l’</b> before a vowel.",
   "The pronoun goes before the verb: <b>Je regarde la télé → Je la regarde</b>.",
   "With aller + infinitive it goes before the infinitive: <b>Je vais la regarder</b>."],
  [("Replace the object: Tu prends le bus ?", ["le bus is masculine", "le before prends"], "<b>Oui, je le prends.</b>")],
  ["Putting the pronoun after the verb as in English: <b>Je regarde la</b>.", "Writing <b>je le aime</b>; it is <b>je l’aime</b>."],
  [("How do I know if an object is direct?", "There is no preposition before it: je regarde le film (direct), je parle à Paul (indirect)."),
   ("Where does it go in a negative?", "Ne goes before the pronoun: Je ne le regarde pas.")],
  lambda: [("le, la, les", [(X.pronoun_maker(("cod",)), 1)]), ("Before a vowel", [(X.pronoun_maker(("cod",)), 1)]), ("With aller + infinitive", [(X.pron_pc_maker(), 1)]),
           ("Pronouns in answers", [(X.pronoun_maker(("cod",)), 1)]), ("Mixed review", [(X.pronoun_maker(("cod",)), 2), (X.pron_pc_maker(), 1)])])

U("indirect-object-pronouns", "Indirect Object Pronouns", "Indirect objects", "Grammar", "Je lui parle",
  "Replace à + person with lui and leur, and tell direct and indirect objects apart.", "use indirect object pronouns",
  ["à + one person becomes <b>lui</b> (to him / to her); à + several people becomes <b>leur</b>.",
   "Like direct pronouns, they go before the verb: <b>Je parle à ma mère → Je lui parle</b>.",
   "Verbs with à: parler à, téléphoner à, répondre à, écrire à, donner à, dire à, envoyer à."],
  [("Replace: J’écris à mes cousins.", ["à + plural people", "→ leur"], "<b>Je leur écris.</b>")],
  ["Using <b>le / la</b> for à + person: <b>Je la téléphone</b>; it is <b>Je lui téléphone</b>.", "Adding -s to leur: <b>je leurs parle</b>; the pronoun never changes."],
  [("What about me, te, nous, vous?", "They are both direct and indirect: Il me parle (to me), Il me voit (me)."),
   ("Is leur the same as leur (their)?", "They look alike. Leur before a verb is a pronoun (je leur parle); before a noun it means their (leur maison).")],
  lambda: [("lui or leur?", [(X.pronoun_maker(("coi",)), 1)]), ("Direct or indirect?", [(X.pronoun_maker(("cod", "coi")), 1)]),
           ("Pronouns in answers", [(X.pronoun_maker(("coi",)), 1)]), ("All object pronouns", [(X.pronoun_maker(("cod", "coi")), 1)]),
           ("Mixed review", [(X.pronoun_maker(("cod", "coi")), 2)])])

U("comparatives-and-superlatives", "Comparatives and Superlatives", "Comparisons", "Grammar", "plus grand que, le meilleur",
  "Compare people and things with plus, moins and aussi, and use the superlative and meilleur / mieux.", "make comparisons and use superlatives",
  ["<b>plus … que</b> (more … than), <b>moins … que</b> (less … than), <b>aussi … que</b> (as … as). The adjective still agrees: <b>Elle est plus grande que lui</b>.",
   "Superlative: <b>le / la / les plus + adjective + de</b>: <b>C’est la plus grande ville de France</b>.",
   "<b>bon → meilleur</b> (adjective), <b>bien → mieux</b> (adverb)."],
  [("Say “Léa is taller than Hugo”.", ["plus + adjective + que", "Léa is female → grande"], "<b>Léa est plus grande que Hugo.</b>")],
  ["Saying <b>plus bon</b>; it is <b>meilleur</b>.", "Using <b>dans</b> after a superlative: it is <b>de</b>: <b>le meilleur de la classe</b>."],
  [("What is the difference between meilleur and mieux?", "Meilleur describes a noun (un meilleur livre); mieux describes a verb (il chante mieux)."),
   ("How do I say “worse”?", "plus mauvais or pire for the adjective, plus mal for the adverb.")],
  lambda: [("plus, moins, aussi", [(X.compar_maker(), 1)]), ("meilleur or mieux?", [(bank_maker(X.IRR_CMP_B), 1)]), ("Superlatives", [(X.superl_maker(), 1)]),
           ("Comparisons", [(X.compar_maker(), 1), (bank_maker(X.IRR_CMP_B), 1)]), ("Mixed review", [(X.compar_maker(), 1), (X.superl_maker(), 1), (bank_maker(X.IRR_CMP_B), 1)])])

U("venir-de-and-depuis", "Venir de, Depuis and Il y a", "Venir de and depuis", "Grammar", "Je viens de manger",
  "Say what has just happened with venir de, how long something has been going on with depuis, and when with il y a.", "use venir de, depuis, pendant and il y a",
  ["<b>venir de + infinitive</b> = to have just done something: <b>Je viens de manger</b> (I have just eaten).",
   "<b>depuis + present</b> = for / since, still true now: <b>J’habite ici depuis cinq ans</b>.",
   "<b>pendant</b> = for (a finished period); <b>il y a</b> = ago: <b>Je suis arrivé il y a deux jours</b>."],
  [("Say “I have been learning French for two years”.", ["still true → depuis", "present tense"], "<b>J’apprends le français depuis deux ans.</b>")],
  ["Using the passé composé with depuis: <b>J’ai habité ici depuis cinq ans</b>; use the present.", "Saying <b>je viens manger</b>; recent past needs <b>de</b>."],
  [("Is venir de a past tense?", "No grammatically it is present (je viens), but it describes a very recent past."),
   ("How do I ask “How long …?”", "Depuis combien de temps … ? Depuis combien de temps tu joues du piano ?")],
  lambda: [("venir de", [(T.venir_de_maker(), 1)]), ("depuis, pendant, il y a", [(T.depuis_maker(), 1)]), ("Recent past", [(T.venir_de_maker(), 1)]),
           ("How long?", [(T.depuis_maker(), 1), (T.venir_de_maker(), 1)]), ("Mixed review", [(T.venir_de_maker(), 1), (T.depuis_maker(), 1)])])

U("savoir-and-connaitre", "Savoir and Connaître", "Savoir and connaître", "Grammar", "Je sais nager, je connais Paris",
  "Choose between savoir (facts, how to) and connaître (people, places, things you know).", "use savoir and connaître correctly",
  ["<b>savoir</b> = to know a fact or how to do something: <b>Je sais la réponse</b>, <b>Je sais nager</b>.",
   "<b>connaître</b> = to know / be familiar with a person, place or thing: <b>Je connais Marie</b>, <b>Je connais Paris</b>.",
   "<b>savoir</b>: je sais, nous savons, ils savent. <b>connaître</b>: je connais, il connaît, nous connaissons."],
  [("Complete: Tu ____ ma sœur ?", ["a person → connaître", "tu → connais"], "<b>Tu connais ma sœur ?</b>")],
  ["Saying <b>Je connais nager</b>; how to do something is <b>savoir</b>.", "Saying <b>Je sais Paris</b>; places are <b>connaître</b>."],
  [("Can savoir be followed by que or a question word?", "Yes: Je sais qu’il est là. Je sais où il habite."),
   ("Is the accent on connaît important?", "Traditionally connaître has î before t (il connaît); the 1990 spelling reform also allows connait.")],
  lambda: [("savoir or connaître?", [(X.savoir_connaitre_maker(), 1)]), ("Forms", [(cm(["savoir", "connaître"], ["pres"], "ask"), 1)]),
           ("In sentences", [(X.savoir_connaitre_maker(), 1)]), ("Other tenses", [(cm(["savoir", "connaître"], ["pc", "imp", "fut"]), 1), (X.savoir_connaitre_maker(), 1)]),
           ("Mixed review", [(X.savoir_connaitre_maker(), 2), (cm(["savoir", "connaître"], ["pres"]), 1)])])

U("relative-pronouns", "Relative Pronouns: Qui, Que, Où, Dont", "Relative pronouns", "Grammar", "le livre que je lis",
  "Join sentences with qui, que, où and dont.", "use the relative pronouns qui, que, où and dont",
  ["<b>qui</b> is the subject of the next verb: <b>le garçon qui chante</b>. <b>que</b> is the object: <b>le livre que je lis</b>.",
   "<b>où</b> refers to a place or a time: <b>la ville où j’habite</b>, <b>le jour où il est arrivé</b>.",
   "<b>dont</b> replaces de + noun: <b>le film dont je parle</b> (parler de)."],
  [("Complete: C’est la fille ____ je connais.", ["je is the subject", "the girl is the object → que"], "<b>que</b>")],
  ["Using <b>qui</b> when a subject follows: <b>le livre qui je lis</b>.", "Using <b>que</b> with verbs that take de: <b>le livre que j’ai besoin</b>; use <b>dont</b>."],
  [("Does que change before a vowel?", "Yes, que becomes qu’ (le gâteau qu’elle fait). Qui never changes."),
   ("Can I leave out the relative pronoun as in English?", "No. “The book I read” must be le livre que je lis.")],
  lambda: [("qui or que?", [(X.relative_maker(("qui", "que", "qu’")), 1)]), ("où", [(X.relative_maker(("où",)), 1)]), ("dont", [(X.relative_maker(("dont",)), 1)]),
           ("Why this pronoun?", [(X.relative_why_maker(), 1)]), ("Mixed review", [(X.relative_maker(), 1), (X.relative_why_maker(), 1)])])

U("y-and-en", "The Pronouns Y and En", "Y and en", "Grammar", "J’y vais, j’en mange",
  "Replace places with y and quantities or de + noun with en.", "use the pronouns y and en",
  ["<b>y</b> replaces a place (à, en, au, chez + place): <b>Tu vas à la piscine ? Oui, j’y vais.</b>",
   "<b>en</b> replaces du / de la / des + noun or a noun after a quantity: <b>Tu as des frères ? Oui, j’en ai deux.</b>",
   "Like other pronouns, they go before the verb; <b>je</b> becomes <b>j’</b>: <b>j’y, j’en</b>."],
  [("Answer with en: Tu manges des légumes ?", ["des légumes → en"], "<b>Oui, j’en mange.</b>")],
  ["Putting y or en after the verb: <b>Je vais y</b>.", "Writing <b>je y</b> or <b>je en</b>; it is <b>j’y</b>, <b>j’en</b>."],
  [("Where do y and en go together with other pronouns?", "They come last: Je lui en donne. Il y en a (there are some)."),
   ("What does il y en a mean?", "There is / there are some: Il y a du pain ? Oui, il y en a.")],
  lambda: [("y", [(X.pronoun_maker(("y",)), 1)]), ("en", [(X.pronoun_maker(("en",)), 1)]), ("y or en?", [(X.pronoun_maker(("y", "en")), 1)]),
           ("All pronouns", [(X.pronoun_maker(("cod", "coi", "y", "en")), 1)]), ("Mixed review", [(X.pronoun_maker(("y", "en")), 2), (X.pronoun_maker(("cod", "coi")), 1)])])

U("object-pronouns-in-compound-tenses", "Object Pronouns in the Passé Composé", "Pronoun position", "Grammar", "Je l’ai vue, je vais la voir",
  "Place object pronouns in the passé composé and before an infinitive, and make the past participle agree.", "place object pronouns in compound tenses and with infinitives",
  ["In the passé composé, the pronoun goes before the auxiliary: <b>Je l’ai vu</b>, <b>Je les ai pris</b>.",
   "With avoir, the participle agrees with a direct object placed before it: <b>la photo → je l’ai prise</b>, <b>les fleurs → je les ai achetées</b>.",
   "With a modal or aller + infinitive, the pronoun goes before the infinitive: <b>Je vais le faire</b>, <b>Je peux t’aider</b>."],
  [("Replace: J’ai mis les chaussures.", ["les before ai", "chaussures is feminine plural → mises"], "<b>Je les ai mises.</b>")],
  ["Putting the pronoun after the auxiliary: <b>J’ai la vue</b>.", "Forgetting agreement with a preceding direct object: <b>la robe que j’ai acheté</b>; it is <b>achetée</b>."],
  [("Does the participle agree with lui and leur?", "No. Only direct objects placed before the verb make it agree."),
   ("Can I hear the agreement?", "Sometimes: je l’ai prise / mise / faite (you hear the consonant). Often it is only written.")],
  lambda: [("Before the auxiliary", [(X.pron_pc_maker(), 1)]), ("Agreement", [(X.pron_pc_maker(), 1)]), ("Before an infinitive", [(X.pron_pc_maker(), 1)]),
           ("All positions", [(X.pron_pc_maker(), 1), (X.pronoun_maker(("cod", "coi")), 1)]), ("Mixed review", [(X.pron_pc_maker(), 2), (X.pronoun_maker(("y", "en")), 1)])])

# ------------------------------------------------------------------ past tenses
PC_AV = [v for v in S.FR if v in S.V and not S.etre(v) and v not in ("être",)]
U("passe-compose-with-avoir", "The Passé Composé with Avoir", "Passé composé: avoir", "Past tenses", "J’ai mangé, tu as fini",
  "Form the passé composé with avoir + past participle and learn the common irregular participles.", "form the passé composé with avoir",
  ["Passé composé = present of <b>avoir</b> + past participle: <b>j’ai parlé, tu as fini, il a vendu</b>.",
   "Regular participles: -er → <b>-é</b>, -ir → <b>-i</b>, -re → <b>-u</b>.",
   "Common irregular ones: <b>fait, pris, mis, dit, écrit, lu, vu, bu, eu, été, pu, voulu, dû, su, ouvert</b>."],
  [("Say “We watched TV”.", ["nous → avons", "regarder → regardé"], "<b>Nous avons regardé la télé.</b>")],
  ["Forgetting the auxiliary: <b>Je mangé</b>; it is <b>J’ai mangé</b>.", "Regularizing irregular participles: <b>j’ai prendu</b>; it is <b>j’ai pris</b>."],
  [("How do I translate “I ate”, “I have eaten” and “I did eat”?", "All three are j’ai mangé."),
   ("Where does ne … pas go?", "Around the auxiliary: Je n’ai pas mangé.")],
  lambda: [("Regular participles", [(X.pp_maker(), 1)]), ("Irregular participles", [(X.pp_maker(True), 1)]), ("In sentences", [(cm(PC_AV, ["pc"]), 1)]),
           ("Forms", [(cm(PC_AV, ["pc"], "ask"), 1), (cm(S.ER, ["pc"]), 1)]), ("Mixed review", [(cm(PC_AV, ["pc"]), 2), (X.pp_maker(True), 1)])])

U("passe-compose-with-etre", "The Passé Composé with Être", "Passé composé: être", "Past tenses", "Je suis allé, elle est partie",
  "Use être as the auxiliary with verbs of movement and reflexive verbs, and make the participle agree.", "form the passé composé with être and make agreements",
  ["Some verbs of movement or change use <b>être</b>: aller, venir, arriver, partir, entrer, sortir, monter, descendre, rester, tomber, naître, mourir, rentrer, revenir.",
   "With être, the participle agrees with the subject: <b>il est allé, elle est allée, ils sont allés, elles sont allées</b>.",
   "Reflexive verbs also take être: <b>je me suis levé(e)</b>."],
  [("Say “My sister arrived late”.", ["arriver takes être", "sœur is feminine → arrivée"], "<b>Ma sœur est arrivée en retard.</b>")],
  ["Using avoir: <b>Elle a allé</b>; it is <b>Elle est allée</b>.", "Forgetting the agreement: <b>Elles sont parti</b>; it is <b>parties</b>."],
  [("How can I remember the être verbs?", "Many learners use DR & MRS VANDERTRAMP or the “house of être”: verbs of coming and going."),
   ("What about je and tu?", "Add -e if the speaker is female: je suis allée. With vous for one person, agree with that person.")],
  lambda: [("avoir or être?", [(X.aux_maker(), 1)]), ("Agreement", [(X.pc_agree_maker(), 1)]), ("In sentences", [(cm(S.ETRE_V, ["pc"]), 1)]),
           ("Reflexive verbs", [(X.refl_maker(("pc",)), 1), (X.pc_agree_maker(), 1)]),
           ("Mixed review", [(X.pc_agree_maker(), 1), (X.aux_maker(), 1), (cm(S.ALL, ["pc"]), 1)])])

U("the-imperfect", "The Imperfect", "Imperfect", "Past tenses", "Je jouais, c’était",
  "Form the imperfect (nous stem + -ais, -ais, -ait, -ions, -iez, -aient) and use it for descriptions and habits in the past.", "form and use the imperfect",
  ["Take the nous form of the present, drop <b>-ons</b> and add <b>-ais, -ais, -ait, -ions, -iez, -aient</b>: nous finissons → <b>je finissais</b>.",
   "The only irregular stem is <b>être</b>: <b>j’étais</b>, <b>c’était</b>.",
   "Use it for descriptions, feelings, background and habits: <b>Quand j’étais petit, je jouais au parc.</b>"],
  [("Say “We used to live in Lyon”.", ["habit / situation → imperfect", "nous habitons → habit- + -ions"], "<b>Nous habitions à Lyon.</b>")],
  ["Building it from the infinitive: <b>je finirais</b> is the conditional; the imperfect is <b>je finissais</b>.", "Forgetting the -i- in <b>nous étudiions</b>."],
  [("How do I translate “used to” and “was …ing”?", "Both are usually the imperfect: je jouais = I used to play / I was playing."),
   ("Why does manger keep the e?", "Before -a the g needs an e to stay soft: je mangeais (but nous mangions).")],
  lambda: [("The imperfect stem", [(X.imp_stem_maker(), 1)]), ("Regular verbs", [(cm(S.ER + S.IR + S.RE, ["imp"]), 1)]), ("être and others", [(cm(S.IRR, ["imp"]), 1)]),
           ("Forms", [(cm(S.ALL, ["imp"], "ask"), 1)]), ("Mixed review", [(cm(S.ALL, ["imp"]), 2), (X.imp_stem_maker(), 1)])])

U("passe-compose-or-imperfect", "Passé Composé or Imperfect?", "PC vs imperfect", "Past tenses", "Je lisais quand il a appelé",
  "Choose the passé composé for completed events and the imperfect for background, descriptions and habits.", "choose between the passé composé and the imperfect",
  ["<b>Passé composé</b>: a finished action at a specific time, or one in a sequence: <b>Hier, je suis allé au cinéma.</b>",
   "<b>Imperfect</b>: what was going on, descriptions, weather, feelings and habits: <b>Il faisait beau. J’étais content.</b>",
   "Together: the imperfect sets the scene, the passé composé interrupts: <b>Je lisais quand le téléphone a sonné.</b>"],
  [("Choose: Quand j’étais petit, je ____ (jouer) au foot tous les samedis.", ["a repeated habit in the past"], "<b>jouais</b> (imperfect)")],
  ["Using the imperfect for a single completed event: <b>Hier, je mangeais au restaurant</b>.", "Using the passé composé for weather or background: <b>Il a fait beau et je me promenais</b> (if it describes the scene)."],
  [("Are there signal words?", "Hier, soudain, un jour, samedi dernier often go with the passé composé; souvent, toujours, d’habitude, quand j’étais petit with the imperfect."),
   ("Can the same verb be in both?", "Yes, depending on meaning: J’avais peur (I was scared) vs J’ai eu peur (I got scared).")],
  lambda: [("Choose the tense", [(X.pc_imp_maker(), 1)]), ("Why this tense?", [(X.pc_imp_maker(True), 1)]), ("Stories", [(X.pc_imp_maker(), 1)]),
           ("Forms", [(cm(S.IRR, ["pc", "imp"]), 1), (X.pc_imp_maker(), 1)]), ("Mixed review", [(X.pc_imp_maker(), 2), (X.pc_imp_maker(True), 1)])])

U("the-pluperfect", "The Pluperfect", "Pluperfect", "Past tenses", "J’avais déjà mangé",
  "Form the pluperfect (imperfect of avoir / être + past participle) for an action before another past action.", "form and use the pluperfect",
  ["Pluperfect = imperfect of <b>avoir</b> or <b>être</b> + past participle: <b>j’avais fini, elle était partie</b>.",
   "It means “had done”: an action before another past action.",
   "The same verbs take être as in the passé composé, with the same agreement."],
  [("Say “When I arrived, the film had started”.", ["before another past action", "avait + commencé"], "<b>Quand je suis arrivé, le film avait commencé.</b>")],
  ["Using the passé composé for the earlier action: <b>le film a commencé</b>.", "Using avoir with être verbs: <b>il avait parti</b>; it is <b>il était parti</b>."],
  [("Is the pluperfect common?", "Yes, in stories and in reported speech: Il a dit qu’il avait fini."),
   ("How is it different from the imperfect?", "The imperfect describes what was going on; the pluperfect what had already happened.")],
  lambda: [("Forms", [(cm(S.ALL, ["pqp"], "ask"), 1)]), ("In sentences", [(X.pqp_maker(), 1)]), ("avoir or être?", [(cm(S.ETRE_V + S.ER, ["pqp"]), 1)]),
           ("Which tense?", [(S.tense_id_maker(S.IRR, ["pc", "pqp", "imp"]), 1), (X.pqp_maker(), 1)]), ("Mixed review", [(X.pqp_maker(), 2), (cm(S.ALL, ["pqp"]), 1)])])

# ------------------------------------------------------------------ future and conditional
U("the-future-tense", "The Future Tense", "Future", "Future and conditional", "je parlerai, j’irai",
  "Form the future (infinitive + -ai, -as, -a, -ons, -ez, -ont) and learn the irregular stems.", "form and use the future tense",
  ["Future = infinitive + <b>-ai, -as, -a, -ons, -ez, -ont</b>: <b>je parlerai, tu finiras</b>. -re verbs drop the final e: <b>je vendrai</b>.",
   "Irregular stems: <b>ser- (être), aur- (avoir), ir- (aller), fer- (faire), viendr- (venir), pourr-, voudr-, devr-, saur-, verr-</b>.",
   "Use it for predictions and plans: <b>Demain, il fera beau.</b> After <b>quand</b> about the future, French uses the future: <b>Quand je serai grand …</b>"],
  [("Say “We will go to Paris”.", ["aller → ir-", "nous → -ons"], "<b>Nous irons à Paris.</b>")],
  ["Using the infinitive stem of irregular verbs: <b>j’allerai</b>; it is <b>j’irai</b>.", "Keeping the e of -re verbs: <b>je prendrerai</b>; it is <b>je prendrai</b>."],
  [("Future or near future?", "Both are fine. The near future (je vais partir) is more common in speech; the future is used in writing and for predictions."),
   ("What tense follows si about the future?", "si + present, then the future: S’il pleut, je resterai chez moi.")],
  lambda: [("Regular verbs", [(cm(S.ER + S.IR + S.RE, ["fut"]), 1)]), ("Irregular stems", [(X.fut_stem_maker(), 1)]), ("In sentences", [(cm(S.ALL, ["fut"]), 1)]),
           ("Future or near future?", [(T.near_future_maker(), 1), (cm(S.ALL, ["fut"]), 1)]), ("Mixed review", [(cm(S.ALL, ["fut"]), 2), (X.fut_stem_maker(), 1)])])

U("the-conditional", "The Conditional", "Conditional", "Future and conditional", "Je voudrais, j’aimerais",
  "Form the conditional (future stem + imperfect endings) and use it for wishes, advice and polite requests.", "form and use the conditional",
  ["Conditional = future stem + imperfect endings <b>-ais, -ais, -ait, -ions, -iez, -aient</b>: <b>je parlerais, j’irais, je serais</b>.",
   "Use it for polite requests (<b>Je voudrais un café</b>), wishes (<b>J’aimerais voyager</b>) and advice (<b>Tu devrais dormir</b>).",
   "It also expresses “would” after si + imperfect: <b>Si j’étais riche, j’achèterais une maison.</b>"],
  [("Say “I would like to visit Rome”.", ["aimer → aimer-", "+ -ais"], "<b>J’aimerais visiter Rome.</b>")],
  ["Mixing up <b>je voudrai</b> (future) and <b>je voudrais</b> (conditional): they sound alike.", "Using the imperfect stem: <b>je allais</b> means “I was going”."],
  [("How is the conditional different from the imperfect?", "Same endings, different stem: je finissais (imperfect) vs je finirais (conditional)."),
   ("What is the past conditional?", "Avoir / être in the conditional + participle: j’aurais aimé (I would have liked).")],
  lambda: [("Forms", [(X.fut_stem_maker(True), 1)]), ("Uses", [(bank_maker(X.COND_USE_B), 1)]), ("In sentences", [(cm(S.ALL, ["cond"]), 1)]),
           ("Future or conditional?", [(S.tense_id_maker(S.IRR, ["fut", "cond", "imp"]), 1), (bank_maker(X.COND_USE_B), 1)]),
           ("Mixed review", [(cm(S.ALL, ["cond"]), 2), (bank_maker(X.COND_USE_B), 1)])])

U("si-clauses", "Si Clauses: Real and Unreal Conditions", "Si clauses", "Future and conditional", "Si j’avais de l’argent, je voyagerais",
  "Use si + present with the future for likely conditions, and si + imperfect with the conditional for unlikely ones.", "make real and unreal conditional sentences",
  ["Likely: <b>si + present → future</b>: <b>S’il fait beau, nous irons à la plage.</b>",
   "Unlikely or imaginary: <b>si + imperfect → conditional</b>: <b>Si j’avais le temps, j’apprendrais le piano.</b>",
   "Never put the future or conditional right after <b>si</b>. <b>si</b> becomes <b>s’</b> only before il / ils."],
  [("Complete: Si tu ____ (étudier), tu réussirais.", ["the result is conditional", "so si + imperfect"], "<b>étudiais</b>")],
  ["Using the conditional after si: <b>Si j’aurais</b>; it is <b>Si j’avais</b>.", "Writing <b>si elle</b> as <b>s’elle</b>; only <b>s’il / s’ils</b> elide."],
  [("Can the si clause come second?", "Yes: J’irai à la plage s’il fait beau."),
   ("What about the past?", "Si + pluperfect, past conditional: Si j’avais su, je serais venu.")],
  lambda: [("Real conditions", [(X.si_maker("1"), 1)]), ("Unreal conditions", [(X.si_maker("2"), 1)]), ("Which pattern?", [(X.si_maker("1"), 1), (X.si_maker("2"), 1)]),
           ("Conditional forms", [(cm(S.ALL, ["cond"]), 1), (X.si_maker("2"), 1)]), ("Mixed review", [(X.si_maker("1"), 1), (X.si_maker("2"), 2)])])

# ------------------------------------------------------------------ imperative and subjunctive
U("the-imperative", "The Imperative", "Imperative", "Commands and subjunctive", "Écoute ! Allons-y ! Fermez la porte !",
  "Give commands with tu, nous and vous, make them negative and learn être and avoir.", "give commands and instructions",
  ["The imperative is the present tense without the pronoun: <b>Finis !</b> (tu), <b>Finissons !</b> (nous), <b>Finissez !</b> (vous).",
   "-er verbs (and aller) drop the -s in the tu form: <b>Mange !</b>, <b>Va !</b>",
   "Negative: <b>ne … pas</b> around the verb: <b>Ne parle pas !</b> Irregular: <b>sois / soyez</b> (être), <b>aie / ayez</b> (avoir)."],
  [("Tell a friend to listen.", ["tu form: tu écoutes", "drop tu and the -s"], "<b>Écoute !</b>")],
  ["Keeping the -s of -er verbs: <b>Manges !</b>; it is <b>Mange !</b>", "Using the infinitive: <b>Ne pas toucher</b> is for signs; to a person say <b>Ne touche pas !</b>"],
  [("What about reflexive verbs?", "The pronoun follows with a hyphen: Lève-toi ! Dépêchez-vous ! In the negative it goes before: Ne te lève pas."),
   ("Is the infinitive ever used for commands?", "Yes, in recipes, signs and instructions: Mélanger la farine.")],
  lambda: [("tu commands", [(X.imper_maker(("tu",)), 1)]), ("nous and vous", [(X.imper_maker(("nous", "vous")), 1)]), ("Negative commands", [(X.imper_maker(neg=True), 1)]),
           ("All commands", [(X.imper_maker(), 1), (X.imper_maker(neg=True), 1)]), ("Mixed review", [(X.imper_maker(), 2), (X.imper_maker(neg=True), 1)])])

U("present-subjunctive-forms", "The Present Subjunctive: Forms", "Subjunctive forms", "Commands and subjunctive", "que je parle, que j’aille",
  "Form the present subjunctive from the ils form and learn the irregular verbs.", "form the present subjunctive",
  ["Take the ils form of the present, drop <b>-ent</b> and add <b>-e, -es, -e, -ions, -iez, -ent</b>: ils finissent → <b>que je finisse</b>.",
   "Irregular: <b>être (que je sois), avoir (que j’aie), aller (que j’aille), faire (que je fasse), pouvoir (que je puisse), savoir (que je sache), vouloir (que je veuille)</b>.",
   "For -er verbs, many forms look like the present: <b>que je parle</b>; the nous and vous forms look like the imperfect: <b>que nous parlions</b>."],
  [("What is the subjunctive of prendre for je?", ["ils prennent → prenn-", "+ -e"], "<b>que je prenne</b>")],
  ["Using the infinitive stem: <b>que je prende</b>; start from <b>ils prennent</b>.", "Forgetting the irregular verbs: <b>que je fais</b>; it is <b>que je fasse</b>."],
  [("Is the subjunctive a tense?", "It is a mood used after certain expressions. The present subjunctive refers to the present or the future."),
   ("How often is it used?", "Very often after il faut que, vouloir que, bien que and expressions of feeling.")],
  lambda: [("Regular verbs", [(X.subj_form_maker(), 1)]), ("Irregular verbs", [(X.subj_form_maker(), 1)]), ("After il faut que", [(X.subj_maker(False), 1)]),
           ("Forms in sentences", [(X.subj_maker(False), 1), (X.subj_form_maker(), 1)]), ("Mixed review", [(X.subj_form_maker(), 2), (X.subj_maker(False), 1)])])

U("subjunctive-triggers", "When to Use the Subjunctive", "Subjunctive triggers", "Commands and subjunctive", "Il faut que tu viennes",
  "Use the subjunctive after necessity, wishes, emotions, doubt and some conjunctions, and the indicative after certainty.", "choose between the subjunctive and the indicative",
  ["Necessity and wishes: <b>il faut que, je veux que, je préfère que</b> + subjunctive.",
   "Emotions and doubt: <b>je suis content que, j’ai peur que, je doute que, je ne pense pas que</b> + subjunctive.",
   "Conjunctions: <b>bien que, pour que, avant que</b>. But certainty and hope take the indicative: <b>je pense que, je sais que, j’espère que</b>."],
  [("Complete: Je veux que tu ____ (venir).", ["a wish about someone else → subjunctive"], "<b>viennes</b>")],
  ["Using the subjunctive after <b>j’espère que</b>; it takes the indicative.", "Using que + subjunctive when the subject is the same: <b>Je veux que je parte</b>; say <b>Je veux partir</b>."],
  [("Why does je pense que take the indicative?", "It expresses what you believe is true. In the negative (je ne pense pas que) doubt appears, so it takes the subjunctive."),
   ("Is après que followed by the subjunctive?", "Officially no (indicative), although many French speakers use the subjunctive.")],
  lambda: [("Wishes and necessity", [(X.subj_maker(False), 1)]), ("Emotions and doubt", [(X.subj_maker(), 1)]), ("Indicative or subjunctive?", [(X.subj_maker(), 1)]),
           ("Conjunctions", [(X.subj_maker(), 1)]), ("Mixed review", [(X.subj_maker(), 2), (X.subj_form_maker(), 1)])])

# ------------------------------------------------------------------ vocabulary, reading, translation
U("false-friends", "False Friends", "False friends", "Vocabulary", "la librairie ≠ the library",
  "Learn French words that look like English words but mean something different.", "recognize and avoid false friends",
  ["Many French and English words look alike and mean the same (cognates), but some are traps.",
   "<b>la librairie</b> is a bookstore; a library is <b>la bibliothèque</b>. <b>actuellement</b> means currently, not actually (<b>en fait</b>).",
   "When a word looks too easy, check the meaning in context."],
  [("What does “Je reste à la maison” mean?", ["rester is a false friend"], "I am staying at home.")],
  ["Saying <b>Je suis actuellement fatigué</b> for “I am actually tired”; use <b>en fait</b>.", "Saying <b>librairie</b> for “library”; it is <b>bibliothèque</b>."],
  [("Are all similar words false friends?", "No. Most cognates are true friends: important, la musique, la famille. Only a small group is misleading."),
   ("What is the French for “to attend school”?", "aller à l’école or assister à un cours. Attendre means to wait.")],
  lambda: [("Real meanings", [(X.false_friend_maker(), 1)]), ("Saying it right", [(X.false_friend_maker(), 1)]), ("More false friends", [(X.false_friend_maker(), 1)]),
           ("Spot the trap", [(X.false_friend_maker(), 1)]), ("Mixed review", [(X.false_friend_maker(), 1)])])

U("reading-comprehension", "Reading Comprehension", "Reading", "Reading and translation", "Read for key details",
  "Read short texts in French about people’s lives and answer questions about the details.", "understand short written texts and find specific details",
  ["Read the question first, then look for the key word in the text (numbers, places, likes).",
   "Watch for negatives: <b>je ne … pas</b>, <b>je déteste</b>, <b>jamais</b>.",
   "Use cognates to help you: <b>la musique, la famille, intéressant</b>."],
  [("“Je me lève à sept heures.” What time does the person get up?", ["se lever = to get up", "sept = 7"], "at 7")],
  ["Choosing an answer because a word from the text appears in it; check the whole meaning.", "Missing a negative such as <b>ne … pas</b> or <b>je déteste</b>."],
  [("How do I get better at reading?", "Read a little every day, learn high-frequency words and guess unknown words from context."),
   ("Do I need to understand every word?", "No. Focus on the words the question asks about.")],
  lambda: [("Profiles", [(X.reading_maker(), 1)]), ("Details", [(X.reading_maker(), 1)]), ("Likes and dislikes", [(X.reading_maker(), 1)]),
           ("Past and future", [(X.reading_maker(), 1)]), ("Mixed review", [(X.reading_maker(), 1)])])

U("translation-practice", "Translation Practice", "Translation", "Reading and translation", "Choose the right translation",
  "Choose the French sentence that means the same as the English one: check the person, the tense and the words.", "translate sentences between English and French",
  ["Find the verb first: who does it (person) and when (tense)?",
   "Then check the other words: articles, agreement, prepositions.",
   "Time words help: <b>hier</b> (yesterday, passé composé), <b>demain</b> (tomorrow, future), <b>autrefois</b> (in the past, imperfect)."],
  [("Which sentence means “We watched a movie yesterday”?", ["we → nous", "yesterday → passé composé: avons vu"], "<b>Nous avons vu un film hier.</b>")],
  ["Translating word for word: “I am 12” is <b>J’ai douze ans</b>, not <b>Je suis douze</b>.", "Choosing the right verb but the wrong person."],
  [("Is word order the same as in English?", "Mostly subject–verb–object, but most adjectives follow the noun and object pronouns go before the verb."),
   ("How do I translate “do” in questions?", "French has no helper verb: Do you speak French? = Tu parles français ? / Est-ce que tu parles français ?")],
  lambda: [("Present", [(X.translate_maker(("pres",)), 1), (X.translate_back(("pres",)), 1)]), ("Passé composé", [(X.translate_maker(("pc",)), 1), (X.translate_back(("pc",)), 1)]), ("Future", [(X.translate_maker(("fut", "near")), 1), (X.translate_back(("fut", "near")), 1)]),
           ("Imperfect", [(X.translate_maker(("imp",)), 1), (X.translate_back(("imp",)), 1)]), ("Mixed review", [(X.translate_maker(("pres", "pc", "fut", "near", "imp")), 1), (X.translate_back(("pres", "pc", "fut", "near", "imp")), 1)])])

VOCAB = [("family", "family-and-descriptions", "Family and Descriptions", "Family", "Ma mère est grande et sympa",
          "Talk about your family and describe people: relatives, physical descriptions and personality."),
         ("school", "school-and-subjects", "School and Subjects", "School", "Ma matière préférée, c’est …",
          "Talk about school: subjects, classroom objects, the timetable and your opinions."),
         ("food", "food-and-drink", "Food and Drink", "Food and drink", "J’ai faim : je voudrais …",
          "Talk about food and drink, meals, ordering in a restaurant and healthy eating."),
         ("home", "house-and-home", "House and Home", "House and home", "J’habite dans une maison …",
          "Describe your house and your room, furniture, where things are and household chores."),
         ("town", "town-and-directions", "Town and Directions", "Town", "Allez tout droit …",
          "Talk about places in town, ask for and give directions, and give your opinion of where you live."),
         ("free-time", "free-time-and-sports", "Free Time and Sports", "Free time", "Pendant mon temps libre …",
          "Talk about hobbies, sports and how often you do things."),
         ("clothes", "clothes-and-shopping", "Clothes and Shopping", "Clothes", "Combien ça coûte ?",
          "Name clothes and colors, shop for clothes and talk about prices and sizes."),
         ("weather", "weather-and-seasons", "Weather and Seasons", "Weather", "Il fait beau, il pleut",
          "Describe the weather, the seasons and the climate, and read a forecast."),
         ("body", "the-body-and-health", "The Body and Health", "Body and health", "J’ai mal à la tête",
          "Name parts of the body, say what hurts and talk about a healthy lifestyle."),
         ("travel", "holidays-and-travel", "Holidays and Travel", "Holidays", "L’été dernier, je suis allé …",
          "Talk about trips, transport, hotels and what you did on vacation."),
         ("jobs", "jobs-and-future-plans", "Jobs and Future Plans", "Jobs", "Je voudrais être …",
          "Name jobs and workplaces and talk about your plans for study and work."),
         ("environment", "the-environment", "The Environment", "Environment", "Il faut recycler",
          "Talk about environmental problems and what we can do to protect the planet."),
         ("technology", "technology-and-media", "Technology and Media", "Technology", "J’utilise mon portable pour …",
          "Talk about phones, the internet, social media, TV and films.")]


def _vocab_unit(theme, slug, title, short, kb, ks):
    def sets():
        m1, m2, odd = S.vocab_makers(theme)
        gt = S.gender_theme_maker(theme)
        return [("Key words", [(m1, 1)]), ("More words", [(m1, 3), (gt, 1)]), ("Useful phrases", [(m2, 3), (m1, 1)]), ("Topic check", [(odd, 1), (gt, 1)]),
                ("Mixed review", [(m1, 2), (m2, 1), (odd, 1)])]
    tname = S.VOC.THEMES[theme][0]
    U(slug, title, short, "Vocabulary", kb, ks, "understand and use vocabulary about %s" % tname,
      ["Learn nouns with their article: it tells you the gender (<b>un / le</b> or <b>une / la</b>). With <b>l’</b> nouns, learn <b>un / une</b>.",
       "Learn whole phrases you can reuse, not only single words.",
       "Group words by topic and practice them in both directions: French → English and English → French."],
      [("How do you learn topic words?", ["Look at the article", "Say the whole phrase aloud"], "Practice both directions")],
      ["Learning nouns without their article.", "Translating word for word instead of using the set phrase."],
      [("How many words should I learn at a time?", "About 10 a day, reviewed after one day, three days and a week, works well for most learners."),
       ("Is the French on these pages from France?", "Yes. Words can differ in Quebec, Belgium and Switzerland (for example, souper for dinner), but France French is understood everywhere.")],
      sets)


for _t, _s, _ti, _sh, _kb, _ks in VOCAB:
    _vocab_unit(_t, _s, _ti, _sh, _kb, _ks)
