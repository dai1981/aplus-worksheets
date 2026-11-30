# -*- coding: utf-8 -*-
"""
Language pack: German (Deutschland, Schweiz) for the English generators (en_core, en_vocab, en_read).
Instructions and explanations in German, du-Form, kurze Sätze. Deutsche Anführungszeichen „…“.
"""
from ws_common import svg_wrap

T = {
    # instructions
    "fill": "Ergänze:", "fill_neg": "Ergänze die Verneinung:", "fill_q": "Ergänze die Frage:", "fill_fact": "Ergänze:",
    "fill_wh": "Welches Fragewort fehlt?", "fill_plural": "Ergänze den Plural von „{w}“:", "fill_tag": "Ergänze das Frageanhängsel:",
    "fill_article": "Ergänze den Artikel:", "no_article": "kein Artikel",
    "which_right": "Welcher Satz ist richtig?", "which_q": "Welche Frage ist richtig?", "which_order": "Welcher Satz hat die richtige Wortstellung?",
    "answer": "Welche Antwort passt?", "ff_to_en": "Was heißt „{w}“ auf Englisch?", "ff_to_l1": "Was bedeutet das englische Wort „{w}“?",
    "ff_e": "„{w}“ = {good}. Falscher Freund: {false} bedeutet „{l1f}“.", "ff_e2": "{w} = „{l1f}“. Falscher Freund: „{l1}“ heißt auf Englisch {good}.", "which_word": "Welches Wort passt zur Erklärung?", "look": "Schau dir das Bild an:", "what_time": "Wie spät ist es?",
    "plural": "Wie heißt der Plural von „{w}“?", "he_form": "Wie heißt die Form von „{w}“ bei he, she und it?",
    "ing_form": "Wie heißt die -ing-Form von „{w}“?", "past_of": "Wie heißt die Simple-past-Form von „{w}“?",
    "pp_of": "Wie heißt das Partizip (3. Form) von „{w}“?", "comp_of": "Wie heißt der Komparativ von „{w}“?",
    "sup_of": "Wie heißt der Superlativ von „{w}“?", "a_an_q": "Welche Form ist richtig?",
    "num_word": "Wie schreibt man {n} auf Englisch?", "word_num": "Welche Zahl ist „{w}“?", "ord_word": "Wie schreibt man {n} als Wort?",
    "ord_short": "Wie kürzt man „{w}“ ab?", "say_date": "Wie sagt man das Datum {d} auf Englisch?", "say_price": "Wie sagt man {n}?",
    "day_after": "Welcher Tag kommt nach {w}?", "month_after": "Welcher Monat kommt nach {w}?", "month_n": "Wie heißt der {n}. Monat des Jahres?",
    "spell_right": "Welches Wort ist richtig geschrieben?", "to_passive": "Wie heißt der Satz im Passiv? „{s}“",
    "report": "{n} sagt: „{d}“", "report_q": "{n} fragt: „{d}“", "report_cmd": "{n} sagt: „{d}“",
    "near": "in der Nähe", "far": "weiter weg", "plural_w": "Plural", "singular_w": "Singular",
    # be, have got
    "be": "Zu „{subj}“ gehört „{form}“: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Verneinung von be: am not, isn’t, aren’t. {s}",
    "be_q": "In Fragen steht die Form von be vorne: {s}",
    "be_short": "Kurzantwort mit be: {s} Bei Yes keine Kurzform am Ende (Yes, I am).",
    "have_got": "Bei he, she und it heißt es has got, sonst have got: {s}",
    "have_got_neg": "Verneinung: hasn’t got (he, she, it), sonst haven’t got. {s}",
    "have_got_q": "Fragen mit have got: Has/Have steht vorne, got bleibt hinter dem Subjekt. {s}",
    # plural
    "plural_s": "Meist hängt man -s an: {sg} → {pl}.",
    "plural_es": "Nach s, x, ch, sh und o hängt man -es an: {sg} → {pl}.",
    "plural_ies": "Konsonant + y: y wird zu -ies. {sg} → {pl}.",
    "plural_ves": "Bei manchen Wörtern auf -f oder -fe wird daraus -ves: {sg} → {pl}.",
    "plural_irr": "Unregelmäßiger Plural, den man lernen muss: {sg} → {pl}.",
    "plural_same": "Singular und Plural sind gleich: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "„an“ steht vor einem Vokal-Laut: {s}.", "a_an_a": "„a“ steht vor einem Konsonanten-Laut: {s}. Es zählt der Laut, nicht der Buchstabe.",
    # possessive
    "poss_det": "Für „{who}“ steht der Begleiter „{form}“.",
    "gen_sg": "Besitz mit ’s: {s}.", "gen_pl": "Bei Plural auf -s steht nur der Apostroph: {s}.", "gen_irr": "Plural ohne -s bekommt ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = Singular, these/those = Plural; this/these = nah, that/those = weiter weg)",
    # simple present
    "ps_3sg": "He, she, it – das „s“ muss mit: {s}",
    "ps_base": "Bei {subj} bleibt das Verb ohne -s: {s}",
    "ps_spell": "{w} → {form}. Nach s, x, ch, sh, o: -es. Konsonant + y: -ies.",
    "ps_neg": "Verneinung im Simple Present: doesn’t (he, she, it), sonst don’t + Grundform. {s}",
    "ps_q": "Fragen im Simple Present mit Does (he, she, it) oder Do + Grundform: {s}",
    "ps_short": "Kurzantwort mit do/does: {s}",
    "freq": "Häufigkeitsadverbien stehen vor dem Vollverb: {s}",
    "freq_be": "Nach be (am, is, are) steht das Häufigkeitsadverb dahinter: {s}",
    # can
    "can_fact": "{s}", "can_form": "Nach can kommt die Grundform ohne to und ohne -s: {s}",
    "can_q": "Fragen mit can: Can steht vorne, ohne do: {s}", "can_short": "Kurzantwort mit can: {s}",
    # question words
    "wh_what": "What = was. {s}", "wh_where": "Where = wo/wohin. {s}", "wh_when": "When = wann. {s}", "wh_who": "Who = wer. {s}",
    "wh_why": "Why = warum. Die Antwort beginnt oft mit Because. {s}", "wh_how": "How = wie. {s}", "wh_how_old": "How old = wie alt. {s}",
    "wh_how_many": "How many = wie viele (zählbar). {s}", "wh_how_much": "How much = wie viel / was kostet. {s}", "wh_whose": "Whose = wessen. {s}",
    "wh_which": "Which = welche(r) aus einer Auswahl. {s}", "wh_what_time": "What time = um wie viel Uhr. {s}", "wh_how_often": "How often = wie oft. {s}",
    "wh_how_long": "How long = wie lange. {s}",
    # prepositions
    "pt_at": "at für Uhrzeiten und feste Zeitpunkte (at night, at the weekend): {s}",
    "pt_on": "on für Tage und Daten: {s}", "pt_in": "in für Monate, Jahre, Jahreszeiten und Tageszeiten: {s}",
    "pp_place": "Das passende Wort für die Lage ist „{w}“.",
    # progressive
    "prog": "Present Progressive: am/is/are + -ing für etwas, das gerade passiert. {s}",
    "ing_spell": "{w} → {form}. Stummes -e fällt weg, -ie wird zu -y, nach kurzem betontem Vokal wird der Konsonant verdoppelt.",
    "prog_q": "Frage: am/is/are vor das Subjekt: {s}", "prog_neg": "Verneinung: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "„{sig}“ zeigt: Es passiert gerade → Present Progressive.",
    "sop_hab": "„{sig}“ zeigt: Es passiert regelmäßig → Simple Present.",
    # past
    "was_were": "Simple Past von be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Regelmäßiges Verb: -ed anhängen ({w} → {form}). {s}", "past_irr": "Unregelmäßiges Verb: {w} → {form}. {s}",
    "past_neg": "Verneinung im Simple Past: didn’t + Grundform. {s}", "past_q": "Fragen im Simple Past: Did + Grundform. {s}",
    "past_prog": "Past Progressive (was/were + -ing) für die längere Handlung, die gerade lief: {s}",
    "when_while_when": "when leitet meist die kurze, plötzliche Handlung ein: {s}",
    "when_while_while": "while leitet die längere Handlung ein, die gerade lief: {s}",
    # some / any, much / many
    "sa_pos": "some in bejahten Sätzen: {s}", "sa_neg": "any in verneinten Sätzen: {s}", "sa_q": "any in Fragen: {s}",
    "sa_offer": "some in Angeboten und Bitten: {s}",
    "mm_count": "„{w}“ kann man zählen → many.", "mm_unc": "„{w}“ kann man nicht zählen → much.",
    "mm_lot": "In bejahten Sätzen sagt man meist a lot of: a lot of {w}.",
    "fl_count": "„{w}“ ist zählbar → (a) few. a few = einige, few = wenige.", "fl_unc": "„{w}“ ist nicht zählbar → (a) little. a little = etwas, little = wenig.",
    # comparison
    "comp_short": "Kurzes Adjektiv: -er. {w} → {form}.", "comp_y": "Konsonant + y wird zu -ier: {w} → {form}.",
    "comp_double": "Kurzer Vokal + Konsonant: Konsonant verdoppeln: {w} → {form}.", "comp_e": "Endet auf -e: nur -r: {w} → {form}.",
    "comp_long": "Langes Adjektiv: more + Adjektiv: {w} → {form}.", "comp_irr": "Unregelmäßig: {w} → {form}.",
    "sup_short": "Kurzes Adjektiv: the …-est. {w} → {form}.", "sup_y": "Konsonant + y wird zu -iest: {w} → {form}.",
    "sup_double": "Kurzer Vokal + Konsonant: Konsonant verdoppeln: {w} → {form}.", "sup_e": "Endet auf -e: nur -st: {w} → {form}.",
    "sup_long": "Langes Adjektiv: the most + Adjektiv: {w} → {form}.", "sup_irr": "Unregelmäßig: {w} → {form}.",
    "than": "Beim Vergleich heißt „als“ than (nicht then): {s}", "as_as": "„so … wie“ heißt as … as: {s}",
    # future
    "going_to": "going to-Future für Pläne: am/is/are going to + Grundform. {s}",
    "going_sign": "Man sieht schon jetzt, dass es passieren wird → going to.",
    "will_pred": "will für Vermutungen über die Zukunft: {s}", "will_offer": "will für spontane Angebote: {s}",
    "will_spont": "will für spontane Entscheidungen: {s}", "will_promise": "will für Versprechen: {s}", "will_fact": "will für Tatsachen in der Zukunft: {s}",
    "fut_arr": "Present Progressive für feste Verabredungen in der Zukunft: {s}",
    "fut_timetable": "Simple Present für Fahrpläne und feste Zeiten: {s}",
    # pronouns
    "obj_pron": "Für „{w}“ steht hier das Objektpronomen „{form}“.", "poss_pron": "„{form}“ steht allein (ohne Nomen): It’s {det} {w} → It’s {form}.",
    "reflex": "Reflexivpronomen: {form}. {s}",
    # present perfect
    "presperf": "Present Perfect: have/has + 3. Form ({w} → {form}). {s}",
    "pp_irr": "Unregelmäßiges Verb: {w} – {p} – {form}.",
    "since": "since + Zeitpunkt (seit wann?): since {w}. {s}", "for": "for + Zeitraum (wie lange?): for {w}. {s}",
    "adv_ever": "ever = jemals (in Fragen): {s}", "adv_never": "never = noch nie: {s}", "adv_already": "already = schon: {s}",
    "adv_yet_q": "yet = schon (in Fragen, am Satzende): {s}", "adv_yet_neg": "not … yet = noch nicht: {s}", "adv_just": "just = gerade eben: {s}",
    "pop_past": "„{sig}“ nennt einen Zeitpunkt in der Vergangenheit → Simple Past.",
    "pop_perf": "„{sig}“ ist ein Signalwort für das Present Perfect.",
    "ppp": "Present Perfect Progressive für etwas, das bis jetzt andauert: have/has been + -ing ({form}).",
    "pastperf": "Past Perfect (had + 3. Form) für das, was vorher passiert war: {s}",
    # conditionals
    "if1_if": "If-Satz Typ 1: Im if-Satz steht das Simple Present (kein will): {s}",
    "if1_main": "If-Satz Typ 1: Im Hauptsatz steht will + Grundform: {s}",
    "if2_if": "If-Satz Typ 2: Im if-Satz steht das Simple Past: {s}", "if2_main": "If-Satz Typ 2: Im Hauptsatz steht would + Grundform: {s}",
    "if3_if": "If-Satz Typ 3: Im if-Satz steht das Past Perfect (had + 3. Form): {s}",
    "if3_main": "If-Satz Typ 3: Im Hauptsatz steht would have + 3. Form: {s}",
    # adverbs
    "adv_ly": "Das Adverb sagt, wie jemand etwas tut: {w} → {form}.", "adv_irr": "Unregelmäßiges Adverb: {w} → {form}.",
    "aoa_link": "Nach Verben wie be, look, feel, taste, smell steht das Adjektiv: {s}",
    "aoa_verb": "Das Adverb beschreibt ein Verb: {s}", "aoa_noun": "Vor einem Nomen steht das Adjektiv: {s}",
    # relative clauses
    "rel_person": "who für Personen: {s}", "rel_thing": "which für Dinge und Tiere: {s}", "rel_whose": "whose = dessen/deren: {s}",
    "rel_place": "where für Orte: {s}",
    "contact_ok": "Das Relativpronomen ist hier Objekt und kann wegfallen: {s}",
    "contact_no": "Das Relativpronomen ist hier Subjekt und darf nicht wegfallen: {s}",
    # modals
    "mod_mustnt": "mustn’t = nicht dürfen (Verbot): {s}", "mod_donthave": "don’t have to = nicht müssen: {s}", "mod_must": "must = müssen: {s}",
    "mod_can_perm": "Can/May I …? = Darf ich …? {s}", "mod_neednt": "needn’t = nicht müssen / nicht brauchen: {s}",
    "mod_have_to": "have to/has to = müssen: {s}", "mod_could": "could = konnte (Vergangenheit von can): {s}", "mod_had_to": "had to = musste: {s}",
    "mod_should": "should = sollte (Ratschlag): {s}", "mod_shouldnt": "shouldn’t = sollte nicht: {s}",
    "mod_be_able": "Ersatzform für can in der Zukunft: will be able to. {s}", "mod_be_able_past": "Ersatzform für konnte: was/were able to. {s}",
    "mod_cant": "can’t = nicht können: {s}", "mod_not_allowed": "not be allowed to = nicht dürfen: {s}", "mod_be_allowed": "Ersatzform für dürfen in der Zukunft: will be allowed to. {s}",
    # passive
    "pass_pres": "Passiv im Simple Present: am/is/are + 3. Form. {s}", "pass_past": "Passiv im Simple Past: was/were + 3. Form. {s}",
    "pass_fut": "Passiv im Futur: will be + 3. Form. {s}", "pass_prog": "Passiv im Present Progressive: am/is/are being + 3. Form. {s}",
    "pass_perf": "Passiv im Present Perfect: has/have been + 3. Form. {s}", "pass_mod": "Passiv mit Modalverb: Modalverb + be + 3. Form. {s}",
    "pass_pastprog": "Passiv im Past Progressive: was/were being + 3. Form. {s}", "pass_pastperf": "Passiv im Past Perfect: had been + 3. Form. {s}",
    "pass_rule": "Das Objekt wird zum Subjekt, das Verb steht in derselben Zeit als be + 3. Form, der Täter kommt mit by: {s}",
    # reported speech
    "rs_is_was": "Zeitverschiebung: am/is → was. Pronomen anpassen. {s}", "rs_pres_past": "Simple Present → Simple Past. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present Perfect → Past Perfect. {s}",
    "rs_past_pastperf": "Simple Past → Past Perfect. {s}", "rs_prog": "Present Progressive → Past Progressive. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Indirekte Frage: Wortstellung wie im Aussagesatz (Subjekt vor Verb), Ja/Nein-Fragen mit if. {s}",
    "rs_cmd": "Indirekte Aufforderung: told + Person + to + Grundform, Verbot mit not to. {s}",
    # gerund / infinitive
    "gerund_verb": "Nach „{w}“ steht das Gerund (-ing): {s}", "inf_verb": "Nach „{w}“ steht to + Grundform: {s}",
    "gerund_prep": "Nach einer Präposition (hier „{w}“) steht das Gerund: {s}",
    # tags
    "tag_pos": "Bejahter Satz → verneintes Frageanhängsel mit demselben Hilfsverb: {s}",
    "tag_neg": "Verneinter Satz → bejahtes Frageanhängsel: {s}", "tag_special": "Sonderfall: {s}",
    # linking words
    "link_reason": "because = weil: {s}", "link_contrast": "but = aber: {s}", "link_although": "although/even though = obwohl (+ Satz): {s}",
    "link_however": "However = jedoch (am Satzanfang mit Komma): {s}", "link_despite": "despite = trotz (+ Nomen oder -ing): {s}",
    "link_result": "so = deshalb/also: {s}", "link_or": "or = oder: {s}", "link_therefore": "Therefore = deshalb: {s}",
    "link_whereas": "whereas = während (Gegensatz): {s}", "link_so_that": "so that = damit: {s}", "link_then": "Then = dann: {s}",
    "link_moreover": "Moreover = außerdem: {s}", "link_unless": "unless = wenn nicht / es sei denn: {s}",
    "word_order": "Wortstellung: Subjekt – Verb – Objekt – Ort – Zeit: {s}",
    # articles
    "art_general": "Bei allgemeinen Aussagen steht kein Artikel: {s}", "art_general_pl": "Allgemeine Aussage im Plural ohne Artikel: {s}",
    "art_unique": "the für etwas, das es nur einmal gibt: {s}", "art_sport": "Vor Sportarten steht kein Artikel: {s}",
    "art_instrument": "Vor Musikinstrumenten steht the: {s}", "art_institution": "go to school, be in hospital – ohne Artikel: {s}",
    "art_specific": "the für etwas Bestimmtes, das beide kennen: {s}", "art_job": "Vor Berufen steht a/an: {s}", "art_meal": "Vor Mahlzeiten steht kein Artikel: {s}",
    "art_river": "Flüsse haben the: {s}", "art_country": "Die meisten Länder stehen ohne Artikel: {s}", "art_country_the": "the bei Ländern mit States, Kingdom oder Republic: {s}",
    # numbers, dates, time, money
    "num": "{n} = {w}", "ord": "{n} = {w}. Ausnahmen: first, second, third, fifth, ninth, twelfth.",
    "date": "Man sagt das Datum mit Ordinalzahl: {s}", "days_list": "Die Wochentage: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Die Monate: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Wochentage und Monate schreibt man im Englischen groß: {w}.",
    "time_oclock": "Volle Stunde: … o’clock.", "time_half": "Achtung: half past three = halb vier (3.30 Uhr).",
    "time_qtr": "quarter past = Viertel nach, quarter to = Viertel vor.", "time_5": "Bis zur halben Stunde: … past, danach: … to.",
    "price": "Preise: {s}",
    # vocabulary
    "v_to_en": "Was heißt „{w}“ auf Englisch?", "v_to_l1": "Was bedeutet „{w}“?", "v_means": "{w} = {tr}",
    "v_odd": "Welches Wort passt nicht dazu?", "v_odd_e": "„{w}“ gehört zum Thema {g}, die anderen zum Thema {g2}.",
    "v_group": "Zu welchem Thema gehört „{w}“?", "v_group_e": "{w} = {tr} (Thema {g})",
    "v_spell": "Wie schreibt man „{tr}“ auf Englisch richtig?", "v_spell_e": "Richtig ist „{w}“ ({tr}).",
    # reading, dialogues, situations
    "read": "Lies den Text und beantworte die Frage:", "rd_e": "Im Text steht: „{s}“", "rd_true": "Nur dieser Satz passt zum Text.",
    "rd_text": "Die Antwort steht im Text.",
    "dia": "Welche Antwort passt?", "dia_e": "Auf „{a}“ passt: „{b}“",
    "sit_q": "{s} Was sagst du?", "sit_e": "Richtig ist: „{s}“ {why}",
    "sit_cola": "Du bist im Café und möchtest eine Cola.", "sit_late": "Du kommst zu spät in den Unterricht.",
    "sit_way_station": "Du fragst eine Frau nach dem Weg zum Bahnhof.", "sit_price": "Du möchtest wissen, was etwas kostet.",
    "sit_name": "Du möchtest wissen, wie ein neues Kind heißt.", "sit_repeat": "Du hast etwas nicht verstanden und bittest um Wiederholung.",
    "sit_spell": "Du möchtest wissen, wie man ein Wort buchstabiert.", "sit_help": "Du brauchst Hilfe und bittest jemanden darum.",
    "sit_birthday": "Deine Freundin hat heute Geburtstag.", "sit_toilet": "Du suchst die Toilette.",
    "sit_open_window": "Es ist heiß. Du möchtest fragen, ob du das Fenster öffnen darfst.", "sit_understand": "Du verstehst eine Frage nicht.",
    "sit_meet": "Du lernst jemanden kennen und begrüßt ihn.", "sit_thanks": "Du bedankst dich herzlich.",
    "sit_weather": "Du fragst, wie das Wetter heute ist.", "sit_hungry": "Du sagst, dass du Hunger hast.", "sit_cold_room": "Du sagst, dass dir kalt ist.",
    "sit_age": "Du sagst, dass du dreizehn Jahre alt bist.", "sit_like_better": "Du sagst, dass du Tee lieber magst als Kaffee.",
    "sit_look_forward": "Du schreibst, dass du dich darauf freust, deine Brieffreundin zu sehen.", "sit_borrow": "Du möchtest dir das Fahrrad deines Freundes leihen.",
    "sit_since_years": "Du sagst, dass du seit drei Jahren hier wohnst.", "sit_become": "Du sagst, dass du Tierärztin oder Tierarzt werden möchtest.",
    "sit_get_present": "Du erzählst, dass du zum Geburtstag ein Fahrrad bekommen hast.", "sit_mobile": "Du möchtest kurz das Handy eines Freundes benutzen.",
    "sit_ticket": "Du kaufst eine einfache Fahrkarte nach London.", "sit_menu": "Ihr möchtet im Restaurant die Speisekarte sehen.",
    "sit_cheaper": "Im Laden ist dir etwas zu teuer. Du fragst nach etwas Billigerem.", "sit_ill": "Du sagst, dass es dir nicht gut geht.",
    "sit_agree": "Du sagst, dass du der gleichen Meinung bist.", "sit_opinion": "Du sagst, dass du die Idee meiner Meinung nach toll findest.",
    "sit_wait": "Du bittest jemanden höflich, kurz zu warten.",
    "why_cola": "Mit please ist die Bitte höflich.", "why_name": "„How are you called?“ ist wörtlich aus dem Deutschen übersetzt.",
    "why_price": "„kosten“: How much is …? Die Wortstellung „How much costs …“ ist falsch.",
    "why_weather": "Es heißt What’s the weather like? (nicht How … like).", "why_hungry": "Auf Englisch: I’m hungry (nicht „I have hunger“).",
    "why_cold_room": "Auf Englisch: I’m cold.", "why_age": "Das Alter sagt man mit be: I’m thirteen (years old).",
    "why_like_better": "prefer … to … = lieber mögen als.", "why_look_forward": "Nach look forward to steht -ing.",
    "why_borrow": "borrow = (sich) leihen, lend = (jemandem) leihen.", "why_since_years": "seit + Zeitraum = for, mit Present Perfect.",
    "why_become": "become = werden, nicht bekommen.", "why_get_present": "bekommen = get (Simple Past: got). became heißt „wurde“.",
    "why_mobile": "„Handy“ ist kein englisches Wort für das Telefon: mobile (phone).", "why_menu": "Speisekarte = menu, nicht card.",
    "why_agree": "Es heißt I agree (ohne am).", "why_opinion": "„meiner Meinung nach“ = in my opinion.",
    "why_ill": "Es heißt I don’t feel well (ohne me).", "why_thanks": "Thank you very much ist die übliche Form.",
    "why_meet": "meet = treffen, meat = Fleisch.", "why_understand": "Verneinung mit don’t: I don’t understand.",
    "v_colour_q": "Welche Farbe ist das?", "v_what_is": "Was ist das auf Englisch?", "v_weather_q": "Wie ist das Wetter?", "v_pic_label": "Bild",
}

THEME = {"colours": "Farben", "school": "Schulsachen", "animals": "Tiere", "family": "Familie", "body": "Körper", "food": "Essen und Trinken",
         "clothes": "Kleidung", "weather": "Wetter", "seasons": "Jahreszeiten", "house": "Haus und Wohnung", "free_time": "Freizeit und Sport",
         "town": "In der Stadt", "transport": "Verkehrsmittel", "jobs": "Berufe", "feelings": "Gefühle", "subjects": "Schulfächer",
         "routine": "Tagesablauf", "holidays": "Ferien und Reisen", "media": "Medien und Technik", "environment": "Umwelt",
         "health": "Gesundheit", "shopping": "Einkaufen", "verbs_basic": "Tätigkeiten", "adjectives": "Eigenschaften",
         "work": "Arbeit und Beruf", "society": "Gesellschaft und Politik", "technology": "Wissenschaft und Technik"}

DE = {
    # work
    "job application": "die Bewerbung", "interview": "das Vorstellungsgespräch", "CV": "der Lebenslauf", "salary": "das Gehalt", "experience": "die Erfahrung",
    "colleague": "die Kollegin / der Kollege", "boss": "die Chefin / der Chef", "employee": "die Angestellte / der Angestellte", "part-time job": "der Teilzeitjob / der Nebenjob",
    "full-time job": "die Vollzeitstelle", "skills": "die Fähigkeiten", "career": "die Laufbahn / die Karriere", "work experience": "das Betriebspraktikum",
    "training": "die Ausbildung", "company": "die Firma", "office": "das Büro", "apply": "sich bewerben", "earn": "verdienen", "unemployed": "arbeitslos",
    "qualifications": "die Abschlüsse / die Qualifikationen",
    # society
    "government": "die Regierung", "election": "die Wahl", "vote": "wählen / abstimmen", "law": "das Gesetz", "rights": "die Rechte", "poverty": "die Armut",
    "equality": "die Gleichberechtigung", "democracy": "die Demokratie", "citizen": "die Bürgerin / der Bürger", "volunteer": "die/der Freiwillige",
    "charity": "die Wohltätigkeitsorganisation", "community": "die Gemeinschaft", "protest": "der Protest", "opinion": "die Meinung",
    "discrimination": "die Diskriminierung", "tolerance": "die Toleranz", "freedom of speech": "die Meinungsfreiheit", "politician": "die Politikerin / der Politiker",
    # technology
    "invention": "die Erfindung", "research": "die Forschung", "scientist": "die Wissenschaftlerin / der Wissenschaftler", "artificial intelligence": "die künstliche Intelligenz",
    "robot": "der Roboter", "data": "die Daten", "privacy": "die Privatsphäre", "device": "das Gerät", "experiment": "das Experiment", "discovery": "die Entdeckung",
    "software": "die Software", "network": "das Netzwerk", "cyberbullying": "das Cybermobbing", "fake news": "die Falschmeldungen", "online banking": "das Onlinebanking",
    "screen time": "die Bildschirmzeit", "virtual reality": "die virtuelle Realität", "update": "das Update / die Aktualisierung",
    # colours
    "red": "rot", "blue": "blau", "green": "grün", "yellow": "gelb", "orange": "orange", "purple": "lila", "pink": "rosa", "brown": "braun",
    "black": "schwarz", "white": "weiß", "grey": "grau",
    # school
    "pen": "der Füller", "pencil": "der Bleistift", "rubber": "der Radiergummi", "ruler": "das Lineal", "book": "das Buch", "exercise book": "das Heft",
    "schoolbag": "die Schultasche", "pencil case": "das Mäppchen", "desk": "der Schreibtisch", "chair": "der Stuhl", "board": "die Tafel",
    "scissors": "die Schere", "glue": "der Kleber", "sharpener": "der Anspitzer", "classroom": "das Klassenzimmer", "teacher": "die Lehrerin / der Lehrer",
    "timetable": "der Stundenplan", "felt tip": "der Filzstift", "calculator": "der Taschenrechner", "dictionary": "das Wörterbuch",
    # animals
    "dog": "der Hund", "cat": "die Katze", "horse": "das Pferd", "cow": "die Kuh", "pig": "das Schwein", "sheep": "das Schaf", "mouse": "die Maus",
    "rabbit": "das Kaninchen", "bird": "der Vogel", "fish": "der Fisch", "duck": "die Ente", "frog": "der Frosch", "lion": "der Löwe", "tiger": "der Tiger",
    "elephant": "der Elefant", "monkey": "der Affe", "giraffe": "die Giraffe", "snake": "die Schlange", "bear": "der Bär", "guinea pig": "das Meerschweinchen",
    "hamster": "der Hamster", "chicken": "das Huhn", "bee": "die Biene", "butterfly": "der Schmetterling", "squirrel": "das Eichhörnchen", "owl": "die Eule",
    # family
    "mother": "die Mutter", "father": "der Vater", "sister": "die Schwester", "brother": "der Bruder", "grandmother": "die Großmutter",
    "grandfather": "der Großvater", "aunt": "die Tante", "uncle": "der Onkel", "cousin": "die Cousine / der Cousin", "parents": "die Eltern",
    "son": "der Sohn", "daughter": "die Tochter", "baby": "das Baby", "grandparents": "die Großeltern", "twins": "die Zwillinge",
    # body
    "head": "der Kopf", "hair": "die Haare", "eye": "das Auge", "ear": "das Ohr", "nose": "die Nase", "mouth": "der Mund", "tooth": "der Zahn",
    "arm": "der Arm", "hand": "die Hand", "finger": "der Finger", "leg": "das Bein", "foot": "der Fuß", "knee": "das Knie", "back": "der Rücken",
    "stomach": "der Bauch", "neck": "der Hals", "shoulder": "die Schulter", "face": "das Gesicht", "toe": "der Zeh",
    # food
    "bread": "das Brot", "butter": "die Butter", "cheese": "der Käse", "milk": "die Milch", "water": "das Wasser", "juice": "der Saft",
    "apple": "der Apfel", "banana": "die Banane", "orange juice": "der Orangensaft", "egg": "das Ei", "potato": "die Kartoffel",
    "carrot": "die Karotte", "tomato": "die Tomate", "rice": "der Reis", "cake": "der Kuchen", "chocolate": "die Schokolade", "ice cream": "das Eis",
    "sandwich": "das belegte Brot", "soup": "die Suppe", "tea": "der Tee", "sausage": "die Wurst", "salad": "der Salat", "strawberry": "die Erdbeere",
    "honey": "der Honig", "jam": "die Marmelade", "pasta": "die Nudeln", "biscuit": "der Keks", "pear": "die Birne", "grapes": "die Weintrauben",
    "onion": "die Zwiebel", "meat": "das Fleisch", "sweets": "die Süßigkeiten",
    # clothes
    "T-shirt": "das T-Shirt", "jumper": "der Pullover", "trousers": "die Hose", "jeans": "die Jeans", "skirt": "der Rock", "dress": "das Kleid",
    "shoes": "die Schuhe", "socks": "die Socken", "jacket": "die Jacke", "coat": "der Mantel", "hat": "der Hut", "cap": "die Mütze / Kappe",
    "scarf": "der Schal", "gloves": "die Handschuhe", "boots": "die Stiefel", "shorts": "die kurze Hose", "shirt": "das Hemd",
    "pyjamas": "der Schlafanzug", "trainers": "die Turnschuhe", "swimsuit": "der Badeanzug",
    # weather, seasons
    "sunny": "sonnig", "rainy": "regnerisch", "snowy": "verschneit", "windy": "windig", "cloudy": "bewölkt", "foggy": "neblig", "stormy": "stürmisch",
    "hot": "heiß", "cold": "kalt", "warm": "warm", "rain": "der Regen", "snow": "der Schnee", "wind": "der Wind", "cloud": "die Wolke",
    "thunderstorm": "das Gewitter", "rainbow": "der Regenbogen",
    "spring": "der Frühling", "summer": "der Sommer", "autumn": "der Herbst", "winter": "der Winter",
    # house
    "kitchen": "die Küche", "bathroom": "das Badezimmer", "bedroom": "das Schlafzimmer", "living room": "das Wohnzimmer", "garden": "der Garten",
    "hall": "der Flur", "stairs": "die Treppe", "window": "das Fenster", "door": "die Tür", "wall": "die Wand", "floor": "der Fußboden", "roof": "das Dach",
    "garage": "die Garage", "bed": "das Bett", "sofa": "das Sofa", "table": "der Tisch", "cupboard": "der Schrank", "wardrobe": "der Kleiderschrank",
    "shelf": "das Regal", "lamp": "die Lampe", "fridge": "der Kühlschrank", "cooker": "der Herd", "shower": "die Dusche", "bath": "die Badewanne",
    "armchair": "der Sessel", "carpet": "der Teppich",
    # free time
    "football": "Fußball", "tennis": "Tennis", "swimming": "Schwimmen", "riding": "Reiten", "reading": "Lesen", "dancing": "Tanzen",
    "painting": "Malen", "cycling": "Radfahren", "skating": "Inlineskaten / Eislaufen", "chess": "Schach", "guitar": "die Gitarre", "piano": "das Klavier",
    "drums": "das Schlagzeug", "basketball": "Basketball", "hockey": "Hockey", "volleyball": "Volleyball", "judo": "Judo", "climbing": "Klettern",
    "gymnastics": "Turnen", "skiing": "Skifahren",
    # town
    "station": "der Bahnhof", "bus stop": "die Bushaltestelle", "supermarket": "der Supermarkt", "baker’s": "die Bäckerei", "library": "die Bücherei",
    "museum": "das Museum", "hospital": "das Krankenhaus", "police station": "die Polizeiwache", "post office": "die Post", "cinema": "das Kino",
    "park": "der Park", "church": "die Kirche", "swimming pool": "das Schwimmbad", "café": "das Café", "bank": "die Bank", "sports centre": "das Sportzentrum",
    "shopping centre": "das Einkaufszentrum", "bridge": "die Brücke", "street": "die Straße", "zoo": "der Zoo", "town hall": "das Rathaus",
    "chemist’s": "die Drogerie / Apotheke",
    # transport
    "car": "das Auto", "bus": "der Bus", "train": "der Zug", "bike": "das Fahrrad", "plane": "das Flugzeug", "ship": "das Schiff",
    "underground": "die U-Bahn", "taxi": "das Taxi", "tram": "die Straßenbahn", "motorbike": "das Motorrad", "lorry": "der Lastwagen", "boat": "das Boot",
    "helicopter": "der Hubschrauber", "scooter": "der Roller",
    # jobs
    "doctor": "die Ärztin / der Arzt", "nurse": "die Krankenpflegerin / der Krankenpfleger", "police officer": "die Polizistin / der Polizist",
    "firefighter": "die Feuerwehrfrau / der Feuerwehrmann", "vet": "die Tierärztin / der Tierarzt", "farmer": "die Bäuerin / der Bauer",
    "cook": "die Köchin / der Koch", "baker": "die Bäckerin / der Bäcker", "shop assistant": "die Verkäuferin / der Verkäufer", "pilot": "die Pilotin / der Pilot",
    "bus driver": "die Busfahrerin / der Busfahrer", "mechanic": "die Mechanikerin / der Mechaniker", "hairdresser": "die Friseurin / der Friseur",
    "waiter": "der Kellner", "engineer": "die Ingenieurin / der Ingenieur", "artist": "die Künstlerin / der Künstler", "journalist": "die Journalistin / der Journalist",
    "dentist": "die Zahnärztin / der Zahnarzt", "lawyer": "die Anwältin / der Anwalt",
    # feelings
    "happy": "glücklich", "sad": "traurig", "angry": "wütend", "tired": "müde", "hungry": "hungrig", "thirsty": "durstig", "bored": "gelangweilt",
    "excited": "aufgeregt (vor Freude)", "scared": "ängstlich", "nervous": "nervös", "proud": "stolz", "surprised": "überrascht", "worried": "besorgt",
    "lonely": "einsam",
    # subjects
    "maths": "Mathe", "English": "Englisch", "German": "Deutsch", "art": "Kunst", "music": "Musik", "PE": "Sport", "history": "Geschichte",
    "geography": "Erdkunde", "biology": "Biologie", "chemistry": "Chemie", "physics": "Physik", "French": "Französisch", "RE": "Religion",
    "drama": "Theater", "computing": "Informatik",
    # routine
    "get up": "aufstehen", "get dressed": "sich anziehen", "have breakfast": "frühstücken", "go to school": "zur Schule gehen", "have lunch": "zu Mittag essen",
    "do homework": "Hausaufgaben machen", "watch TV": "fernsehen", "go to bed": "ins Bett gehen", "brush your teeth": "Zähne putzen", "have a shower": "duschen",
    "tidy your room": "das Zimmer aufräumen", "feed the cat": "die Katze füttern", "walk the dog": "mit dem Hund Gassi gehen", "make your bed": "das Bett machen",
    "have dinner": "zu Abend essen",
    # holidays
    "beach": "der Strand", "sea": "das Meer", "mountain": "der Berg", "river": "der Fluss", "lake": "der See", "forest": "der Wald", "island": "die Insel",
    "tent": "das Zelt", "suitcase": "der Koffer", "passport": "der Reisepass", "ticket": "die Fahrkarte", "map": "die Landkarte", "hotel": "das Hotel",
    "campsite": "der Campingplatz", "sightseeing": "die Besichtigung", "souvenir": "das Andenken", "sunglasses": "die Sonnenbrille", "postcard": "die Postkarte",
    # media
    "smartphone": "das Smartphone", "laptop": "der Laptop", "screen": "der Bildschirm", "keyboard": "die Tastatur", "app": "die App", "website": "die Webseite",
    "password": "das Passwort", "message": "die Nachricht", "download": "herunterladen", "charger": "das Ladegerät", "headphones": "die Kopfhörer",
    "social media": "die sozialen Medien", "selfie": "das Selfie", "printer": "der Drucker", "search engine": "die Suchmaschine", "battery": "der Akku",
    # environment
    "pollution": "die Verschmutzung", "rubbish": "der Müll", "recycling": "das Recycling", "climate change": "der Klimawandel", "energy": "die Energie",
    "waste": "der Abfall", "plastic": "das Plastik", "solar power": "die Solarenergie", "flood": "die Überschwemmung", "drought": "die Dürre",
    "environment": "die Umwelt", "protect": "schützen", "wind farm": "der Windpark", "greenhouse gas": "das Treibhausgas", "deforestation": "die Abholzung",
    "endangered species": "die bedrohte Tierart", "public transport": "die öffentlichen Verkehrsmittel", "renewable energy": "die erneuerbare Energie",
    # health
    "headache": "die Kopfschmerzen", "a cold": "eine Erkältung", "fever": "das Fieber", "cough": "der Husten", "sore throat": "die Halsschmerzen",
    "medicine": "das Medikament", "appointment": "der Termin", "injury": "die Verletzung", "stomach ache": "die Bauchschmerzen", "plaster": "das Pflaster",
    "temperature": "die Temperatur / das Fieber", "toothache": "die Zahnschmerzen", "healthy": "gesund", "ill": "krank",
    # shopping
    "price": "der Preis", "cheap": "billig", "expensive": "teuer", "receipt": "der Kassenbon", "size": "die Größe", "try on": "anprobieren",
    "change": "das Wechselgeld", "sale": "der Ausverkauf", "cash": "das Bargeld", "credit card": "die Kreditkarte", "customer": "die Kundin / der Kunde",
    "changing room": "die Umkleidekabine", "discount": "der Rabatt", "pay": "bezahlen", "queue": "die Warteschlange",
    # verbs
    "run": "rennen", "jump": "springen", "swim": "schwimmen", "sing": "singen", "dance": "tanzen", "read": "lesen", "write": "schreiben", "draw": "zeichnen",
    "eat": "essen", "drink": "trinken", "sleep": "schlafen", "play": "spielen", "listen": "zuhören", "speak": "sprechen", "open": "öffnen",
    "close": "schließen", "help": "helfen", "buy": "kaufen", "ride": "reiten / fahren", "climb": "klettern",
    # adjectives
    "big": "groß", "small": "klein", "old": "alt", "new": "neu", "young": "jung", "long": "lang", "short": "kurz", "fast": "schnell", "slow": "langsam",
    "easy": "leicht", "difficult": "schwierig", "loud": "laut", "quiet": "leise", "clean": "sauber", "dirty": "schmutzig",
    "full": "voll", "empty": "leer", "heavy": "schwer", "light": "leicht (Gewicht)", "strong": "stark", "weak": "schwach", "friendly": "freundlich", "funny": "lustig",
    # pictures
    "flower": "die Blume", "ball": "der Ball", "cup": "die Tasse", "star": "der Stern", "moon": "der Mond", "umbrella": "der Regenschirm", "tree": "der Baum",
    "house": "das Haus", "heart": "das Herz", "button": "der Knopf",
}


# falsche Freunde: (deutsches Wort, richtiges Englisch, falscher Freund, Bedeutung des falschen Freundes)
FALSE_FRIENDS = [
    ("bekommen", "get", "become", "werden"), ("also", "so / therefore", "also", "auch"), ("der Chef", "boss", "chef", "Koch"),
    ("das Handy", "mobile phone", "handy", "praktisch"), ("sensibel", "sensitive", "sensible", "vernünftig"), ("eventuell", "possibly", "eventually", "schließlich"),
    ("das Gift", "poison", "gift", "Geschenk"), ("brav", "well-behaved", "brave", "mutig"), ("das Rezept (Kochen)", "recipe", "receipt", "Kassenbon"),
    ("aktuell", "current", "actual", "tatsächlich"), ("bald", "soon", "bald", "kahl"), ("der Rock", "skirt", "rock", "Fels"),
    ("die Wand", "wall", "wand", "Zauberstab"), ("fast", "almost", "fast", "schnell"), ("die Kaution", "deposit", "caution", "Vorsicht"),
    ("spenden", "donate", "spend", "ausgeben"), ("die Fabrik", "factory", "fabric", "Stoff"), ("der Kittel", "overall", "kettle", "Wasserkocher"),
    ("das Gymnasium", "grammar school", "gymnasium", "Turnhalle"), ("die Mappe", "folder", "map", "Landkarte"), ("die Note", "mark", "note", "Notiz"),
    ("ordinär", "vulgar", "ordinary", "gewöhnlich"), ("die Billion", "trillion", "billion", "Milliarde"), ("blamieren", "embarrass", "blame", "die Schuld geben"),
    ("die Hose", "trousers", "hose", "Schlauch"), ("die Puppe", "doll", "puppet", "Marionette"),
    ("die Art", "kind / type", "art", "Kunst"), ("der Smoking", "dinner jacket", "smoking", "Rauchen"), ("wer", "who", "where", "wo"), ("will (ich will)", "want", "will", "werden (Zukunft)"), ("die Chips (Kartoffelchips)", "crisps", "chips", "Pommes frites"),
    ("bilden", "form / educate", "build", "bauen"), ("kontrollieren", "check", "control", "steuern / beherrschen"),
]


T.update({
    "phrasal_q": "Ergänze das Phrasal Verb ({de}):", "phrasal": "{w} = {de}. Die Partikel verändert die Bedeutung: {s}",
    "wf_noun": "Welches Nomen gehört zu „{w}“?", "wf_adj": "Welches Adjektiv gehört zu „{w}“?", "wf_opp": "Was ist das Gegenteil von „{w}“?",
    "wf_person": "Wie heißt die Person zu „{w}“?",
    "wf_e_noun": "{w} → {form}. Nomen bildet man oft mit -tion, -ment, -ness, -ity, -dom, -ship oder -hood.",
    "wf_e_adj": "{w} → {form}. Adjektive bildet man oft mit -ful, -ous, -able, -al oder -y.",
    "wf_e_opp": "{w} → {form}. Gegenteile bildet man mit un-, in-, im-, il-, ir-, dis- oder mis-; welche Vorsilbe passt, muss man lernen.",
    "wf_e_person": "{w} → {form}. Personen bildet man mit -er, -or, -ist oder -ian.",
    "part_q": "Welcher Satz mit Partizip bedeutet dasselbe? „{s}“",
    "part_pres": "Aktive Bedeutung (who is … / who …): Present Participle (-ing): {s}",
    "part_past": "Passive Bedeutung (which was … / which are …): Past Participle (3. Form): {s}",
    "part_adv": "Der Nebensatz wird zur -ing-Form, wenn beide Teile dasselbe Subjekt haben (Verneinung: Not + -ing): {s}",
    "part_adv_perf": "Vorzeitigkeit (after he had …): Having + 3. Form: {s}",
    "coll": "Feste Wortverbindung (Kollokation), die man als Ganzes lernt: {s}",
    "wish_now": "Wunsch über die Gegenwart: I wish + Simple Past (bei be oft were): {s}",
    "wish_past": "Bedauern über die Vergangenheit: I wish + Past Perfect (had + 3. Form): {s}",
    "wish_would": "Ärger über das Verhalten eines anderen: I wish + would + Grundform: {s}",
    "report_time": "Indirekte Rede: {d}",
    "rs_time": "In der indirekten Rede ändern sich oft Zeit- und Ortsangaben: {w} → {form}.",
    "formal_q": "Welche Formulierung passt in einen formellen Brief oder eine formelle E-Mail?",
    "formal_greet": "Formelle Anrede, wenn man den Namen nicht kennt: {s}",
    "formal_close_ff": "Nach „Dear Sir or Madam“ endet man mit „Yours faithfully“: {s}",
    "formal_close_s": "Nach „Dear Mr/Ms …“ (mit Namen) endet man mit „Yours sincerely“: {s}",
    "formal_purpose": "Den Grund für das Schreiben nennt man höflich und vollständig: {s}",
    "formal_end": "Typischer formeller Schlusssatz: {s}",
    "formal_request": "Höfliche Bitte mit would/could statt Befehl: {s}",
    "formal_decline": "Höfliche Absage mit „I am afraid …“ und ohne Kurzformen: {s}",
    "formal_thanks": "Formeller Dank mit Bezug auf das Schreiben: {s}",
    "formal_complain": "Sachliche Beschwerde ohne unhöfliche Wörter: {s}",
    "formal_attach": "Formeller Hinweis auf einen Anhang: {s}",
    "formal_apology": "Formelle Entschuldigung mit „apologise“: {s}",
    "formal_offer": "Formelles Angebot für Rückfragen: {s}",
    "err_since_for": "since steht mit einem Zeitpunkt, for mit einer Zeitdauer; „seit“ mit Dauer bis jetzt → Present Perfect: {s}",
    "err_look_forward": "look forward to + -ing (to ist hier eine Präposition): {s}",
    "err_good_at": "good at = gut in: {s}", "err_past": "Mit yesterday steht das Simple Past; nach did steht die Grundform: {s}",
    "err_ps_neg": "he/she/it: doesn’t + Grundform (ohne -s): {s}", "err_there_are": "„Es gibt“ = there is/there are; Leute zählt man: a lot of people: {s}",
    "err_interested": "interested in = interessiert an (interesting = interessant): {s}", "err_discuss": "discuss steht ohne about: {s}",
    "err_age": "Das Alter sagt man mit be: I’m 15 (years old): {s}", "err_if1": "Im if-Satz steht kein will: {s}",
    "err_word_order": "Wortstellung: Subjekt – Verb – Objekt/Ort – Art und Weise – Zeit: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "Beim Vergleich steht than (nicht as oder then): {s}", "err_news": "news ist im Englischen Singular: {s}",
    "err_information": "information hat keinen Plural und keinen Artikel a: {s}", "err_advice": "advice hat keinen Plural; „ein Rat“ = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = an etwas gewöhnt sein: {s}", "err_everybody": "everybody steht mit dem Verb im Singular: {s}",
    "err_agree": "agree ist ein Verb, also ohne am: I agree with you: {s}", "err_make_let": "make/let + Person + Grundform ohne to: {s}",
    "err_want_you": "want + Person + to-Infinitiv (nicht want that): {s}", "err_afraid": "afraid of = Angst vor: {s}",
    "err_depend": "depend on = abhängen von: {s}", "err_enjoy": "enjoy braucht ein Objekt; über sich selbst: enjoy yourself: {s}",
    "err_any": "Im Englischen gibt es keine doppelte Verneinung: don’t … any: {s}", "err_lend": "lend = (ver)leihen, borrow = (sich) ausleihen: {s}",
    "mperf_must": "must have + 3. Form = muss … haben (sichere Vermutung über die Vergangenheit): {s}",
    "mperf_cant": "can’t have + 3. Form = kann nicht … haben (es ist unmöglich): {s}",
    "mperf_might": "might/may have + 3. Form = könnte … haben (vielleicht): {s}",
    "mperf_should": "should have + 3. Form = hätte … sollen (Kritik, Bedauern): {s}",
    "mperf_shouldnt": "shouldn’t have + 3. Form = hätte nicht … sollen: {s}",
    "mperf_could": "could have + 3. Form = hätte … können (Möglichkeit, die man nicht genutzt hat): {s}",
    "num_sum": "Rechne auf Englisch:", "num_sum_e": "{s} – auf Englisch: {w}",
    "err_when_as": "Für einen Zeitraum in der Vergangenheit („als“) steht when: {s}",
})

T.update({
    "adv_choose": "Welcher Satz ist richtig?",
    "rv_q": "Gib mit dem passenden Berichtsverb wieder: {d}",
    "pr_q": "Forme ins Passiv mit Berichtsverb um: {d}",
    "inv": "Steht ein verneinendes oder einschränkendes Wort (never, rarely, little, at no time, under no circumstances …) am Satzanfang, folgt die Wortstellung einer Frage (Hilfsverb vor dem Subjekt): {s}",
    "inv_only": "Nach Only then / Only when / Only by / Not until am Satzanfang steht im Hauptsatz die Wortstellung einer Frage: {s}",
    "inv_notonly": "Not only am Satzanfang: Hilfsverb vor das Subjekt, danach but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + Past Perfect mit Umstellung (kaum … als): {s}",
    "inv_so": "So + Adjektiv am Satzanfang: Verb vor das Subjekt, danach that: {s}",
    "inv_cond": "Gehobener Bedingungssatz ohne if: Had, Should oder Were steht am Satzanfang: {s}",
    "cleft_it": "Hervorhebung mit It is/was … that/who (Cleft Sentence): Der betonte Satzteil steht nach It is/was: {s}",
    "cleft_what": "Hervorhebung mit What/All …, danach is/was: Was ich brauche, ist … = What I need is …: {s}",
    "mixed_pn": "Gemischter Bedingungssatz: Bedingung in der Vergangenheit (if + Past Perfect), Folge in der Gegenwart (would + Grundform): {s}",
    "mixed_np": "Gemischter Bedingungssatz: dauerhafte Bedingung in der Gegenwart (if + Simple Past), Folge in der Vergangenheit (would have + 3. Form): {s}",
    "unreal_time": "It’s (high/about) time + Subjekt + Simple Past = Es ist höchste Zeit, dass …: {s}",
    "unreal_rather": "I’d rather + andere Person + Simple Past = Mir wäre lieber, du …: {s}",
    "unreal_rather_self": "I’d rather + Grundform (ohne to), wenn es um einen selbst geht: {s}",
    "unreal_better": "had better (’d better) + Grundform ohne to = sollte lieber: {s}",
    "unreal_asif": "as if / as though + Simple Past (Gegenwart) oder Past Perfect (Vergangenheit) für etwas, das nicht stimmt: {s}",
    "unreal_suppose": "Suppose / Imagine + Simple Past für eine gedachte Situation, danach would: {s}",
    "fperf": "Future Perfect (will have + 3. Form): Bis zu einem Zeitpunkt in der Zukunft ist etwas abgeschlossen, oft mit by: {s}",
    "fprog": "Future Progressive (will be + -ing): Zu einem Zeitpunkt in der Zukunft ist etwas gerade im Gange: {s}",
    "rv_ing": "deny, admit, suggest + -ing-Form: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + Grundform: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + Person + (not) to + Grundform: {s}",
    "rv_prep": "Verb + Präposition (apologise for, accuse of, congratulate on, insist on, dream of) + -ing-Form: {s}",
    "rv_that": "complain, claim + that + Zeitverschiebung (Simple Past → Past Perfect): {s}",
    "pr_inf": "Persönliches Passiv mit Berichtsverb: Subjekt + is said/believed/expected + to + Grundform (gleichzeitig oder später): {s}",
    "pr_perf": "Liegt das Ereignis vor dem Sagen oder Glauben, steht to have + 3. Form (Passiv: to have been + 3. Form): {s}",
    "pr_prog": "Für etwas, das gerade passiert: to be + -ing: {s}",
    "pr_it": "Unpersönliches Passiv: It is said/thought/known that …: {s}",
    "dc_contrast": "Gegensatz: however, on the other hand, whereas: {s}",
    "dc_add": "Ergänzung: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Folge: as a result, therefore, so: {s}",
    "dc_cause": "Grund: because, since + Satz; because of, due to + Nomen: {s}",
    "dc_concession": "Einräumung: although, even though + Satz; despite, in spite of + Nomen; nevertheless als Satzadverb: {s}",
    "dc_example": "Beispiel: for example, for instance, such as: {s}",
    "dc_conclusion": "Schluss: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Zweck: so that + Satz, in order to + Grundform: {s}",
    "dc_condition": "Bedingung: unless (= if not), provided that: {s}",
})
THEME.update({"global": "Globalisierung und Migration", "economy": "Wirtschaft und Finanzen"})
DE.update({
    "globalisation": "die Globalisierung", "migration": "die Migration", "refugee": "der Flüchtling", "immigrant": "die Einwanderin / der Einwanderer",
    "asylum": "das Asyl", "border": "die Grenze", "citizenship": "die Staatsbürgerschaft", "human rights": "die Menschenrechte",
    "developing country": "das Entwicklungsland", "inequality": "die Ungleichheit", "free trade": "der Freihandel", "multinational company": "der multinationale Konzern",
    "cultural diversity": "die kulturelle Vielfalt", "identity": "die Identität", "integration": "die Integration", "prejudice": "das Vorurteil",
    "minority": "die Minderheit", "emigrate": "auswandern", "native speaker": "die Muttersprachlerin / der Muttersprachler", "heritage": "das (kulturelle) Erbe",
    "economy": "die Wirtschaft", "inflation": "die Inflation", "unemployment": "die Arbeitslosigkeit", "tax": "die Steuer", "income": "das Einkommen",
    "profit": "der Gewinn", "debt": "die Schulden", "loan": "der Kredit", "interest rate": "der Zinssatz", "budget": "das Budget",
    "consumer": "die Verbraucherin / der Verbraucher", "supply and demand": "Angebot und Nachfrage", "market": "der Markt", "investment": "die Investition",
    "shareholder": "die Aktionärin / der Aktionär", "recession": "die Rezession", "wage": "der Lohn", "economic growth": "das Wirtschaftswachstum",
    "industry": "die Industrie", "bankruptcy": "die Insolvenz",
})


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS

    lang = "de"

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    T = T

    def word(self, w):
        return DE.get(w)

    def theme(self, th):
        return THEME[th]

    def adj_kind(self, a):
        from en_core import ADJ
        c = ADJ[a][0]
        if a in ("good", "bad", "far"):
            return "irr"
        if c.startswith("more "):
            return "long"
        if a.endswith("y"):
            return "y"
        if a.endswith("e"):
            return "e"
        if c.endswith(a[-1] * 2 + "er"):
            return "double"
        return "short"

    def clock(self, h, m):
        from de_common import clock
        return clock(h % 12 or 12, m)

    def label_svg(self, svg):
        return svg


P = Pack()
