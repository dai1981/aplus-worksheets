# -*- coding: utf-8 -*-
"""apu2.com のトップ・About に使う 言語ごとの文言と 算数プリントの国の一覧"""

LANGS = ["en", "ja", "vi", "id", "zh", "tw", "ko", "de", "fr", "it", "es", "pt", "tr"]
NEW = ["de", "fr", "it", "es", "pt", "tr"]
HREFLANG = {"en": "en", "ja": "ja", "vi": "vi", "id": "id", "zh": "zh-Hans", "tw": "zh-Hant", "ko": "ko",
            "de": "de", "fr": "fr", "it": "it", "es": "es", "pt": "pt", "tr": "tr"}
SEL = [("en", "English"), ("ja", "日本語"), ("vi", "Tiếng Việt"), ("id", "Bahasa Indonesia"), ("zh", "简体中文"),
       ("tw", "繁體中文"), ("ko", "한국어"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"),
       ("es", "Español"), ("pt", "Português"), ("tr", "Türkçe"),
       ("us", "English (US)"), ("uk", "English (UK)"), ("au", "English (AU)"), ("ca", "English (CA)"), ("sg", "English (SG)")]
LOCALE = {"en": "en_US", "de": "de_DE", "fr": "fr_FR", "it": "it_IT", "es": "es_ES", "pt": "pt_BR", "tr": "tr_TR"}

JW, EW = 20791, 25955        # 日本語辞書・英語辞書の 語数
DICT_J = {"en", "de", "fr", "es", "pt"}   # 日本語辞書が その言語で ある（ほかに vi zh tw ko id ru th ar）
DICT_E = {"de", "fr", "es", "pt"}         # 英語辞書が その言語で ある


def n(x, L):
    L = VAR_BASE.get(L, L)
    s = "{:,}".format(x)
    if L in ("fr", "es", "nb"):
        return s.replace(",", " ")
    if L in ("de", "it", "pt", "tr", "vi", "id", "nl", "da"):
        return s.replace(",", ".")
    return s


# 算数プリント：コード, URL, 生徒の ことば, その国の ことばの 説明
MATH = [
    ("us", "/worksheets/us/math/", "en", "Kindergarten – Precalculus · Common Core"),
    ("us-tx", "/worksheets/us-tx/math/", "en", "Kindergarten – Precalculus · TEKS"),
    ("uk", "/worksheets/uk/maths/", "en", "Years 1–9 · National Curriculum"),
    ("ca-on", "/worksheets/ca-on/math/", "en", "Grades 1–8 · Ontario Curriculum"),
    ("ca-bc", "/worksheets/ca-bc/math/", "en", "Kindergarten – Grade 9 · BC Curriculum"),
    ("au", "/worksheets/au/maths/", "en", "Foundation – Year 8 · Australian Curriculum"),
    ("sg", "/worksheets/sg/maths/", "en", "Primary 1 – Secondary 4 · MOE syllabus"),
    ("in", "/worksheets/in/maths/", "en", "Classes 1–12 · CBSE / NCERT"),
    ("za", "/worksheets/za/maths/", "en", "Grade R – Grade 12 · CAPS"),
    ("ph", "/worksheets/ph/math/", "en", "Grades 1, 4 and 7 · MATATAG"),
    ("de", "/worksheets/de/mathe/", "de", "Klasse 1–10 · KMK-Bildungsstandards"),
    ("ch", "/worksheets/ch/mathematik/", "de", "Kindergarten – Gymnasium · Lehrplan 21"),
    ("fr", "/worksheets/fr/maths/", "fr", "CP – Première · programmes de l’Éducation nationale"),
    ("it", "/worksheets/it/matematica/", "it", "Classe prima – quinta liceo · Indicazioni nazionali"),
    ("es", "/worksheets/es/matematicas/", "es", "1.º de Primaria – 2.º de Bachillerato · LOMLOE"),
    ("mx", "/worksheets/mx/matematicas/", "es", "Preescolar – Bachillerato · NEM"),
    ("br", "/worksheets/br/matematica/", "pt", "1º ano – 3ª série · BNCC"),
    ("kr", "/worksheets/kr/math/", "ko", "유치원 – 고등학교 · 2022 개정 교육과정"),
    ("cn", "/worksheets/cn/math/", "zh-Hans", "幼儿园大班 – 高中 · 数学课程标准"),
    ("tw", "/worksheets/tw/math/", "zh-Hant", "國小一年級 – 國中九年級 · 108課綱"),
    ("id", "/worksheets/id/matematika/", "id", "TK – Kelas 12 · Kurikulum Merdeka"),
    ("tr", "/worksheets/tr/matematik/", "tr", "Okul öncesi – 12. sınıf · Maarif Modeli"),
]
# 英語ページの「あなた向け」に出す 短い範囲
SHORT = {"us": "K – Precalculus", "us-tx": "K – Precalculus", "uk": "Years 1–9", "ca-on": "Grades 1–8", "ca-bc": "K – Grade 9",
         "au": "Foundation – Year 8", "sg": "Primary 1 – Sec 4", "in": "Classes 1–12", "za": "Grade R – 12", "ph": "Grades 1, 4, 7"}
OWN = {"en": ["us", "us-tx", "uk", "ca-on", "ca-bc", "au", "sg", "in", "za", "ph"], "de": ["de", "ch"], "fr": ["fr"],
       "it": ["it"], "es": ["es", "mx"], "pt": ["br"], "tr": ["tr"]}
CC = {  # 国名（ページの ことば）
 "en": "United States|Texas (USA)|United Kingdom|Canada · Ontario|Canada · British Columbia|Australia|Singapore|India|South Africa|Philippines|Germany|Switzerland|France|Italy|Spain|Mexico|Brazil|South Korea|China|Taiwan|Indonesia|Türkiye",
 "de": "Vereinigte Staaten|Texas (USA)|Vereinigtes Königreich|Kanada · Ontario|Kanada · British Columbia|Australien|Singapur|Indien|Südafrika|Philippinen|Deutschland|Schweiz|Frankreich|Italien|Spanien|Mexiko|Brasilien|Südkorea|China|Taiwan|Indonesien|Türkei",
 "fr": "États-Unis|Texas (États-Unis)|Royaume-Uni|Canada · Ontario|Canada · Colombie-Britannique|Australie|Singapour|Inde|Afrique du Sud|Philippines|Allemagne|Suisse|France|Italie|Espagne|Mexique|Brésil|Corée du Sud|Chine|Taïwan|Indonésie|Turquie",
 "it": "Stati Uniti|Texas (USA)|Regno Unito|Canada · Ontario|Canada · Columbia Britannica|Australia|Singapore|India|Sudafrica|Filippine|Germania|Svizzera|Francia|Italia|Spagna|Messico|Brasile|Corea del Sud|Cina|Taiwan|Indonesia|Turchia",
 "es": "Estados Unidos|Texas (EE. UU.)|Reino Unido|Canadá · Ontario|Canadá · Columbia Británica|Australia|Singapur|India|Sudáfrica|Filipinas|Alemania|Suiza|Francia|Italia|España|México|Brasil|Corea del Sur|China|Taiwán|Indonesia|Turquía",
 "pt": "Estados Unidos|Texas (EUA)|Reino Unido|Canadá · Ontário|Canadá · Colúmbia Britânica|Austrália|Singapura|Índia|África do Sul|Filipinas|Alemanha|Suíça|França|Itália|Espanha|México|Brasil|Coreia do Sul|China|Taiwan|Indonésia|Turquia",
 "tr": "Amerika Birleşik Devletleri|Teksas (ABD)|Birleşik Krallık|Kanada · Ontario|Kanada · Britanya Kolumbiyası|Avustralya|Singapur|Hindistan|Güney Afrika|Filipinler|Almanya|İsviçre|Fransa|İtalya|İspanya|Meksika|Brezilya|Güney Kore|Çin|Tayvan|Endonezya|Türkiye",
}
CC = {L: dict(zip([m[0] for m in MATH], v.split("|"))) for L, v in CC.items()}

# ------------------------------------------------------------------ トップの 文言
T = {}
T["en"] = dict(
 title="aplus | Free learning made for you: Japanese, English and maths",
 desc="Free lessons and practice for what you need: Japanese (JLPT N5–N1) and English (IELTS, TOEFL) with dictionaries in 13 languages, and maths worksheets for {nk} school curricula in {nc} countries and regions. No sign-up.",
 h1="Free learning,<br><em>made for you.</em>",
 hp="Pick what you need. Explained in your language, matched to your exam or your school year.",
 about="About", lang="Language",
 s_empty="This word is not in the dictionary yet.", s_j="Japanese dictionary", s_e="English dictionary",
 s_words="{n} words", s_jph="Search (kanji, kana, romaji or meaning)", s_eph="Search (e.g. ability)",
 s_all="See all words ›", s_btn="Search",
 p_learn="Learn", p_prac="Practise", p_j="Japanese", p_e="English", p_m="Maths", p_my="Your school year",
 j_h="Learn Japanese", j_lead="Vocabulary and reading for JLPT N5–N1, plus a {jw}-word dictionary with readings, audio and example sentences.",
 j_dict="Japanese dictionary", j_dict_s="{jw} words · in English", j_all="All 13 languages", j_all_s="Courses and dictionaries",
 e_h="Learn English", e_lead="IELTS and TOEFL vocabulary, synonyms and reading, plus a {ew}-word dictionary with meanings in 12 languages.",
 e_dict="", e_dict_s="", e_all="All 12 languages", e_all_s="Courses and dictionaries",
 m_h="Maths worksheets", m_sub="For your country and your school year",
 m_lead="Each topic follows your country's curriculum and has a short lesson, 100 practice questions and a printable worksheet. Free for home and the classroom.",
 m_own="In English", m_oth="In other languages", mine="For you",
 feats=[("Your language", "Every step explained in it"), ("Your goal", "Your exam or school year"),
        ("Smart review", "Missed questions come back"), ("10 minutes a day", "Free, no sign-up")],
 faq_h="FAQ",
 faq=[("Is aplus free?", "Yes. All lessons, quizzes, audio and printable worksheets are free. No sign-up is needed."),
      ("What can I learn?", "Japanese for JLPT N5–N1 and English for IELTS and TOEFL, explained in your language. Our Japanese dictionary has {jw} words in 13 languages, and our English dictionary has {ew} words in 12 languages. We also have maths worksheets for {nk} school curricula in {nc} countries and regions, each in the language of that country."),
      ("Do the maths worksheets match my school's curriculum?", "Yes. Each topic follows one official curriculum, such as Common Core in the US, the National Curriculum in England, the Ontario and British Columbia curricula, the Australian Curriculum, the MOE syllabus in Singapore and CBSE in India. Each topic has a short lesson, 100 practice questions and a printable worksheet with answers."),
      ("How long should I study each day?", "About 10 minutes. Questions you miss come back so you remember them."),
      ("Who runs aplus?", "Aplus Inc. in Japan, the team behind 英語漬け.com, used by over 3 million learners a year.")],
 dc_k="Free community", dc_h="Ask about Japanese on Discord", dc_p="Stuck on a word, a grammar point or a line from an anime? Ask learners from around the world. Write in any language.", dc_b="Join on Discord",
 ln_k="Only on aplus", ln_h="Speak Japanese with Japanese people", ln_p="Our LINE group is in Japanese. Write in Japanese, and Japanese people reply. Short sentences are fine.", ln_b="Join on LINE",
 more="New words and worksheets are added every month.",
 f_j="Japanese", f_e="English", f_g="Games", f_m="Maths worksheets", f_a="About", f_p="Privacy", f_c="Contact",
 ld_list="What you can learn on aplus", ld_j="Japanese dictionary in 13 languages and JLPT N5–N1 courses", ld_e="English dictionary in 12 languages and IELTS, TOEFL courses", ld_m="Maths worksheets",
)
T["de"] = dict(
 title="aplus | Kostenlos lernen: Mathe, Japanisch und Englisch",
 desc="Kostenlose Mathe-Arbeitsblätter nach dem Lehrplan deines Landes (KMK-Bildungsstandards, Lehrplan 21 und {nk2} weitere), dazu Japanisch (JLPT N5–N1) und Englisch (IELTS, TOEFL) mit Wörterbüchern auf Deutsch. Ohne Anmeldung.",
 h1="Kostenlos lernen,<br><em>passend für dich.</em>",
 hp="Wähle, was du brauchst: in deiner Sprache erklärt, passend zu deiner Prüfung oder deinem Schuljahr.",
 about="Über uns", lang="Sprache",
 s_empty="Dieses Wort ist noch nicht im Wörterbuch.", s_j="Japanisch-Wörterbuch", s_e="Englisch-Wörterbuch",
 s_words="{n} Wörter", s_jph="Suchen (Kanji, Kana, Romaji oder Bedeutung)", s_eph="Suchen (z. B. ability)",
 s_all="Alle Wörter ›", s_btn="Suchen",
 p_learn="Lernen", p_prac="Üben", p_j="Japanisch", p_e="Englisch", p_m="Mathe", p_my="Dein Schuljahr",
 j_h="Japanisch lernen", j_lead="Wortschatz für JLPT N5–N1 und ein Wörterbuch mit {jw} Wörtern: Lesung, Aussprache und Beispielsätze, auf Deutsch erklärt.",
 j_dict="Japanisch-Wörterbuch", j_dict_s="{jw} Wörter · auf Deutsch", j_all="Alle 13 Sprachen", j_all_s="Kurse und Wörterbücher",
 e_h="Englisch lernen", e_lead="Wortschatz für IELTS und TOEFL und ein Wörterbuch mit {ew} Wörtern: Bedeutungen auf Deutsch, Aussprache und Beispielsätze.",
 e_dict="Englisch-Wörterbuch", e_dict_s="{ew} Wörter · auf Deutsch", e_all="Alle 12 Sprachen", e_all_s="Kurse und Wörterbücher",
 m_h="Mathe-Arbeitsblätter", m_sub="Für dein Land und dein Schuljahr",
 m_lead="Jedes Thema folgt dem Lehrplan deines Landes: eine kurze Erklärung, 100 Übungsaufgaben und ein Arbeitsblatt zum Ausdrucken. Kostenlos für zu Hause und den Unterricht.",
 m_own="Auf Deutsch", m_oth="Weitere Länder", mine="Für dich",
 feats=[("Deine Sprache", "Alles in deiner Sprache erklärt"), ("Dein Ziel", "Deine Prüfung oder dein Schuljahr"),
        ("Kluge Wiederholung", "Fehler kommen wieder dran"), ("10 Minuten am Tag", "Kostenlos, ohne Anmeldung")],
 faq_h="Häufige Fragen",
 faq=[("Ist aplus kostenlos?", "Ja. Alle Erklärungen, Übungen, Hörbeispiele und Arbeitsblätter sind kostenlos. Eine Anmeldung ist nicht nötig."),
      ("Was kann ich hier lernen?", "Mathe nach dem Lehrplan deines Landes, dazu Japanisch für JLPT N5–N1 und Englisch für IELTS und TOEFL. Das Japanisch-Wörterbuch hat {jw} Wörter in 13 Sprachen, das Englisch-Wörterbuch {ew} Wörter in 12 Sprachen, beide auch auf Deutsch."),
      ("Passen die Arbeitsblätter zu meinem Lehrplan?", "Ja. Jedes Thema folgt einem offiziellen Lehrplan: in Deutschland den KMK-Bildungsstandards, in der Schweiz dem Lehrplan 21. Zu jedem Thema gibt es eine kurze Erklärung, 100 Übungsaufgaben und ein Arbeitsblatt mit Lösungen."),
      ("Wie lange sollte ich am Tag lernen?", "Etwa 10 Minuten. Aufgaben, die du falsch beantwortest, kommen wieder, bis du sie kannst."),
      ("Wer betreibt aplus?", "Aplus Inc. aus Japan, das Team hinter 英語漬け.com, das jedes Jahr über 3 Millionen Lernende nutzen.")],
 dc_k="Kostenlose Community", dc_h="Fragen zu Japanisch auf Discord", dc_p="Du kommst bei einem Wort, einer Grammatikregel oder einem Satz aus einem Anime nicht weiter? Frag Lernende aus aller Welt. Du kannst in jeder Sprache schreiben.", dc_b="Auf Discord mitmachen",
 ln_k="Nur bei aplus", ln_h="Japanisch mit Japanern sprechen", ln_p="Unsere LINE-Gruppe ist auf Japanisch. Schreib auf Japanisch, und Japaner antworten dir. Kurze Sätze reichen.", ln_b="Bei LINE mitmachen",
 more="Jeden Monat kommen neue Wörter und Arbeitsblätter dazu.",
 f_j="Japanisch", f_e="Englisch", f_g="Spiele", f_m="Mathe-Arbeitsblätter", f_a="Über uns", f_p="Datenschutz", f_c="Kontakt",
 ld_list="Was du bei aplus lernen kannst", ld_j="Japanisch-Wörterbuch auf Deutsch", ld_e="Englisch-Wörterbuch auf Deutsch", ld_m="Mathe-Arbeitsblätter",
)
T["fr"] = dict(
 title="aplus | Apprendre gratuitement : maths, japonais et anglais",
 desc="Fiches de maths gratuites qui suivent les programmes de ton pays (programmes de l’Éducation nationale et {nk1} autres), plus le japonais (JLPT N5–N1) et l’anglais (IELTS, TOEFL) avec des dictionnaires en français. Sans inscription.",
 h1="Apprendre gratuitement,<br><em>à ta mesure.</em>",
 hp="Choisis ce dont tu as besoin : expliqué dans ta langue, adapté à ton examen ou à ta classe.",
 about="À propos", lang="Langue",
 s_empty="Ce mot n’est pas encore dans le dictionnaire.", s_j="Dictionnaire japonais", s_e="Dictionnaire anglais",
 s_words="{n} mots", s_jph="Rechercher (kanji, kana, romaji ou sens)", s_eph="Rechercher (ex. : ability)",
 s_all="Tous les mots ›", s_btn="Rechercher",
 p_learn="Apprendre", p_prac="S’entraîner", p_j="Japonais", p_e="Anglais", p_m="Maths", p_my="Ta classe",
 j_h="Apprendre le japonais", j_lead="Le vocabulaire du JLPT N5–N1 et un dictionnaire de {jw} mots : lecture, prononciation et phrases d’exemple, expliqués en français.",
 j_dict="Dictionnaire japonais", j_dict_s="{jw} mots · en français", j_all="Les 13 langues", j_all_s="Cours et dictionnaires",
 e_h="Apprendre l’anglais", e_lead="Le vocabulaire de l’IELTS et du TOEFL et un dictionnaire de {ew} mots : sens en français, prononciation et phrases d’exemple.",
 e_dict="Dictionnaire anglais", e_dict_s="{ew} mots · en français", e_all="Les 12 langues", e_all_s="Cours et dictionnaires",
 m_h="Fiches de maths", m_sub="Pour ton pays et ta classe",
 m_lead="Chaque thème suit le programme de ton pays : une courte leçon, 100 exercices et une fiche à imprimer. Gratuit, à la maison comme en classe.",
 m_own="En français", m_oth="Autres pays", mine="Pour toi",
 feats=[("Ta langue", "Tout est expliqué dans ta langue"), ("Ton objectif", "Ton examen ou ta classe"),
        ("Révision intelligente", "Tes erreurs reviennent"), ("10 minutes par jour", "Gratuit, sans inscription")],
 faq_h="Questions fréquentes",
 faq=[("aplus est-il gratuit ?", "Oui. Toutes les leçons, les exercices, l’audio et les fiches à imprimer sont gratuits. Aucune inscription n’est nécessaire."),
      ("Qu’est-ce que je peux apprendre ?", "Les maths selon le programme de ton pays, ainsi que le japonais pour le JLPT N5–N1 et l’anglais pour l’IELTS et le TOEFL. Le dictionnaire japonais compte {jw} mots en 13 langues, et le dictionnaire anglais {ew} mots en 12 langues, tous deux aussi en français."),
      ("Les fiches suivent-elles le programme de mon école ?", "Oui. Chaque thème suit un programme officiel, en France les programmes de l’Éducation nationale, du CP à la première. Chaque thème a une courte leçon, 100 exercices et une fiche corrigée à imprimer."),
      ("Combien de temps faut-il travailler par jour ?", "Environ 10 minutes. Les questions que tu rates reviennent jusqu’à ce que tu les saches."),
      ("Qui gère aplus ?", "Aplus Inc., au Japon, l’équipe de 英語漬け.com, utilisé par plus de 3 millions d’apprenants par an.")],
 dc_k="Communauté gratuite", dc_h="Pose tes questions sur le japonais sur Discord", dc_p="Bloqué sur un mot, un point de grammaire ou une phrase d’anime ? Demande à des apprenants du monde entier. Tu peux écrire dans n’importe quelle langue.", dc_b="Rejoindre Discord",
 ln_k="Seulement sur aplus", ln_h="Parle japonais avec des Japonais", ln_p="Notre groupe LINE est en japonais. Écris en japonais, et des Japonais te répondent. Des phrases courtes suffisent.", ln_b="Rejoindre LINE",
 more="De nouveaux mots et de nouvelles fiches sont ajoutés chaque mois.",
 f_j="Japonais", f_e="Anglais", f_g="Jeux", f_m="Fiches de maths", f_a="À propos", f_p="Confidentialité", f_c="Contact",
 ld_list="Ce que tu peux apprendre sur aplus", ld_j="Dictionnaire japonais en français", ld_e="Dictionnaire anglais en français", ld_m="Fiches de maths",
)
T["it"] = dict(
 title="aplus | Imparare gratis: matematica, giapponese e inglese",
 desc="Schede di matematica gratuite che seguono le Indicazioni nazionali e i programmi di altri {nk1} sistemi scolastici, più giapponese (JLPT N5–N1) e inglese (IELTS, TOEFL). Senza registrazione.",
 h1="Imparare gratis,<br><em>su misura per te.</em>",
 hp="Scegli quello che ti serve: spiegato nella tua lingua, adatto al tuo esame o alla tua classe.",
 about="Chi siamo", lang="Lingua",
 p_learn="Imparare", p_prac="Esercitarsi", p_j="Giapponese", p_e="Inglese", p_m="Matematica", p_my="La tua classe",
 j_h="Imparare il giapponese", j_lead="Il vocabolario del JLPT N5–N1 e un dizionario di {jw} parole con lettura, pronuncia ed esempi, spiegati in 13 lingue.",
 j_dict="Dizionario di giapponese", j_dict_s="{jw} parole · in inglese", j_all="Tutte le 13 lingue", j_all_s="Corsi e dizionari",
 e_h="Imparare l’inglese", e_lead="Il vocabolario di IELTS e TOEFL e un dizionario di {ew} parole con significati in 12 lingue, pronuncia ed esempi.",
 e_dict="", e_dict_s="", e_all="Tutte le 12 lingue", e_all_s="Corsi e dizionari",
 m_h="Schede di matematica", m_sub="Per il tuo paese e la tua classe",
 m_lead="Ogni argomento segue il programma del tuo paese: una breve lezione, 100 esercizi e una scheda da stampare. Gratis, a casa e in classe.",
 m_own="In italiano", m_oth="Altri paesi", mine="Per te",
 feats=[("La tua lingua", "Tutto spiegato nella tua lingua"), ("Il tuo obiettivo", "Il tuo esame o la tua classe"),
        ("Ripasso intelligente", "Gli errori tornano"), ("10 minuti al giorno", "Gratis, senza registrazione")],
 faq_h="Domande frequenti",
 faq=[("aplus è gratis?", "Sì. Tutte le lezioni, gli esercizi, gli audio e le schede da stampare sono gratis. Non serve registrarsi."),
      ("Che cosa posso imparare?", "La matematica secondo il programma del tuo paese, il giapponese per il JLPT N5–N1 e l’inglese per IELTS e TOEFL. Il dizionario di giapponese ha {jw} parole in 13 lingue e quello di inglese {ew} parole in 12 lingue."),
      ("Le schede seguono il programma della mia scuola?", "Sì. Ogni argomento segue un programma ufficiale: in Italia le Indicazioni nazionali, dalla classe prima della primaria alla quinta del liceo. Ogni argomento ha una breve lezione, 100 esercizi e una scheda con le soluzioni."),
      ("Quanto devo studiare ogni giorno?", "Circa 10 minuti. Le domande che sbagli tornano finché non le sai."),
      ("Chi gestisce aplus?", "Aplus Inc., in Giappone, il team di 英語漬け.com, usato da oltre 3 milioni di studenti all’anno.")],
 dc_k="Community gratuita", dc_h="Domande sul giapponese su Discord", dc_p="Ti sei bloccato su una parola, una regola di grammatica o una frase di un anime? Chiedi a studenti di tutto il mondo. Puoi scrivere in qualsiasi lingua.", dc_b="Entra su Discord",
 ln_k="Solo su aplus", ln_h="Parla giapponese con giapponesi", ln_p="Il nostro gruppo LINE è in giapponese. Scrivi in giapponese e ti rispondono dei giapponesi. Bastano frasi brevi.", ln_b="Entra su LINE",
 more="Ogni mese aggiungiamo nuove parole e nuove schede.",
 f_j="Giapponese", f_e="Inglese", f_g="Giochi", f_m="Schede di matematica", f_a="Chi siamo", f_p="Privacy", f_c="Contatti",
 ld_list="Che cosa puoi imparare su aplus", ld_j="Dizionario di giapponese in 13 lingue", ld_e="Dizionario di inglese in 12 lingue", ld_m="Schede di matematica",
)
T["es"] = dict(
 title="aplus | Aprende gratis: matemáticas, japonés e inglés",
 desc="Fichas de matemáticas gratis según el currículo de tu país (LOMLOE, NEM y {nk2} más), y japonés (JLPT N5–N1) e inglés (IELTS, TOEFL) con diccionarios en español. Sin registro.",
 h1="Aprende gratis,<br><em>a tu medida.</em>",
 hp="Elige lo que necesitas: explicado en tu idioma y adaptado a tu examen o a tu curso.",
 about="Quiénes somos", lang="Idioma",
 s_empty="Esta palabra todavía no está en el diccionario.", s_j="Diccionario de japonés", s_e="Diccionario de inglés",
 s_words="{n} palabras", s_jph="Buscar (kanji, kana, romaji o significado)", s_eph="Buscar (p. ej., ability)",
 s_all="Ver todas las palabras ›", s_btn="Buscar",
 p_learn="Aprender", p_prac="Practicar", p_j="Japonés", p_e="Inglés", p_m="Matemáticas", p_my="Tu curso",
 j_h="Aprender japonés", j_lead="Vocabulario del JLPT N5–N1 y un diccionario de {jw} palabras con lectura, pronunciación y ejemplos explicados en español.",
 j_dict="Diccionario de japonés", j_dict_s="{jw} palabras · en español", j_all="Los 13 idiomas", j_all_s="Cursos y diccionarios",
 e_h="Aprender inglés", e_lead="Vocabulario de IELTS y TOEFL y un diccionario de {ew} palabras con significados en español, pronunciación y ejemplos.",
 e_dict="Diccionario de inglés", e_dict_s="{ew} palabras · en español", e_all="Los 12 idiomas", e_all_s="Cursos y diccionarios",
 m_h="Fichas de matemáticas", m_sub="Para tu país y tu curso",
 m_lead="Cada tema sigue el currículo de tu país: una lección breve, 100 ejercicios y una ficha para imprimir. Gratis, en casa y en clase.",
 m_own="En español", m_oth="Otros países", mine="Para ti",
 feats=[("Tu idioma", "Todo explicado en tu idioma"), ("Tu meta", "Tu examen o tu curso"),
        ("Repaso inteligente", "Los errores vuelven a salir"), ("10 minutos al día", "Gratis, sin registro")],
 faq_h="Preguntas frecuentes",
 faq=[("¿aplus es gratis?", "Sí. Todas las lecciones, ejercicios, audios y fichas para imprimir son gratis. No hace falta registrarse."),
      ("¿Qué puedo aprender?", "Matemáticas según el currículo de tu país, japonés para el JLPT N5–N1 e inglés para IELTS y TOEFL. El diccionario de japonés tiene {jw} palabras en 13 idiomas y el de inglés {ew} palabras en 12 idiomas, los dos también en español."),
      ("¿Las fichas siguen el currículo de mi escuela?", "Sí. Cada tema sigue un currículo oficial: la LOMLOE en España y la Nueva Escuela Mexicana en México. Cada tema tiene una lección breve, 100 ejercicios y una ficha con soluciones."),
      ("¿Cuánto tiempo debo estudiar cada día?", "Unos 10 minutos. Las preguntas que fallas vuelven a salir hasta que te las sabes."),
      ("¿Quién está detrás de aplus?", "Aplus Inc., en Japón, el equipo de 英語漬け.com, que usan más de 3 millones de estudiantes al año.")],
 dc_k="Comunidad gratis", dc_h="Pregunta sobre japonés en Discord", dc_p="¿Te has atascado con una palabra, un punto de gramática o una frase de un anime? Pregunta a estudiantes de todo el mundo. Puedes escribir en cualquier idioma.", dc_b="Unirse en Discord",
 ln_k="Solo en aplus", ln_h="Habla japonés con japoneses", ln_p="Nuestro grupo de LINE es en japonés. Escribe en japonés y te responden japoneses. Bastan frases cortas.", ln_b="Unirse en LINE",
 more="Cada mes añadimos palabras y fichas nuevas.",
 f_j="Japonés", f_e="Inglés", f_g="Juegos", f_m="Fichas de matemáticas", f_a="Quiénes somos", f_p="Privacidad", f_c="Contacto",
 ld_list="Qué puedes aprender en aplus", ld_j="Diccionario de japonés en español", ld_e="Diccionario de inglés en español", ld_m="Fichas de matemáticas",
)
T["pt"] = dict(
 title="aplus | Aprenda de graça: matemática, japonês e inglês",
 desc="Atividades de matemática grátis de acordo com a BNCC e os currículos de outros {nk1} sistemas escolares, além de japonês (JLPT N5–N1) e inglês (IELTS, TOEFL) com dicionários em português. Sem cadastro.",
 h1="Aprenda de graça,<br><em>do seu jeito.</em>",
 hp="Escolha o que você precisa: explicado no seu idioma e de acordo com a sua prova ou o seu ano escolar.",
 about="Sobre", lang="Idioma",
 s_empty="Esta palavra ainda não está no dicionário.", s_j="Dicionário de japonês", s_e="Dicionário de inglês",
 s_words="{n} palavras", s_jph="Pesquisar (kanji, kana, romaji ou significado)", s_eph="Pesquisar (ex.: ability)",
 s_all="Ver todas as palavras ›", s_btn="Pesquisar",
 p_learn="Aprender", p_prac="Praticar", p_j="Japonês", p_e="Inglês", p_m="Matemática", p_my="Seu ano escolar",
 j_h="Aprender japonês", j_lead="Vocabulário do JLPT N5–N1 e um dicionário de {jw} palavras com leitura, pronúncia e exemplos explicados em português.",
 j_dict="Dicionário de japonês", j_dict_s="{jw} palavras · em português", j_all="Os 13 idiomas", j_all_s="Cursos e dicionários",
 e_h="Aprender inglês", e_lead="Vocabulário do IELTS e do TOEFL e um dicionário de {ew} palavras com significados em português, pronúncia e exemplos.",
 e_dict="Dicionário de inglês", e_dict_s="{ew} palavras · em português", e_all="Os 12 idiomas", e_all_s="Cursos e dicionários",
 m_h="Atividades de matemática", m_sub="Para o seu país e o seu ano escolar",
 m_lead="Cada tema segue o currículo do seu país: uma explicação curta, 100 exercícios e uma atividade para imprimir. Grátis, em casa e na escola.",
 m_own="Em português", m_oth="Outros países", mine="Para você",
 feats=[("Seu idioma", "Tudo explicado no seu idioma"), ("Seu objetivo", "Sua prova ou seu ano escolar"),
        ("Revisão inteligente", "Os erros voltam para revisar"), ("10 minutos por dia", "Grátis, sem cadastro")],
 faq_h="Perguntas frequentes",
 faq=[("O aplus é grátis?", "Sim. Todas as explicações, exercícios, áudios e atividades para imprimir são grátis. Não é preciso fazer cadastro."),
      ("O que posso aprender?", "Matemática de acordo com o currículo do seu país, japonês para o JLPT N5–N1 e inglês para IELTS e TOEFL. O dicionário de japonês tem {jw} palavras em 13 idiomas e o de inglês {ew} palavras em 12 idiomas, os dois também em português."),
      ("As atividades seguem o currículo da minha escola?", "Sim. Cada tema segue um currículo oficial: no Brasil, a BNCC, do 1º ano do Ensino Fundamental à 3ª série do Ensino Médio. Cada tema tem uma explicação curta, 100 exercícios e uma atividade com gabarito."),
      ("Quanto tempo devo estudar por dia?", "Cerca de 10 minutos. As questões que você erra voltam até você aprender."),
      ("Quem faz o aplus?", "A Aplus Inc., no Japão, a equipe do 英語漬け.com, usado por mais de 3 milhões de estudantes por ano.")],
 dc_k="Comunidade grátis", dc_h="Tire dúvidas de japonês no Discord", dc_p="Travou em uma palavra, uma regra de gramática ou uma fala de anime? Pergunte a estudantes do mundo todo. Escreva em qualquer idioma.", dc_b="Entrar no Discord",
 ln_k="Só no aplus", ln_h="Fale japonês com japoneses", ln_p="Nosso grupo no LINE é em japonês. Escreva em japonês e japoneses respondem. Frases curtas já bastam.", ln_b="Entrar no LINE",
 more="Todo mês entram palavras e atividades novas.",
 f_j="Japonês", f_e="Inglês", f_g="Jogos", f_m="Atividades de matemática", f_a="Sobre", f_p="Privacidade", f_c="Contato",
 ld_list="O que você pode aprender no aplus", ld_j="Dicionário de japonês em português", ld_e="Dicionário de inglês em português", ld_m="Atividades de matemática",
)
T["tr"] = dict(
 title="aplus | Ücretsiz öğren: matematik, Japonca ve İngilizce",
 desc="Türkiye Yüzyılı Maarif Modeli’ne ve {nk1} başka öğretim programına uygun ücretsiz matematik çalışma kâğıtları, ayrıca Japonca (JLPT N5–N1) ve İngilizce (IELTS, TOEFL). Üyelik gerekmez.",
 h1="Ücretsiz öğren,<br><em>sana göre.</em>",
 hp="İhtiyacın olanı seç: kendi dilinde anlatılır, sınavına ya da sınıfına uygundur.",
 about="Hakkımızda", lang="Dil",
 p_learn="Öğren", p_prac="Pratik yap", p_j="Japonca", p_e="İngilizce", p_m="Matematik", p_my="Senin sınıfın",
 j_h="Japonca öğren", j_lead="JLPT N5–N1 kelimeleri ve okunuşu, sesi ve örnek cümleleriyle {jw} kelimelik bir sözlük; açıklamalar 13 dilde.",
 j_dict="Japonca sözlük", j_dict_s="{jw} kelime · İngilizce", j_all="13 dilin hepsi", j_all_s="Kurslar ve sözlükler",
 e_h="İngilizce öğren", e_lead="IELTS ve TOEFL kelimeleri ve anlamları 12 dilde verilen {ew} kelimelik bir sözlük.",
 e_dict="", e_dict_s="", e_all="12 dilin hepsi", e_all_s="Kurslar ve sözlükler",
 m_h="Matematik çalışma kâğıtları", m_sub="Ülkene ve sınıfına göre",
 m_lead="Her konu ülkenin öğretim programına uyar: kısa bir anlatım, 100 alıştırma ve yazdırılabilir bir çalışma kâğıdı. Evde ve sınıfta ücretsiz.",
 m_own="Türkçe", m_oth="Diğer ülkeler", mine="Senin için",
 feats=[("Senin dilin", "Her şey kendi dilinde"), ("Senin hedefin", "Sınavın ya da sınıfın"),
        ("Akıllı tekrar", "Yanlışların yeniden sorulur"), ("Günde 10 dakika", "Ücretsiz, üyelik yok")],
 faq_h="Sık sorulan sorular",
 faq=[("aplus ücretsiz mi?", "Evet. Bütün anlatımlar, testler, sesler ve çalışma kâğıtları ücretsizdir. Üye olmak gerekmez."),
      ("Neler öğrenebilirim?", "Ülkenin öğretim programına göre matematik, JLPT N5–N1 için Japonca ve IELTS ile TOEFL için İngilizce. Japonca sözlükte 13 dilde {jw} kelime, İngilizce sözlükte 12 dilde {ew} kelime var."),
      ("Çalışma kâğıtları okulumun programına uygun mu?", "Evet. Her konu resmî bir öğretim programına uyar: Türkiye’de Türkiye Yüzyılı Maarif Modeli, okul öncesinden 12. sınıfa kadar. Her konuda kısa bir anlatım, 100 alıştırma ve cevap anahtarlı bir çalışma kâğıdı var."),
      ("Her gün ne kadar çalışmalıyım?", "Yaklaşık 10 dakika. Yanlış yaptığın sorular, öğrenene kadar yeniden sorulur."),
      ("aplus’ı kim yapıyor?", "Japonya’daki Aplus Inc.; her yıl 3 milyondan fazla kişinin kullandığı 英語漬け.com’un ekibi.")],
 dc_k="Ücretsiz topluluk", dc_h="Japonca sorularını Discord’da sor", dc_p="Bir kelimede, bir dil bilgisi konusunda ya da bir anime repliğinde mi takıldın? Dünyanın her yerinden öğrencilere sor. İstediğin dilde yazabilirsin.", dc_b="Discord’a katıl",
 ln_k="Sadece aplus’ta", ln_h="Japonlarla Japonca konuş", ln_p="LINE grubumuz Japonca. Japonca yaz, Japonlar sana cevap versin. Kısa cümleler yeter.", ln_b="LINE’a katıl",
 more="Her ay yeni kelimeler ve çalışma kâğıtları ekleniyor.",
 f_j="Japonca", f_e="İngilizce", f_g="Oyunlar", f_m="Matematik çalışma kâğıtları", f_a="Hakkımızda", f_p="Gizlilik", f_c="İletişim",
 ld_list="aplus’ta neler öğrenebilirsin", ld_j="13 dilde Japonca sözlük", ld_e="12 dilde İngilizce sözlük", ld_m="Matematik çalışma kâğıtları",
)

# ------------------------------------------------------------------ About の 文言
A = {}
A["en"] = dict(
 title="About aplus | Free learning made for each learner",
 desc="aplus is a free learning site from Japan: Japanese and English dictionaries in 13 languages, JLPT, IELTS and TOEFL courses, maths worksheets for {nk} school curricula in {nc} countries and regions, and games. The international edition of 英語漬け.com.",
 h1="Free learning, made for each learner",
 lead="aplus is a free learning site from Japan. You choose what you need: Japanese, English or school maths. You learn it in your language, at your level, for your exam or your school year. No sign-up, no fees.",
 stats=[("3M+", "learners a year on 英語漬け.com"), ("100M+", "questions answered"), ("2024", "Japan e-Learning Award, English Education Special Prize")],
 h_what="What you can learn",
 jd=("Japanese dictionary", "{jw} words, explained in 13 languages. Every JLPT N5–N1 word, plus words people often look up: anime and manga words, slang, onomatopoeia, proverbs, business Japanese, place names and Japanese names. Each word has its reading, romaji, audio, example sentences with furigana and a short quiz."),
 ed=("English dictionary", "{ew} words with meanings in 12 languages, pronunciation, example sentences and synonyms."),
 co=("Courses", "JLPT N5 to N1 vocabulary and reading in Vietnamese, Indonesian, Chinese and Korean. IELTS and TOEFL vocabulary, synonyms by score level and academic reading in Vietnamese, Chinese and Korean."),
 mw=("Maths worksheets", "for {nk} school curricula in {nc} countries and regions, from kindergarten to the last year of school, each in the language of the country:", "Each topic has a short lesson, 100 practice questions and a printable worksheet with answers."),
 gm=("Games", "Tangoda, a typing game for hiragana, katakana and basic Japanese words, with audio and meanings in 9 languages."),
 h_you="Made for you",
 you=[("Your language.", "Explanations are written in the language you read best."),
      ("Your goal.", "Every page matches a real exam level or a real school year, so you only study what you need."),
      ("Your pace.", "About 10 minutes a day on your phone. Questions you miss come back until you know them."),
      ("Free.", "No sign-up, no fees. Your progress is saved in your browser.")],
 h_exp="Built on the experience of 英語漬け.com",
 exp="英語漬け.com has helped Japanese learners study for many years, with vocabulary quizzes, grammar, reading, AI writing and speaking practice, and tools for schools. Its learning design is based on more than 100 million answered questions. aplus brings the same method to you.",
 h_mis="Our mission",
 mis="Good learning should not depend on where you live or what you can pay. We build free, clear lessons for each country and each language, so anyone can start today.",
 h_start="Start learning", start="Start learning ›",
 h_op="Operator",
 op=[("Name", "Aplus Inc. (えいぷら Aplus)"), ("Country", "Japan"), ("Main service", "英語漬け.com (eigo-duke.com)"), ("Website", "https://www.apu2.com/"),
     ("Contact", "<a href=\"/mailform/\">Contact form</a> (any language). We usually reply within a few days."),
     ("Community", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japanese LINE group</a>")],
 pp="Privacy Policy", corp="Company website",
)
A["de"] = dict(
 title="Über aplus | Kostenlos lernen, passend für jeden",
 desc="aplus ist eine kostenlose Lernseite aus Japan: Mathe-Arbeitsblätter für {nk} Lehrpläne in {nc} Ländern und Regionen, Japanisch- und Englisch-Wörterbücher in vielen Sprachen, Kurse für JLPT, IELTS und TOEFL und Spiele. Die internationale Ausgabe von 英語漬け.com.",
 h1="Kostenlos lernen, passend für jeden",
 lead="aplus ist eine kostenlose Lernseite aus Japan. Du wählst, was du brauchst: Mathe für die Schule, Japanisch oder Englisch. Du lernst in deiner Sprache, auf deinem Niveau, für deine Prüfung oder dein Schuljahr. Ohne Anmeldung, ohne Kosten.",
 stats=[("3 Mio.+", "Lernende pro Jahr auf 英語漬け.com"), ("100 Mio.+", "beantwortete Fragen"), ("2024", "Japan e-Learning Award, Sonderpreis Englischunterricht")],
 h_what="Was du lernen kannst",
 jd=("Japanisch-Wörterbuch", "{jw} Wörter, erklärt in 13 Sprachen, auch auf Deutsch. Alle Wörter für JLPT N5–N1 und Wörter, die oft gesucht werden: aus Anime und Manga, Umgangssprache, Lautmalerei, Sprichwörter, Geschäftsjapanisch, Ortsnamen und japanische Namen. Zu jedem Wort gibt es Lesung, Romaji, Aussprache, Beispielsätze mit Furigana und ein kurzes Quiz."),
 ed=("Englisch-Wörterbuch", "{ew} Wörter mit Bedeutungen in 12 Sprachen, auch auf Deutsch, dazu Aussprache, Beispielsätze und Synonyme."),
 co=("Kurse", "Wortschatz und Lesen für JLPT N5 bis N1 auf Vietnamesisch, Indonesisch, Chinesisch und Koreanisch. Wortschatz, Synonyme und Lesetexte für IELTS und TOEFL auf Vietnamesisch, Chinesisch und Koreanisch."),
 mw=("Mathe-Arbeitsblätter", "für {nk} Lehrpläne in {nc} Ländern und Regionen, vom Kindergarten bis zum letzten Schuljahr, jeweils in der Sprache des Landes:", "Zu jedem Thema gibt es eine kurze Erklärung, 100 Übungsaufgaben und ein Arbeitsblatt mit Lösungen."),
 gm=("Spiele", "Tangoda, ein Tippspiel für Hiragana, Katakana und einfache japanische Wörter, mit Aussprache und Bedeutungen in 9 Sprachen."),
 h_you="Passend für dich",
 you=[("Deine Sprache.", "Die Erklärungen sind in der Sprache geschrieben, die du am besten liest."),
      ("Dein Ziel.", "Jede Seite passt zu einer echten Prüfungsstufe oder einem echten Schuljahr. So lernst du nur, was du brauchst."),
      ("Dein Tempo.", "Etwa 10 Minuten am Tag auf dem Handy. Aufgaben, die du falsch beantwortest, kommen wieder, bis du sie kannst."),
      ("Kostenlos.", "Ohne Anmeldung, ohne Kosten. Dein Lernstand wird in deinem Browser gespeichert.")],
 h_exp="Mit der Erfahrung von 英語漬け.com",
 exp="英語漬け.com hilft Lernenden in Japan seit vielen Jahren: mit Vokabelquiz, Grammatik, Lesen, KI-Übungen zum Schreiben und Sprechen und Werkzeugen für Schulen. Der Aufbau beruht auf mehr als 100 Millionen beantworteten Fragen. aplus bringt dieselbe Methode zu dir.",
 h_mis="Unser Ziel",
 mis="Gutes Lernen soll nicht davon abhängen, wo du wohnst oder wie viel du bezahlen kannst. Wir machen kostenlose, klare Lektionen für jedes Land und jede Sprache, damit alle heute anfangen können.",
 h_start="Jetzt anfangen", start="Jetzt anfangen ›",
 h_op="Betreiber",
 op=[("Name", "Aplus Inc. (えいぷら Aplus)"), ("Land", "Japan"), ("Hauptangebot", "英語漬け.com (eigo-duke.com)"), ("Website", "https://www.apu2.com/"),
     ("Kontakt", "<a href=\"/mailform/\">Kontaktformular</a> (in jeder Sprache). Wir antworten meist innerhalb weniger Tage."),
     ("Community", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japanische LINE-Gruppe</a>")],
 pp="Datenschutz", corp="Website des Unternehmens",
)
A["fr"] = dict(
 title="À propos d’aplus | Apprendre gratuitement, à la mesure de chacun",
 desc="aplus est un site d’apprentissage gratuit venu du Japon : des fiches de maths pour {nk} programmes scolaires dans {nc} pays et régions, des dictionnaires de japonais et d’anglais en plusieurs langues, des cours pour le JLPT, l’IELTS et le TOEFL, et des jeux. L’édition internationale de 英語漬け.com.",
 h1="Apprendre gratuitement, à la mesure de chacun",
 lead="aplus est un site d’apprentissage gratuit venu du Japon. Tu choisis ce dont tu as besoin : les maths de l’école, le japonais ou l’anglais. Tu apprends dans ta langue, à ton niveau, pour ton examen ou ta classe. Sans inscription et sans frais.",
 stats=[("3 M+", "apprenants par an sur 英語漬け.com"), ("100 M+", "réponses données"), ("2024", "Japan e-Learning Award, prix spécial de l’enseignement de l’anglais")],
 h_what="Ce que tu peux apprendre",
 jd=("Dictionnaire japonais", "{jw} mots, expliqués en 13 langues, dont le français. Tous les mots du JLPT N5–N1, et les mots souvent recherchés : vocabulaire des animes et des mangas, argot, onomatopées, proverbes, japonais des affaires, noms de lieux et prénoms japonais. Chaque mot a sa lecture, son rōmaji, l’audio, des phrases d’exemple avec furigana et un petit quiz."),
 ed=("Dictionnaire anglais", "{ew} mots avec leur sens en 12 langues, dont le français, la prononciation, des phrases d’exemple et des synonymes."),
 co=("Cours", "vocabulaire et lecture du JLPT N5 à N1 en vietnamien, indonésien, chinois et coréen. Vocabulaire, synonymes et lecture pour l’IELTS et le TOEFL en vietnamien, chinois et coréen."),
 mw=("Fiches de maths", "pour {nk} programmes scolaires dans {nc} pays et régions, de la maternelle à la dernière année, chacune dans la langue du pays :", "Chaque thème a une courte leçon, 100 exercices et une fiche corrigée à imprimer."),
 gm=("Jeux", "Tangoda, un jeu de frappe pour les hiragana, les katakana et les mots japonais de base, avec l’audio et le sens en 9 langues."),
 h_you="Fait pour toi",
 you=[("Ta langue.", "Les explications sont écrites dans la langue que tu lis le mieux."),
      ("Ton objectif.", "Chaque page correspond à un vrai niveau d’examen ou à une vraie classe : tu travailles seulement ce dont tu as besoin."),
      ("Ton rythme.", "Environ 10 minutes par jour sur ton téléphone. Les questions que tu rates reviennent jusqu’à ce que tu les saches."),
      ("Gratuit.", "Sans inscription et sans frais. Ta progression est enregistrée dans ton navigateur.")],
 h_exp="Fort de l’expérience de 英語漬け.com",
 exp="Depuis de nombreuses années, 英語漬け.com aide les apprenants au Japon avec des quiz de vocabulaire, de la grammaire, de la lecture, des exercices d’écriture et d’oral avec l’IA et des outils pour les écoles. Sa méthode s’appuie sur plus de 100 millions de réponses. aplus t’apporte la même méthode.",
 h_mis="Notre mission",
 mis="Bien apprendre ne doit pas dépendre de l’endroit où l’on vit ni de ce que l’on peut payer. Nous créons des leçons claires et gratuites pour chaque pays et chaque langue, pour que chacun puisse commencer aujourd’hui.",
 h_start="Commencer", start="Commencer ›",
 h_op="Éditeur",
 op=[("Nom", "Aplus Inc. (えいぷら Aplus)"), ("Pays", "Japon"), ("Service principal", "英語漬け.com (eigo-duke.com)"), ("Site", "https://www.apu2.com/"),
     ("Contact", "<a href=\"/mailform/\">Formulaire de contact</a> (dans toutes les langues). Nous répondons en général en quelques jours."),
     ("Communauté", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Groupe LINE en japonais</a>")],
 pp="Politique de confidentialité", corp="Site de l’entreprise",
)
A["it"] = dict(
 title="Chi siamo | aplus, imparare gratis su misura",
 desc="aplus è un sito gratuito per imparare, creato in Giappone: schede di matematica per {nk} programmi scolastici in {nc} paesi e regioni, dizionari di giapponese e inglese, corsi per JLPT, IELTS e TOEFL e giochi. L’edizione internazionale di 英語漬け.com.",
 h1="Imparare gratis, su misura per ognuno",
 lead="aplus è un sito gratuito per imparare, creato in Giappone. Scegli quello che ti serve: la matematica della scuola, il giapponese o l’inglese. Impari nella tua lingua, al tuo livello, per il tuo esame o la tua classe. Senza registrazione e senza costi.",
 stats=[("3 mln+", "studenti all’anno su 英語漬け.com"), ("100 mln+", "risposte date"), ("2024", "Japan e-Learning Award, premio speciale per l’insegnamento dell’inglese")],
 h_what="Che cosa puoi imparare",
 jd=("Dizionario di giapponese", "{jw} parole spiegate in 13 lingue. Tutte le parole del JLPT N5–N1 e le parole più cercate: anime e manga, slang, onomatopee, proverbi, giapponese per il lavoro, nomi di luoghi e nomi giapponesi. Ogni parola ha lettura, romaji, audio, frasi di esempio con furigana e un breve quiz."),
 ed=("Dizionario di inglese", "{ew} parole con significati in 12 lingue, pronuncia, frasi di esempio e sinonimi."),
 co=("Corsi", "vocabolario e lettura per il JLPT dal N5 all’N1 in vietnamita, indonesiano, cinese e coreano. Vocabolario, sinonimi e lettura per IELTS e TOEFL in vietnamita, cinese e coreano."),
 mw=("Schede di matematica", "per {nk} programmi scolastici in {nc} paesi e regioni, dalla scuola dell’infanzia all’ultimo anno, ognuna nella lingua del paese:", "Ogni argomento ha una breve lezione, 100 esercizi e una scheda da stampare con le soluzioni."),
 gm=("Giochi", "Tangoda, un gioco di digitazione per hiragana, katakana e parole giapponesi di base, con audio e significati in 9 lingue."),
 h_you="Su misura per te",
 you=[("La tua lingua.", "Le spiegazioni sono scritte nella lingua che leggi meglio."),
      ("Il tuo obiettivo.", "Ogni pagina corrisponde a un vero livello d’esame o a una vera classe: studi solo quello che ti serve."),
      ("Il tuo ritmo.", "Circa 10 minuti al giorno sul telefono. Le domande che sbagli tornano finché non le sai."),
      ("Gratis.", "Senza registrazione e senza costi. I tuoi progressi restano salvati nel browser.")],
 h_exp="Con l’esperienza di 英語漬け.com",
 exp="Da molti anni 英語漬け.com aiuta chi studia in Giappone con quiz di vocabolario, grammatica, lettura, esercizi di scrittura e conversazione con l’IA e strumenti per le scuole. Il suo metodo si basa su oltre 100 milioni di risposte. aplus porta lo stesso metodo a te.",
 h_mis="La nostra missione",
 mis="Imparare bene non deve dipendere da dove vivi o da quanto puoi pagare. Creiamo lezioni chiare e gratuite per ogni paese e ogni lingua, così tutti possono cominciare oggi.",
 h_start="Inizia", start="Inizia ›",
 h_op="Gestore",
 op=[("Nome", "Aplus Inc. (えいぷら Aplus)"), ("Paese", "Giappone"), ("Servizio principale", "英語漬け.com (eigo-duke.com)"), ("Sito", "https://www.apu2.com/"),
     ("Contatti", "<a href=\"/mailform/\">Modulo di contatto</a> (in qualsiasi lingua). Di solito rispondiamo in pochi giorni."),
     ("Community", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Gruppo LINE in giapponese</a>")],
 pp="Informativa sulla privacy", corp="Sito dell’azienda",
)
A["es"] = dict(
 title="Quiénes somos | aplus, aprender gratis a tu medida",
 desc="aplus es un sitio gratuito para aprender, creado en Japón: fichas de matemáticas para {nk} currículos escolares en {nc} países y regiones, diccionarios de japonés e inglés en varios idiomas, cursos para el JLPT, IELTS y TOEFL, y juegos. La edición internacional de 英語漬け.com.",
 h1="Aprender gratis, a la medida de cada uno",
 lead="aplus es un sitio gratuito para aprender, creado en Japón. Tú eliges lo que necesitas: las matemáticas del colegio, japonés o inglés. Aprendes en tu idioma, a tu nivel, para tu examen o tu curso. Sin registro y sin pagar nada.",
 stats=[("3 M+", "estudiantes al año en 英語漬け.com"), ("100 M+", "preguntas respondidas"), ("2024", "Japan e-Learning Award, premio especial de enseñanza del inglés")],
 h_what="Qué puedes aprender",
 jd=("Diccionario de japonés", "{jw} palabras explicadas en 13 idiomas, entre ellos el español. Todas las palabras del JLPT N5–N1 y las palabras que más se buscan: de anime y manga, jerga, onomatopeyas, refranes, japonés de negocios, nombres de lugares y nombres japoneses. Cada palabra tiene lectura, romaji, audio, ejemplos con furigana y un pequeño quiz."),
 ed=("Diccionario de inglés", "{ew} palabras con significados en 12 idiomas, entre ellos el español, pronunciación, ejemplos y sinónimos."),
 co=("Cursos", "vocabulario y lectura del JLPT N5 a N1 en vietnamita, indonesio, chino y coreano. Vocabulario, sinónimos y lectura para IELTS y TOEFL en vietnamita, chino y coreano."),
 mw=("Fichas de matemáticas", "para {nk} currículos escolares de {nc} países y regiones, desde infantil hasta el último curso, cada una en el idioma del país:", "Cada tema tiene una lección breve, 100 ejercicios y una ficha para imprimir con soluciones."),
 gm=("Juegos", "Tangoda, un juego de mecanografía para hiragana, katakana y palabras japonesas básicas, con audio y significados en 9 idiomas."),
 h_you="Hecho para ti",
 you=[("Tu idioma.", "Las explicaciones están escritas en el idioma que mejor lees."),
      ("Tu meta.", "Cada página corresponde a un nivel de examen o a un curso reales: solo estudias lo que necesitas."),
      ("Tu ritmo.", "Unos 10 minutos al día en el móvil. Las preguntas que fallas vuelven a salir hasta que te las sabes."),
      ("Gratis.", "Sin registro y sin pagar nada. Tu progreso se guarda en el navegador.")],
 h_exp="Con la experiencia de 英語漬け.com",
 exp="Desde hace muchos años, 英語漬け.com ayuda a estudiantes en Japón con quizzes de vocabulario, gramática, lectura, práctica de escritura y conversación con IA y herramientas para escuelas. Su método se basa en más de 100 millones de respuestas. aplus te trae el mismo método.",
 h_mis="Nuestra misión",
 mis="Aprender bien no debería depender de dónde vives ni de lo que puedes pagar. Creamos lecciones claras y gratuitas para cada país y cada idioma, para que cualquiera pueda empezar hoy.",
 h_start="Empieza ya", start="Empezar ›",
 h_op="Responsable",
 op=[("Nombre", "Aplus Inc. (えいぷら Aplus)"), ("País", "Japón"), ("Servicio principal", "英語漬け.com (eigo-duke.com)"), ("Sitio web", "https://www.apu2.com/"),
     ("Contacto", "<a href=\"/mailform/\">Formulario de contacto</a> (en cualquier idioma). Solemos responder en pocos días."),
     ("Comunidad", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Grupo de LINE en japonés</a>")],
 pp="Política de privacidad", corp="Web de la empresa",
)
A["pt"] = dict(
 title="Sobre o aplus | Aprender de graça, do jeito de cada um",
 desc="O aplus é um site gratuito para aprender, criado no Japão: atividades de matemática para {nk} currículos escolares em {nc} países e regiões, dicionários de japonês e inglês em vários idiomas, cursos para JLPT, IELTS e TOEFL, e jogos. A edição internacional do 英語漬け.com.",
 h1="Aprender de graça, do jeito de cada um",
 lead="O aplus é um site gratuito para aprender, criado no Japão. Você escolhe o que precisa: a matemática da escola, japonês ou inglês. Você aprende no seu idioma, no seu nível, para a sua prova ou o seu ano escolar. Sem cadastro e sem pagar nada.",
 stats=[("3 mi+", "estudantes por ano no 英語漬け.com"), ("100 mi+", "questões respondidas"), ("2024", "Japan e-Learning Award, prêmio especial de ensino de inglês")],
 h_what="O que você pode aprender",
 jd=("Dicionário de japonês", "{jw} palavras explicadas em 13 idiomas, incluindo o português. Todas as palavras do JLPT N5–N1 e as palavras mais procuradas: de anime e mangá, gírias, onomatopeias, provérbios, japonês para negócios, nomes de lugares e nomes japoneses. Cada palavra tem leitura, romaji, áudio, frases de exemplo com furigana e um quiz rápido."),
 ed=("Dicionário de inglês", "{ew} palavras com significados em 12 idiomas, incluindo o português, pronúncia, frases de exemplo e sinônimos."),
 co=("Cursos", "vocabulário e leitura do JLPT N5 ao N1 em vietnamita, indonésio, chinês e coreano. Vocabulário, sinônimos e leitura para IELTS e TOEFL em vietnamita, chinês e coreano."),
 mw=("Atividades de matemática", "para {nk} currículos escolares de {nc} países e regiões, da educação infantil ao último ano, cada uma no idioma do país:", "Cada tema tem uma explicação curta, 100 exercícios e uma atividade para imprimir com gabarito."),
 gm=("Jogos", "Tangoda, um jogo de digitação de hiragana, katakana e palavras básicas em japonês, com áudio e significados em 9 idiomas."),
 h_you="Feito para você",
 you=[("Seu idioma.", "As explicações são escritas no idioma que você lê melhor."),
      ("Seu objetivo.", "Cada página corresponde a um nível de prova ou a um ano escolar de verdade: você estuda só o que precisa."),
      ("Seu ritmo.", "Cerca de 10 minutos por dia no celular. As questões que você erra voltam até você aprender."),
      ("Grátis.", "Sem cadastro e sem pagar nada. O seu progresso fica salvo no navegador.")],
 h_exp="Com a experiência do 英語漬け.com",
 exp="Há muitos anos o 英語漬け.com ajuda estudantes no Japão com quizzes de vocabulário, gramática, leitura, prática de escrita e conversação com IA e ferramentas para escolas. O método se baseia em mais de 100 milhões de respostas. O aplus leva o mesmo método até você.",
 h_mis="Nossa missão",
 mis="Aprender bem não deveria depender de onde você mora ou de quanto pode pagar. Criamos aulas claras e gratuitas para cada país e cada idioma, para que qualquer pessoa possa começar hoje.",
 h_start="Comece agora", start="Começar ›",
 h_op="Responsável",
 op=[("Nome", "Aplus Inc. (えいぷら Aplus)"), ("País", "Japão"), ("Serviço principal", "英語漬け.com (eigo-duke.com)"), ("Site", "https://www.apu2.com/"),
     ("Contato", "<a href=\"/mailform/\">Formulário de contato</a> (em qualquer idioma). Costumamos responder em poucos dias."),
     ("Comunidade", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Grupo no LINE em japonês</a>")],
 pp="Política de privacidade", corp="Site da empresa",
)
A["tr"] = dict(
 title="aplus hakkında | Herkese göre ücretsiz öğrenme",
 desc="aplus, Japonya’dan ücretsiz bir öğrenme sitesi: {nc} ülke ve bölgede {nk} öğretim programına uygun matematik çalışma kâğıtları, Japonca ve İngilizce sözlükler, JLPT, IELTS ve TOEFL kursları ve oyunlar. 英語漬け.com’un uluslararası sürümü.",
 h1="Herkese göre ücretsiz öğrenme",
 lead="aplus, Japonya’dan ücretsiz bir öğrenme sitesi. İhtiyacın olanı sen seçersin: okul matematiği, Japonca ya da İngilizce. Kendi dilinde, kendi seviyende, sınavına ya da sınıfına göre öğrenirsin. Üyelik yok, ücret yok.",
 stats=[("3 milyon+", "yılda 英語漬け.com kullanıcısı"), ("100 milyon+", "cevaplanan soru"), ("2024", "Japan e-Learning Award, İngilizce Eğitimi Özel Ödülü")],
 h_what="Neler öğrenebilirsin",
 jd=("Japonca sözlük", "13 dilde açıklanan {jw} kelime. JLPT N5–N1’in bütün kelimeleri ve sık aranan kelimeler: anime ve manga kelimeleri, argo, yansıma sözcükler, atasözleri, iş Japoncası, yer adları ve Japon isimleri. Her kelimenin okunuşu, romajisi, sesi, furiganalı örnek cümleleri ve kısa bir testi var."),
 ed=("İngilizce sözlük", "12 dilde anlamları, telaffuzu, örnek cümleleri ve eş anlamlılarıyla {ew} kelime."),
 co=("Kurslar", "Vietnamca, Endonezce, Çince ve Korece JLPT N5–N1 kelime ve okuma kursları. Vietnamca, Çince ve Korece IELTS ve TOEFL kelime, eş anlamlı kelime ve okuma kursları."),
 mw=("Matematik çalışma kâğıtları", "{nc} ülke ve bölgede {nk} öğretim programı için, okul öncesinden son sınıfa kadar, her biri o ülkenin dilinde:", "Her konuda kısa bir anlatım, 100 alıştırma ve cevap anahtarlı, yazdırılabilir bir çalışma kâğıdı var."),
 gm=("Oyunlar", "Tangoda: hiragana, katakana ve temel Japonca kelimeler için bir klavye oyunu; sesli ve 9 dilde anlamlı."),
 h_you="Sana göre",
 you=[("Senin dilin.", "Açıklamalar en iyi okuduğun dilde yazılır."),
      ("Senin hedefin.", "Her sayfa gerçek bir sınav seviyesine ya da gerçek bir sınıfa uyar; sadece ihtiyacın olanı çalışırsın."),
      ("Senin hızın.", "Telefonda günde yaklaşık 10 dakika. Yanlış yaptığın sorular, öğrenene kadar yeniden sorulur."),
      ("Ücretsiz.", "Üyelik yok, ücret yok. İlerlemen tarayıcında saklanır.")],
 h_exp="英語漬け.com’un deneyimiyle",
 exp="英語漬け.com yıllardır Japonya’daki öğrencilere kelime testleri, dil bilgisi, okuma, yapay zekâ ile yazma ve konuşma alıştırmaları ve okullar için araçlarla yardım ediyor. Yöntemi 100 milyondan fazla cevaplanmış soruya dayanıyor. aplus aynı yöntemi sana getiriyor.",
 h_mis="Amacımız",
 mis="İyi öğrenmek, nerede yaşadığına ya da ne kadar ödeyebildiğine bağlı olmamalı. Herkes bugün başlayabilsin diye her ülke ve her dil için ücretsiz, anlaşılır dersler hazırlıyoruz.",
 h_start="Hemen başla", start="Başla ›",
 h_op="İşletmeci",
 op=[("Adı", "Aplus Inc. (えいぷら Aplus)"), ("Ülke", "Japonya"), ("Ana hizmet", "英語漬け.com (eigo-duke.com)"), ("Web sitesi", "https://www.apu2.com/"),
     ("İletişim", "<a href=\"/mailform/\">İletişim formu</a> (her dilde). Genellikle birkaç gün içinde cevap veririz."),
     ("Topluluk", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japonca LINE grubu</a>")],
 pp="Gizlilik politikası", corp="Şirket web sitesi",
)

# ------------------------------------------------------------------ About だけ（ja vi id zh tw ko）
ABOUT_ONLY = ["ja", "vi", "id", "zh", "tw", "ko"]
LOCALE.update({"ja": "ja_JP", "vi": "vi_VN", "id": "id_ID", "zh": "zh_CN", "tw": "zh_TW", "ko": "ko_KR"})
OWN.update({"ja": [], "vi": [], "id": ["id"], "zh": ["cn"], "tw": ["tw"], "ko": ["kr"]})
for _L, _v in {
 "ja": "アメリカ|テキサス州（アメリカ）|イギリス|カナダ・オンタリオ州|カナダ・ブリティッシュコロンビア州|オーストラリア|シンガポール|インド|南アフリカ|フィリピン|ドイツ|スイス|フランス|イタリア|スペイン|メキシコ|ブラジル|韓国|中国|台湾|インドネシア|トルコ",
 "vi": "Hoa Kỳ|Texas (Hoa Kỳ)|Vương quốc Anh|Canada · Ontario|Canada · British Columbia|Úc|Singapore|Ấn Độ|Nam Phi|Philippines|Đức|Thụy Sĩ|Pháp|Ý|Tây Ban Nha|Mexico|Brazil|Hàn Quốc|Trung Quốc|Đài Loan|Indonesia|Thổ Nhĩ Kỳ",
 "id": "Amerika Serikat|Texas (AS)|Britania Raya|Kanada · Ontario|Kanada · British Columbia|Australia|Singapura|India|Afrika Selatan|Filipina|Jerman|Swiss|Prancis|Italia|Spanyol|Meksiko|Brasil|Korea Selatan|Tiongkok|Taiwan|Indonesia|Turki",
 "zh": "美国|得克萨斯州（美国）|英国|加拿大·安大略省|加拿大·不列颠哥伦比亚省|澳大利亚|新加坡|印度|南非|菲律宾|德国|瑞士|法国|意大利|西班牙|墨西哥|巴西|韩国|中国|台湾|印度尼西亚|土耳其",
 "tw": "美國|德州（美國）|英國|加拿大・安大略省|加拿大・卑詩省|澳洲|新加坡|印度|南非|菲律賓|德國|瑞士|法國|義大利|西班牙|墨西哥|巴西|韓國|中國|台灣|印尼|土耳其",
 "ko": "미국|텍사스주(미국)|영국|캐나다 · 온타리오주|캐나다 · 브리티시컬럼비아주|호주|싱가포르|인도|남아프리카 공화국|필리핀|독일|스위스|프랑스|이탈리아|스페인|멕시코|브라질|대한민국|중국|대만|인도네시아|튀르키예"}.items():
    CC[_L] = dict(zip([m[0] for m in MATH], _v.split("|")))
for _L, _v in {"ja": "aplus について|言語|日本語|英語|ゲーム|算数・数学プリント|aplus について|プライバシー|お問い合わせ",
               "vi": "Giới thiệu|Ngôn ngữ|Tiếng Nhật|Tiếng Anh|Trò chơi|Bài tập toán|Giới thiệu|Bảo mật|Liên hệ",
               "id": "Tentang|Bahasa|Bahasa Jepang|Bahasa Inggris|Permainan|Lembar kerja matematika|Tentang|Privasi|Kontak",
               "zh": "关于 aplus|语言|日语|英语|游戏|数学练习|关于 aplus|隐私政策|联系我们",
               "tw": "關於 aplus|語言|日語|英語|遊戲|數學練習|關於 aplus|隱私政策|聯絡我們",
               "ko": "aplus 소개|언어|일본어|영어|게임|수학 학습지|aplus 소개|개인정보|문의"}.items():
    T[_L] = dict(zip(["about", "lang", "f_j", "f_e", "f_g", "f_m", "f_a", "f_p", "f_c"], _v.split("|")))

_MF = '<a href="/mailform/?lang=%s">%s</a>'
_LN = '<a href="{line}" target="_blank" rel="noopener">%s</a>'
A["ja"] = dict(
 title="aplus について | 一人ひとりに合った無料の学び",
 desc="aplus は日本発の無料学習サイトです。13言語の日本語辞書と英語辞書、JLPT・IELTS・TOEFL の講座、{nc}の国と地域・{nk}の教育課程に合わせた算数・数学プリント、ゲームがあります。英語漬け.com の海外版です。",
 h1="一人ひとりに合った、無料の学び",
 lead="aplus は日本発の無料学習サイトです。日本語、英語、学校の算数・数学から、必要なものを選べます。自分の言葉で、自分のレベルで、受ける試験や学年に合わせて学べます。会員登録も料金もいりません。",
 stats=[("300万人超", "英語漬け.com の年間利用者"), ("1億問以上", "これまでに解かれた問題"), ("2024", "日本e-Learning大賞 英語教育特別部門賞")],
 h_what="学べること",
 jd=("日本語辞書", "{jw}語を13言語で説明。JLPT N5〜N1 のすべての単語に加え、アニメ・マンガの言葉、スラング、オノマトペ、ことわざ、ビジネス日本語、地名、日本人の名前など、よく調べられる言葉を収録しています。読み方、ローマ字、音声、ふりがな付きの例文、小テストがあります。"),
 ed=("英語辞書", "{ew}語。12言語の意味、発音、例文、類義語があります。"),
 co=("講座", "JLPT N5〜N1 の単語と読解（ベトナム語・インドネシア語・中国語・韓国語）。IELTS・TOEFL の単語、点数別の類義語、学術的な読解（ベトナム語・中国語・韓国語）。"),
 mw=("算数・数学プリント", "{nc}の国と地域・{nk}の教育課程に合わせ、幼稚園から高校の最終学年まで、それぞれの国の言葉で作っています", "各単元に短いレッスン、100問の練習問題、解答付きの印刷用プリントがあります。"),
 gm=("ゲーム", "単語打。ひらがな・カタカナ・基本の単語をタイピングで覚えるゲームです。音声と9言語の意味付き。"),
 h_you="あなたに合わせて",
 you=[("あなたの言葉で。", "説明は、いちばん読みやすい言葉で書いています。"),
      ("あなたの目標に。", "どのページも実際の試験レベルや学年に合わせているので、必要なことだけを学べます。"),
      ("あなたのペースで。", "スマホで1日10分ほど。間違えた問題は、覚えるまでくり返し出ます。"),
      ("無料。", "会員登録も料金もいりません。学習の記録はブラウザに保存されます。")],
 h_exp="英語漬け.com の実績から",
 exp="英語漬け.com は、単語クイズ・文法・長文読解・AIライティング／スピーキング・学校向け学習管理などで、長年にわたり日本の英語学習者を支えてきました。学習設計は、1億問を超える解答データにもとづいています。aplus は、その方法をあなたに届けます。",
 h_mis="私たちの思い",
 mis="よい学びは、住んでいる場所や払えるお金で決まるべきではありません。国ごと・言語ごとにわかりやすい無料のレッスンを作り、だれでも今日から学び始められるようにします。",
 h_start="学習をはじめる", start="学習をはじめる ›",
 h_op="運営者",
 op=[("名称", "えいぷら Aplus（Aplus Inc.）"), ("所在国", "日本"), ("主なサービス", "英語漬け.com（eigo-duke.com）"), ("ウェブサイト", "https://www.apu2.com/"),
     ("お問い合わせ", _MF % ("ja", "お問い合わせフォーム") + "（どの言語でも可）。通常、数日以内にお返事します。"),
     ("コミュニティ", _LN % "日本語の LINE グループ")],
 pp="プライバシーポリシー", corp="会社サイト",
)
A["vi"] = dict(
 title="Giới thiệu aplus | Học miễn phí, phù hợp với từng người",
 desc="aplus là trang học miễn phí từ Nhật Bản: từ điển tiếng Nhật và tiếng Anh nhiều ngôn ngữ, khóa học JLPT, IELTS, TOEFL, bài tập toán theo {nk} chương trình của {nc} quốc gia và vùng lãnh thổ, và trò chơi. Phiên bản quốc tế của 英語漬け.com.",
 h1="Học miễn phí, phù hợp với từng người",
 lead="aplus là trang học miễn phí từ Nhật Bản. Bạn chọn điều mình cần: tiếng Nhật, tiếng Anh hoặc toán ở trường. Bạn học bằng tiếng mẹ đẻ, đúng trình độ, đúng kỳ thi hoặc lớp học của mình. Không cần đăng ký, không mất phí.",
 stats=[("3 triệu+", "người học mỗi năm trên 英語漬け.com"), ("100 triệu+", "câu hỏi đã được trả lời"), ("2024", "Giải thưởng e-Learning Nhật Bản, giải đặc biệt về giáo dục tiếng Anh")],
 h_what="Bạn có thể học gì",
 jd=("Từ điển tiếng Nhật", "{jw} từ, giải thích bằng 13 ngôn ngữ, có tiếng Việt. Tất cả từ JLPT N5–N1 và những từ hay được tra: từ trong anime và manga, tiếng lóng, từ tượng thanh, tục ngữ, tiếng Nhật thương mại, địa danh và tên người Nhật. Mỗi từ có cách đọc, romaji, phát âm, câu ví dụ có furigana và bài kiểm tra ngắn."),
 ed=("Từ điển tiếng Anh", "{ew} từ, có nghĩa bằng 12 ngôn ngữ (có tiếng Việt), phát âm, câu ví dụ và từ đồng nghĩa."),
 co=("Khóa học", "từ vựng và đọc hiểu JLPT N5 đến N1 bằng tiếng Việt, tiếng Indonesia, tiếng Trung và tiếng Hàn. Từ vựng IELTS, TOEFL, từ đồng nghĩa theo mức điểm và đọc hiểu học thuật bằng tiếng Việt, tiếng Trung và tiếng Hàn."),
 mw=("Bài tập toán", "theo {nk} chương trình của {nc} quốc gia và vùng lãnh thổ, từ mẫu giáo đến năm cuối phổ thông, mỗi bộ bằng ngôn ngữ của nước đó:", "Mỗi chủ đề có bài học ngắn, 100 câu luyện tập và phiếu bài tập in được, có đáp án."),
 gm=("Trò chơi", "Tangoda, trò chơi gõ phím để nhớ hiragana, katakana và từ tiếng Nhật cơ bản, có phát âm và nghĩa bằng 9 ngôn ngữ."),
 h_you="Dành riêng cho bạn",
 you=[("Ngôn ngữ của bạn.", "Lời giải thích được viết bằng ngôn ngữ bạn đọc tốt nhất."),
      ("Mục tiêu của bạn.", "Mỗi trang khớp với một cấp độ thi hoặc một lớp học thật, nên bạn chỉ học điều mình cần."),
      ("Tốc độ của bạn.", "Khoảng 10 phút mỗi ngày trên điện thoại. Câu sai sẽ được hỏi lại cho đến khi bạn nhớ."),
      ("Miễn phí.", "Không cần đăng ký, không mất phí. Tiến độ được lưu trong trình duyệt.")],
 h_exp="Ra đời từ kinh nghiệm của 英語漬け.com",
 exp="Nhiều năm qua, 英語漬け.com đã giúp người Nhật học tiếng Anh với quiz từ vựng, ngữ pháp, đọc hiểu, luyện viết và nói với AI, và công cụ cho trường học. Cách học được thiết kế dựa trên hơn 100 triệu câu trả lời. aplus mang phương pháp đó đến với bạn.",
 h_mis="Sứ mệnh của chúng tôi",
 mis="Việc học tốt không nên phụ thuộc vào nơi bạn sống hay số tiền bạn có. Chúng tôi làm bài học rõ ràng, miễn phí cho từng quốc gia và từng ngôn ngữ, để ai cũng có thể bắt đầu ngay hôm nay.",
 h_start="Bắt đầu học", start="Bắt đầu học ›",
 h_op="Đơn vị vận hành",
 op=[("Tên", "Aplus Inc. (えいぷら Aplus)"), ("Quốc gia", "Nhật Bản"), ("Dịch vụ chính", "英語漬け.com (eigo-duke.com)"), ("Website", "https://www.apu2.com/"),
     ("Liên hệ", _MF % ("vi", "Mẫu liên hệ") + " (viết bằng ngôn ngữ nào cũng được). Chúng tôi thường trả lời trong vài ngày."),
     ("Cộng đồng", _LN % "Nhóm LINE tiếng Nhật")],
 pp="Chính sách bảo mật", corp="Trang web công ty",
)
A["id"] = dict(
 title="Tentang aplus | Belajar gratis, sesuai untuk setiap orang",
 desc="aplus adalah situs belajar gratis dari Jepang: kamus bahasa Jepang dan Inggris dalam banyak bahasa, kursus JLPT, IELTS, dan TOEFL, lembar kerja matematika untuk {nk} kurikulum di {nc} negara dan wilayah, serta permainan. Edisi internasional 英語漬け.com.",
 h1="Belajar gratis, sesuai untuk setiap orang",
 lead="aplus adalah situs belajar gratis dari Jepang. Kamu memilih yang kamu butuhkan: bahasa Jepang, bahasa Inggris, atau matematika sekolah. Kamu belajar dalam bahasamu, sesuai level, ujian, atau kelasmu. Tanpa daftar, tanpa biaya.",
 stats=[("3 juta+", "pelajar per tahun di 英語漬け.com"), ("100 juta+", "soal telah dijawab"), ("2024", "Japan e-Learning Award, Penghargaan Khusus Pendidikan Bahasa Inggris")],
 h_what="Apa yang bisa dipelajari",
 jd=("Kamus bahasa Jepang", "{jw} kata, dijelaskan dalam 13 bahasa, termasuk bahasa Indonesia. Semua kata JLPT N5–N1 dan kata yang sering dicari: kata dari anime dan manga, slang, onomatope, peribahasa, bahasa Jepang bisnis, nama tempat, dan nama orang Jepang. Setiap kata punya cara baca, romaji, audio, contoh kalimat dengan furigana, dan kuis singkat."),
 ed=("Kamus bahasa Inggris", "{ew} kata dengan arti dalam 12 bahasa (termasuk bahasa Indonesia), pengucapan, contoh kalimat, dan sinonim."),
 co=("Kursus", "kosakata dan membaca JLPT N5 sampai N1 dalam bahasa Vietnam, Indonesia, Mandarin, dan Korea. Kosakata IELTS dan TOEFL, sinonim per level skor, dan membaca akademik dalam bahasa Vietnam, Mandarin, dan Korea."),
 mw=("Lembar kerja matematika", "untuk {nk} kurikulum di {nc} negara dan wilayah, dari TK sampai kelas terakhir, masing-masing dalam bahasa negaranya:", "Setiap topik punya pelajaran singkat, 100 soal latihan, dan lembar kerja yang bisa dicetak beserta kunci jawaban."),
 gm=("Permainan", "Tangoda, permainan mengetik untuk menghafal hiragana, katakana, dan kata dasar bahasa Jepang, dengan audio dan arti dalam 9 bahasa."),
 h_you="Dibuat untukmu",
 you=[("Bahasamu.", "Penjelasan ditulis dalam bahasa yang paling mudah kamu baca."),
      ("Tujuanmu.", "Setiap halaman sesuai dengan level ujian atau kelas yang nyata, jadi kamu hanya mempelajari yang kamu perlukan."),
      ("Kecepatanmu.", "Sekitar 10 menit sehari di ponsel. Soal yang salah akan muncul lagi sampai kamu hafal."),
      ("Gratis.", "Tanpa daftar, tanpa biaya. Kemajuanmu disimpan di browser.")],
 h_exp="Dibangun dari pengalaman 英語漬け.com",
 exp="Selama bertahun-tahun, 英語漬け.com membantu orang Jepang belajar bahasa Inggris dengan kuis kosakata, tata bahasa, membaca, latihan menulis dan berbicara dengan AI, serta alat untuk sekolah. Desain belajarnya berdasarkan lebih dari 100 juta jawaban. aplus membawa metode yang sama untukmu.",
 h_mis="Misi kami",
 mis="Belajar dengan baik tidak boleh bergantung pada tempat tinggal atau kemampuan membayar. Kami membuat pelajaran gratis yang jelas untuk setiap negara dan setiap bahasa, supaya siapa saja bisa mulai hari ini.",
 h_start="Mulai belajar", start="Mulai belajar ›",
 h_op="Pengelola",
 op=[("Nama", "Aplus Inc. (えいぷら Aplus)"), ("Negara", "Jepang"), ("Layanan utama", "英語漬け.com (eigo-duke.com)"), ("Situs web", "https://www.apu2.com/"),
     ("Kontak", _MF % ("id", "Formulir kontak") + " (bahasa apa saja). Biasanya kami membalas dalam beberapa hari."),
     ("Komunitas", _LN % "Grup LINE berbahasa Jepang")],
 pp="Kebijakan Privasi", corp="Situs perusahaan",
)
A["zh"] = dict(
 title="关于 aplus | 为每个人量身打造的免费学习",
 desc="aplus 是来自日本的免费学习网站：多语种的日语词典和英语词典，JLPT、IELTS、TOEFL 课程，符合{nc}个国家和地区{nk}套课程标准的数学练习，以及游戏。它是英語漬け.com 的海外版。",
 h1="为每个人量身打造的免费学习",
 lead="aplus 是来自日本的免费学习网站。你可以选择自己需要的：日语、英语或学校的数学。用你的母语、按你的水平、配合你的考试或年级来学习。无需注册，完全免费。",
 stats=[("300万+", "英語漬け.com 年度学习者"), ("1亿+", "累计作答题数"), ("2024", "日本 e-Learning 大奖 英语教育特别奖")],
 h_what="可以学什么",
 jd=("日语词典", "{jw} 个词，用13种语言解释，包括中文。收录 JLPT N5–N1 的全部词汇，以及常被查询的词：动漫词汇、流行语、拟声拟态词、谚语、商务日语、地名和日本人名。每个词都有读音、罗马字、发音、带假名注音的例句和小测验。"),
 ed=("英语词典", "{ew} 个词，有12种语言的释义（包括中文）、发音、例句和同义词。"),
 co=("课程", "JLPT N5 到 N1 的词汇和阅读，附越南语、印尼语、中文和韩语释义。IELTS、TOEFL 词汇、按分数段的同义词和学术阅读，附越南语、中文和韩语释义。"),
 mw=("数学练习", "符合{nc}个国家和地区的{nk}套课程标准，从幼儿园到高中最后一年，都用该国的语言编写", "每个单元都有简短讲解、100道练习题和带答案的打印练习纸。"),
 gm=("游戏", "单词打：用打字记住平假名、片假名和基础日语单词的游戏，附发音和9种语言的释义。"),
 h_you="为你量身打造",
 you=[("你的语言。", "讲解用你最容易读懂的语言来写。"),
      ("你的目标。", "每一页都对应真实的考试级别或年级，只学你需要的内容。"),
      ("你的节奏。", "在手机上每天约10分钟。答错的题会反复出现，直到你记住。"),
      ("免费。", "无需注册，完全免费。学习进度保存在浏览器中。")],
 h_exp="源自英語漬け.com 的经验",
 exp="多年来，英語漬け.com 通过词汇测验、语法、阅读、AI 写作与口语练习以及学校管理工具，帮助日本学习者学英语。学习设计基于超过1亿次作答数据。aplus 把同样的方法带给你。",
 h_mis="我们的使命",
 mis="好的学习不应取决于你住在哪里或能付多少钱。我们为每个国家、每种语言制作清晰的免费课程，让任何人今天就能开始学习。",
 h_start="开始学习", start="开始学习 ›",
 h_op="运营方",
 op=[("名称", "Aplus Inc.（えいぷら Aplus）"), ("国家", "日本"), ("主要服务", "英語漬け.com（eigo-duke.com）"), ("网站", "https://www.apu2.com/"),
     ("联系方式", _MF % ("zh", "联系表单") + "（任何语言均可）。我们通常在几天内回复。"),
     ("社群", _LN % "日语 LINE 群")],
 pp="隐私政策", corp="公司网站",
)
A["tw"] = dict(
 title="關於 aplus | 為每個人量身打造的免費學習",
 desc="aplus 是來自日本的免費學習網站：多語種的日語辭典和英語辭典，JLPT、IELTS、TOEFL 課程，符合{nc}個國家和地區{nk}套課綱的數學練習，以及遊戲。它是英語漬け.com 的海外版。",
 h1="為每個人量身打造的免費學習",
 lead="aplus 是來自日本的免費學習網站。你可以選擇自己需要的：日語、英語或學校的數學。用你的母語、依你的程度、配合你的考試或年級來學習。無需註冊，完全免費。",
 stats=[("300萬+", "英語漬け.com 年度學習者"), ("1億+", "累計作答題數"), ("2024", "日本 e-Learning 大獎 英語教育特別獎")],
 h_what="可以學什麼",
 jd=("日語辭典", "{jw} 個詞，用13種語言解釋，包括中文。收錄 JLPT N5–N1 的全部詞彙，以及常被查詢的詞：動漫詞彙、流行語、擬聲擬態詞、諺語、商務日語、地名和日本人名。每個詞都有讀音、羅馬字、發音、附假名標音的例句和小測驗。"),
 ed=("英語辭典", "{ew} 個詞，有12種語言的釋義（包括中文）、發音、例句和同義詞。"),
 co=("課程", "JLPT N5 到 N1 的詞彙和閱讀，附越南語、印尼語、中文和韓語釋義。IELTS、TOEFL 詞彙、按分數段的同義詞和學術閱讀，附越南語、中文和韓語釋義。"),
 mw=("數學練習", "符合{nc}個國家和地區的{nk}套課綱，從幼兒園到高中最後一年，都用該國的語言編寫", "每個單元都有簡短講解、100道練習題和附答案的列印練習單。"),
 gm=("遊戲", "單語打：用打字記住平假名、片假名和基礎日語單字的遊戲，附發音和9種語言的釋義。"),
 h_you="為你量身打造",
 you=[("你的語言。", "講解用你最容易讀懂的語言來寫。"),
      ("你的目標。", "每一頁都對應真實的考試級別或年級，只學你需要的內容。"),
      ("你的節奏。", "在手機上每天約10分鐘。答錯的題會反覆出現，直到你記住。"),
      ("免費。", "無需註冊，完全免費。學習進度儲存在瀏覽器中。")],
 h_exp="源自英語漬け.com 的經驗",
 exp="多年來，英語漬け.com 透過詞彙測驗、語法、閱讀、AI 寫作與口語練習以及學校管理工具，幫助日本學習者學英語。學習設計基於超過1億次作答資料。aplus 把同樣的方法帶給你。",
 h_mis="我們的使命",
 mis="好的學習不應取決於你住在哪裡或能付多少錢。我們為每個國家、每種語言製作清楚的免費課程，讓任何人今天就能開始學習。",
 h_start="開始學習", start="開始學習 ›",
 h_op="運營方",
 op=[("名稱", "Aplus Inc.（えいぷら Aplus）"), ("國家", "日本"), ("主要服務", "英語漬け.com（eigo-duke.com）"), ("網站", "https://www.apu2.com/"),
     ("聯絡方式", _MF % ("tw", "聯絡表單") + "（任何語言皆可）。我們通常在幾天內回覆。"),
     ("社群", _LN % "日語 LINE 群組")],
 pp="隱私政策", corp="公司網站",
)
A["ko"] = dict(
 title="aplus 소개 | 한 사람 한 사람에게 맞춘 무료 학습",
 desc="aplus는 일본에서 만든 무료 학습 사이트입니다. 여러 언어로 된 일본어 사전과 영어 사전, JLPT·IELTS·TOEFL 강좌, {nc}개 나라와 지역의 {nk}개 교육과정에 맞춘 수학 학습지, 게임이 있습니다. 英語漬け.com의 해외판입니다.",
 h1="한 사람 한 사람에게 맞춘 무료 학습",
 lead="aplus는 일본에서 만든 무료 학습 사이트입니다. 일본어, 영어, 학교 수학 중에서 필요한 것을 고르세요. 내 언어로, 내 수준에 맞게, 내 시험이나 학년에 맞춰 배울 수 있습니다. 회원가입도 비용도 필요 없습니다.",
 stats=[("300만+", "英語漬け.com 연간 학습자"), ("1억+", "지금까지 푼 문제 수"), ("2024", "일본 e-Learning 대상 영어교육 특별부문상")],
 h_what="배울 수 있는 것",
 jd=("일본어 사전", "13개 언어로 설명한 {jw}단어(한국어 포함). JLPT N5~N1의 모든 단어와 애니메이션·만화 단어, 속어, 의성어·의태어, 속담, 비즈니스 일본어, 지명, 일본인 이름 등 자주 찾는 단어를 담았습니다. 단어마다 읽는 법, 로마자, 발음, 후리가나가 달린 예문, 짧은 퀴즈가 있습니다."),
 ed=("영어 사전", "12개 언어의 뜻(한국어 포함), 발음, 예문, 동의어가 있는 {ew}단어."),
 co=("강좌", "JLPT N5~N1 단어와 독해(베트남어·인도네시아어·중국어·한국어). IELTS·TOEFL 단어, 점수대별 동의어, 학술 독해(베트남어·중국어·한국어)."),
 mw=("수학 학습지", "{nc}개 나라와 지역의 {nk}개 교육과정에 맞춰 유치원부터 고등학교 마지막 학년까지, 각 나라의 언어로 만들었습니다:", "단원마다 짧은 설명, 연습 문제 100개, 정답이 있는 인쇄용 학습지가 있습니다."),
 gm=("게임", "단어타: 타자로 히라가나·가타카나·기초 일본어 단어를 익히는 게임입니다. 발음과 9개 언어의 뜻이 있습니다."),
 h_you="나에게 맞춰",
 you=[("내 언어로.", "설명은 가장 읽기 쉬운 언어로 씁니다."),
      ("내 목표에.", "모든 페이지가 실제 시험 수준이나 학년에 맞춰져 있어, 필요한 것만 공부할 수 있습니다."),
      ("내 속도로.", "스마트폰으로 하루 10분 정도. 틀린 문제는 외울 때까지 다시 나옵니다."),
      ("무료.", "회원가입도 비용도 필요 없습니다. 학습 기록은 브라우저에 저장됩니다.")],
 h_exp="英語漬け.com의 경험에서 탄생",
 exp="英語漬け.com은 오랫동안 단어 퀴즈, 문법, 독해, AI 쓰기·말하기 연습, 학교용 학습 관리로 일본 학습자의 영어 공부를 도왔습니다. 학습 설계는 1억 건이 넘는 답안 데이터를 바탕으로 합니다. aplus는 같은 방법을 여러분에게 전합니다.",
 h_mis="우리의 목표",
 mis="좋은 배움은 어디에 사는지, 얼마를 낼 수 있는지에 따라 달라져서는 안 됩니다. 나라마다, 언어마다 알기 쉬운 무료 수업을 만들어 누구나 오늘 바로 시작할 수 있게 합니다.",
 h_start="학습 시작하기", start="학습 시작하기 ›",
 h_op="운영자",
 op=[("이름", "Aplus Inc. (えいぷら Aplus)"), ("국가", "일본"), ("주요 서비스", "英語漬け.com (eigo-duke.com)"), ("웹사이트", "https://www.apu2.com/"),
     ("문의", _MF % ("ko", "문의 양식") + " (어떤 언어로든 가능). 보통 며칠 안에 답장합니다."),
     ("커뮤니티", _LN % "일본어 LINE 그룹")],
 pp="개인정보 처리방침", corp="회사 사이트",
)


# ------------------------------------------------------------------ 2026-11-26: スウェーデン語（sv）と、スウェーデン・ナイジェリアの算数
LANGS.append("sv")
NEW.append("sv")
HREFLANG["sv"] = "sv"
SEL.insert([k for k, _ in SEL].index("tr") + 1, ("sv", "Svenska"))
LOCALE["sv"] = "sv_SE"
MATH.insert([m[0] for m in MATH].index("ph") + 1, ("ng", "/worksheets/ng/maths/", "en", "Kindergarten – SSS 3 · NERDC curriculum"))
MATH.insert([m[0] for m in MATH].index("tr") + 1, ("se", "/worksheets/se/matematik/", "sv", "Förskoleklass – gymnasiet · Lgr22 och Gy25"))
SHORT["ng"] = "Kindergarten – SSS 3"
OWN["en"].append("ng")
OWN["sv"] = ["se"]
CC["sv"] = dict(zip([m[0] for m in MATH if m[0] not in ("ng", "se")],
                    "USA|Texas (USA)|Storbritannien|Kanada · Ontario|Kanada · British Columbia|Australien|Singapore|Indien|Sydafrika|Filippinerna|Tyskland|Schweiz|Frankrike|Italien|Spanien|Mexiko|Brasilien|Sydkorea|Kina|Taiwan|Indonesien|Turkiet".split("|")))
for _L, (_se, _ng) in {"en": ("Sweden", "Nigeria"), "de": ("Schweden", "Nigeria"), "fr": ("Suède", "Nigeria"), "it": ("Svezia", "Nigeria"),
                       "es": ("Suecia", "Nigeria"), "pt": ("Suécia", "Nigéria"), "tr": ("İsveç", "Nijerya"), "ja": ("スウェーデン", "ナイジェリア"),
                       "vi": ("Thụy Điển", "Nigeria"), "id": ("Swedia", "Nigeria"), "zh": ("瑞典", "尼日利亚"), "tw": ("瑞典", "奈及利亞"),
                       "ko": ("스웨덴", "나이지리아"), "sv": ("Sverige", "Nigeria")}.items():
    CC[_L]["se"], CC[_L]["ng"] = _se, _ng
assert all(set(CC[L]) == {m[0] for m in MATH} for L in LANGS)

# 教育課程の数と 国・地域の数（文言の {nk} {nc} {nk1} {nk2}）
NK = len(MATH)
NC = len({m[0].split("-")[0] for m in MATH})

T["sv"] = dict(
 title="aplus | Lär dig gratis: matematik, japanska och engelska",
 desc="Gratis arbetsblad i matematik enligt Lgr22 och Gy25 och {nk1} andra läroplaner, plus japanska (JLPT N5–N1) och engelska (IELTS, TOEFL). Ingen registrering.",
 h1="Lär dig gratis,<br><em>på ditt sätt.</em>",
 hp="Välj det du behöver: förklarat på ditt språk, anpassat till ditt prov eller din årskurs.",
 about="Om oss", lang="Språk",
 p_learn="Lär dig", p_prac="Öva", p_j="Japanska", p_e="Engelska", p_m="Matematik", p_my="Din årskurs",
 j_h="Lär dig japanska", j_lead="Ordförråd för JLPT N5–N1 och en ordbok med {jw} ord: uttal, ljud och exempelmeningar, förklarade på engelska.",
 j_dict="Japansk ordbok", j_dict_s="{jw} ord · på engelska", j_all="Alla 13 språk", j_all_s="Kurser och ordböcker",
 e_h="Lär dig engelska", e_lead="Ordförråd för IELTS och TOEFL och en ordbok med {ew} ord och betydelser på 12 språk.",
 e_dict="", e_dict_s="", e_all="Alla 12 språk", e_all_s="Kurser och ordböcker",
 m_h="Arbetsblad i matematik", m_sub="För ditt land och din årskurs",
 m_lead="Varje område följer läroplanen i ditt land: en kort genomgång, 100 övningsuppgifter och ett arbetsblad att skriva ut. Gratis hemma och i klassrummet.",
 m_own="På svenska", m_oth="Andra länder", mine="För dig",
 feats=[("Ditt språk", "Allt förklaras på ditt språk"), ("Ditt mål", "Ditt prov eller din årskurs"),
        ("Smart repetition", "Fel svar kommer tillbaka"), ("10 minuter om dagen", "Gratis, ingen registrering")],
 faq_h="Vanliga frågor",
 faq=[("Är aplus gratis?", "Ja. Alla genomgångar, övningar, ljud och arbetsblad är gratis. Du behöver inte registrera dig."),
      ("Vad kan jag lära mig?", "Matematik enligt läroplanen i ditt land, japanska för JLPT N5–N1 och engelska för IELTS och TOEFL. Den japanska ordboken har {jw} ord på 13 språk och den engelska ordboken {ew} ord på 12 språk."),
      ("Följer arbetsbladen min skolas läroplan?", "Ja. Varje område följer en officiell läroplan: i Sverige Lgr22 för förskoleklass och årskurs 1–9 och Gy25 för gymnasiet (Matematik nivå 1c–5). Varje område har en kort genomgång, 100 övningsuppgifter och ett arbetsblad med facit."),
      ("Hur länge ska jag öva varje dag?", "Ungefär 10 minuter. Uppgifter du svarar fel på kommer tillbaka tills du kan dem."),
      ("Vem driver aplus?", "Aplus Inc. i Japan, teamet bakom 英語漬け.com, som över 3 miljoner elever använder varje år.")],
 dc_k="Gratis gemenskap", dc_h="Fråga om japanska på Discord", dc_p="Har du fastnat på ett ord, en grammatikregel eller en replik i en anime? Fråga elever från hela världen. Du kan skriva på vilket språk som helst.", dc_b="Gå med på Discord",
 ln_k="Bara på aplus", ln_h="Prata japanska med japaner", ln_p="Vår LINE-grupp är på japanska. Skriv på japanska, så svarar japaner dig. Korta meningar räcker.", ln_b="Gå med på LINE",
 more="Nya ord och arbetsblad läggs till varje månad.",
 f_j="Japanska", f_e="Engelska", f_g="Spel", f_m="Arbetsblad i matematik", f_a="Om oss", f_p="Integritet", f_c="Kontakt",
 ld_list="Det här kan du lära dig på aplus", ld_j="Japansk ordbok på 13 språk", ld_e="Engelsk ordbok på 12 språk", ld_m="Arbetsblad i matematik",
)
A["sv"] = dict(
 title="Om aplus | Gratis lärande anpassat för varje elev",
 desc="aplus är en gratis webbplats för lärande från Japan: arbetsblad i matematik för {nk} läroplaner i {nc} länder och regioner, japanska och engelska ordböcker, kurser för JLPT, IELTS och TOEFL samt spel. Den internationella versionen av 英語漬け.com.",
 h1="Gratis lärande, anpassat för varje elev",
 lead="aplus är en gratis webbplats för lärande från Japan. Du väljer det du behöver: skolmatematik, japanska eller engelska. Du lär dig på ditt språk, på din nivå, för ditt prov eller din årskurs. Ingen registrering, inga avgifter.",
 stats=[("3 milj.+", "elever per år på 英語漬け.com"), ("100 milj.+", "besvarade frågor"), ("2024", "Japan e-Learning Award, specialpris för engelskundervisning")],
 h_what="Det här kan du lära dig",
 jd=("Japansk ordbok", "{jw} ord förklarade på 13 språk. Alla ord för JLPT N5–N1 och ord som många slår upp: ord från anime och manga, slang, ljudhärmande ord, ordspråk, affärsjapanska, ortnamn och japanska namn. Varje ord har uttal, romaji, ljud, exempelmeningar med furigana och ett litet test."),
 ed=("Engelsk ordbok", "{ew} ord med betydelser på 12 språk, uttal, exempelmeningar och synonymer."),
 co=("Kurser", "Ordförråd och läsning för JLPT N5–N1 på vietnamesiska, indonesiska, kinesiska och koreanska. Ordförråd, synonymer och akademisk läsning för IELTS och TOEFL på vietnamesiska, kinesiska och koreanska."),
 mw=("Arbetsblad i matematik", "för {nk} läroplaner i {nc} länder och regioner, från förskolan till skolans sista år, på respektive lands språk:", "Varje område har en kort genomgång, 100 övningsuppgifter och ett arbetsblad med facit att skriva ut."),
 gm=("Spel", "Tangoda, ett skrivspel för hiragana, katakana och grundläggande japanska ord, med ljud och betydelser på 9 språk."),
 h_you="Gjort för dig",
 you=[("Ditt språk.", "Förklaringarna är skrivna på det språk du läser bäst."),
      ("Ditt mål.", "Varje sida motsvarar en riktig provnivå eller en riktig årskurs, så du övar bara det du behöver."),
      ("Ditt tempo.", "Ungefär 10 minuter om dagen i mobilen. Frågor du svarar fel på kommer tillbaka tills du kan dem."),
      ("Gratis.", "Ingen registrering, inga avgifter. Dina framsteg sparas i din webbläsare.")],
 h_exp="Byggt på erfarenheten från 英語漬け.com",
 exp="英語漬け.com har hjälpt elever i Japan i många år med ordförrådstester, grammatik, läsning, skriv- och talövningar med AI och verktyg för skolor. Metoden bygger på över 100 miljoner besvarade frågor. aplus ger dig samma metod.",
 h_mis="Vårt uppdrag",
 mis="Bra lärande ska inte bero på var du bor eller vad du har råd med. Vi gör gratis, tydliga lektioner för varje land och varje språk, så att alla kan börja i dag.",
 h_start="Börja lära dig", start="Börja ›",
 h_op="Utgivare",
 op=[("Namn", "Aplus Inc. (えいぷら Aplus)"), ("Land", "Japan"), ("Huvudtjänst", "英語漬け.com (eigo-duke.com)"), ("Webbplats", "https://www.apu2.com/"),
     ("Kontakt", "<a href=\"/mailform/\">Kontaktformulär</a> (på vilket språk som helst). Vi svarar oftast inom några dagar."),
     ("Gemenskap", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japansk LINE-grupp</a>")],
 pp="Integritetspolicy", corp="Företagets webbplats",
)

# ------------------------------------------------------------------ トップの 文言（ja vi id zh tw ko。以前は手作りの別ファイル）
# j_c・e_c はその言語の講座（/japanese/vi/ など）、e_more は英語のセクションの前に足すリンク
T["ja"].update(
 title="aplus | 無料で学べる：英語・算数・数学・日本語",
 desc="英語（英語漬け.com・IELTS・TOEFL）と、{nc}の国と地域・{nk}の教育課程に合わせた算数・数学プリント、13言語の日本語辞書。すべて無料、会員登録なし。",
 h1="無料で学ぶ、<br><em>あなたに合わせて。</em>",
 hp="必要なものを選んでください。あなたの言葉で、試験や学年に合わせて学べます。",
 p_learn="学ぶ", p_prac="練習", p_j="日本語", p_e="英語", p_m="算数・数学", p_my="世界の教育課程",
 j_h="日本語を学ぶ人へ", j_lead="日本語を学ぶ海外の人のための {jw} 語の辞書と JLPT N5〜N1 の講座。説明は13言語です。外国の友だちや生徒に紹介してください。",
 j_dict="日本語辞書", j_dict_s="{jw}語 · 13言語", j_all="13言語のすべて", j_all_s="講座と辞書",
 e_h="英語を学ぶ", e_lead="日本の学習者向けの 英語漬け.com（英検・TOEIC・文法・長文）と、{ew}語の英語辞書・IELTS・TOEFL の講座。",
 e_more=[("https://www.eigo-duke.com/", "英語漬け.com", "英検・TOEIC・文法・長文読解")],
 e_dict="", e_dict_s="", e_all="12言語のすべて", e_all_s="講座と辞書",
 m_h="算数・数学プリント", m_sub="世界の国と学年に合わせて",
 m_lead="どの単元も、その国の教育課程に合わせた短いレッスン、100問の練習問題、印刷用プリントがあります。帰国子女・インターナショナルスクールの子どもや、海外の算数に興味がある人に。無料です。",
 m_own="", m_oth="国を選ぶ", mine="あなたへ",
 feats=[("あなたの言葉で", "わかりやすい説明"), ("あなたの目標に", "試験や学年に合わせて"),
        ("かしこい復習", "間違えた問題がまた出る"), ("1日10分", "無料・登録なし")],
 faq_h="よくある質問",
 faq=[("aplus は無料ですか？", "はい。レッスン、クイズ、音声、印刷用プリントはすべて無料です。会員登録もいりません。"),
      ("何が学べますか？", "英語（日本の学習者は 英語漬け.com、ほかの国の人は IELTS・TOEFL）、海外の人のための日本語（JLPT N5〜N1）、世界の算数・数学です。日本語辞書は13言語で{jw}語、英語辞書は12言語で{ew}語です。"),
      ("算数・数学プリントは日本の学校の内容ですか？", "いいえ。アメリカの Common Core、イギリスの National Curriculum など、{nc}の国と地域・{nk}の教育課程に合わせています。それぞれの国の言葉で書かれているので、英語で算数を学びたい子どもや、インターナショナルスクールの子どもにも使えます。"),
      ("1日にどれくらい学べばいいですか？", "10分ほどです。間違えた問題は、覚えるまでくり返し出ます。"),
      ("aplus はだれが作っていますか？", "日本の Aplus Inc. です。年間300万人以上が使う 英語漬け.com を作っているチームです。")],
 dc_k="無料コミュニティ", dc_h="Discord で日本語の質問に答える", dc_p="世界の日本語学習者が、単語や文法、アニメのせりふについて質問しています。どの言語でも書きこめます。", dc_b="Discord に参加",
 ln_k="aplus だけ", ln_h="日本語を学ぶ人と話そう", ln_p="LINE グループでは、世界の日本語学習者が日本語で書きこみます。日本人のあなたが返事をすると、とても喜ばれます。", ln_b="LINE に参加",
 more="毎月、新しい単語とプリントを追加しています。",
 ld_list="aplus で学べること", ld_j="13言語の日本語辞書", ld_e="英語漬け.com と英語辞書", ld_m="算数・数学プリント",
 order="emj",
)
T["vi"].update(
 title="aplus | Học miễn phí: tiếng Nhật, tiếng Anh và toán",
 desc="Học tiếng Nhật (JLPT N5–N1) và tiếng Anh (IELTS, TOEFL) bằng tiếng Việt, với từ điển và khóa học miễn phí, cùng bài tập toán theo {nk} chương trình của {nc} quốc gia và vùng lãnh thổ. Không cần đăng ký.",
 h1="Học miễn phí,<br><em>dành riêng cho bạn.</em>",
 hp="Chọn điều bạn cần: giải thích bằng tiếng Việt, đúng với kỳ thi hoặc lớp học của bạn.",
 p_learn="Học", p_prac="Luyện tập", p_j="Tiếng Nhật", p_e="Tiếng Anh", p_m="Toán", p_my="Theo chương trình",
 j_h="Học tiếng Nhật", j_lead="Từ vựng và đọc hiểu JLPT N5–N1 bằng tiếng Việt, cùng từ điển {jw} từ có cách đọc, âm thanh và câu ví dụ.",
 j_c="Khóa học JLPT", j_c_s="N5–N1 · bằng tiếng Việt",
 j_dict="Từ điển tiếng Nhật", j_dict_s="{jw} từ · tiếng Việt", j_all="Cả 13 ngôn ngữ", j_all_s="Khóa học và từ điển",
 e_h="Học tiếng Anh", e_lead="Từ vựng, từ đồng nghĩa và đọc hiểu IELTS, TOEFL bằng tiếng Việt, cùng từ điển {ew} từ.",
 e_c="Khóa học IELTS · TOEFL", e_c_s="Từ vựng và đọc hiểu",
 e_dict="Từ điển tiếng Anh", e_dict_s="{ew} từ · tiếng Việt", e_all="Cả 12 ngôn ngữ", e_all_s="Khóa học và từ điển",
 m_h="Bài tập toán", m_sub="Theo quốc gia và lớp học",
 m_lead="Mỗi bài theo chương trình chính thức của một quốc gia: bài học ngắn, 100 câu luyện tập và phiếu bài tập để in. Phù hợp cho học sinh trường quốc tế. Miễn phí.",
 m_own="", m_oth="Chọn quốc gia", mine="Dành cho bạn",
 feats=[("Ngôn ngữ của bạn", "Giải thích bằng tiếng Việt"), ("Mục tiêu của bạn", "Kỳ thi hoặc lớp học"),
        ("Ôn tập thông minh", "Câu sai sẽ được hỏi lại"), ("10 phút mỗi ngày", "Miễn phí, không cần đăng ký")],
 faq_h="Câu hỏi thường gặp",
 faq=[("aplus có miễn phí không?", "Có. Tất cả bài học, bài kiểm tra, âm thanh và phiếu bài tập đều miễn phí. Không cần đăng ký."),
      ("Tôi có thể học gì?", "Tiếng Nhật cho JLPT N5–N1 và tiếng Anh cho IELTS, TOEFL, giải thích bằng tiếng Việt. Từ điển tiếng Nhật có {jw} từ và từ điển tiếng Anh có {ew} từ. Ngoài ra còn có bài tập toán theo chương trình của {nc} quốc gia và vùng lãnh thổ."),
      ("Có chương trình toán của Việt Nam không?", "Hiện chưa có. Bài tập toán theo các chương trình như Common Core (Hoa Kỳ), Singapore và Anh, phù hợp cho học sinh trường quốc tế hoặc muốn học toán bằng tiếng Anh."),
      ("Mỗi ngày nên học bao lâu?", "Khoảng 10 phút. Những câu bạn làm sai sẽ được hỏi lại cho đến khi bạn nhớ."),
      ("Ai làm aplus?", "Aplus Inc. ở Nhật Bản, đội ngũ làm ra 英語漬け.com, được hơn 3 triệu người dùng mỗi năm.")],
 dc_k="Cộng đồng miễn phí", dc_h="Hỏi về tiếng Nhật trên Discord", dc_p="Bạn gặp khó với một từ, một điểm ngữ pháp hay một câu trong anime? Hãy hỏi người học khắp thế giới. Bạn có thể viết bằng bất kỳ ngôn ngữ nào.", dc_b="Tham gia Discord",
 ln_k="Chỉ có ở aplus", ln_h="Nói tiếng Nhật với người Nhật", ln_p="Nhóm LINE của chúng tôi dùng tiếng Nhật. Bạn viết bằng tiếng Nhật, người Nhật sẽ trả lời. Câu ngắn cũng được.", ln_b="Tham gia LINE",
 more="Mỗi tháng đều có thêm từ mới và phiếu bài tập.",
 ld_list="Những gì bạn có thể học trên aplus", ld_j="Từ điển tiếng Nhật và khóa học JLPT bằng tiếng Việt", ld_e="Từ điển tiếng Anh và khóa học IELTS, TOEFL bằng tiếng Việt", ld_m="Bài tập toán",
 order="jem",
)
T["id"].update(
 title="aplus | Belajar gratis: matematika, bahasa Jepang dan bahasa Inggris",
 desc="Latihan soal matematika sesuai Kurikulum Merdeka dan {nk1} kurikulum lain, serta bahasa Jepang (JLPT N5–N1) dan bahasa Inggris dengan kamus dalam bahasa Indonesia. Gratis, tanpa daftar.",
 h1="Belajar gratis,<br><em>sesuai kebutuhanmu.</em>",
 hp="Pilih yang kamu butuhkan: dijelaskan dalam bahasa Indonesia, sesuai ujian atau kelasmu.",
 p_learn="Belajar", p_prac="Latihan", p_j="Bahasa Jepang", p_e="Bahasa Inggris", p_m="Matematika", p_my="Kelasmu",
 j_h="Belajar bahasa Jepang", j_lead="Kosakata dan membaca JLPT N5–N1 dalam bahasa Indonesia, serta kamus {jw} kata dengan cara baca, suara dan contoh kalimat.",
 j_c="Kursus JLPT", j_c_s="N5–N1 · bahasa Indonesia",
 j_dict="Kamus bahasa Jepang", j_dict_s="{jw} kata · bahasa Indonesia", j_all="Semua 13 bahasa", j_all_s="Kursus dan kamus",
 e_h="Belajar bahasa Inggris", e_lead="Kamus {ew} kata dengan arti dalam bahasa Indonesia, pengucapan dan contoh kalimat, untuk IELTS dan TOEFL.",
 e_dict="Kamus bahasa Inggris", e_dict_s="{ew} kata · bahasa Indonesia", e_all="Semua 12 bahasa", e_all_s="Kursus dan kamus",
 m_h="Lembar kerja matematika", m_sub="Untuk negaramu dan kelasmu",
 m_lead="Setiap materi mengikuti kurikulum negaramu: penjelasan singkat, 100 soal latihan dan lembar kerja untuk dicetak. Gratis untuk di rumah dan di kelas.",
 m_own="Dalam bahasa Indonesia", m_oth="Negara lain", mine="Untukmu",
 feats=[("Bahasamu", "Semua dijelaskan dalam bahasamu"), ("Tujuanmu", "Ujian atau kelasmu"),
        ("Ulangan pintar", "Soal yang salah muncul lagi"), ("10 menit sehari", "Gratis, tanpa daftar")],
 faq_h="Pertanyaan umum",
 faq=[("Apakah aplus gratis?", "Ya. Semua penjelasan, latihan, suara dan lembar kerja gratis. Tidak perlu mendaftar."),
      ("Apa yang bisa saya pelajari?", "Matematika sesuai kurikulum negaramu, bahasa Jepang untuk JLPT N5–N1 dan bahasa Inggris untuk IELTS dan TOEFL. Kamus bahasa Jepang berisi {jw} kata dalam 13 bahasa, dan kamus bahasa Inggris {ew} kata dalam 12 bahasa."),
      ("Apakah lembar kerjanya sesuai kurikulum sekolah saya?", "Ya. Untuk Indonesia, setiap materi mengikuti Capaian Pembelajaran Kurikulum Merdeka, dari TK sampai Kelas 12. Setiap materi punya penjelasan singkat, 100 soal latihan dan lembar kerja dengan kunci jawaban."),
      ("Berapa lama saya harus belajar setiap hari?", "Sekitar 10 menit. Soal yang kamu jawab salah akan muncul lagi sampai kamu ingat."),
      ("Siapa yang membuat aplus?", "Aplus Inc. di Jepang, tim di balik 英語漬け.com yang dipakai lebih dari 3 juta orang setiap tahun.")],
 dc_k="Komunitas gratis", dc_h="Tanya bahasa Jepang di Discord", dc_p="Bingung dengan kata, tata bahasa atau kalimat dari anime? Tanyakan ke pelajar dari seluruh dunia. Kamu boleh menulis dalam bahasa apa pun.", dc_b="Gabung di Discord",
 ln_k="Hanya di aplus", ln_h="Bicara bahasa Jepang dengan orang Jepang", ln_p="Grup LINE kami memakai bahasa Jepang. Tulis dalam bahasa Jepang, orang Jepang akan membalas. Kalimat pendek juga boleh.", ln_b="Gabung di LINE",
 more="Setiap bulan ada kata dan lembar kerja baru.",
 ld_list="Yang bisa kamu pelajari di aplus", ld_j="Kamus bahasa Jepang dan kursus JLPT", ld_e="Kamus bahasa Inggris", ld_m="Lembar kerja matematika",
)
T["zh"].update(
 title="aplus | 免费学习：数学、日语和英语",
 desc="符合《义务教育数学课程标准》等{nk}套课程的免费数学练习，以及用中文学习日语（JLPT N5–N1）和英语（IELTS、TOEFL）的词典与课程。无需注册。",
 h1="免费学习，<br><em>为你量身定做。</em>",
 hp="选择你需要的内容：用中文讲解，符合你的考试或年级。",
 p_learn="学习", p_prac="练习", p_j="日语", p_e="英语", p_m="数学", p_my="你的年级",
 j_h="学日语", j_lead="用中文学习 JLPT N5–N1 的词汇和阅读，还有 {jw} 词的词典，附读音、音频和例句。",
 j_c="JLPT 课程", j_c_s="N5–N1 · 中文讲解",
 j_dict="日语词典", j_dict_s="{jw}词 · 中文", j_all="全部 13 种语言", j_all_s="课程和词典",
 e_h="学英语", e_lead="用中文学习 IELTS、TOEFL 的词汇、同义词和阅读，还有 {ew} 词的英语词典。",
 e_c="IELTS · TOEFL 课程", e_c_s="词汇和阅读",
 e_dict="英语词典", e_dict_s="{ew}词 · 中文", e_all="全部 12 种语言", e_all_s="课程和词典",
 m_h="数学练习", m_sub="按国家和年级",
 m_lead="每个单元都符合该国的课程标准：简短讲解、100 道练习题和可打印的练习纸。在家和课堂都可以免费使用。",
 m_own="中文", m_oth="其他国家", mine="为你推荐",
 feats=[("你的语言", "用中文讲解"), ("你的目标", "你的考试或年级"),
        ("聪明复习", "做错的题会再出现"), ("每天 10 分钟", "免费，无需注册")],
 faq_h="常见问题",
 faq=[("aplus 是免费的吗？", "是的。所有讲解、练习、音频和练习纸都免费，不需要注册。"),
      ("可以学什么？", "符合课程标准的数学，以及用中文学习的日语（JLPT N5–N1）和英语（IELTS、TOEFL）。日语词典有 13 种语言、{jw}词，英语词典有 12 种语言、{ew}词。"),
      ("数学练习符合我们学校的课程吗？", "是的。中国的单元符合《义务教育数学课程标准（2022年版）》和普通高中数学课程标准，从幼儿园大班到高中。每个单元都有简短讲解、100 道练习题和附答案的练习纸。"),
      ("每天学多久比较好？", "大约 10 分钟。做错的题会一再出现，直到你记住为止。"),
      ("aplus 是谁做的？", "日本的 Aplus Inc.，也就是每年有 300 多万人使用的 英語漬け.com 的团队。")],
 dc_k="免费社区", dc_h="在 Discord 上问日语问题", dc_p="单词、语法或动漫台词看不懂？向世界各地的学习者提问。用任何语言都可以。", dc_b="加入 Discord",
 ln_k="aplus 独有", ln_h="和日本人用日语聊天", ln_p="我们的 LINE 群用日语交流。你用日语写，日本人会回复你。短句也可以。", ln_b="加入 LINE",
 more="每个月都会增加新的词汇和练习。",
 ld_list="在 aplus 可以学什么", ld_j="日语词典和 JLPT 课程（中文）", ld_e="英语词典和 IELTS、TOEFL 课程（中文）", ld_m="数学练习",
)
T["tw"].update(
 title="aplus | 免費學習：數學、日語和英語",
 desc="符合 108課綱等{nk}套課程的免費數學練習，以及用中文學習英語（IELTS、TOEFL）的課程和日語詞典。不需要註冊。",
 h1="免費學習，<br><em>為你量身打造。</em>",
 hp="選擇你需要的內容：用中文講解，符合你的考試或年級。",
 p_learn="學習", p_prac="練習", p_j="日語", p_e="英語", p_m="數學", p_my="你的年級",
 j_h="學日語", j_lead="JLPT N5–N1 的單字，以及 {jw} 個詞的日語詞典，附讀音、音訊和例句，用中文說明。",
 j_dict="日語詞典", j_dict_s="{jw}個詞 · 中文", j_all="全部 13 種語言", j_all_s="課程和詞典",
 e_h="學英語", e_lead="用中文學習 IELTS、TOEFL 的單字、同義詞和閱讀，還有 {ew} 個詞的英語詞典。",
 e_c="IELTS · TOEFL 課程", e_c_s="單字和閱讀",
 e_dict="英語詞典", e_dict_s="{ew}個詞 · 中文", e_all="全部 12 種語言", e_all_s="課程和詞典",
 m_h="數學練習", m_sub="依國家和年級",
 m_lead="每個單元都符合該國的課綱：簡短講解、100 題練習和可列印的學習單。在家和課堂都能免費使用。",
 m_own="中文", m_oth="其他國家", mine="為你推薦",
 feats=[("你的語言", "用中文講解"), ("你的目標", "你的考試或年級"),
        ("聰明複習", "答錯的題會再出現"), ("每天 10 分鐘", "免費，不需註冊")],
 faq_h="常見問題",
 faq=[("aplus 是免費的嗎？", "是的。所有講解、練習、音訊和學習單都免費，不需要註冊。"),
      ("可以學什麼？", "符合課綱的數學，以及用中文學習的英語（IELTS、TOEFL）和日語。日語詞典有 13 種語言、{jw} 個詞，英語詞典有 12 種語言、{ew} 個詞。"),
      ("數學練習符合學校的課綱嗎？", "是的。台灣的單元符合十二年國教課綱（108課綱），從國小一年級到國中九年級。每個單元都有簡短講解、100 題練習和附解答的學習單。"),
      ("每天學多久比較好？", "大約 10 分鐘。答錯的題會一再出現，直到你記住為止。"),
      ("aplus 是誰做的？", "日本的 Aplus Inc.，也就是每年有 300 多萬人使用的 英語漬け.com 的團隊。")],
 dc_k="免費社群", dc_h="在 Discord 上問日語問題", dc_p="單字、文法或動漫台詞看不懂？向世界各地的學習者發問。用任何語言都可以。", dc_b="加入 Discord",
 ln_k="aplus 獨有", ln_h="和日本人用日語聊天", ln_p="我們的 LINE 群組用日語交流。你用日語寫，日本人會回覆你。短句也可以。", ln_b="加入 LINE",
 more="每個月都會增加新的單字和練習。",
 ld_list="在 aplus 可以學什麼", ld_j="日語詞典", ld_e="英語詞典和 IELTS、TOEFL 課程（中文）", ld_m="數學練習",
)
T["ko"].update(
 title="aplus | 무료로 배우기: 수학, 일본어, 영어",
 desc="2022 개정 교육과정 등 {nk}개 교육과정에 맞춘 무료 수학 학습지, 그리고 한국어로 배우는 일본어(JLPT N5–N1)와 영어(IELTS, TOEFL) 사전과 강좌. 회원 가입이 필요 없습니다.",
 h1="무료로 배우기,<br><em>나에게 맞게.</em>",
 hp="필요한 것을 고르세요. 한국어로 설명하고, 시험이나 학년에 맞춰 배울 수 있습니다.",
 p_learn="배우기", p_prac="연습", p_j="일본어", p_e="영어", p_m="수학", p_my="나의 학년",
 j_h="일본어 배우기", j_lead="한국어로 배우는 JLPT N5–N1 단어와 독해, 그리고 읽는 법·음성·예문이 있는 {jw}개 단어의 사전.",
 j_c="JLPT 강좌", j_c_s="N5–N1 · 한국어",
 j_dict="일본어 사전", j_dict_s="{jw}개 단어 · 한국어", j_all="13개 언어 전체", j_all_s="강좌와 사전",
 e_h="영어 배우기", e_lead="한국어로 배우는 IELTS, TOEFL 단어, 유의어, 독해, 그리고 {ew}개 단어의 영어 사전.",
 e_c="IELTS · TOEFL 강좌", e_c_s="단어와 독해",
 e_dict="영어 사전", e_dict_s="{ew}개 단어 · 한국어", e_all="12개 언어 전체", e_all_s="강좌와 사전",
 m_h="수학 학습지", m_sub="나라와 학년에 맞춰",
 m_lead="모든 단원이 그 나라의 교육과정을 따릅니다. 짧은 설명, 100문제의 연습, 인쇄용 학습지가 있습니다. 집과 교실에서 무료로 쓸 수 있습니다.",
 m_own="한국어", m_oth="다른 나라", mine="추천",
 feats=[("나의 언어", "한국어로 설명"), ("나의 목표", "시험이나 학년에 맞춰"),
        ("똑똑한 복습", "틀린 문제가 다시 나옴"), ("하루 10분", "무료, 가입 없음")],
 faq_h="자주 묻는 질문",
 faq=[("aplus는 무료인가요?", "네. 모든 설명, 퀴즈, 음성, 학습지가 무료입니다. 회원 가입도 필요 없습니다."),
      ("무엇을 배울 수 있나요?", "교육과정에 맞춘 수학, 한국어로 배우는 일본어(JLPT N5–N1)와 영어(IELTS, TOEFL)입니다. 일본어 사전은 13개 언어로 {jw}개, 영어 사전은 12개 언어로 {ew}개 단어가 있습니다."),
      ("수학 학습지는 우리 학교 교육과정에 맞나요?", "네. 한국 단원은 2022 개정 교육과정에 맞추었고, 유치원부터 고등학교까지 있습니다. 단원마다 짧은 설명, 100문제의 연습, 정답이 있는 학습지가 있습니다."),
      ("하루에 얼마나 공부하면 되나요?", "10분 정도면 됩니다. 틀린 문제는 외울 때까지 다시 나옵니다."),
      ("aplus는 누가 만드나요?", "일본의 Aplus Inc.입니다. 해마다 300만 명 넘게 쓰는 英語漬け.com을 만드는 팀입니다.")],
 dc_k="무료 커뮤니티", dc_h="Discord에서 일본어 질문하기", dc_p="단어, 문법, 애니메이션 대사가 어렵나요? 세계의 학습자에게 물어보세요. 어떤 언어로 써도 됩니다.", dc_b="Discord 참여",
 ln_k="aplus에서만", ln_h="일본 사람과 일본어로 이야기하기", ln_p="LINE 그룹은 일본어로 이야기합니다. 일본어로 쓰면 일본 사람이 답해 줍니다. 짧은 문장도 괜찮습니다.", ln_b="LINE 참여",
 more="매달 새 단어와 학습지가 추가됩니다.",
 ld_list="aplus에서 배울 수 있는 것", ld_j="일본어 사전과 JLPT 강좌(한국어)", ld_e="영어 사전과 IELTS, TOEFL 강좌(한국어)", ld_m="수학 학습지",
)

# ------------------------------------------------------------------ 各言語のトップは その言語の内容だけ（2026-11-28）
# 算数の国がない vi は 算数の話を出さない
T["vi"]["desc"] = "Học tiếng Nhật (JLPT N5–N1) và tiếng Anh (IELTS, TOEFL) bằng tiếng Việt, với từ điển và khóa học miễn phí. Không cần đăng ký."
T["vi"]["faq"] = [T["vi"]["faq"][0],
                  ("Tôi có thể học gì?", "Tiếng Nhật cho JLPT N5–N1 và tiếng Anh cho IELTS, TOEFL, giải thích bằng tiếng Việt. Từ điển tiếng Nhật có {jw} từ và từ điển tiếng Anh có {ew} từ."),
                  T["vi"]["faq"][3], T["vi"]["faq"][4]]

# 日本語のトップは 英語漬け.com の教科の一覧
ED = "https://www.eigo-duke.com"
JA_SUBJ = [("英語", "英検・TOEIC・文法・長文", ED + "/"), ("算数", "小学1〜6年", ED + "/sansu/"),
           ("数学", "中学・高校（数学I〜III・A〜C）", ED + "/sugaku/"), ("理科", "小学・中学・高校", ED + "/rika/"),
           ("社会", "地理・歴史・公民", ED + "/shakai/"), ("国語", "小学1年〜高校", ED + "/kokugo/"),
           ("古文", "古文単語・文法", ED + "/exam/koten/"), ("世界史", "高校・大学入試", ED + "/exam/worldhistory/"),
           ("情報", "高校 情報I・共通テスト", ED + "/joho/"), ("保健", "小学・中学・高校", ED + "/hoken-taiiku/hoken/"),
           ("体育", "中学・高校", ED + "/hoken-taiiku/taiiku/"), ("家庭", "家庭科", ED + "/katei/"),
           ("韓国語", "入門〜上級", ED + "/kankokugo/")]
JA_ALL = [("すべての教科", "教科・学年の一覧", ED + "/subjectindex.html"), ("プリント一覧", "全教科の印刷用プリント", ED + "/printindex.html")]
T["ja"].update(
 title="aplus | 無料で学べる：英語・算数・数学・理科・社会・国語",
 desc="英語（英検・TOEIC・文法）、算数、数学、理科、社会、国語、古文、情報などを、英語漬け.com で無料・会員登録なしで学べます。",
 h1="無料で学ぶ、<br><em>すべての教科を。</em>",
 hp="英語から算数・数学・理科・社会・国語まで。学年に合わせたレッスン、問題、印刷用プリントがそろっています。",
 s_h="教科を選ぶ", s_lead="どの教科も無料・会員登録なしで使えます。日本の学習者向けのサイト「英語漬け.com」で学べます。",
 faq=[("aplus は無料ですか？", "はい。レッスン、問題、音声、印刷用プリントはすべて無料です。会員登録もいりません。"),
      ("何が学べますか？", "英語（英検・TOEIC・文法・長文）、算数、数学、理科、社会、国語、古文、世界史、情報、保健、体育、家庭、韓国語です。日本の学習者向けの 英語漬け.com で学べます。"),
      ("1日にどれくらい学べばいいですか？", "10分ほどです。間違えた問題は、覚えるまでくり返し出ます。"),
      ("aplus はだれが作っていますか？", "日本の Aplus Inc. です。年間300万人以上が使う 英語漬け.com を作っているチームです。")],
 ld_list="aplus（英語漬け.com）で学べる教科",
)


# ------------------------------------------------------------------ 2026-11-30: オランダ語・ポーランド語・タイ語（nl pl th）と、
# ベトナム・オランダ・ベルギー（2 つ）・ポーランド・アルゼンチン・タイの算数
for _L, _n in (("nl", "Nederlands"), ("pl", "Polski"), ("th", "ไทย")):
    LANGS.append(_L)
    NEW.append(_L)
    HREFLANG[_L] = _L
    SEL.insert([k for k, _ in SEL].index("us"), (_L, _n))
LOCALE.update({"nl": "nl_NL", "pl": "pl_PL", "th": "th_TH"})
DICT_J.add("th")   # 日本語辞書（/japanese/th/word/）はタイ語がある


def _ins(after, row):
    MATH.insert([m[0] for m in MATH].index(after) + 1, row)


_ins("fr", ("be-fr", "/worksheets/be-fr/maths/", "fr", "1re primaire – 5e secondaire · référentiels du tronc commun"))
_ins("mx", ("ar", "/worksheets/ar/matematica/", "es", "1.er grado – 6.º año · NAP"))
_ins("se", ("nl", "/worksheets/nl/rekenen/", "nl", "Groep 1–2 – wiskunde B · kerndoelen (SLO)"))
_ins("nl", ("be-vl", "/worksheets/be-vl/wiskunde/", "nl", "3de kleuterklas – 3de jaar secundair · minimumdoelen"))
_ins("be-vl", ("pl", "/worksheets/pl/matematyka/", "pl", "Klasa 1 – liceum, klasa 4 · podstawa programowa"))
_ins("id", ("th", "/worksheets/th/math/", "th", "ป.1 – ม.6 · หลักสูตรแกนกลางฯ 2551"))
_ins("th", ("vn", "/worksheets/vn/toan/", "vi", "Lớp 1 – Lớp 12 · Chương trình GDPT 2018"))
OWN.update({"vi": ["vn"], "fr": ["fr", "be-fr"], "es": ["es", "mx", "ar"], "nl": ["nl", "be-vl"], "pl": ["pl"], "th": ["th"]})

_NEWC = ["vn", "nl", "be-vl", "be-fr", "pl", "ar", "th"]
for _L, _v in {
 "en": "Vietnam|Netherlands|Belgium · Flanders|Belgium · Wallonia-Brussels|Poland|Argentina|Thailand",
 "de": "Vietnam|Niederlande|Belgien · Flandern|Belgien · Wallonie-Brüssel|Polen|Argentinien|Thailand",
 "fr": "Viêt Nam|Pays-Bas|Belgique · Flandre|Belgique · Fédération Wallonie-Bruxelles|Pologne|Argentine|Thaïlande",
 "it": "Vietnam|Paesi Bassi|Belgio · Fiandre|Belgio · Vallonia-Bruxelles|Polonia|Argentina|Thailandia",
 "es": "Vietnam|Países Bajos|Bélgica · Flandes|Bélgica · Valonia-Bruselas|Polonia|Argentina|Tailandia",
 "pt": "Vietnã|Países Baixos|Bélgica · Flandres|Bélgica · Valônia-Bruxelas|Polônia|Argentina|Tailândia",
 "tr": "Vietnam|Hollanda|Belçika · Flandre|Belçika · Valonya-Brüksel|Polonya|Arjantin|Tayland",
 "ja": "ベトナム|オランダ|ベルギー・フランデレン|ベルギー・ワロン＝ブリュッセル|ポーランド|アルゼンチン|タイ",
 "vi": "Việt Nam|Hà Lan|Bỉ · Flanders|Bỉ · Wallonie-Bruxelles|Ba Lan|Argentina|Thái Lan",
 "id": "Vietnam|Belanda|Belgia · Flandria|Belgia · Wallonia-Brussel|Polandia|Argentina|Thailand",
 "zh": "越南|荷兰|比利时·弗拉芒|比利时·瓦隆-布鲁塞尔|波兰|阿根廷|泰国",
 "tw": "越南|荷蘭|比利時・法蘭德斯|比利時・瓦隆-布魯塞爾|波蘭|阿根廷|泰國",
 "ko": "베트남|네덜란드|벨기에 · 플랑드르|벨기에 · 왈롱-브뤼셀|폴란드|아르헨티나|태국",
 "sv": "Vietnam|Nederländerna|Belgien · Flandern|Belgien · Vallonien-Bryssel|Polen|Argentina|Thailand"}.items():
    CC[_L].update(zip(_NEWC, _v.split("|")))
_ALLC = ["us", "us-tx", "uk", "ca-on", "ca-bc", "au", "sg", "in", "za", "ph", "ng", "de", "ch", "fr", "it", "es", "mx", "br", "kr", "cn", "tw", "id", "tr", "se"] + _NEWC
for _L, _v in {
 "nl": "Verenigde Staten|Texas (VS)|Verenigd Koninkrijk|Canada · Ontario|Canada · Brits-Columbia|Australië|Singapore|India|Zuid-Afrika|Filipijnen|Nigeria|Duitsland|Zwitserland|Frankrijk|Italië|Spanje|Mexico|Brazilië|Zuid-Korea|China|Taiwan|Indonesië|Turkije|Zweden|Vietnam|Nederland|België · Vlaanderen|België · Federatie Wallonië-Brussel|Polen|Argentinië|Thailand",
 "pl": "Stany Zjednoczone|Teksas (USA)|Wielka Brytania|Kanada · Ontario|Kanada · Kolumbia Brytyjska|Australia|Singapur|Indie|Republika Południowej Afryki|Filipiny|Nigeria|Niemcy|Szwajcaria|Francja|Włochy|Hiszpania|Meksyk|Brazylia|Korea Południowa|Chiny|Tajwan|Indonezja|Turcja|Szwecja|Wietnam|Holandia|Belgia · Flandria|Belgia · Walonia-Bruksela|Polska|Argentyna|Tajlandia",
 "th": "สหรัฐอเมริกา|เท็กซัส (สหรัฐฯ)|สหราชอาณาจักร|แคนาดา · ออนแทรีโอ|แคนาดา · บริติชโคลัมเบีย|ออสเตรเลีย|สิงคโปร์|อินเดีย|แอฟริกาใต้|ฟิลิปปินส์|ไนจีเรีย|เยอรมนี|สวิตเซอร์แลนด์|ฝรั่งเศส|อิตาลี|สเปน|เม็กซิโก|บราซิล|เกาหลีใต้|จีน|ไต้หวัน|อินโดนีเซีย|ตุรกี|สวีเดน|เวียดนาม|เนเธอร์แลนด์|เบลเยียม · ฟลานเดอร์ส|เบลเยียม · วัลลูน-บรัสเซลส์|โปแลนด์|อาร์เจนตินา|ประเทศไทย"}.items():
    _x = _v.split("|")
    assert len(_x) == len(_ALLC), _L
    CC[_L] = dict(zip(_ALLC, _x))
# Österreich (2026-12-08)
_ins("ch", ("at", "/worksheets/at/mathematik/", "de", "1. Klasse Volksschule – 8. Klasse AHS · österreichische Lehrpläne"))
OWN["de"] = ["de", "ch", "at"]
for _L, _v in {"en": "Austria", "ja": "オーストリア", "vi": "Áo", "id": "Austria", "zh": "奥地利", "tw": "奧地利", "ko": "오스트리아",
               "de": "Österreich", "fr": "Autriche", "it": "Austria", "es": "Austria", "pt": "Áustria", "tr": "Avusturya", "sv": "Österrike",
               "nl": "Oostenrijk", "pl": "Austria", "th": "ออสเตรีย"}.items():
    CC[_L]["at"] = _v
# Ireland (2026-12-08)
_ins("uk", ("ie", "/worksheets/ie/maths/", "en", "Senior Infants – 6th Year · NCCA curriculum"))
OWN["en"].insert(OWN["en"].index("uk") + 1, "ie")
for _L, _v in {"en": "Ireland", "ja": "アイルランド", "vi": "Ireland", "id": "Irlandia", "zh": "爱尔兰", "tw": "愛爾蘭", "ko": "아일랜드",
               "de": "Irland", "fr": "Irlande", "it": "Irlanda", "es": "Irlanda", "pt": "Irlanda", "tr": "İrlanda", "sv": "Irland",
               "nl": "Ierland", "pl": "Irlandia", "th": "ไอร์แลนด์"}.items():
    CC[_L]["ie"] = _v
# New Zealand (2026-12-08)
_ins("au", ("nz", "/worksheets/nz/maths/", "en", "Year 1 – Year 13 · New Zealand Curriculum and NCEA"))
OWN["en"].insert(OWN["en"].index("au") + 1, "nz")
for _L, _v in {"en": "New Zealand", "ja": "ニュージーランド", "vi": "New Zealand", "id": "Selandia Baru", "zh": "新西兰", "tw": "紐西蘭", "ko": "뉴질랜드",
               "de": "Neuseeland", "fr": "Nouvelle-Zélande", "it": "Nuova Zelanda", "es": "Nueva Zelanda", "pt": "Nova Zelândia", "tr": "Yeni Zelanda", "sv": "Nya Zeeland",
               "nl": "Nieuw-Zeeland", "pl": "Nowa Zelandia", "th": "นิวซีแลนด์"}.items():
    CC[_L]["nz"] = _v
# Malaysia (2026-12-09)
_ins("sg", ("my", "/worksheets/my/maths/", "en", "Year 1 – Form 6 · KSSR, KSSM and STPM"))
OWN["en"].insert(OWN["en"].index("sg") + 1, "my")
for _L, _v in {"en": "Malaysia", "ja": "マレーシア", "vi": "Malaysia", "id": "Malaysia", "zh": "马来西亚", "tw": "馬來西亞", "ko": "말레이시아",
               "de": "Malaysia", "fr": "Malaisie", "it": "Malesia", "es": "Malasia", "pt": "Malásia", "tr": "Malezya", "sv": "Malaysia",
               "nl": "Maleisië", "pl": "Malezja", "th": "มาเลเซีย"}.items():
    CC[_L]["my"] = _v
# Norge (2026-12-09)
_ins("se", ("no", "/worksheets/no/matematikk/", "nb", "1. trinn – Vg3 · LK20"))
for _L, _v in {"en": "Norway", "ja": "ノルウェー", "vi": "Na Uy", "id": "Norwegia", "zh": "挪威", "tw": "挪威", "ko": "노르웨이",
               "de": "Norwegen", "fr": "Norvège", "it": "Norvegia", "es": "Noruega", "pt": "Noruega", "tr": "Norveç", "sv": "Norge",
               "nl": "Noorwegen", "pl": "Norwegia", "th": "นอร์เวย์"}.items():
    CC[_L]["no"] = _v
# Danmark (2026-12-09)
_ins("no", ("dk", "/worksheets/dk/matematik/", "da", "0. klasse – 3.g · fagplaner"))
for _L, _v in {"en": "Denmark", "ja": "デンマーク", "vi": "Đan Mạch", "id": "Denmark", "zh": "丹麦", "tw": "丹麥", "ko": "덴마크",
               "de": "Dänemark", "fr": "Danemark", "it": "Danimarca", "es": "Dinamarca", "pt": "Dinamarca", "tr": "Danimarka", "sv": "Danmark",
               "nl": "Denemarken", "pl": "Dania", "th": "เดนมาร์ก"}.items():
    CC[_L]["dk"] = _v
assert all(set(CC[L]) == {m[0] for m in MATH} for L in LANGS), [L for L in LANGS if set(CC[L]) != {m[0] for m in MATH}]
NK = len(MATH)
NC = len({m[0].split("-")[0] for m in MATH})

# ------------------------------------------------------------------ 2026-12-09: norsk (nb) og dansk (da)
for _L, _n in (("nb", "Norsk"), ("da", "Dansk")):
    LANGS.append(_L)
    NEW.append(_L)
    HREFLANG[_L] = _L
    SEL.insert([k for k, _ in SEL].index("us"), (_L, _n))
LOCALE.update({"nb": "nb_NO", "da": "da_DK"})
OWN["nb"], OWN["da"] = ["no"], ["dk"]
CC["nb"] = dict(CC["sv"]); CC["da"] = dict(CC["sv"])
CC["nb"].update({"us": "USA", "us-tx": "Texas (USA)", "uk": "Storbritannia", "ca-on": "Canada · Ontario", "ca-bc": "Canada · British Columbia",
                 "au": "Australia", "in": "India", "za": "Sør-Afrika", "ph": "Filippinene", "de": "Tyskland", "ch": "Sveits", "fr": "Frankrike",
                 "it": "Italia", "es": "Spania", "mx": "Mexico", "br": "Brasil", "kr": "Sør-Korea", "id": "Indonesia", "tr": "Tyrkia",
                 "se": "Sverige", "vn": "Vietnam", "nl": "Nederland", "be-vl": "Belgia · Flandern", "be-fr": "Belgia · Wallonia-Brussel",
                 "pl": "Polen", "ar": "Argentina", "th": "Thailand", "at": "Østerrike", "ie": "Irland", "nz": "New Zealand",
                 "my": "Malaysia", "no": "Norge", "dk": "Danmark", "cn": "Kina", "tw": "Taiwan", "sg": "Singapore", "ng": "Nigeria"})
CC["da"].update({"us": "USA", "us-tx": "Texas (USA)", "uk": "Storbritannien", "ca-on": "Canada · Ontario", "ca-bc": "Canada · British Columbia",
                 "au": "Australien", "in": "Indien", "za": "Sydafrika", "ph": "Filippinerne", "de": "Tyskland", "ch": "Schweiz", "fr": "Frankrig",
                 "it": "Italien", "es": "Spanien", "mx": "Mexico", "br": "Brasilien", "kr": "Sydkorea", "id": "Indonesien", "tr": "Tyrkiet",
                 "se": "Sverige", "vn": "Vietnam", "nl": "Nederlandene", "be-vl": "Belgien · Flandern", "be-fr": "Belgien · Vallonien-Bruxelles",
                 "pl": "Polen", "ar": "Argentina", "th": "Thailand", "at": "Østrig", "ie": "Irland", "nz": "New Zealand",
                 "my": "Malaysia", "no": "Norge", "dk": "Danmark", "cn": "Kina", "tw": "Taiwan", "sg": "Singapore", "ng": "Nigeria"})
assert set(CC["nb"]) == set(CC["da"]) == {m[0] for m in MATH}

T["nb"] = dict(
 title="aplus | Lær gratis: matematikk, japansk og engelsk",
 desc="Gratis arbeidsark i matematikk etter LK20 og {nk1} andre læreplaner, pluss japansk (JLPT N5–N1) og engelsk (IELTS, TOEFL). Ingen registrering.",
 h1="Lær gratis,<br><em>på din måte.</em>",
 hp="Velg det du trenger: forklart på ditt språk, tilpasset din prøve eller ditt trinn.",
 about="Om oss", lang="Språk",
 p_learn="Lær", p_prac="Øv", p_j="Japansk", p_e="Engelsk", p_m="Matematikk", p_my="Ditt trinn",
 j_h="Lær japansk", j_lead="Ordforråd for JLPT N5–N1 og en ordbok med {jw} ord: uttale, lyd og eksempelsetninger, forklart på engelsk.",
 j_dict="Japansk ordbok", j_dict_s="{jw} ord · på engelsk", j_all="Alle 13 språk", j_all_s="Kurs og ordbøker",
 e_h="Lær engelsk", e_lead="Ordforråd for IELTS og TOEFL og en ordbok med {ew} ord og betydninger på 12 språk.",
 e_dict="", e_dict_s="", e_all="Alle 12 språk", e_all_s="Kurs og ordbøker",
 m_h="Arbeidsark i matematikk", m_sub="For ditt land og ditt trinn",
 m_lead="Hvert emne følger læreplanen i landet ditt: en kort gjennomgang, 100 øvingsoppgaver og et arbeidsark du kan skrive ut. Gratis hjemme og i klasserommet.",
 m_own="På norsk", m_oth="Andre land", mine="For deg",
 feats=[("Ditt språk", "Alt forklart på ditt språk"), ("Ditt mål", "Din prøve eller ditt trinn"),
        ("Smart repetisjon", "Feil svar kommer tilbake"), ("10 minutter om dagen", "Gratis, ingen registrering")],
 faq_h="Vanlige spørsmål",
 faq=[("Er aplus gratis?", "Ja. Alle gjennomganger, oppgaver, lyder og arbeidsark er gratis. Du trenger ikke å registrere deg."),
      ("Hva kan jeg lære?", "Matematikk etter læreplanen i landet ditt, japansk for JLPT N5–N1 og engelsk for IELTS og TOEFL. Den japanske ordboken har {jw} ord på 13 språk, og den engelske ordboken har {ew} ord på 12 språk."),
      ("Følger arbeidsarkene skolens læreplan?", "Ja. Hvert emne følger en offisiell læreplan: i Norge LK20 for 1.–10. trinn og læreplanene i matematikk og naturfag for videregående (Vg1–Vg3). Hvert emne har en kort gjennomgang, 100 øvingsoppgaver og et arbeidsark med fasit."),
      ("Hvor lenge bør jeg øve hver dag?", "Omtrent 10 minutter. Oppgaver du svarer feil på, kommer tilbake til du kan dem."),
      ("Hvem lager aplus?", "Aplus Inc. i Japan, teamet bak 英語漬け.com, som over 3 millioner elever bruker hvert år.")],
 dc_k="Gratis fellesskap", dc_h="Spør om japansk på Discord", dc_p="Står du fast på et ord, en grammatikkregel eller en replikk i en anime? Spør elever fra hele verden. Du kan skrive på hvilket språk som helst.", dc_b="Bli med på Discord",
 ln_k="Bare på aplus", ln_h="Snakk japansk med japanere", ln_p="LINE-gruppen vår er på japansk. Skriv på japansk, så svarer japanere deg. Korte setninger holder.", ln_b="Bli med på LINE",
 more="Nye ord og arbeidsark kommer hver måned.",
 f_j="Japansk", f_e="Engelsk", f_g="Spill", f_m="Arbeidsark i matematikk", f_a="Om oss", f_p="Personvern", f_c="Kontakt",
 ld_list="Dette kan du lære på aplus", ld_j="Japansk ordbok på 13 språk", ld_e="Engelsk ordbok på 12 språk", ld_m="Arbeidsark i matematikk",
)
A["nb"] = dict(
 title="Om aplus | Gratis læring tilpasset hver elev",
 desc="aplus er et gratis læringsnettsted fra Japan: arbeidsark i matematikk for {nk} læreplaner i {nc} land og regioner, japanske og engelske ordbøker, kurs for JLPT, IELTS og TOEFL og spill. Den internasjonale versjonen av 英語漬け.com.",
 h1="Gratis læring, tilpasset hver elev",
 lead="aplus er et gratis læringsnettsted fra Japan. Du velger det du trenger: skolematematikk, japansk eller engelsk. Du lærer på ditt språk, på ditt nivå, for din prøve eller ditt trinn. Ingen registrering og ingen kostnader.",
 stats=[("3 mill.+", "elever i året på 英語漬け.com"), ("100 mill.+", "besvarte spørsmål"), ("2024", "Japan e-Learning Award, spesialpris for engelskundervisning")],
 h_what="Dette kan du lære",
 jd=("Japansk ordbok", "{jw} ord forklart på 13 språk. Alle ordene for JLPT N5–N1 og ord mange slår opp: ord fra anime og manga, slang, lydmalende ord, ordtak, forretningsjapansk, stedsnavn og japanske navn. Hvert ord har uttale, romaji, lyd, eksempelsetninger med furigana og en liten quiz."),
 ed=("Engelsk ordbok", "{ew} ord med betydninger på 12 språk, uttale, eksempelsetninger og synonymer."),
 co=("Kurs", "Ordforråd og lesing for JLPT N5–N1 på vietnamesisk, indonesisk, kinesisk og koreansk. Ordforråd, synonymer og akademisk lesing for IELTS og TOEFL på vietnamesisk, kinesisk og koreansk."),
 mw=("Arbeidsark i matematikk", "for {nk} læreplaner i {nc} land og regioner, fra barnehagen til siste skoleår, på hvert lands språk:", "Hvert emne har en kort gjennomgang, 100 øvingsoppgaver og et arbeidsark med fasit som kan skrives ut."),
 gm=("Spill", "Tangoda, et skrivespill for hiragana, katakana og enkle japanske ord, med lyd og betydninger på 9 språk."),
 h_you="Laget for deg",
 you=[("Ditt språk.", "Forklaringene er skrevet på det språket du leser best."),
      ("Ditt mål.", "Hver side svarer til et ekte prøvenivå eller et ekte trinn, så du øver bare på det du trenger."),
      ("Ditt tempo.", "Omtrent 10 minutter om dagen på mobilen. Spørsmål du svarer feil på, kommer tilbake til du kan dem."),
      ("Gratis.", "Ingen registrering og ingen kostnader. Framgangen din lagres i nettleseren.")],
 h_exp="Bygget på erfaringen fra 英語漬け.com",
 exp="英語漬け.com har i mange år hjulpet elever i Japan med ordforrådsprøver, grammatikk, lesing, skrive- og taleøvelser med KI og verktøy for skoler. Metoden bygger på over 100 millioner besvarte spørsmål. aplus gir deg den samme metoden.",
 h_mis="Vårt oppdrag",
 mis="God læring skal ikke avhenge av hvor du bor eller hva du har råd til. Vi lager gratis og tydelige leksjoner for hvert land og hvert språk, slik at alle kan begynne i dag.",
 h_start="Begynn å lære", start="Begynn ›",
 h_op="Utgiver",
 op=[("Navn", "Aplus Inc. (えいぷら Aplus)"), ("Land", "Japan"), ("Hovedtjeneste", "英語漬け.com (eigo-duke.com)"), ("Nettsted", "https://www.apu2.com/"),
     ("Kontakt", "<a href=\"/mailform/\">Kontaktskjema</a> (på hvilket som helst språk). Vi svarer som regel innen noen dager."),
     ("Fellesskap", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japansk LINE-gruppe</a>")],
 pp="Personvernerklæring", corp="Firmaets nettsted",
)

T["da"] = dict(
 title="aplus | Lær gratis: matematik, japansk og engelsk",
 desc="Gratis arbejdsark i matematik efter folkeskolens fagplaner og stx-læreplanerne og {nk1} andre læreplaner, plus japansk (JLPT N5–N1) og engelsk (IELTS, TOEFL). Ingen tilmelding.",
 h1="Lær gratis,<br><em>på din måde.</em>",
 hp="Vælg det, du har brug for: forklaret på dit sprog og tilpasset din prøve eller dit klassetrin.",
 about="Om os", lang="Sprog",
 p_learn="Lær", p_prac="Øv", p_j="Japansk", p_e="Engelsk", p_m="Matematik", p_my="Dit klassetrin",
 j_h="Lær japansk", j_lead="Ordforråd til JLPT N5–N1 og en ordbog med {jw} ord: udtale, lyd og eksempelsætninger, forklaret på engelsk.",
 j_dict="Japansk ordbog", j_dict_s="{jw} ord · på engelsk", j_all="Alle 13 sprog", j_all_s="Kurser og ordbøger",
 e_h="Lær engelsk", e_lead="Ordforråd til IELTS og TOEFL og en ordbog med {ew} ord og betydninger på 12 sprog.",
 e_dict="", e_dict_s="", e_all="Alle 12 sprog", e_all_s="Kurser og ordbøger",
 m_h="Arbejdsark i matematik", m_sub="Til dit land og dit klassetrin",
 m_lead="Hvert emne følger læreplanen i dit land: en kort gennemgang, 100 øvelsesopgaver og et arbejdsark, du kan printe. Gratis derhjemme og i klassen.",
 m_own="På dansk", m_oth="Andre lande", mine="Til dig",
 feats=[("Dit sprog", "Alt forklaret på dit sprog"), ("Dit mål", "Din prøve eller dit klassetrin"),
        ("Smart gentagelse", "Forkerte svar kommer igen"), ("10 minutter om dagen", "Gratis, ingen tilmelding")],
 faq_h="Ofte stillede spørgsmål",
 faq=[("Er aplus gratis?", "Ja. Alle gennemgange, opgaver, lyde og arbejdsark er gratis. Du behøver ikke at tilmelde dig."),
      ("Hvad kan jeg lære?", "Matematik efter læreplanen i dit land, japansk til JLPT N5–N1 og engelsk til IELTS og TOEFL. Den japanske ordbog har {jw} ord på 13 sprog, og den engelske ordbog har {ew} ord på 12 sprog."),
      ("Følger arbejdsarkene skolens læreplan?", "Ja. Hvert emne følger en officiel læreplan: i Danmark folkeskolens fagplaner for 0.–9. klasse og læreplanerne for stx (1.g–3.g). Hvert emne har en kort gennemgang, 100 øvelsesopgaver og et arbejdsark med facit."),
      ("Hvor længe skal jeg øve hver dag?", "Omkring 10 minutter. Opgaver, du svarer forkert på, kommer igen, til du kan dem."),
      ("Hvem laver aplus?", "Aplus Inc. i Japan, holdet bag 英語漬け.com, som over 3 millioner elever bruger hvert år.")],
 dc_k="Gratis fællesskab", dc_h="Spørg om japansk på Discord", dc_p="Sidder du fast i et ord, en grammatikregel eller en replik i en anime? Spørg elever fra hele verden. Du kan skrive på alle sprog.", dc_b="Vær med på Discord",
 ln_k="Kun på aplus", ln_h="Tal japansk med japanere", ln_p="Vores LINE-gruppe er på japansk. Skriv på japansk, så svarer japanere dig. Korte sætninger er fint.", ln_b="Vær med på LINE",
 more="Nye ord og arbejdsark kommer til hver måned.",
 f_j="Japansk", f_e="Engelsk", f_g="Spil", f_m="Arbejdsark i matematik", f_a="Om os", f_p="Privatliv", f_c="Kontakt",
 ld_list="Det kan du lære på aplus", ld_j="Japansk ordbog på 13 sprog", ld_e="Engelsk ordbog på 12 sprog", ld_m="Arbejdsark i matematik",
)
A["da"] = dict(
 title="Om aplus | Gratis læring tilpasset hver elev",
 desc="aplus er et gratis læringssite fra Japan: arbejdsark i matematik til {nk} læreplaner i {nc} lande og regioner, japanske og engelske ordbøger, kurser til JLPT, IELTS og TOEFL samt spil. Den internationale udgave af 英語漬け.com.",
 h1="Gratis læring, tilpasset hver elev",
 lead="aplus er et gratis læringssite fra Japan. Du vælger det, du har brug for: skolematematik, japansk eller engelsk. Du lærer på dit sprog, på dit niveau, til din prøve eller dit klassetrin. Ingen tilmelding og ingen udgifter.",
 stats=[("3 mio.+", "elever om året på 英語漬け.com"), ("100 mio.+", "besvarede spørgsmål"), ("2024", "Japan e-Learning Award, specialpris for engelskundervisning")],
 h_what="Det kan du lære",
 jd=("Japansk ordbog", "{jw} ord forklaret på 13 sprog. Alle ord til JLPT N5–N1 og ord, mange slår op: ord fra anime og manga, slang, lydord, ordsprog, forretningsjapansk, stednavne og japanske navne. Hvert ord har udtale, romaji, lyd, eksempelsætninger med furigana og en lille quiz."),
 ed=("Engelsk ordbog", "{ew} ord med betydninger på 12 sprog, udtale, eksempelsætninger og synonymer."),
 co=("Kurser", "Ordforråd og læsning til JLPT N5–N1 på vietnamesisk, indonesisk, kinesisk og koreansk. Ordforråd, synonymer og akademisk læsning til IELTS og TOEFL på vietnamesisk, kinesisk og koreansk."),
 mw=("Arbejdsark i matematik", "til {nk} læreplaner i {nc} lande og regioner, fra børnehaveklassen til skolens sidste år, på hvert lands sprog:", "Hvert emne har en kort gennemgang, 100 øvelsesopgaver og et arbejdsark med facit, som kan printes."),
 gm=("Spil", "Tangoda, et skrivespil med hiragana, katakana og enkle japanske ord, med lyd og betydninger på 9 sprog."),
 h_you="Lavet til dig",
 you=[("Dit sprog.", "Forklaringerne er skrevet på det sprog, du læser bedst."),
      ("Dit mål.", "Hver side passer til et rigtigt prøveniveau eller et rigtigt klassetrin, så du kun øver det, du har brug for."),
      ("Dit tempo.", "Omkring 10 minutter om dagen på mobilen. Spørgsmål, du svarer forkert på, kommer igen, til du kan dem."),
      ("Gratis.", "Ingen tilmelding og ingen udgifter. Dine fremskridt gemmes i din browser.")],
 h_exp="Bygget på erfaringen fra 英語漬け.com",
 exp="英語漬け.com har i mange år hjulpet elever i Japan med ordforrådsprøver, grammatik, læsning, skrive- og taleøvelser med AI og værktøjer til skoler. Metoden bygger på over 100 millioner besvarede spørgsmål. aplus giver dig den samme metode.",
 h_mis="Vores mission",
 mis="God læring må ikke afhænge af, hvor du bor, eller hvad du har råd til. Vi laver gratis og tydelige lektioner til hvert land og hvert sprog, så alle kan begynde i dag.",
 h_start="Begynd at lære", start="Begynd ›",
 h_op="Udgiver",
 op=[("Navn", "Aplus Inc. (えいぷら Aplus)"), ("Land", "Japan"), ("Hovedtjeneste", "英語漬け.com (eigo-duke.com)"), ("Websted", "https://www.apu2.com/"),
     ("Kontakt", "<a href=\"/mailform/\">Kontaktformular</a> (på alle sprog). Vi svarer som regel inden for nogle dage."),
     ("Fællesskab", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japansk LINE-gruppe</a>")],
 pp="Privatlivspolitik", corp="Virksomhedens websted",
)

# 既存の言語ページ：新しく足した国
T["fr"]["faq"][2] = ("Les fiches suivent-elles le programme de mon école ?", "Oui. Chaque thème suit un programme officiel : en France les programmes de l’Éducation nationale, du CP à la première, et en Belgique les référentiels de la Fédération Wallonie-Bruxelles. Chaque thème a une courte leçon, 100 exercices et une fiche corrigée à imprimer.")
T["es"]["faq"][2] = ("¿Las fichas siguen el currículo de mi escuela?", "Sí. Cada tema sigue un currículo oficial: la LOMLOE en España, la Nueva Escuela Mexicana en México y los NAP en Argentina. Cada tema tiene una lección breve, 100 ejercicios y una ficha con soluciones.")
T["es"]["desc"] = "Fichas de matemáticas gratis según el currículo de tu país (LOMLOE, NEM, NAP y {nk3} más), y japonés (JLPT N5–N1) e inglés (IELTS, TOEFL) con diccionarios en español. Sin registro."
T["vi"].update(
 desc="Bài tập toán miễn phí theo Chương trình GDPT 2018 từ lớp 1 đến lớp 12, cùng tiếng Nhật (JLPT N5–N1) và tiếng Anh (IELTS, TOEFL) bằng tiếng Việt với từ điển và khóa học. Không cần đăng ký.",
 p_my="Lớp 1–12",
 m_h="Bài tập toán", m_sub="Theo Chương trình GDPT 2018",
 m_lead="Mỗi bài theo Chương trình giáo dục phổ thông 2018: bài học ngắn, 100 câu luyện tập và phiếu bài tập để in có đáp án. Miễn phí ở nhà và trên lớp.",
 order="mje",
 faq=[T["vi"]["faq"][0],
      ("Tôi có thể học gì?", "Toán theo Chương trình GDPT 2018 từ lớp 1 đến lớp 12, tiếng Nhật cho JLPT N5–N1 và tiếng Anh cho IELTS, TOEFL, giải thích bằng tiếng Việt. Từ điển tiếng Nhật có {jw} từ và từ điển tiếng Anh có {ew} từ."),
      ("Bài tập toán có theo chương trình của trường không?", "Có. Mỗi chủ đề theo Chương trình giáo dục phổ thông 2018 (Thông tư 32/2018/TT-BGDĐT) và thứ tự bài trong sách giáo khoa. Mỗi chủ đề có bài học ngắn, 100 câu luyện tập và phiếu bài tập có đáp án."),
      T["vi"]["faq"][2], T["vi"]["faq"][3]])

T["nl"] = dict(
 title="aplus | Gratis leren: rekenen-wiskunde, Japans en Engels",
 desc="Gratis werkbladen rekenen en wiskunde volgens de kerndoelen in Nederland en de minimumdoelen in Vlaanderen, en {nk2} andere leerplannen, plus Japans (JLPT N5–N1) en Engels (IELTS, TOEFL). Zonder account.",
 h1="Gratis leren,<br><em>op jouw manier.</em>",
 hp="Kies wat je nodig hebt: uitgelegd in jouw taal, passend bij jouw examen of jouw groep en klas.",
 about="Over ons", lang="Taal",
 p_learn="Leren", p_prac="Oefenen", p_j="Japans", p_e="Engels", p_m="Rekenen", p_my="Jouw groep",
 j_h="Japans leren", j_lead="Woordenschat voor JLPT N5–N1 en een woordenboek met {jw} woorden: uitspraak, geluid en voorbeeldzinnen, uitgelegd in het Engels.",
 j_dict="Japans woordenboek", j_dict_s="{jw} woorden · in het Engels", j_all="Alle 13 talen", j_all_s="Cursussen en woordenboeken",
 e_h="Engels leren", e_lead="Woordenschat voor IELTS en TOEFL en een woordenboek met {ew} woorden en betekenissen in 12 talen.",
 e_dict="", e_dict_s="", e_all="Alle 12 talen", e_all_s="Cursussen en woordenboeken",
 m_h="Werkbladen rekenen-wiskunde", m_sub="Voor jouw land en jouw groep of klas",
 m_lead="Elk onderwerp volgt het leerplan van jouw land: een korte uitleg, 100 oefenvragen en een werkblad om te printen. Gratis voor thuis en in de klas.",
 m_own="In het Nederlands", m_oth="Andere landen", mine="Voor jou",
 feats=[("Jouw taal", "Alles in jouw taal uitgelegd"), ("Jouw doel", "Jouw examen of jouw groep"),
        ("Slim herhalen", "Foute antwoorden komen terug"), ("10 minuten per dag", "Gratis, zonder account")],
 faq_h="Veelgestelde vragen",
 faq=[("Is aplus gratis?", "Ja. Alle uitleg, oefeningen, geluiden en werkbladen zijn gratis. Je hebt geen account nodig."),
      ("Wat kan ik hier leren?", "Rekenen en wiskunde volgens het leerplan van jouw land, Japans voor JLPT N5–N1 en Engels voor IELTS en TOEFL. Het Japanse woordenboek heeft {jw} woorden in 13 talen en het Engelse woordenboek {ew} woorden in 12 talen."),
      ("Passen de werkbladen bij het leerplan van mijn school?", "Ja. Elk onderwerp volgt een officieel leerplan: in Nederland de kerndoelen van SLO (groep 1 tot en met 8 en klas 1 tot en met 3) en de examenprogramma’s wiskunde A en B, in Vlaanderen de minimumdoelen en eindtermen. Elk onderwerp heeft een korte uitleg, 100 oefenvragen en een werkblad met antwoorden."),
      ("Hoe lang moet ik per dag oefenen?", "Ongeveer 10 minuten. Vragen die je fout hebt, komen terug tot je ze kent."),
      ("Wie maakt aplus?", "Aplus Inc. in Japan, het team achter 英語漬け.com, dat elk jaar door meer dan 3 miljoen leerlingen wordt gebruikt.")],
 dc_k="Gratis community", dc_h="Vragen over Japans op Discord", dc_p="Kom je niet verder met een woord, een grammaticaregel of een zin uit een anime? Vraag het aan leerlingen van over de hele wereld. Je mag in elke taal schrijven.", dc_b="Doe mee op Discord",
 ln_k="Alleen bij aplus", ln_h="Japans praten met Japanners", ln_p="Onze LINE-groep is in het Japans. Schrijf in het Japans, dan antwoorden Japanners. Korte zinnen zijn prima.", ln_b="Doe mee op LINE",
 more="Elke maand komen er nieuwe woorden en werkbladen bij.",
 f_j="Japans", f_e="Engels", f_g="Spellen", f_m="Werkbladen rekenen-wiskunde", f_a="Over ons", f_p="Privacy", f_c="Contact",
 ld_list="Wat je kunt leren bij aplus", ld_j="Japans woordenboek in 13 talen", ld_e="Engels woordenboek in 12 talen", ld_m="Werkbladen rekenen-wiskunde",
)
A["nl"] = dict(
 title="Over aplus | Gratis leren, gemaakt voor elke leerling",
 desc="aplus is een gratis leersite uit Japan: werkbladen rekenen-wiskunde voor {nk} leerplannen in {nc} landen en regio’s, Japanse en Engelse woordenboeken, cursussen voor JLPT, IELTS en TOEFL, en spellen. De internationale versie van 英語漬け.com.",
 h1="Gratis leren, gemaakt voor elke leerling",
 lead="aplus is een gratis leersite uit Japan. Jij kiest wat je nodig hebt: rekenen en wiskunde voor school, Japans of Engels. Je leert in jouw taal, op jouw niveau, voor jouw examen of jouw groep en klas. Geen account, geen kosten.",
 stats=[("3 mln.+", "leerlingen per jaar op 英語漬け.com"), ("100 mln.+", "beantwoorde vragen"), ("2024", "Japan e-Learning Award, speciale prijs voor Engelsonderwijs")],
 h_what="Wat je kunt leren",
 jd=("Japans woordenboek", "{jw} woorden, uitgelegd in 13 talen. Alle woorden voor JLPT N5–N1 en woorden die veel worden opgezocht: woorden uit anime en manga, straattaal, klanknabootsingen, spreekwoorden, zakelijk Japans, plaatsnamen en Japanse namen. Elk woord heeft de uitspraak, romaji, geluid, voorbeeldzinnen met furigana en een korte quiz."),
 ed=("Engels woordenboek", "{ew} woorden met betekenissen in 12 talen, uitspraak, voorbeeldzinnen en synoniemen."),
 co=("Cursussen", "Woordenschat en lezen voor JLPT N5 tot N1 in het Vietnamees, Indonesisch, Chinees en Koreaans. Woordenschat, synoniemen en academisch lezen voor IELTS en TOEFL in het Vietnamees, Chinees en Koreaans."),
 mw=("Werkbladen rekenen-wiskunde", "voor {nk} leerplannen in {nc} landen en regio’s, van de kleuterklas tot het laatste schooljaar, telkens in de taal van het land:", "Elk onderwerp heeft een korte uitleg, 100 oefenvragen en een werkblad met antwoorden om te printen."),
 gm=("Spellen", "Tangoda, een typspel voor hiragana, katakana en eenvoudige Japanse woorden, met geluid en betekenissen in 9 talen."),
 h_you="Gemaakt voor jou",
 you=[("Jouw taal.", "De uitleg is geschreven in de taal die je het best leest."),
      ("Jouw doel.", "Elke pagina hoort bij een echt examenniveau of een echte groep of klas, dus je oefent alleen wat je nodig hebt."),
      ("Jouw tempo.", "Ongeveer 10 minuten per dag op je telefoon. Vragen die je fout hebt, komen terug tot je ze kent."),
      ("Gratis.", "Geen account, geen kosten. Je voortgang wordt in je browser bewaard.")],
 h_exp="Gebouwd op de ervaring van 英語漬け.com",
 exp="英語漬け.com helpt leerlingen in Japan al vele jaren met woordenschatquizzen, grammatica, lezen, schrijf- en spreekoefeningen met AI en hulpmiddelen voor scholen. De aanpak is gebaseerd op meer dan 100 miljoen beantwoorde vragen. aplus brengt dezelfde aanpak naar jou.",
 h_mis="Onze missie",
 mis="Goed leren mag niet afhangen van waar je woont of wat je kunt betalen. We maken gratis, duidelijke lessen voor elk land en elke taal, zodat iedereen vandaag kan beginnen.",
 h_start="Begin met leren", start="Begin ›",
 h_op="Uitgever",
 op=[("Naam", "Aplus Inc. (えいぷら Aplus)"), ("Land", "Japan"), ("Belangrijkste dienst", "英語漬け.com (eigo-duke.com)"), ("Website", "https://www.apu2.com/"),
     ("Contact", "<a href=\"/mailform/\">Contactformulier</a> (in elke taal). We antwoorden meestal binnen een paar dagen."),
     ("Community", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japanse LINE-groep</a>")],
 pp="Privacybeleid", corp="Bedrijfswebsite",
)

T["pl"] = dict(
 title="aplus | Ucz się za darmo: matematyka, japoński i angielski",
 desc="Darmowe karty pracy z matematyki zgodne z podstawą programową (od klasy 1 szkoły podstawowej do klasy 4 liceum) i {nk1} innymi programami, a także japoński (JLPT N5–N1) i angielski (IELTS, TOEFL). Bez rejestracji.",
 h1="Ucz się za darmo,<br><em>po swojemu.</em>",
 hp="Wybierz to, czego potrzebujesz: wyjaśnione w twoim języku, dopasowane do twojego egzaminu albo twojej klasy.",
 about="O nas", lang="Język",
 p_learn="Ucz się", p_prac="Ćwicz", p_j="Japoński", p_e="Angielski", p_m="Matematyka", p_my="Twoja klasa",
 j_h="Ucz się japońskiego", j_lead="Słownictwo do JLPT N5–N1 i słownik z {jw} słowami: wymowa, nagrania i przykładowe zdania, wyjaśnione po angielsku.",
 j_dict="Słownik japoński", j_dict_s="{jw} słów · po angielsku", j_all="Wszystkie 13 języków", j_all_s="Kursy i słowniki",
 e_h="Ucz się angielskiego", e_lead="Słownictwo do IELTS i TOEFL oraz słownik z {ew} słowami i znaczeniami w 12 językach.",
 e_dict="", e_dict_s="", e_all="Wszystkie 12 języków", e_all_s="Kursy i słowniki",
 m_h="Karty pracy z matematyki", m_sub="Dla twojego kraju i twojej klasy",
 m_lead="Każdy temat jest zgodny z programem nauczania twojego kraju: krótkie wyjaśnienie, 100 zadań do ćwiczeń i karta pracy do wydrukowania. Za darmo w domu i w klasie.",
 m_own="Po polsku", m_oth="Inne kraje", mine="Dla ciebie",
 feats=[("Twój język", "Wszystko wyjaśnione w twoim języku"), ("Twój cel", "Twój egzamin albo twoja klasa"),
        ("Mądre powtórki", "Błędne odpowiedzi wracają"), ("10 minut dziennie", "Za darmo, bez rejestracji")],
 faq_h="Najczęstsze pytania",
 faq=[("Czy aplus jest darmowy?", "Tak. Wszystkie lekcje, ćwiczenia, nagrania i karty pracy są darmowe. Nie trzeba się rejestrować."),
      ("Czego mogę się tu nauczyć?", "Matematyki zgodnej z programem nauczania twojego kraju, japońskiego do JLPT N5–N1 i angielskiego do IELTS i TOEFL. Słownik japoński ma {jw} słów w 13 językach, a słownik angielski {ew} słów w 12 językach."),
      ("Czy karty pracy są zgodne z podstawą programową?", "Tak. Każdy temat jest zgodny z oficjalnym programem: w Polsce z podstawą programową kształcenia ogólnego dla szkoły podstawowej (klasy 1–8) i dla liceum (zakres podstawowy). Każdy temat ma krótkie wyjaśnienie, 100 zadań i kartę pracy z odpowiedziami."),
      ("Ile czasu dziennie się uczyć?", "Około 10 minut. Zadania, w których się pomylisz, wracają, dopóki ich nie opanujesz."),
      ("Kto tworzy aplus?", "Aplus Inc. z Japonii, zespół, który stworzył 英語漬け.com. Co roku korzysta z niego ponad 3 miliony uczniów.")],
 dc_k="Darmowa społeczność", dc_h="Pytaj o japoński na Discordzie", dc_p="Utknąłeś na słowie, regule gramatycznej albo zdaniu z anime? Zapytaj uczących się z całego świata. Możesz pisać w dowolnym języku.", dc_b="Dołącz na Discordzie",
 ln_k="Tylko w aplus", ln_h="Rozmawiaj po japońsku z Japończykami", ln_p="Nasza grupa na LINE jest po japońsku. Napisz po japońsku, a Japończycy ci odpowiedzą. Krótkie zdania wystarczą.", ln_b="Dołącz na LINE",
 more="Co miesiąc dodajemy nowe słowa i karty pracy.",
 f_j="Japoński", f_e="Angielski", f_g="Gry", f_m="Karty pracy z matematyki", f_a="O nas", f_p="Prywatność", f_c="Kontakt",
 ld_list="Czego możesz się nauczyć w aplus", ld_j="Słownik japoński w 13 językach", ld_e="Słownik angielski w 12 językach", ld_m="Karty pracy z matematyki",
)
A["pl"] = dict(
 title="O aplus | Darmowa nauka dopasowana do każdego ucznia",
 desc="aplus to darmowa strona do nauki z Japonii: karty pracy z matematyki dla {nk} programów nauczania w {nc} krajach i regionach, słowniki japońskiego i angielskiego, kursy do JLPT, IELTS i TOEFL oraz gry. Międzynarodowa wersja 英語漬け.com.",
 h1="Darmowa nauka dopasowana do każdego ucznia",
 lead="aplus to darmowa strona do nauki z Japonii. Wybierasz to, czego potrzebujesz: matematykę szkolną, japoński albo angielski. Uczysz się w swoim języku, na swoim poziomie, do swojego egzaminu albo do swojej klasy. Bez rejestracji i bez opłat.",
 stats=[("3 mln+", "uczniów rocznie w 英語漬け.com"), ("100 mln+", "rozwiązanych zadań"), ("2024", "Japan e-Learning Award, nagroda specjalna za nauczanie angielskiego")],
 h_what="Czego możesz się nauczyć",
 jd=("Słownik japoński", "{jw} słów wyjaśnionych w 13 językach. Wszystkie słowa do JLPT N5–N1 i słowa, których często się szuka: słowa z anime i mangi, slang, wyrazy dźwiękonaśladowcze, przysłowia, japoński w biznesie, nazwy miejsc i japońskie imiona. Każde słowo ma czytanie, romaji, nagranie, przykładowe zdania z furiganą i krótki quiz."),
 ed=("Słownik angielski", "{ew} słów ze znaczeniami w 12 językach, wymową, przykładowymi zdaniami i synonimami."),
 co=("Kursy", "Słownictwo i czytanie do JLPT N5–N1 po wietnamsku, indonezyjsku, chińsku i koreańsku. Słownictwo, synonimy i czytanie akademickie do IELTS i TOEFL po wietnamsku, chińsku i koreańsku."),
 mw=("Karty pracy z matematyki", "dla {nk} programów nauczania w {nc} krajach i regionach, od przedszkola do ostatniej klasy szkoły, zawsze w języku danego kraju:", "Każdy temat ma krótkie wyjaśnienie, 100 zadań i kartę pracy z odpowiedziami do wydrukowania."),
 gm=("Gry", "Tangoda, gra w pisanie na klawiaturze do nauki hiragany, katakany i podstawowych słów japońskich, z nagraniami i znaczeniami w 9 językach."),
 h_you="Stworzone dla ciebie",
 you=[("Twój język.", "Wyjaśnienia są napisane w języku, który czytasz najlepiej."),
      ("Twój cel.", "Każda strona odpowiada prawdziwemu poziomowi egzaminu albo prawdziwej klasie, więc ćwiczysz tylko to, czego potrzebujesz."),
      ("Twoje tempo.", "Około 10 minut dziennie na telefonie. Zadania, w których się pomylisz, wracają, dopóki ich nie opanujesz."),
      ("Za darmo.", "Bez rejestracji i bez opłat. Twoje postępy są zapisywane w przeglądarce.")],
 h_exp="Na doświadczeniu 英語漬け.com",
 exp="英語漬け.com od wielu lat pomaga uczniom w Japonii: quizy ze słownictwa, gramatyka, czytanie, ćwiczenia z pisania i mówienia z AI oraz narzędzia dla szkół. Metoda opiera się na ponad 100 milionach rozwiązanych zadań. aplus daje ci tę samą metodę.",
 h_mis="Nasza misja",
 mis="Dobra nauka nie powinna zależeć od tego, gdzie mieszkasz ani ile możesz zapłacić. Tworzymy darmowe, jasne lekcje dla każdego kraju i każdego języka, żeby każdy mógł zacząć już dziś.",
 h_start="Zacznij naukę", start="Zacznij ›",
 h_op="Wydawca",
 op=[("Nazwa", "Aplus Inc. (えいぷら Aplus)"), ("Kraj", "Japonia"), ("Główny serwis", "英語漬け.com (eigo-duke.com)"), ("Strona", "https://www.apu2.com/"),
     ("Kontakt", "<a href=\"/mailform/\">Formularz kontaktowy</a> (w dowolnym języku). Zwykle odpowiadamy w ciągu kilku dni."),
     ("Społeczność", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">Japońska grupa na LINE</a>")],
 pp="Polityka prywatności", corp="Strona firmy",
)

T["th"] = dict(
 title="aplus | เรียนฟรี: คณิตศาสตร์ ภาษาญี่ปุ่น และภาษาอังกฤษ",
 desc="ใบงานคณิตศาสตร์ฟรีตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน ตั้งแต่ ป.1 ถึง ม.6 และหลักสูตรอื่นอีก {nk1} หลักสูตร พร้อมภาษาญี่ปุ่น (JLPT N5–N1) และภาษาอังกฤษ (IELTS, TOEFL) ไม่ต้องสมัครสมาชิก",
 h1="เรียนฟรี<br><em>ในแบบของคุณ</em>",
 hp="เลือกสิ่งที่ต้องการ อธิบายเป็นภาษาของคุณ ตรงกับการสอบหรือชั้นเรียนของคุณ",
 about="เกี่ยวกับเรา", lang="ภาษา",
 s_empty="ยังไม่มีคำนี้ในพจนานุกรม", s_j="พจนานุกรมภาษาญี่ปุ่น", s_e="พจนานุกรมภาษาอังกฤษ",
 s_words="{n} คำ", s_jph="ค้นหา (คันจิ คานะ โรมาจิ หรือความหมาย)", s_eph="ค้นหา (เช่น ability)",
 s_all="ดูคำทั้งหมด ›", s_btn="ค้นหา",
 p_learn="เรียน", p_prac="ฝึก", p_j="ภาษาญี่ปุ่น", p_e="ภาษาอังกฤษ", p_m="คณิตศาสตร์", p_my="ป.1 – ม.6",
 j_h="เรียนภาษาญี่ปุ่น", j_lead="พจนานุกรมภาษาญี่ปุ่น {jw} คำ อธิบายเป็นภาษาไทย มีคำอ่าน เสียง และประโยคตัวอย่าง ครบทุกคำของ JLPT N5–N1",
 j_dict="พจนานุกรมภาษาญี่ปุ่น", j_dict_s="{jw} คำ · ภาษาไทย", j_all="ทั้ง 13 ภาษา", j_all_s="คอร์สและพจนานุกรม",
 e_h="เรียนภาษาอังกฤษ", e_lead="คำศัพท์ IELTS และ TOEFL พร้อมพจนานุกรม {ew} คำ ที่มีความหมาย 12 ภาษา",
 e_dict="", e_dict_s="", e_all="ทั้ง 12 ภาษา", e_all_s="คอร์สและพจนานุกรม",
 m_h="ใบงานคณิตศาสตร์", m_sub="ตามหลักสูตรของประเทศและชั้นเรียนของคุณ",
 m_lead="ทุกหัวข้อเป็นไปตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน มีบทเรียนสั้น ๆ แบบฝึกหัด 100 ข้อ และใบงานสำหรับพิมพ์พร้อมเฉลย ใช้ได้ฟรีทั้งที่บ้านและในห้องเรียน",
 m_own="ภาษาไทย", m_oth="ประเทศอื่น", mine="สำหรับคุณ",
 feats=[("ภาษาของคุณ", "อธิบายเป็นภาษาของคุณ"), ("เป้าหมายของคุณ", "การสอบหรือชั้นเรียนของคุณ"),
        ("ทบทวนอย่างฉลาด", "ข้อที่ตอบผิดจะกลับมาอีก"), ("วันละ 10 นาที", "ฟรี ไม่ต้องสมัคร")],
 faq_h="คำถามที่พบบ่อย",
 faq=[("aplus ใช้ฟรีไหม", "ใช่ บทเรียน แบบฝึกหัด เสียง และใบงานทั้งหมดใช้ได้ฟรี ไม่ต้องสมัครสมาชิก"),
      ("เรียนอะไรได้บ้าง", "คณิตศาสตร์ตามหลักสูตรแกนกลางฯ ตั้งแต่ ป.1 ถึง ม.6 ภาษาญี่ปุ่นสำหรับ JLPT N5–N1 และภาษาอังกฤษสำหรับ IELTS และ TOEFL พจนานุกรมภาษาญี่ปุ่นมี {jw} คำ อธิบายเป็นภาษาไทย"),
      ("ใบงานตรงกับหลักสูตรของโรงเรียนไหม", "ตรง ทุกหัวข้อเป็นไปตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พุทธศักราช 2551 (ฉบับปรับปรุง พ.ศ. 2560) และเรียงตามหนังสือเรียนของ สสวท. แต่ละหัวข้อมีบทเรียนสั้น ๆ แบบฝึกหัด 100 ข้อ และใบงานพร้อมเฉลย"),
      ("ควรเรียนวันละเท่าไร", "ประมาณ 10 นาที ข้อที่ตอบผิดจะกลับมาให้ทำอีกจนกว่าจะจำได้"),
      ("ใครเป็นผู้จัดทำ aplus", "Aplus Inc. จากประเทศญี่ปุ่น ทีมผู้สร้าง 英語漬け.com ที่มีผู้ใช้มากกว่า 3 ล้านคนต่อปี")],
 dc_k="ชุมชนฟรี", dc_h="ถามเรื่องภาษาญี่ปุ่นใน Discord", dc_p="ติดคำศัพท์ ไวยากรณ์ หรือประโยคในอนิเมะใช่ไหม ถามผู้เรียนจากทั่วโลกได้เลย เขียนภาษาอะไรก็ได้", dc_b="เข้าร่วม Discord",
 ln_k="มีเฉพาะที่ aplus", ln_h="คุยภาษาญี่ปุ่นกับคนญี่ปุ่น", ln_p="กลุ่ม LINE ของเราใช้ภาษาญี่ปุ่น เขียนเป็นภาษาญี่ปุ่นแล้วคนญี่ปุ่นจะตอบ ประโยคสั้น ๆ ก็ได้", ln_b="เข้าร่วม LINE",
 more="มีคำศัพท์และใบงานใหม่เพิ่มทุกเดือน",
 f_j="ภาษาญี่ปุ่น", f_e="ภาษาอังกฤษ", f_g="เกม", f_m="ใบงานคณิตศาสตร์", f_a="เกี่ยวกับเรา", f_p="ความเป็นส่วนตัว", f_c="ติดต่อเรา",
 ld_list="สิ่งที่เรียนได้ใน aplus", ld_j="พจนานุกรมภาษาญี่ปุ่น (ภาษาไทย)", ld_e="พจนานุกรมภาษาอังกฤษ 12 ภาษา", ld_m="ใบงานคณิตศาสตร์",
)
A["th"] = dict(
 title="เกี่ยวกับ aplus | เรียนฟรี เหมาะกับผู้เรียนแต่ละคน",
 desc="aplus เป็นเว็บไซต์เรียนฟรีจากประเทศญี่ปุ่น มีใบงานคณิตศาสตร์ตามหลักสูตร {nk} หลักสูตรใน {nc} ประเทศและภูมิภาค พจนานุกรมภาษาญี่ปุ่นและภาษาอังกฤษ คอร์ส JLPT IELTS TOEFL และเกม เป็นฉบับนานาชาติของ 英語漬け.com",
 h1="เรียนฟรี เหมาะกับผู้เรียนแต่ละคน",
 lead="aplus เป็นเว็บไซต์เรียนฟรีจากประเทศญี่ปุ่น คุณเลือกสิ่งที่ต้องการได้ ทั้งคณิตศาสตร์ในโรงเรียน ภาษาญี่ปุ่น หรือภาษาอังกฤษ เรียนเป็นภาษาของคุณ ตามระดับของคุณ ตรงกับการสอบหรือชั้นเรียนของคุณ ไม่ต้องสมัคร ไม่มีค่าใช้จ่าย",
 stats=[("3 ล้าน+", "ผู้เรียนต่อปีใน 英語漬け.com"), ("100 ล้าน+", "ข้อที่ถูกตอบแล้ว"), ("2024", "Japan e-Learning Award รางวัลพิเศษด้านการสอนภาษาอังกฤษ")],
 h_what="สิ่งที่คุณเรียนได้",
 jd=("พจนานุกรมภาษาญี่ปุ่น", "{jw} คำ อธิบายเป็น 13 ภาษา รวมภาษาไทย มีทุกคำของ JLPT N5–N1 และคำที่คนค้นหาบ่อย เช่น คำในอนิเมะและมังงะ คำแสลง คำเลียนเสียง สุภาษิต ภาษาญี่ปุ่นธุรกิจ ชื่อสถานที่และชื่อคนญี่ปุ่น ทุกคำมีคำอ่าน โรมาจิ เสียง ประโยคตัวอย่างพร้อมฟุริงานะ และแบบทดสอบสั้น ๆ"),
 ed=("พจนานุกรมภาษาอังกฤษ", "{ew} คำ มีความหมาย 12 ภาษา คำอ่าน ประโยคตัวอย่าง และคำพ้องความหมาย"),
 co=("คอร์ส", "คำศัพท์และการอ่าน JLPT N5–N1 เป็นภาษาเวียดนาม อินโดนีเซีย จีน และเกาหลี คำศัพท์ คำพ้องความหมาย และการอ่านเชิงวิชาการสำหรับ IELTS และ TOEFL เป็นภาษาเวียดนาม จีน และเกาหลี"),
 mw=("ใบงานคณิตศาสตร์", "ตาม {nk} หลักสูตรใน {nc} ประเทศและภูมิภาค ตั้งแต่อนุบาลจนถึงชั้นปีสุดท้าย เป็นภาษาของแต่ละประเทศ:", "ทุกหัวข้อมีบทเรียนสั้น ๆ แบบฝึกหัด 100 ข้อ และใบงานสำหรับพิมพ์พร้อมเฉลย"),
 gm=("เกม", "Tangoda เกมพิมพ์ฝึกฮิรางานะ คาตากานะ และคำภาษาญี่ปุ่นพื้นฐาน มีเสียงและความหมาย 9 ภาษา"),
 h_you="ทำมาเพื่อคุณ",
 you=[("ภาษาของคุณ", "คำอธิบายเขียนเป็นภาษาที่คุณอ่านได้ดีที่สุด"),
      ("เป้าหมายของคุณ", "ทุกหน้าตรงกับระดับการสอบหรือชั้นเรียนจริง คุณจึงฝึกเฉพาะสิ่งที่ต้องใช้"),
      ("จังหวะของคุณ", "วันละประมาณ 10 นาทีบนมือถือ ข้อที่ตอบผิดจะกลับมาจนกว่าคุณจะทำได้"),
      ("ฟรี", "ไม่ต้องสมัคร ไม่มีค่าใช้จ่าย ความก้าวหน้าจะบันทึกไว้ในเบราว์เซอร์ของคุณ")],
 h_exp="สร้างจากประสบการณ์ของ 英語漬け.com",
 exp="英語漬け.com ช่วยผู้เรียนในญี่ปุ่นมาหลายปี ทั้งแบบทดสอบคำศัพท์ ไวยากรณ์ การอ่าน การฝึกเขียนและพูดด้วย AI และเครื่องมือสำหรับโรงเรียน วิธีเรียนของเรามาจากข้อมูลการตอบคำถามมากกว่า 100 ล้านข้อ aplus นำวิธีเดียวกันนี้มาให้คุณ",
 h_mis="พันธกิจของเรา",
 mis="การเรียนที่ดีไม่ควรขึ้นอยู่กับว่าคุณอยู่ที่ไหนหรือจ่ายได้เท่าไร เราทำบทเรียนฟรีที่เข้าใจง่ายสำหรับทุกประเทศและทุกภาษา เพื่อให้ทุกคนเริ่มเรียนได้ตั้งแต่วันนี้",
 h_start="เริ่มเรียน", start="เริ่มเรียน ›",
 h_op="ผู้ให้บริการ",
 op=[("ชื่อ", "Aplus Inc. (えいぷら Aplus)"), ("ประเทศ", "ญี่ปุ่น"), ("บริการหลัก", "英語漬け.com (eigo-duke.com)"), ("เว็บไซต์", "https://www.apu2.com/"),
     ("ติดต่อ", "<a href=\"/mailform/\">แบบฟอร์มติดต่อ</a> (ภาษาอะไรก็ได้) โดยปกติเราตอบภายในไม่กี่วัน"),
     ("ชุมชน", "<a href=\"{line}\" target=\"_blank\" rel=\"noopener\">กลุ่ม LINE ภาษาญี่ปุ่น</a>")],
 pp="นโยบายความเป็นส่วนตัว", corp="เว็บไซต์บริษัท",
)

# ------------------------------------------------------------------ 2026-12-08：算数だけでなく 理科・英語・情報も
# (title, desc の置き換え (古い, 新しい), 学習帳の名前（m_h・f_m・ld_m・about の見出し）)
SCHOOL = {
 "en": ("aplus | Free learning made for you: quizzes & worksheets for school and exams, English and Japanese",
        ("and maths worksheets for", "and quizzes & worksheets in maths, science, English and computing for"), "Quizzes & Worksheets"),
 "vi": ("aplus | Học miễn phí: toán, khoa học, tiếng Anh, tin học và tiếng Nhật",
        ("Bài tập toán miễn phí", "Bài tập toán, khoa học, tiếng Anh và tin học miễn phí"), "Phiếu bài tập"),
 "id": ("aplus | Belajar gratis: matematika, IPA, bahasa Inggris, informatika dan bahasa Jepang",
        ("Latihan soal matematika", "Latihan soal matematika, IPA, bahasa Inggris dan informatika"), "Lembar kerja"),
 "zh": ("aplus | 免费学习：数学、科学、英语、信息科技和日语",
        ("免费数学练习", "免费数学、科学、英语和信息科技练习"), "练习题"),
 "tw": ("aplus | 免費學習：數學、自然科學、英語、資訊科技和日語",
        ("免費數學練習", "免費數學、自然科學、英語和資訊科技練習"), "學習單"),
 "ko": ("aplus | 무료로 배우기: 수학, 과학, 영어, 정보, 일본어",
        ("무료 수학 학습지", "무료 수학·과학·영어·정보 학습지"), "학습지"),
 "de": ("aplus | Kostenlos lernen: Mathe, Naturwissenschaften, Englisch, Informatik und Japanisch",
        ("Kostenlose Mathe-Arbeitsblätter", "Kostenlose Arbeitsblätter für Mathe, Naturwissenschaften, Englisch und Informatik"), "Arbeitsblätter"),
 "fr": ("aplus | Apprendre gratuitement : maths, sciences, anglais, informatique et japonais",
        ("Fiches de maths gratuites", "Fiches gratuites de maths, sciences, anglais et informatique"), "Fiches d’exercices"),
 "it": ("aplus | Imparare gratis: matematica, scienze, inglese, informatica e giapponese",
        ("Schede di matematica gratuite", "Schede gratuite di matematica, scienze, inglese e informatica"), "Schede didattiche"),
 "es": ("aplus | Aprende gratis: matemáticas, ciencias, inglés, tecnología digital y japonés",
        ("Fichas de matemáticas gratis", "Fichas gratis de matemáticas, ciencias, inglés y tecnología digital"), "Fichas"),
 "pt": ("aplus | Aprenda de graça: matemática, ciências, inglês, computação e japonês",
        ("Atividades de matemática grátis", "Atividades grátis de matemática, ciências, inglês e computação"), "Atividades"),
 "tr": ("aplus | Ücretsiz öğren: matematik, fen bilimleri, İngilizce, bilişim ve Japonca",
        ("ücretsiz matematik çalışma kâğıtları", "ücretsiz matematik, fen bilimleri, İngilizce ve bilişim çalışma kâğıtları"), "Çalışma kâğıtları"),
 "sv": ("aplus | Lär dig gratis: matematik, NO, engelska, programmering och japanska",
        ("Gratis arbetsblad i matematik", "Gratis arbetsblad i matematik, NO, engelska och programmering"), "Arbetsblad"),
 "nl": ("aplus | Gratis leren: rekenen-wiskunde, natuur en techniek, Engels, informatica en Japans",
        ("Gratis werkbladen rekenen en wiskunde", "Gratis werkbladen rekenen en wiskunde, natuur en techniek, Engels en informatica"), "Werkbladen"),
 "pl": ("aplus | Ucz się za darmo: matematyka, przyroda, angielski, informatyka i japoński",
        ("Darmowe karty pracy z matematyki", "Darmowe karty pracy z matematyki, przyrody, angielskiego i informatyki"), "Karty pracy"),
 "th": ("aplus | เรียนฟรี: คณิตศาสตร์ วิทยาศาสตร์ ภาษาอังกฤษ วิทยาการคำนวณ และภาษาญี่ปุ่น",
        ("ใบงานคณิตศาสตร์ฟรี", "ใบงานฟรีวิชาคณิตศาสตร์ วิทยาศาสตร์ ภาษาอังกฤษ และวิทยาการคำนวณ"), "ใบงาน"),
 "nb": ("aplus | Lær gratis: matematikk, naturfag, engelsk, programmering og japansk",
        ("Gratis arbeidsark i matematikk", "Gratis arbeidsark i matematikk, naturfag, engelsk og programmering"), "Arbeidsark"),
 "da": ("aplus | Lær gratis: matematik, naturfag, engelsk, programmering og japansk",
        ("Gratis arbejdsark i matematik", "Gratis arbejdsark i matematik, naturfag, engelsk og programmering"), "Arbejdsark"),
}
for _L, (_t, (_a, _b), _w) in SCHOOL.items():
    assert _a in T[_L]["desc"], _L
    T[_L]["title"], T[_L]["desc"] = _t, T[_L]["desc"].replace(_a, _b)
    T[_L]["m_h"] = T[_L]["f_m"] = T[_L]["ld_m"] = _w
    A[_L]["mw"] = (_w,) + tuple(A[_L]["mw"][1:])
T["en"]["m_lead"] = ("Maths, science, English and computing. Each topic follows your country's curriculum and has a short lesson, "
                     "100 practice questions and a printable worksheet. Free for home and the classroom.")
A["en"]["desc"] = A["en"]["desc"].replace("maths worksheets for", "maths, science, English and computing quizzes & worksheets for")
A["en"]["mw"] = (A["en"]["mw"][0], A["en"]["mw"][1], "Maths, science, English and computing. " + A["en"]["mw"][2])
T["en"]["p_m"] = "Quizzes & Worksheets"
# 「何を学べる？」の答えにも 理科・英語・情報
for _L, (_a, _b) in {
 "vi": ("Toán theo", "Toán, khoa học, tiếng Anh và tin học theo"),
 "id": ("Matematika sesuai", "Matematika, IPA, bahasa Inggris dan informatika sesuai"),
 "zh": ("符合课程标准的数学", "符合课程标准的数学、科学、英语和信息科技"),
 "tw": ("符合課綱的數學", "符合課綱的數學、自然科學、英語和資訊科技"),
 "ko": ("교육과정에 맞춘 수학", "교육과정에 맞춘 수학·과학·영어·정보"),
 "de": ("Mathe nach dem", "Mathe, Naturwissenschaften, Englisch und Informatik nach dem"),
 "fr": ("Les maths selon", "Les maths, les sciences, l’anglais et l’informatique selon"),
 "it": ("La matematica secondo", "Matematica, scienze, inglese e informatica secondo"),
 "es": ("Matemáticas según", "Matemáticas, ciencias, inglés y tecnología digital según"),
 "pt": ("Matemática de acordo", "Matemática, ciências, inglês e computação de acordo"),
 "tr": ("göre matematik,", "göre matematik, fen bilimleri, İngilizce ve bilişim;"),
 "sv": ("Matematik enligt", "Matematik, NO, engelska och programmering enligt"),
 "nl": ("Rekenen en wiskunde volgens", "Rekenen en wiskunde, natuur en techniek, Engels en informatica volgens"),
 "pl": ("Matematyki zgodnej", "Matematyki, przyrody, angielskiego i informatyki zgodnie"),
 "th": ("คณิตศาสตร์ตามหลักสูตร", "คณิตศาสตร์ วิทยาศาสตร์ ภาษาอังกฤษ และวิทยาการคำนวณตามหลักสูตร"),
 "nb": ("Matematikk etter", "Matematikk, naturfag, engelsk og programmering etter"),
 "da": ("Matematik efter", "Matematik, naturfag, engelsk og programmering efter"),
}.items():
    _q, _ans = T[_L]["faq"][1]
    assert _a in _ans, _L
    T[_L]["faq"][1] = (_q, _ans.replace(_a, _b, 1))
_q, _ans = T["en"]["faq"][1]
assert "We also have maths worksheets for" in _ans
T["en"]["faq"][1] = (_q, _ans.replace("We also have maths worksheets for", "We also have maths, science, English and computing quizzes & worksheets for"))

# 問い合わせのカード（Discord・LINE の上）: (k, h, p, b)
CONTACT = {
 "en": ("Contact", "Questions or ideas? Write to us", "Found a mistake, want a new subject or have a request? Send us a message in any language. We usually reply within a few days.", "Contact us"),
 "de": ("Kontakt", "Fragen oder Ideen? Schreib uns", "Einen Fehler gefunden, ein neues Fach gewünscht oder eine Bitte? Schreib uns in jeder Sprache. Wir antworten meist innerhalb weniger Tage.", "Nachricht senden"),
 "fr": ("Contact", "Une question, une idée ? Écris-nous", "Tu as trouvé une erreur, tu veux une nouvelle matière ou tu as une demande ? Écris-nous dans n’importe quelle langue. Nous répondons en général en quelques jours.", "Nous écrire"),
 "it": ("Contatti", "Domande o idee? Scrivici", "Hai trovato un errore, vuoi una nuova materia o hai una richiesta? Scrivici in qualsiasi lingua. Di solito rispondiamo in pochi giorni.", "Scrivici"),
 "es": ("Contacto", "¿Preguntas o ideas? Escríbenos", "¿Has encontrado un error, quieres una asignatura nueva o tienes una petición? Escríbenos en cualquier idioma. Solemos responder en pocos días.", "Escríbenos"),
 "pt": ("Contato", "Dúvidas ou ideias? Fale com a gente", "Achou um erro, quer uma nova matéria ou tem um pedido? Escreva em qualquer idioma. Costumamos responder em poucos dias.", "Enviar mensagem"),
 "tr": ("İletişim", "Soruların ya da fikirlerin mi var? Bize yaz", "Bir hata mı buldun, yeni bir ders mi istiyorsun ya da bir isteğin mi var? Bize istediğin dilde yaz. Genellikle birkaç gün içinde yanıt veriyoruz.", "Mesaj gönder"),
 "ja": ("お問い合わせ", "ご質問・ご要望はこちらから", "まちがいを見つけた、新しい教科がほしい、こんな機能がほしい。どの言語でも送れます。ふつうは数日以内にお返事します。", "お問い合わせフォーム"),
 "vi": ("Liên hệ", "Có câu hỏi hay ý tưởng? Hãy viết cho chúng tôi", "Bạn thấy lỗi, muốn có môn học mới hay có yêu cầu? Hãy gửi tin nhắn bằng bất kỳ ngôn ngữ nào. Chúng tôi thường trả lời trong vài ngày.", "Gửi tin nhắn"),
 "id": ("Kontak", "Ada pertanyaan atau ide? Tulis ke kami", "Menemukan kesalahan, ingin mata pelajaran baru, atau punya permintaan? Kirim pesan dalam bahasa apa pun. Biasanya kami membalas dalam beberapa hari.", "Kirim pesan"),
 "zh": ("联系我们", "有问题或建议？欢迎来信", "发现错误、想要新科目或有其他需求？可以用任何语言给我们留言。我们通常会在几天内回复。", "联系我们"),
 "tw": ("聯絡我們", "有問題或建議？歡迎來信", "發現錯誤、想要新科目或有其他需求？可以用任何語言留言給我們。我們通常會在幾天內回覆。", "聯絡我們"),
 "ko": ("문의", "질문이나 아이디어가 있나요? 보내 주세요", "틀린 곳을 찾았거나 새 과목이 필요하거나 요청이 있나요? 어떤 언어로든 보내 주세요. 보통 며칠 안에 답장합니다.", "문의하기"),
 "sv": ("Kontakt", "Frågor eller idéer? Skriv till oss", "Har du hittat ett fel, vill du ha ett nytt ämne eller har du en önskan? Skriv till oss på vilket språk som helst. Vi svarar oftast inom några dagar.", "Skicka meddelande"),
 "nb": ("Kontakt", "Spørsmål eller ideer? Skriv til oss", "Har du funnet en feil, vil du ha et nytt fag eller har du et ønske? Skriv til oss på hvilket som helst språk. Vi svarer som regel innen noen dager.", "Send melding"),
 "da": ("Kontakt", "Spørgsmål eller idéer? Skriv til os", "Har du fundet en fejl, vil du have et nyt fag, eller har du et ønske? Skriv til os på et hvilket som helst sprog. Vi svarer som regel inden for et par dage.", "Send besked"),
 "nl": ("Contact", "Vragen of ideeën? Schrijf ons", "Een fout gevonden, een nieuw vak gewenst of een verzoek? Stuur ons een bericht in elke taal. We antwoorden meestal binnen een paar dagen.", "Stuur een bericht"),
 "pl": ("Kontakt", "Pytania lub pomysły? Napisz do nas", "Znalazłeś błąd, chcesz nowego przedmiotu albo masz prośbę? Napisz do nas w dowolnym języku. Zwykle odpowiadamy w ciągu kilku dni.", "Napisz do nas"),
 "th": ("ติดต่อเรา", "มีคำถามหรือไอเดีย? เขียนถึงเรา", "พบข้อผิดพลาด อยากได้วิชาใหม่ หรือมีคำขอ? ส่งข้อความถึงเราได้ทุกภาษา โดยปกติเราจะตอบภายในไม่กี่วัน", "ส่งข้อความ"),
}
for _L, (_k, _h, _p, _b) in CONTACT.items():
    T[_L].update(ct_k=_k, ct_h=_h, ct_p=_p, ct_b=_b)

# 学校の教科の見出し: どのページにもクイズと印刷プリントがあるので「クイズとプリント」
QUIZ_WS = {"vi": "Trắc nghiệm và phiếu bài tập", "id": "Kuis dan lembar kerja", "zh": "测验与练习题", "tw": "測驗與學習單",
           "ko": "퀴즈와 학습지", "de": "Quiz und Arbeitsblätter", "fr": "Quiz et fiches d’exercices", "it": "Quiz e schede didattiche",
           "es": "Quiz y fichas", "pt": "Quiz e atividades", "tr": "Test ve çalışma kâğıtları", "sv": "Quiz och arbetsblad",
           "nl": "Quizzen en werkbladen", "pl": "Quizy i karty pracy", "th": "แบบทดสอบและใบงาน", "nb": "Quiz og arbeidsark", "da": "Quiz og arbejdsark"}
for _L, _w in QUIZ_WS.items():
    T[_L]["m_h"] = T[_L]["f_m"] = T[_L]["ld_m"] = _w
    A[_L]["mw"] = (_w,) + tuple(A[_L]["mw"][1:])

# 英語: メニューは短く、見出しは学校と試験の両方
T["en"]["m_h"] = T["en"]["ld_m"] = "Quizzes & worksheets for school and exams"
A["en"]["mw"] = (T["en"]["m_h"],) + tuple(A["en"]["mw"][1:])


# ---- スペイン語の国別トップ（英語の /us/ /uk/ と同じ）：/es-es/ /es-mx/ /es-ar/。中身は T["es"]、その国の教科だけ
VAR = {"es-es": ("es", "es", "es-ES", "es_ES", "Español (España)"),
       "es-mx": ("es", "mx", "es-MX", "es_MX", "Español (México)"),
       "es-ar": ("es", "ar", "es-AR", "es_AR", "Español (Argentina)")}
VAR_BASE = {k: v[0] for k, v in VAR.items()}
_VT = {
 "es-es": dict(title="aplus España | Fichas gratis de matemáticas, lengua, ciencias, inglés y tecnología (LOMLOE)",
               desc="Fichas gratis según la LOMLOE, de 1.º de Primaria a 2.º de Bachillerato: matemáticas, lengua, ciencias, inglés y tecnología, con práctica para la PAU. Cada tema tiene una lección corta, preguntas con respuestas y una ficha para imprimir. Sin registro.",
               h1="Fichas gratis<br><em>para cada curso.</em>"),
 "es-mx": dict(title="aplus México | Fichas gratis de matemáticas, español, ciencias, inglés y cultura digital (NEM)",
               desc="Fichas gratis según la Nueva Escuela Mexicana, de preescolar a bachillerato: matemáticas, español, ciencias, inglés y cultura digital, con práctica para el EXANI-II. Cada tema tiene una lección corta, preguntas con respuestas y una ficha para imprimir. Sin registro.",
               h1="Fichas gratis<br><em>para cada grado.</em>"),
 "es-ar": dict(title="aplus Argentina | Fichas gratis de matemática, lengua, ciencias, inglés y educación digital (NAP)",
               desc="Fichas gratis según los NAP, de 1.er grado a 6.º año: matemática, lengua, ciencias naturales, inglés y educación digital. Cada tema tiene una lección corta, preguntas con respuestas y una ficha para imprimir. Sin registro.",
               h1="Fichas gratis<br><em>para cada grado y año.</em>"),
}
for _v, (_b, _c, _hl, _loc, _lab) in VAR.items():
    T[_v] = dict(T[_b], **_VT[_v])
    A[_v] = A[_b]
    OWN[_v] = [_c]
    CC[_v] = CC[_b]
    HREFLANG[_v] = _hl
    LOCALE[_v] = _loc
    if _b in DICT_J: DICT_J.add(_v)
    if _b in DICT_E: DICT_E.add(_v)
_i = [k for k, _ in SEL].index("es") + 1
SEL[_i:_i] = [(_v, VAR[_v][4]) for _v in VAR]

# ------------------------------------------------------------------ Alberta (2026-12-18)
_ins("ca-bc", ("ca-ab", "/worksheets/ca-ab/math/", "en", "Kindergarten – Mathematics 31 · Alberta curriculum"))
OWN["en"].insert(OWN["en"].index("ca-bc") + 1, "ca-ab")
SHORT["ca-ab"] = "K – Math 31"
for _L, _v in {"ja": "カナダ・アルバータ州", "zh": "加拿大·艾伯塔省", "tw": "加拿大・亞伯達省", "ko": "캐나다 · 앨버타주",
               "th": "แคนาดา · แอลเบอร์ตา"}.items():
    CC[_L]["ca-ab"] = _v
for _L in LANGS:
    CC[_L].setdefault("ca-ab", CC[_L]["ca-bc"].split("·")[0].rstrip() + " · Alberta")
assert all(set(CC[L]) == {m[0] for m in MATH} for L in LANGS)
NK = len(MATH)
NC = len({m[0].split("-")[0] for m in MATH})

# ---- Top and About without 英語漬け.com (except Japanese), what you can learn (2026-12-19)
import top_data_about as _tda
_tda.apply(T, A)
