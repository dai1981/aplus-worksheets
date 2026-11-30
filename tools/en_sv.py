# -*- coding: utf-8 -*-
"""
Language pack: svenska (Sverige) for the English generators (en_core, en_vocab, en_read).
Instruktioner och förklaringar på svenska, du-tilltal, korta meningar. Citattecken ”…”.
Grammatiktermer som i svenska läromedel: present simple, present continuous, past simple, present perfect …
"""

T = {
    # instruktioner
    "fill": "Fyll i:", "fill_neg": "Fyll i nekande form:", "fill_q": "Fyll i frågan:", "fill_fact": "Fyll i:",
    "fill_wh": "Vilket frågeord saknas?", "fill_plural": "Fyll i plural av ”{w}”:", "fill_tag": "Fyll i question tag:",
    "fill_article": "Fyll i artikeln:", "no_article": "ingen artikel",
    "which_right": "Vilken mening är rätt?", "which_q": "Vilken fråga är rätt?", "which_order": "I vilken mening är ordföljden rätt?",
    "answer": "Vilket svar passar?", "ff_to_en": "Hur säger man ”{w}” på engelska?", "ff_to_l1": "Vad betyder det engelska ordet ”{w}”?",
    "ff_e": "”{w}” = {good}. Falsk vän: {false} betyder ”{l1f}”.", "ff_e2": "{w} = ”{l1f}”. Falsk vän: ”{l1}” heter {good} på engelska.",
    "which_word": "Vilket ord passar till förklaringen?", "look": "Titta på bilden:", "what_time": "Vad är klockan?",
    "plural": "Vad är plural av ”{w}”?", "he_form": "Vilken form har ”{w}” med he, she och it?",
    "ing_form": "Vad är -ing-formen av ”{w}”?", "past_of": "Vad är past simple av ”{w}”?",
    "pp_of": "Vad är particip (tredje formen) av ”{w}”?", "comp_of": "Vad är komparativ av ”{w}”?",
    "sup_of": "Vad är superlativ av ”{w}”?", "a_an_q": "Vilken form är rätt?",
    "num_word": "Hur skriver man {n} på engelska?", "word_num": "Vilket tal är ”{w}”?", "ord_word": "Hur skriver man {n} med bokstäver?",
    "ord_short": "Hur förkortar man ”{w}”?", "say_date": "Hur säger man datumet {d} på engelska?", "say_price": "Hur säger man {n}?",
    "day_after": "Vilken dag kommer efter {w}?", "month_after": "Vilken månad kommer efter {w}?", "month_n": "Vad heter månad nummer {n} på året?",
    "spell_right": "Vilket ord är rätt stavat?", "to_passive": "Hur blir meningen i passiv form? ”{s}”",
    "report": "{n} säger: ”{d}”", "report_q": "{n} frågar: ”{d}”", "report_cmd": "{n} säger: ”{d}”",
    "near": "nära", "far": "längre bort", "plural_w": "plural", "singular_w": "singular",
    # be, have got
    "be": "Till ”{subj}” hör ”{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Nekande form av be: am not, isn’t, aren’t. {s}",
    "be_q": "I frågor står formen av be först: {s}",
    "be_short": "Kortsvar med be: {s} Efter Yes används ingen kortform sist (Yes, I am).",
    "have_got": "Med he, she och it heter det has got, annars have got: {s}",
    "have_got_neg": "Nekande: hasn’t got (he, she, it), annars haven’t got. {s}",
    "have_got_q": "Frågor med have got: Has/Have först, got står kvar efter subjektet. {s}",
    # plural
    "plural_s": "Oftast lägger man till -s: {sg} → {pl}.",
    "plural_es": "Efter s, x, ch, sh och o lägger man till -es: {sg} → {pl}.",
    "plural_ies": "Konsonant + y: y blir -ies. {sg} → {pl}.",
    "plural_ves": "Vissa ord på -f eller -fe får -ves: {sg} → {pl}.",
    "plural_irr": "Oregelbunden plural som man måste lära sig: {sg} → {pl}.",
    "plural_same": "Singular och plural är likadana: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "”an” står före ett vokalljud: {s}.", "a_an_a": "”a” står före ett konsonantljud: {s}. Det är ljudet som räknas, inte bokstaven.",
    # ägande
    "poss_det": "Till ”{who}” hör possessiva pronomenet ”{form}”.",
    "gen_sg": "Ägande med ’s: {s}.", "gen_pl": "Vid plural på -s skriver man bara apostrof: {s}.", "gen_irr": "Plural utan -s får ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = singular, these/those = plural; this/these = nära, that/those = längre bort)",
    # present simple
    "ps_3sg": "He, she, it – glöm inte s: {s}",
    "ps_base": "Med {subj} har verbet inget -s: {s}",
    "ps_spell": "{w} → {form}. Efter s, x, ch, sh, o: -es. Konsonant + y: -ies.",
    "ps_neg": "Nekande i present simple: doesn’t (he, she, it), annars don’t + grundform. {s}",
    "ps_q": "Frågor i present simple med Does (he, she, it) eller Do + grundform: {s}",
    "ps_short": "Kortsvar med do/does: {s}",
    "freq": "Frekvensadverb står före huvudverbet: {s}",
    "freq_be": "Efter be (am, is, are) står frekvensadverbet efter verbet: {s}",
    # can
    "can_fact": "{s}", "can_form": "Efter can kommer grundformen utan to och utan -s: {s}",
    "can_q": "Frågor med can: Can först, utan do: {s}", "can_short": "Kortsvar med can: {s}",
    # frågeord
    "wh_what": "What = vad. {s}", "wh_where": "Where = var/vart. {s}", "wh_when": "When = när. {s}", "wh_who": "Who = vem. {s}",
    "wh_why": "Why = varför. Svaret börjar ofta med Because. {s}", "wh_how": "How = hur. {s}", "wh_how_old": "How old = hur gammal. {s}",
    "wh_how_many": "How many = hur många (räknebart). {s}", "wh_how_much": "How much = hur mycket / vad kostar. {s}", "wh_whose": "Whose = vems. {s}",
    "wh_which": "Which = vilken (av flera). {s}", "wh_what_time": "What time = vilken tid. {s}", "wh_how_often": "How often = hur ofta. {s}",
    "wh_how_long": "How long = hur länge. {s}",
    # prepositioner
    "pt_at": "at med klockslag och fasta tidpunkter (at night, at the weekend): {s}",
    "pt_on": "on med dagar och datum: {s}", "pt_in": "in med månader, år, årstider och delar av dagen: {s}",
    "pp_place": "Ordet som passar till platsen är ”{w}”.",
    # continuous
    "prog": "Present continuous: am/is/are + -ing för något som pågår just nu. {s}",
    "ing_spell": "{w} → {form}. Stumt -e faller bort, -ie blir -y, efter kort betonad vokal dubbleras konsonanten.",
    "prog_q": "Fråga: am/is/are före subjektet: {s}", "prog_neg": "Nekande: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "”{sig}” visar att det händer nu → present continuous.",
    "sop_hab": "”{sig}” visar att det händer regelbundet → present simple.",
    # dåtid
    "was_were": "Past simple av be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Regelbundet verb: lägg till -ed ({w} → {form}). {s}", "past_irr": "Oregelbundet verb: {w} → {form}. {s}",
    "past_neg": "Nekande i past simple: didn’t + grundform. {s}", "past_q": "Frågor i past simple: Did + grundform. {s}",
    "past_prog": "Past continuous (was/were + -ing) för den längre handlingen som pågick: {s}",
    "when_while_when": "when inleder oftast den korta, plötsliga handlingen: {s}",
    "when_while_while": "while inleder den längre handlingen som pågick: {s}",
    # some / any, much / many
    "sa_pos": "some i jakande meningar: {s}", "sa_neg": "any i nekande meningar: {s}", "sa_q": "any i frågor: {s}",
    "sa_offer": "some i erbjudanden och artiga frågor: {s}",
    "mm_count": "”{w}” går att räkna → many.", "mm_unc": "”{w}” går inte att räkna → much.",
    "mm_lot": "I jakande meningar säger man oftast a lot of: a lot of {w}.",
    "fl_count": "”{w}” är räknebart → (a) few. a few = några, few = få.", "fl_unc": "”{w}” är inte räknebart → (a) little. a little = lite, little = lite (nästan inget).",
    # komparation
    "comp_short": "Kort adjektiv: -er. {w} → {form}.", "comp_y": "Konsonant + y blir -ier: {w} → {form}.",
    "comp_double": "Kort vokal + konsonant: dubbelteckna konsonanten: {w} → {form}.", "comp_e": "Slutar på -e: bara -r: {w} → {form}.",
    "comp_long": "Långt adjektiv: more + adjektiv: {w} → {form}.", "comp_irr": "Oregelbundet: {w} → {form}.",
    "sup_short": "Kort adjektiv: the …-est. {w} → {form}.", "sup_y": "Konsonant + y blir -iest: {w} → {form}.",
    "sup_double": "Kort vokal + konsonant: dubbelteckna konsonanten: {w} → {form}.", "sup_e": "Slutar på -e: bara -st: {w} → {form}.",
    "sup_long": "Långt adjektiv: the most + adjektiv: {w} → {form}.", "sup_irr": "Oregelbundet: {w} → {form}.",
    "than": "Vid jämförelse heter ”än” than (inte then): {s}", "as_as": "”lika … som” heter as … as: {s}",
    # framtid
    "going_to": "going to för planer: am/is/are going to + grundform. {s}",
    "going_sign": "Man ser redan nu att det kommer att hända → going to.",
    "will_pred": "will för förutsägelser: {s}", "will_offer": "will för spontana erbjudanden: {s}",
    "will_spont": "will för beslut som man fattar just då: {s}", "will_promise": "will för löften: {s}", "will_fact": "will för fakta i framtiden: {s}",
    "fut_arr": "Present continuous för bestämda planer i framtiden: {s}",
    "fut_timetable": "Present simple för tidtabeller och fasta tider: {s}",
    # pronomen
    "obj_pron": "Här står objektsformen ”{form}” för ”{w}”.", "poss_pron": "”{form}” står ensamt (utan substantiv): It’s {det} {w} → It’s {form}.",
    "reflex": "Reflexivt pronomen: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + particip ({w} → {form}). {s}",
    "pp_irr": "Oregelbundet verb: {w} – {p} – {form}.",
    "since": "since + tidpunkt (sedan när?): since {w}. {s}", "for": "for + tidsperiod (hur länge?): for {w}. {s}",
    "adv_ever": "ever = någonsin (i frågor): {s}", "adv_never": "never = aldrig: {s}", "adv_already": "already = redan: {s}",
    "adv_yet_q": "yet = än / ännu (i frågor, sist i meningen): {s}", "adv_yet_neg": "not … yet = inte än: {s}", "adv_just": "just = precis: {s}",
    "pop_past": "”{sig}” anger en avslutad tidpunkt i det förflutna → past simple.",
    "pop_perf": "”{sig}” är ett signalord för present perfect.",
    "ppp": "Present perfect continuous för något som har pågått fram till nu: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + particip) för det som hade hänt före något annat: {s}",
    # villkorsbisatser
    "if1_if": "If-sats typ 1: i if-satsen står present simple (inte will): {s}",
    "if1_main": "If-sats typ 1: i huvudsatsen står will + grundform: {s}",
    "if2_if": "If-sats typ 2: i if-satsen står past simple: {s}", "if2_main": "If-sats typ 2: i huvudsatsen står would + grundform: {s}",
    "if3_if": "If-sats typ 3: i if-satsen står past perfect (had + particip): {s}",
    "if3_main": "If-sats typ 3: i huvudsatsen står would have + particip: {s}",
    # adverb
    "adv_ly": "Adverbet säger hur någon gör något: {w} → {form}.", "adv_irr": "Oregelbundet adverb: {w} → {form}.",
    "aoa_link": "Efter be, look, feel, taste, smell står adjektiv: {s}",
    "aoa_verb": "Adverbet beskriver ett verb: {s}", "aoa_noun": "Före ett substantiv står adjektiv: {s}",
    # relativsatser
    "rel_person": "who för personer: {s}", "rel_thing": "which för saker och djur: {s}", "rel_whose": "whose = vars: {s}",
    "rel_place": "where för platser: {s}",
    "contact_ok": "Relativpronomenet är objekt här och kan utelämnas: {s}",
    "contact_no": "Relativpronomenet är subjekt här och kan inte utelämnas: {s}",
    # modala verb
    "mod_mustnt": "mustn’t = får inte (förbud): {s}", "mod_donthave": "don’t have to = behöver inte: {s}", "mod_must": "must = måste: {s}",
    "mod_can_perm": "Can/May I …? = Får jag …? {s}", "mod_neednt": "needn’t = behöver inte: {s}",
    "mod_have_to": "have to/has to = måste: {s}", "mod_could": "could = kunde (dåtid av can): {s}", "mod_had_to": "had to = var tvungen att: {s}",
    "mod_should": "should = borde (råd): {s}", "mod_shouldnt": "shouldn’t = borde inte: {s}",
    "mod_be_able": "Ersättningsform för can i framtiden: will be able to. {s}", "mod_be_able_past": "Ersättningsform för ”kunde, lyckades”: was/were able to. {s}",
    "mod_cant": "can’t = kan inte: {s}", "mod_not_allowed": "not be allowed to = får inte: {s}", "mod_be_allowed": "Ersättningsform för ”få” i framtiden: will be allowed to. {s}",
    # passiv
    "pass_pres": "Passiv i present simple: am/is/are + particip. {s}", "pass_past": "Passiv i past simple: was/were + particip. {s}",
    "pass_fut": "Passiv i framtid: will be + particip. {s}", "pass_prog": "Passiv i present continuous: am/is/are being + particip. {s}",
    "pass_perf": "Passiv i present perfect: has/have been + particip. {s}", "pass_mod": "Passiv med modalt verb: modalt verb + be + particip. {s}",
    "pass_pastprog": "Passiv i past continuous: was/were being + particip. {s}", "pass_pastperf": "Passiv i past perfect: had been + particip. {s}",
    "pass_rule": "Objektet blir subjekt, verbet står i samma tid som be + particip, den som gör handlingen kommer efter by: {s}",
    # indirekt tal
    "rs_is_was": "Tidsförskjutning: am/is → was. Byt pronomen. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Indirekt fråga: ordföljd som i ett påstående (subjekt före verb), ja/nej-frågor med if. {s}",
    "rs_cmd": "Indirekt uppmaning: told + person + to + grundform, förbud med not to. {s}",
    # gerund / infinitiv
    "gerund_verb": "Efter ”{w}” står gerundium (-ing): {s}", "inf_verb": "Efter ”{w}” står to + grundform: {s}",
    "gerund_prep": "Efter en preposition (här ”{w}”) står gerundium: {s}",
    # question tags
    "tag_pos": "Jakande mening → nekande question tag med samma hjälpverb: {s}",
    "tag_neg": "Nekande mening → jakande question tag: {s}", "tag_special": "Undantag: {s}",
    # sambandsord
    "link_reason": "because = eftersom: {s}", "link_contrast": "but = men: {s}", "link_although": "although/even though = fast/trots att (+ sats): {s}",
    "link_however": "However = dock, däremot (i början av meningen, med komma): {s}", "link_despite": "despite = trots (+ substantiv eller -ing): {s}",
    "link_result": "so = så / därför: {s}", "link_or": "or = eller: {s}", "link_therefore": "Therefore = därför: {s}",
    "link_whereas": "whereas = medan (kontrast): {s}", "link_so_that": "so that = så att: {s}", "link_then": "Then = sedan: {s}",
    "link_moreover": "Moreover = dessutom: {s}", "link_unless": "unless = om inte: {s}",
    "word_order": "Ordföljd: subjekt – verb – objekt – plats – tid: {s}",
    # artiklar
    "art_general": "I allmänna påståenden står ingen artikel: {s}", "art_general_pl": "Allmänt påstående i plural utan artikel: {s}",
    "art_unique": "the för något som det bara finns en av: {s}", "art_sport": "Före sporter står ingen artikel: {s}",
    "art_instrument": "Före musikinstrument står the: {s}", "art_institution": "go to school, be in hospital – utan artikel: {s}",
    "art_specific": "the för något bestämt som båda känner till: {s}", "art_job": "Före yrken står a/an: {s}", "art_meal": "Före måltider står ingen artikel: {s}",
    "art_river": "Floder har the: {s}", "art_country": "De flesta länder står utan artikel: {s}", "art_country_the": "the med länder som har States, Kingdom eller Republic: {s}",
    # tal, datum, tid, pengar
    "num": "{n} = {w}", "ord": "{n} = {w}. Undantag: first, second, third, fifth, ninth, twelfth.",
    "date": "Datum säger man med ordningstal: {s}", "days_list": "Veckodagarna: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Månaderna: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Veckodagar och månader skrivs med stor bokstav på engelska: {w}.",
    "time_oclock": "Hel timme: … o’clock.", "time_half": "Obs: half past three = halv fyra (3.30).",
    "time_qtr": "quarter past = kvart över, quarter to = kvart i.", "time_5": "Fram till halv: … past, sedan: … to.",
    "price": "Priser: {s}",
    # ordförråd
    "v_to_en": "Hur säger man ”{w}” på engelska?", "v_to_l1": "Vad betyder ”{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Vilket ord passar inte in?", "v_odd_e": "”{w}” hör till temat {g}, de andra till temat {g2}.",
    "v_group": "Vilket tema hör ”{w}” till?", "v_group_e": "{w} = {tr} (temat {g})",
    "v_spell": "Hur stavar man ”{tr}” rätt på engelska?", "v_spell_e": "Rätt är ”{w}” ({tr}).",
    # läsa, dialoger, situationer
    "read": "Läs texten och svara på frågan:", "rd_e": "I texten står det: ”{s}”", "rd_true": "Bara den här meningen stämmer med texten.",
    "rd_text": "Svaret står i texten.",
    "dia": "Vilket svar passar?", "dia_e": "Till ”{a}” passar: ”{b}”",
    "sit_q": "{s} Vad säger du?", "sit_e": "Rätt är: ”{s}” {why}",
    "sit_cola": "Du är på ett kafé och vill ha en cola.", "sit_late": "Du kommer för sent till lektionen.",
    "sit_way_station": "Du frågar en kvinna om vägen till stationen.", "sit_price": "Du vill veta vad något kostar.",
    "sit_name": "Du vill veta vad ett nytt barn heter.", "sit_repeat": "Du hörde inte och ber om att få höra det igen.",
    "sit_spell": "Du vill veta hur ett ord stavas.", "sit_help": "Du behöver hjälp och ber om det.",
    "sit_birthday": "Din kompis fyller år i dag.", "sit_toilet": "Du letar efter toaletten.",
    "sit_open_window": "Det är varmt. Du vill fråga om du får öppna fönstret.", "sit_understand": "Du förstår inte en fråga.",
    "sit_meet": "Du träffar någon för första gången och hälsar.", "sit_thanks": "Du tackar så mycket.",
    "sit_weather": "Du frågar hur vädret är i dag.", "sit_hungry": "Du säger att du är hungrig.", "sit_cold_room": "Du säger att du fryser.",
    "sit_age": "Du säger att du är tretton år.", "sit_like_better": "Du säger att du hellre dricker te än kaffe.",
    "sit_look_forward": "Du skriver att du ser fram emot att träffa din brevvän.", "sit_borrow": "Du vill låna din kompis cykel.",
    "sit_since_years": "Du säger att du har bott här i tre år.", "sit_become": "Du säger att du vill bli veterinär.",
    "sit_get_present": "Du berättar att du fick en cykel i födelsedagspresent.", "sit_mobile": "Du vill låna en kompis mobil en stund.",
    "sit_ticket": "Du köper en enkelbiljett till London.", "sit_menu": "Ni vill se menyn på restaurangen.",
    "sit_cheaper": "Något i affären är för dyrt. Du frågar efter något billigare.", "sit_ill": "Du säger att du inte mår bra.",
    "sit_agree": "Du säger att du håller med någon.", "sit_opinion": "Du säger att du tycker att idén är jättebra.",
    "sit_wait": "Du ber någon artigt att vänta en stund.",
    "why_cola": "Med please blir frågan artig.", "why_name": "”How are you called?” är översatt ord för ord från svenska (Vad heter du?).",
    "why_price": "Vad kostar …? = How much is …? Ordföljden ”How much costs …” är fel.",
    "why_weather": "Det heter What’s the weather like? (inte How … like).", "why_hungry": "På engelska: I’m hungry.",
    "why_cold_room": "På engelska: I’m cold (inte ”I freeze”).", "why_age": "Ålder säger man med be + years old: I’m thirteen (years old). ”I am thirteen years” räcker inte.",
    "why_like_better": "prefer … to … = föredra … framför ….", "why_look_forward": "Efter look forward to står -ing.",
    "why_borrow": "borrow = låna (av någon), lend = låna ut (till någon).", "why_since_years": "i tre år (fram till nu) = for + present perfect.",
    "why_become": "Före ett yrke står a/an: become a vet (på svenska utan artikel: bli veterinär).",
    "why_get_present": "En avslutad tidpunkt (din födelsedag) → past simple: I got.",
    "why_mobile": "mobil = mobile (phone).", "why_menu": "meny = menu, inte card.",
    "why_agree": "Det heter I agree (utan am).", "why_opinion": "”jag tycker / enligt mig” = in my opinion.",
    "why_ill": "Det heter I don’t feel well (utan me).", "why_thanks": "Thank you very much är den vanliga formen.",
    "why_meet": "meet = träffa, meat = kött.", "why_understand": "Nekande med don’t: I don’t understand.",
    "v_colour_q": "Vilken färg är det?", "v_what_is": "Vad heter det på engelska?", "v_weather_q": "Hur är vädret?", "v_pic_label": "bild",
}

THEME = {"colours": "färger", "school": "skolsaker", "animals": "djur", "family": "familj", "body": "kroppen", "food": "mat och dryck",
         "clothes": "kläder", "weather": "väder", "seasons": "årstider", "house": "hemmet", "free_time": "fritid och sport",
         "town": "i staden", "transport": "fordon", "jobs": "yrken", "feelings": "känslor", "subjects": "skolämnen",
         "routine": "dagens rutiner", "holidays": "semester och resor", "media": "medier och teknik", "environment": "miljö",
         "health": "hälsa", "shopping": "handla", "verbs_basic": "aktiviteter", "adjectives": "egenskaper",
         "work": "arbete och yrke", "society": "samhälle och politik", "technology": "vetenskap och teknik"}

SV = {
    # work
    "job application": "jobbansökan", "interview": "anställningsintervju", "CV": "cv", "salary": "månadslön", "experience": "erfarenhet",
    "colleague": "kollega", "boss": "chef", "employee": "anställd", "part-time job": "deltidsjobb / extrajobb",
    "full-time job": "heltidsjobb", "skills": "färdigheter", "career": "karriär", "work experience": "praktik (prao)",
    "training": "utbildning", "company": "företag", "office": "kontor", "apply": "söka (jobb)", "earn": "tjäna", "unemployed": "arbetslös",
    "qualifications": "meriter / behörighet",
    # society
    "government": "regering", "election": "val", "vote": "rösta", "law": "lag", "rights": "rättigheter", "poverty": "fattigdom",
    "equality": "jämlikhet", "democracy": "demokrati", "citizen": "medborgare", "volunteer": "volontär",
    "charity": "välgörenhetsorganisation", "community": "gemenskap / lokalsamhälle", "protest": "protest", "opinion": "åsikt",
    "discrimination": "diskriminering", "tolerance": "tolerans", "freedom of speech": "yttrandefrihet", "politician": "politiker",
    # technology
    "invention": "uppfinning", "research": "forskning", "scientist": "forskare", "artificial intelligence": "artificiell intelligens (AI)",
    "robot": "robot", "data": "data / uppgifter", "privacy": "integritet", "device": "apparat / enhet", "experiment": "experiment", "discovery": "upptäckt",
    "software": "programvara", "network": "nätverk", "cyberbullying": "nätmobbning", "fake news": "falska nyheter", "online banking": "internetbank",
    "screen time": "skärmtid", "virtual reality": "virtuell verklighet", "update": "uppdatering",
    # colours
    "red": "röd", "blue": "blå", "green": "grön", "yellow": "gul", "orange": "orange", "purple": "lila", "pink": "rosa", "brown": "brun",
    "black": "svart", "white": "vit", "grey": "grå",
    # school
    "pen": "penna (bläck)", "pencil": "blyertspenna", "rubber": "suddgummi", "ruler": "linjal", "book": "bok", "exercise book": "skrivhäfte",
    "schoolbag": "skolväska", "pencil case": "pennfodral", "desk": "skolbänk", "chair": "stol", "board": "tavla",
    "scissors": "sax", "glue": "lim", "sharpener": "pennvässare", "classroom": "klassrum", "teacher": "lärare",
    "timetable": "schema", "felt tip": "tuschpenna", "calculator": "miniräknare", "dictionary": "ordbok",
    # animals
    "dog": "hund", "cat": "katt", "horse": "häst", "cow": "ko", "pig": "gris", "sheep": "får", "mouse": "mus",
    "rabbit": "kanin", "bird": "fågel", "fish": "fisk", "duck": "anka", "frog": "groda", "lion": "lejon", "tiger": "tiger",
    "elephant": "elefant", "monkey": "apa", "giraffe": "giraff", "snake": "orm", "bear": "björn", "guinea pig": "marsvin",
    "hamster": "hamster", "chicken": "höna", "bee": "bi", "butterfly": "fjäril", "squirrel": "ekorre", "owl": "uggla",
    # family
    "mother": "mamma", "father": "pappa", "sister": "syster", "brother": "bror", "grandmother": "mormor / farmor",
    "grandfather": "morfar / farfar", "aunt": "moster / faster", "uncle": "morbror / farbror", "cousin": "kusin", "parents": "föräldrar",
    "son": "son", "daughter": "dotter", "baby": "bebis", "grandparents": "far- och morföräldrar", "twins": "tvillingar",
    # body
    "head": "huvud", "hair": "hår", "eye": "öga", "ear": "öra", "nose": "näsa", "mouth": "mun", "tooth": "tand",
    "arm": "arm", "hand": "hand", "finger": "finger", "leg": "ben", "foot": "fot", "knee": "knä", "back": "rygg",
    "stomach": "mage", "neck": "nacke / hals", "shoulder": "axel", "face": "ansikte", "toe": "tå",
    # food
    "bread": "bröd", "butter": "smör", "cheese": "ost", "milk": "mjölk", "water": "vatten", "juice": "juice",
    "apple": "äpple", "banana": "banan", "orange juice": "apelsinjuice", "egg": "ägg", "potato": "potatis",
    "carrot": "morot", "tomato": "tomat", "rice": "ris", "cake": "tårta / kaka", "chocolate": "choklad", "ice cream": "glass",
    "sandwich": "smörgås", "soup": "soppa", "tea": "te", "sausage": "korv", "salad": "sallad", "strawberry": "jordgubbe",
    "honey": "honung", "jam": "sylt", "pasta": "pasta", "biscuit": "kex", "pear": "päron", "grapes": "vindruvor",
    "onion": "lök", "meat": "kött", "sweets": "godis",
    # clothes
    "T-shirt": "t-shirt", "jumper": "tröja", "trousers": "byxor", "jeans": "jeans", "skirt": "kjol", "dress": "klänning",
    "shoes": "skor", "socks": "strumpor", "jacket": "jacka", "coat": "kappa / rock", "hat": "hatt", "cap": "keps",
    "scarf": "halsduk", "gloves": "handskar", "boots": "stövlar / kängor", "shorts": "shorts", "shirt": "skjorta",
    "pyjamas": "pyjamas", "trainers": "gympaskor", "swimsuit": "baddräkt",
    # weather, seasons
    "sunny": "soligt", "rainy": "regnigt", "snowy": "snöigt", "windy": "blåsigt", "cloudy": "molnigt", "foggy": "dimmigt", "stormy": "stormigt",
    "hot": "varmt (hett)", "cold": "kallt", "warm": "varmt", "rain": "regn", "snow": "snö", "wind": "vind", "cloud": "moln",
    "thunderstorm": "åskväder", "rainbow": "regnbåge",
    "spring": "vår", "summer": "sommar", "autumn": "höst", "winter": "vinter",
    # house
    "kitchen": "kök", "bathroom": "badrum", "bedroom": "sovrum", "living room": "vardagsrum", "garden": "trädgård",
    "hall": "hall", "stairs": "trappa", "window": "fönster", "door": "dörr", "wall": "vägg", "floor": "golv", "roof": "tak",
    "garage": "garage", "bed": "säng", "sofa": "soffa", "table": "bord", "cupboard": "skåp", "wardrobe": "garderob",
    "shelf": "hylla", "lamp": "lampa", "fridge": "kylskåp", "cooker": "spis", "shower": "dusch", "bath": "badkar",
    "armchair": "fåtölj", "carpet": "matta",
    # free time
    "football": "fotboll", "tennis": "tennis", "swimming": "simning", "riding": "ridning", "reading": "läsning", "dancing": "dans",
    "painting": "målning", "cycling": "cykling", "skating": "skridskoåkning / rullskridskor", "chess": "schack", "guitar": "gitarr", "piano": "piano",
    "drums": "trummor", "basketball": "basket", "hockey": "hockey", "volleyball": "volleyboll", "judo": "judo", "climbing": "klättring",
    "gymnastics": "gymnastik", "skiing": "skidåkning",
    # town
    "station": "station", "bus stop": "busshållplats", "supermarket": "mataffär", "baker’s": "bageri", "library": "bibliotek",
    "museum": "museum", "hospital": "sjukhus", "police station": "polisstation", "post office": "postkontor", "cinema": "bio",
    "park": "park", "church": "kyrka", "swimming pool": "simhall", "café": "kafé", "bank": "bank", "sports centre": "sporthall",
    "shopping centre": "köpcentrum", "bridge": "bro", "street": "gata", "zoo": "djurpark", "town hall": "stadshus",
    "chemist’s": "apotek",
    # transport
    "car": "bil", "bus": "buss", "train": "tåg", "bike": "cykel", "plane": "flygplan", "ship": "fartyg",
    "underground": "tunnelbana", "taxi": "taxi", "tram": "spårvagn", "motorbike": "motorcykel", "lorry": "lastbil", "boat": "båt",
    "helicopter": "helikopter", "scooter": "sparkcykel / skoter",
    # jobs
    "doctor": "läkare", "nurse": "sjuksköterska", "police officer": "polis",
    "firefighter": "brandman", "vet": "veterinär", "farmer": "bonde",
    "cook": "kock", "baker": "bagare", "shop assistant": "butiksbiträde", "pilot": "pilot",
    "bus driver": "busschaufför", "mechanic": "mekaniker", "hairdresser": "frisör",
    "waiter": "servitör", "engineer": "ingenjör", "artist": "konstnär", "journalist": "journalist",
    "dentist": "tandläkare", "lawyer": "advokat",
    # feelings
    "happy": "glad", "sad": "ledsen", "angry": "arg", "tired": "trött", "hungry": "hungrig", "thirsty": "törstig", "bored": "uttråkad",
    "excited": "förväntansfull / uppspelt", "scared": "rädd", "nervous": "nervös", "proud": "stolt", "surprised": "förvånad", "worried": "orolig",
    "lonely": "ensam",
    # subjects
    "maths": "matte", "English": "engelska", "German": "tyska", "art": "bild", "music": "musik", "PE": "idrott och hälsa", "history": "historia",
    "geography": "geografi", "biology": "biologi", "chemistry": "kemi", "physics": "fysik", "French": "franska", "RE": "religion",
    "drama": "drama", "computing": "programmering / datakunskap",
    # routine
    "get up": "stiga upp", "get dressed": "klä på sig", "have breakfast": "äta frukost", "go to school": "gå till skolan", "have lunch": "äta lunch",
    "do homework": "göra läxor", "watch TV": "titta på tv", "go to bed": "gå och lägga sig", "brush your teeth": "borsta tänderna", "have a shower": "duscha",
    "tidy your room": "städa rummet", "feed the cat": "mata katten", "walk the dog": "gå ut med hunden", "make your bed": "bädda sängen",
    "have dinner": "äta middag",
    # holidays
    "beach": "strand", "sea": "hav", "mountain": "berg", "river": "flod / å", "lake": "sjö", "forest": "skog", "island": "ö",
    "tent": "tält", "suitcase": "resväska", "passport": "pass", "ticket": "biljett", "map": "karta", "hotel": "hotell",
    "campsite": "camping", "sightseeing": "sightseeing", "souvenir": "souvenir", "sunglasses": "solglasögon", "postcard": "vykort",
    # media
    "smartphone": "smartphone / mobil", "laptop": "bärbar dator", "screen": "skärm", "keyboard": "tangentbord", "app": "app", "website": "webbplats",
    "password": "lösenord", "message": "meddelande", "download": "ladda ner", "charger": "laddare", "headphones": "hörlurar",
    "social media": "sociala medier", "selfie": "selfie", "printer": "skrivare", "search engine": "sökmotor", "battery": "batteri",
    # environment
    "pollution": "föroreningar", "rubbish": "skräp / sopor", "recycling": "återvinning", "climate change": "klimatförändringar", "energy": "energi",
    "waste": "avfall / slöseri", "plastic": "plast", "solar power": "solenergi", "flood": "översvämning", "drought": "torka",
    "environment": "miljö", "protect": "skydda", "wind farm": "vindkraftspark", "greenhouse gas": "växthusgas", "deforestation": "skogsskövling",
    "endangered species": "utrotningshotad art", "public transport": "kollektivtrafik", "renewable energy": "förnybar energi",
    # health
    "headache": "huvudvärk", "a cold": "en förkylning", "fever": "feber", "cough": "hosta", "sore throat": "ont i halsen",
    "medicine": "medicin", "appointment": "tid (hos läkaren)", "injury": "skada", "stomach ache": "ont i magen", "plaster": "plåster",
    "temperature": "temperatur / feber", "toothache": "tandvärk", "healthy": "frisk / nyttig", "ill": "sjuk",
    # shopping
    "price": "pris", "cheap": "billig", "expensive": "dyr", "receipt": "kvitto", "size": "storlek", "try on": "prova",
    "change": "växel", "sale": "rea", "cash": "kontanter", "credit card": "kreditkort", "customer": "kund",
    "changing room": "provrum", "discount": "rabatt", "pay": "betala", "queue": "kö",
    # verbs
    "run": "springa", "jump": "hoppa", "swim": "simma", "sing": "sjunga", "dance": "dansa", "read": "läsa", "write": "skriva", "draw": "rita",
    "eat": "äta", "drink": "dricka", "sleep": "sova", "play": "leka / spela", "listen": "lyssna", "speak": "tala", "open": "öppna",
    "close": "stänga", "help": "hjälpa", "buy": "köpa", "ride": "rida / åka", "climb": "klättra",
    # adjectives
    "big": "stor", "small": "liten", "old": "gammal", "new": "ny", "young": "ung", "long": "lång", "short": "kort", "fast": "snabb", "slow": "långsam",
    "easy": "lätt (enkel)", "difficult": "svår", "loud": "högljudd", "quiet": "tyst", "clean": "ren", "dirty": "smutsig",
    "full": "full", "empty": "tom", "heavy": "tung", "light": "lätt (vikt)", "strong": "stark", "weak": "svag", "friendly": "vänlig", "funny": "rolig",
    # pictures
    "flower": "blomma", "ball": "boll", "cup": "kopp", "star": "stjärna", "moon": "måne", "umbrella": "paraply", "tree": "träd",
    "house": "hus", "heart": "hjärta", "button": "knapp",
}

# falska vänner: (svenskt ord, rätt engelska, falsk vän, den falska vännens betydelse)
FALSE_FRIENDS = [
    ("eventuellt", "possibly", "eventually", "till slut"), ("aktuell", "current", "actual", "verklig, faktisk"), ("sensibel", "sensitive", "sensible", "förnuftig"),
    ("gift (äktenskap)", "married", "gift", "present"), ("chef", "boss", "chef", "kock"), ("semester", "holiday", "semester", "termin"),
    ("glass", "ice cream", "glass", "glas"), ("fabrik", "factory", "fabric", "tyg"), ("kind (ansikte)", "cheek", "kind", "snäll"),
    ("brav", "well-behaved", "brave", "modig"), ("rock (plagg)", "coat", "rock", "sten, klippa"), ("novell", "short story", "novel", "roman"),
    ("prov (i skolan)", "test", "prove", "bevisa"), ("biljon", "trillion", "billion", "miljard"), ("konkurrent", "competitor", "concurrent", "samtidig"),
    ("genial", "brilliant", "genial", "vänlig, gemytlig"), 
    ("sympatisk", "nice / likeable", "sympathetic", "medkännande"), ("öm", "sore / tender", "um", "eh (tvekan)"),
    ("blankett", "form", "blanket", "filt"), ("vaktmästare", "caretaker", "warden", "uppsyningsman"),
    ("bekväm (lat)", "lazy", "comfortable", "bekväm (skön)"), ("ordinär", "ordinary", "ordinal", "ordningstal"),
    ("dekoration", "decoration", "deck", "däck"),
    ("hem", "home", "hem", "fåll"), ("handla", "go shopping", "handle", "hantera"), ("gymnasium", "upper secondary school", "gymnasium", "idrottshall"),
    ("tid", "time", "tide", "tidvatten"), ("rar", "sweet", "rare", "sällsynt"), ("stol", "chair", "stool", "pall"), ("affär (butik)", "shop", "affair", "affär (kärlek, händelse)"),
    ("barn", "child", "barn", "lada"), ("brand", "fire", "brand", "varumärke"), ("vrist", "ankle", "wrist", "handled"),
    ("kostym", "suit", "costume", "maskeraddräkt"), ("sky (sås)", "gravy", "sky", "himmel"), ("damm (vatten)", "pond", "dam", "fördämning"),
    ("lag (grupp)", "team", "lag", "fördröjning"), ("ful", "ugly", "full", "full, mätt"), ("tillfälle", "occasion", "coincidence", "slump"), 
]
FALSE_FRIENDS = [r for r in FALSE_FRIENDS if r[0] not in ("öm", "ordinär", "dekoration", "tillfälle", "vaktmästare", "bekväm (lat)")]

# phrasal verbs: betydelse på svenska
PHRASAL_L1 = {
    "look after": "ta hand om", "give up": "ge upp", "find out": "ta reda på", "put on": "ta på sig", "take off": "ta av sig",
    "turn on": "sätta på", "turn off": "stänga av", "look up": "slå upp (i en ordbok)", "get on with": "komma överens med",
    "run out of": "få slut på", "come across": "råka hitta", "set off": "ge sig av", "pick up": "hämta (någon)",
    "look forward to": "se fram emot", "grow up": "växa upp", "break down": "gå sönder (bil)", "fill in": "fylla i", "go on": "fortsätta",
    "wake up": "vakna", "get up": "stiga upp", "sit down": "sätta sig", "call back": "ringa tillbaka", "throw away": "slänga",
    "put off": "skjuta upp", "carry on": "fortsätta", "show off": "skryta, visa upp sig", "make up": "hitta på", "check in": "checka in",
    "turn down": "sänka (ljudet)", "look for": "leta efter",
}

# typiska fel för svensktalande: (rätt mening, [fel], nyckel)
ERR = [("I have lived here for three years.", ["I live here for three years.", "I have lived here since three years.", "I am living here for three years."], "since_for"),
       ("I am looking forward to seeing you.", ["I am looking forward to see you.", "I look forward to see you.", "I am looking forward seeing you."], "look_forward"),
       ("She is good at maths.", ["She is good in maths.", "She is good on maths.", "She is good with maths."], "good_at"),
       ("I didn’t see him yesterday.", ["I haven’t seen him yesterday.", "I didn’t saw him yesterday.", "I have not seen him yesterday."], "past"),
       ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not likes fish."], "ps_neg"),
       ("There are a lot of people here.", ["There is a lot of people here.", "There are a lot of peoples here.", "It is a lot of people here."], "there_are"),
       ("I’m interested in history.", ["I’m interesting in history.", "I’m interested of history.", "I’m interesting of history."], "interested"),
       ("We discussed the problem.", ["We discussed about the problem.", "We discussed of the problem.", "We have discussed about the problem."], "discuss"),
       ("I’m 15 years old.", ["I am 15 years.", "I have 15 years.", "I’m 15 year old."], "age"),
       ("If it rains, we will stay at home.", ["If it will rain, we will stay at home.", "If it rains, we stay at home tomorrow.", "If it would rain, we will stay at home."], "if1"),
       ("I play tennis every Saturday.", ["I play every Saturday tennis.", "Every Saturday play I tennis.", "I every Saturday play tennis."], "word_order"),
       ("She explained the problem to me.", ["She explained me the problem.", "She explained to me the problem.", "She has explained me the problem."], "explain"),
       ("My brother is older than me.", ["My brother is older that me.", "My brother is more old than me.", "My brother is older then me."], "than"),
       ("The news is good.", ["The news are good.", "The newses are good.", "The new is good."], "news"),
       ("I need some information.", ["I need some informations.", "I need an information.", "I need many informations."], "information"),
       ("He gave me some good advice.", ["He gave me some good advices.", "He gave me a good advice.", "He gave me many advices."], "advice"),
       ("Everybody knows the answer.", ["Everybody know the answer.", "Everybody are knowing the answer.", "Everybodys know the answer."], "everybody"),
       ("I agree with you.", ["I am agree with you.", "I agree you.", "I’m agreeing you."], "agree"),
       ("He made me laugh.", ["He made me to laugh.", "He made me laughing.", "He made that I laughed."], "make_let"),
       ("I want you to come.", ["I want that you come.", "I want you come.", "I want that you will come."], "want_you"),
       ("How long have you known her?", ["Since when do you know her?", "How long do you know her?", "How long are you knowing her?"], "since_when"),
       ("I’m afraid of spiders.", ["I’m afraid for spiders.", "I’m scared for spiders.", "I’m afraid from spiders."], "afraid"),
       ("It depends on the weather.", ["It depends of the weather.", "It depends from the weather.", "It depends about the weather."], "depend"),
       ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can I lend your pen?", "Can you borrow your pen to me?"], "lend"),
       ("The people are very friendly.", ["The people is very friendly.", "The peoples are very friendly.", "The people is very friendlys."], "people"),
       ("My mother is a nurse.", ["My mother is nurse.", "My mother is the nurse.", "My mother is an nurse."], "job"),
       ("I’m listening to music.", ["I’m listening on music.", "I’m listening music.", "I’m hearing on music."], "listen"),
       ("We are waiting for the bus.", ["We are waiting on the bus.", "We are waiting the bus.", "We are expecting for the bus."], "wait"),
       ("She told me the truth.", ["She said me the truth.", "She told to me the truth.", "She said to me the truth."], "say_tell"),
       ("I met her two years ago.", ["I met her for two years ago.", "I have met her two years ago.", "I met her since two years."], "ago"),
       ("We bought some new furniture.", ["We bought some new furnitures.", "We bought a new furniture.", "We bought many new furnitures."], "furniture"),
       ("I have a lot of homework tonight.", ["I have a lot of homeworks tonight.", "I have many homeworks tonight.", "I have a homework tonight."], "homework"),
       ("She is married to a doctor.", ["She is married with a doctor.", "She is married a doctor.", "She is gift with a doctor."], "married"),
       ("We arrived in London at six.", ["We arrived to London at six.", "We came to London at six o’clock arrived.", "We arrived London at six."], "arrive"),
       ("He broke his arm.", ["He broke the arm.", "He broke him arm.", "He broke himself the arm."], "possessive"),
       ("I’m used to getting up early.", ["I’m used to get up early.", "I use to getting up early.", "I’m using to get up early."], "used_to")]

# situationer: samma nycklar som en_read.Read.SIT; typiska fel för svensktalande
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I get a cola.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m early.", "You are late.", "Sorry for that I’m late."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "What costs this?"]),
    ("name", "What’s your name?", ["How are you called?", "What are you called for?", "Who name are you?"]),
    ("repeat", "Could you say that again, please?", ["Can you take that again, please?", "Say it new!", "What do you mean with that?"]),
    ("spell", "How do you spell that?", ["How do you letter that?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["Congratulations on your birthday!", "Good birthday!", "Happy party!"]),
    ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where is the WC-room?", "Where can I make toilet?", "Toilet is where?"]),
    ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "May I open up the window up?"]),
    ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I understand not.", "Sorry, I am not understanding."]),
    ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
    ("thanks", "Thank you very much.", ["Thank you so very.", "Many thanks very.", "Please very much."]),
    ("weather", "What’s the weather like today?", ["How is the weather like today?", "What weather is it today?", "Is today weather?"]),
    ("hungry", "I’m hungry.", ["I have hunger.", "I am hunger.", "I make hungry."]),
    ("cold_room", "I’m cold.", ["I freeze.", "I have cold.", "It is me cold."]),
    ("age", "I’m thirteen years old.", ["I am thirteen years.", "I have thirteen years.", "I’m thirteen old years."]),
    ("like_better", "I prefer tea to coffee.", ["I rather drink tea than coffee.", "I prefer tea than coffee.", "I like tea better than coffee more."]),
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I’m looking forward at seeing you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Give your bike me."]),
    ("since_years", "I have lived here for three years.", ["I live here for three years.", "I have lived here in three years.", "I live here since three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I will become vet."]),
    ("get_present", "I got a bike for my birthday.", ["I have got a bike for my birthday last year.", "I got a bike in birthday present.", "I became a bike for my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your mobil?", "Can I borrow your handy?", "Can I take your telephone mobile?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "An enkel ticket to London, please.", "A one-way trip ticket for London."]),
    ("menu", "Could we see the menu, please?", ["Could we see the card, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something more cheap?", "Is there cheaper?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel me bad.", "I am not good feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I hold with you."]),
    ("opinion", "In my opinion, it’s a great idea.", ["I think that it’s a great idea, I mean.", "In my meaning, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you wait on a moment?", "You can wait a moment!"]),
]

DIA_FIX = {"I’m from Germany.": "I’m from Sweden."}

T.update({
    "phrasal_q": "Fyll i phrasal verbet ({de}):", "phrasal": "{w} = {de}. Partikeln ändrar betydelsen: {s}",
    "wf_noun": "Vilket substantiv hör ihop med ”{w}”?", "wf_adj": "Vilket adjektiv hör ihop med ”{w}”?", "wf_opp": "Vad är motsatsen till ”{w}”?",
    "wf_person": "Vad heter personen som hör ihop med ”{w}”?",
    "wf_e_noun": "{w} → {form}. Substantiv bildas ofta med -tion, -ment, -ness, -ity, -dom, -ship eller -hood.",
    "wf_e_adj": "{w} → {form}. Adjektiv bildas ofta med -ful, -ous, -able, -al eller -y.",
    "wf_e_opp": "{w} → {form}. Motsatser bildas med un-, in-, im-, il-, ir-, dis- eller mis-; vilket prefix som passar måste man lära sig.",
    "wf_e_person": "{w} → {form}. Personer bildas med -er, -or, -ist eller -ian.",
    "part_q": "Vilken mening med particip betyder samma sak? ”{s}”",
    "part_pres": "Aktiv betydelse (who is … / who …): presens particip (-ing): {s}",
    "part_past": "Passiv betydelse (which was … / which are …): perfekt particip (tredje formen): {s}",
    "part_adv": "Bisatsen blir en -ing-form när båda delarna har samma subjekt (nekande: Not + -ing): {s}",
    "part_adv_perf": "Det som hände först (after he had …): Having + particip: {s}",
    "coll": "Fast ordförbindelse (kollokation) som man lär sig som en helhet: {s}",
    "wish_now": "Önskan om nuet: I wish + past simple (med be ofta were): {s}",
    "wish_past": "Ånger över det förflutna: I wish + past perfect (had + particip): {s}",
    "wish_would": "Irritation över vad någon annan gör: I wish + would + grundform: {s}",
    "report_time": "Indirekt tal: {d}",
    "rs_time": "I indirekt tal ändras ofta tids- och platsuttryck: {w} → {form}.",
    "formal_q": "Vilken formulering passar i ett formellt brev eller mejl?",
    "formal_greet": "Formell hälsning när man inte vet namnet: {s}",
    "formal_close_ff": "Efter ”Dear Sir or Madam” avslutar man med ”Yours faithfully”: {s}",
    "formal_close_s": "Efter ”Dear Mr/Ms …” (med namn) avslutar man med ”Yours sincerely”: {s}",
    "formal_purpose": "Syftet med brevet anger man artigt och i hela meningar: {s}",
    "formal_end": "Typisk formell avslutning: {s}",
    "formal_request": "Artig begäran med would/could i stället för en uppmaning: {s}",
    "formal_decline": "Artigt nej med ”I am afraid …” och utan kortformer: {s}",
    "formal_thanks": "Formellt tack med hänvisning till brevet: {s}",
    "formal_complain": "Saklig klagan utan ohövliga ord: {s}",
    "formal_attach": "Formell hänvisning till en bilaga: {s}",
    "formal_apology": "Formell ursäkt med ”apologise”: {s}",
    "formal_offer": "Formellt erbjudande om att svara på frågor: {s}",
    "err_since_for": "since med en tidpunkt, for med en tidsperiod; ”i tre år (fram till nu)” → present perfect: {s}",
    "err_look_forward": "look forward to + -ing (to är en preposition här): {s}",
    "err_good_at": "good at = bra på: {s}", "err_past": "Med yesterday står past simple; efter did kommer grundformen: {s}",
    "err_ps_neg": "he/she/it: doesn’t + grundform (utan -s): {s}", "err_there_are": "”det finns” = there is/there are; people är plural: {s}",
    "err_interested": "interested in = intresserad av (interesting = intressant): {s}", "err_discuss": "discuss står utan about: {s}",
    "err_age": "Ålder: I’m 15 (years old) – years old hör ihop, ”I am 15 years” räcker inte: {s}", "err_if1": "I if-satsen står inte will: {s}",
    "err_word_order": "Ordföljd: subjekt – verb – objekt/plats – sätt – tid; ingen omvänd ordföljd efter tidsuttryck: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "Vid jämförelse står than (inte as eller then): {s}", "err_news": "news är singular på engelska: {s}",
    "err_information": "information har ingen plural och ingen artikel a: {s}", "err_advice": "advice har ingen plural; ”ett råd” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = vara van vid: {s}", "err_everybody": "everybody tar verb i singular: {s}",
    "err_agree": "agree är ett verb, alltså utan am: I agree with you: {s}", "err_make_let": "make/let + person + grundform utan to: {s}",
    "err_want_you": "want + person + to + grundform (inte want that): {s}", "err_afraid": "afraid of = rädd för: {s}",
    "err_depend": "depend on = bero på: {s}", "err_enjoy": "enjoy behöver ett objekt; om sig själv: enjoy yourself: {s}",
    "err_any": "Engelska har ingen dubbel negation: don’t … any: {s}", "err_lend": "lend = låna ut, borrow = låna (av någon): {s}",
    "err_people": "people är plural: people are: {s}", "err_job": "Före yrken kräver engelskan a/an (svenskan har ingen artikel): {s}",
    "err_since_when": "”sedan när?” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (lyssna på): {s}", "err_wait": "wait for (vänta på): {s}",
    "err_say_tell": "tell + person; say utan person: {s}", "err_ago": "”för … sedan” = … ago, utan for, med past simple: {s}",
    "err_hair": "hair är oräknebart (håret): {s}", "err_furniture": "furniture är oräknebart (möbler): {s}",
    "err_homework": "homework är oräknebart (läxor): {s}", "err_married": "”gift med” = married to: {s}",
    "err_arrive": "arrive at (en plats) / arrive in (en stad, ett land): {s}", "err_possessive": "Med kroppsdelar använder engelskan possessivt pronomen: {s}",
    "mperf_must": "must have + particip = måste ha … (säker gissning om det förflutna): {s}",
    "mperf_cant": "can’t have + particip = kan inte ha … (omöjligt): {s}",
    "mperf_might": "might/may have + particip = kan ha … (kanske): {s}",
    "mperf_should": "should have + particip = borde ha … (kritik, ånger): {s}",
    "mperf_shouldnt": "shouldn’t have + particip = borde inte ha …: {s}",
    "mperf_could": "could have + particip = kunde ha … (möjlighet som inte användes): {s}",
    "num_sum": "Räkna på engelska:", "num_sum_e": "{s} – på engelska: {w}",
    "err_when_as": "För en period i det förflutna (”när jag var …”) använder man when: {s}",
})

T.update({
    "adv_choose": "Vilken mening är rätt?",
    "rv_q": "Återge med ett passande rapporterande verb: {d}",
    "pr_q": "Gör om till passiv med rapporterande verb: {d}",
    "inv": "Står ett nekande eller begränsande ord (never, rarely, little, at no time, under no circumstances …) först i meningen, får man frågeordföljd (hjälpverb före subjektet): {s}",
    "inv_only": "Efter Only then / Only when / Only by / Not until i början får huvudsatsen frågeordföljd: {s}",
    "inv_notonly": "Not only först: hjälpverb före subjektet, sedan but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect med omvänd ordföljd (knappt … förrän): {s}",
    "inv_so": "So + adjektiv först: verb före subjektet, sedan that: {s}",
    "inv_cond": "Formell villkorssats utan if: Had, Should eller Were först: {s}",
    "cleft_it": "Betoning med It is/was … that/who (cleft sentence): det betonade ledet står efter It is/was: {s}",
    "cleft_what": "Betoning med What/All …, sedan is/was: Det jag behöver är … = What I need is …: {s}",
    "mixed_pn": "Blandad villkorssats: villkor i det förflutna (if + past perfect), följd nu (would + grundform): {s}",
    "mixed_np": "Blandad villkorssats: bestående villkor nu (if + past simple), följd i det förflutna (would have + particip): {s}",
    "unreal_time": "It’s (high/about) time + subjekt + past simple = det är hög tid att …: {s}",
    "unreal_rather": "I’d rather + annan person + past simple = jag skulle hellre vilja att du …: {s}",
    "unreal_rather_self": "I’d rather + grundform (utan to) när det gäller en själv: {s}",
    "unreal_better": "had better (’d better) + grundform utan to = det är bäst att du …: {s}",
    "unreal_asif": "as if / as though + past simple (nu) eller past perfect (förr) för något som inte stämmer: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple för en tänkt situation, sedan would: {s}",
    "fperf": "Future perfect (will have + particip): före en tidpunkt i framtiden är något klart, ofta med by: {s}",
    "fprog": "Future continuous (will be + -ing): vid en tidpunkt i framtiden pågår något: {s}",
    "rv_ing": "deny, admit, suggest + -ing-form: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + grundform: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + person + (not) to + grundform: {s}",
    "rv_prep": "Verb + preposition (apologise for, accuse of, congratulate on, insist on, dream of) + -ing-form: {s}",
    "rv_that": "complain, claim + that + tidsförskjutning (past simple → past perfect): {s}",
    "pr_inf": "Personlig passiv med rapporterande verb: subjekt + is said/believed/expected + to + grundform (samtidigt eller senare): {s}",
    "pr_perf": "Om händelsen skedde före själva sägandet eller tänkandet: to have + particip (passiv: to have been + particip): {s}",
    "pr_prog": "För något som pågår: to be + -ing: {s}",
    "pr_it": "Opersonlig passiv: It is said/thought/known that … (man säger att …): {s}",
    "dc_contrast": "Motsats: however, on the other hand, whereas: {s}",
    "dc_add": "Tillägg: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Följd: as a result, therefore, so: {s}",
    "dc_cause": "Orsak: because, since + sats; because of, due to + substantiv: {s}",
    "dc_concession": "Medgivande: although, even though + sats; despite, in spite of + substantiv; nevertheless som satsadverb: {s}",
    "dc_example": "Exempel: for example, for instance, such as: {s}",
    "dc_conclusion": "Avslutning: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Syfte: so that + sats, in order to + grundform: {s}",
    "dc_condition": "Villkor: unless (= if not), provided that: {s}",
})
THEME.update({"global": "globalisering och migration", "economy": "ekonomi och finans"})
SV.update({
    "globalisation": "globalisering", "migration": "migration", "refugee": "flykting", "immigrant": "invandrare",
    "asylum": "asyl", "border": "gräns", "citizenship": "medborgarskap", "human rights": "mänskliga rättigheter",
    "developing country": "utvecklingsland", "inequality": "ojämlikhet", "free trade": "frihandel", "multinational company": "multinationellt företag",
    "cultural diversity": "kulturell mångfald", "identity": "identitet", "integration": "integration", "prejudice": "fördom",
    "minority": "minoritet", "emigrate": "emigrera", "native speaker": "infödd talare", "heritage": "kulturarv",
    "economy": "ekonomi", "inflation": "inflation", "unemployment": "arbetslöshet", "tax": "skatt", "income": "inkomst",
    "profit": "vinst", "debt": "skuld", "loan": "lån", "interest rate": "ränta", "budget": "budget",
    "consumer": "konsument", "supply and demand": "utbud och efterfrågan", "market": "marknad", "investment": "investering",
    "shareholder": "aktieägare", "recession": "lågkonjunktur", "wage": "timlön / lön", "economic growth": "ekonomisk tillväxt",
    "industry": "industri", "bankruptcy": "konkurs",
})


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "sv"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return SV.get(w)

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
        from se_common import klocka
        return klocka(h % 12 or 12, m)

    def label_svg(self, svg):
        return svg


P = Pack()
