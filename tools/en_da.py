# -*- coding: utf-8 -*-
"""
Language pack: svenska (Sverige) for the English generators (en_core, en_vocab, en_read).
Instruktioner och förklaringar på svenska, du-tilltal, korta meningar. Citattecken ”…”.
Grammatiktermer som i svenska läromedel: present simple, present continuous, past simple, present perfect …
"""

T = {
    # instruktioner
    "fill": "Udfyld:", "fill_neg": "Udfyld benægtende form:", "fill_q": "Udfyld spørgsmålet:", "fill_fact": "Udfyld:",
    "fill_wh": "Hvilket spørgeord mangler?", "fill_plural": "Udfyld flertal af ”{w}”:", "fill_tag": "Udfyld question tag:",
    "fill_article": "Udfyld artiklen:", "no_article": "ingen artikel",
    "which_right": "Hvilken sætning er rigtig?", "which_q": "Hvilket spørgsmål er rigtig?", "which_order": "I hvilken sætning er ordstillingen rigtig?",
    "answer": "Hvilket svar passer?", "ff_to_en": "Hvordan siger man ”{w}” på engelsk?", "ff_to_l1": "Hvad betyder det engelske ord ”{w}”?",
    "ff_e": "”{w}” = {good}. Falsk ven: {false} betyder ”{l1f}”.", "ff_e2": "{w} = ”{l1f}”. Falsk ven: ”{l1}” hedder {good} på engelsk.",
    "which_word": "Hvilket ord passer til forklaringen?", "look": "Se på billedet:", "what_time": "Hvad er klokken?",
    "plural": "Hvad er flertal af ”{w}”?", "he_form": "Hvilken form har ”{w}” med he, she og it?",
    "ing_form": "Hvad er -ing-formen af ”{w}”?", "past_of": "Hvad er past simple af ”{w}”?",
    "pp_of": "Hvad er perfektum participium (tredje form) af ”{w}”?", "comp_of": "Hvad er komparativ af ”{w}”?",
    "sup_of": "Hvad er superlativ af ”{w}”?", "a_an_q": "Hvilken form er rigtig?",
    "num_word": "Hvordan skriver man {n} på engelsk?", "word_num": "Hvilket tal er ”{w}”?", "ord_word": "Hvordan skriver man {n} med bogstaver?",
    "ord_short": "Hvordan forkorter man ”{w}”?", "say_date": "Hvordan siger man datoen {d} på engelsk?", "say_price": "Hvordan siger man {n}?",
    "day_after": "Hvilken dag kommer efter {w}?", "month_after": "Hvilken måned kommer efter {w}?", "month_n": "Hvad hedder måned nummer {n} på året?",
    "spell_right": "Hvilket ord er rigtig stavet?", "to_passive": "Hvordan bliver sætningen i passiv form? ”{s}”",
    "report": "{n} siger: ”{d}”", "report_q": "{n} spørger: ”{d}”", "report_cmd": "{n} siger: ”{d}”",
    "near": "nær", "far": "længere væk", "plural_w": "plural", "singular_w": "singular",
    # be, have got
    "be": "Til ”{subj}” hører ”{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Benægtende form af be: am not, isn’t, aren’t. {s}",
    "be_q": "I spørgsmål står formen af be først: {s}",
    "be_short": "Kortsvar med be: {s} Efter Yes bruges ingen kort form sidst (Yes, I am).",
    "have_got": "Med he, she og it hedder det has got, ellers have got: {s}",
    "have_got_neg": "Benægtende: hasn’t got (he, she, it), ellers haven’t got. {s}",
    "have_got_q": "Spørgsmål med have got: Has/Have først, got står efter subjektet. {s}",
    # plural
    "plural_s": "Oftest lægger man til -s: {sg} → {pl}.",
    "plural_es": "Efter s, x, ch, sh og o lægger man til -es: {sg} → {pl}.",
    "plural_ies": "Konsonant + y: y bliver -ies. {sg} → {pl}.",
    "plural_ves": "Nogle ord på -f eller -fe får -ves: {sg} → {pl}.",
    "plural_irr": "Uregelmæssigt flertal som man skal lære: {sg} → {pl}.",
    "plural_same": "Ental og flertal er lige: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "”an” står før en vokallyd: {s}.", "a_an_a": "”a” står før en konsonantlyd: {s}. Det er lyden som tælles, ikke bogstavet.",
    # ägande
    "poss_det": "Til ”{who}” hører ejestedordet ”{form}”.",
    "gen_sg": "Ejeform med ’s: {s}.", "gen_pl": "Ved flertal på -s skriver man kun apostrof: {s}.", "gen_irr": "Flertal uden -s får ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = ental, these/those = flertal; this/these = tæt på, that/those = længere væk)",
    # present simple
    "ps_3sg": "He, she, it – glem ikke s: {s}",
    "ps_base": "Med {subj} har verbet ikke noget -s: {s}",
    "ps_spell": "{w} → {form}. Efter s, x, ch, sh, o: -es. Konsonant + y: -ies.",
    "ps_neg": "Benægtende i present simple: doesn’t (he, she, it), ellers don’t + infinitiv. {s}",
    "ps_q": "Spørgsmål i present simple med Does (he, she, it) eller Do + infinitiv: {s}",
    "ps_short": "Kortsvar med do/does: {s}",
    "freq": "Hyppighedsadverbier står før hovedverbet: {s}",
    "freq_be": "Efter be (am, is, are) står hyppighedsadverbiet efter verbet: {s}",
    # can
    "can_fact": "{s}", "can_form": "Efter can kommer infinitiven uden to og uden -s: {s}",
    "can_q": "Spørgsmål med can: Can først, uden do: {s}", "can_short": "Kortsvar med can: {s}",
    # frågeord
    "wh_what": "What = hvad. {s}", "wh_where": "Where = hvor. {s}", "wh_when": "When = når. {s}", "wh_who": "Who = hvem. {s}",
    "wh_why": "Why = hvorfor. Svaret begynder ofte med Because. {s}", "wh_how": "How = hvordan. {s}", "wh_how_old": "How old = hvor gammel. {s}",
    "wh_how_many": "How many = hvor mange (tælleligt). {s}", "wh_how_much": "How much = hvor meget / hvad koster. {s}", "wh_whose": "Whose = hvem sin. {s}",
    "wh_which": "Which = hvilken (af flere). {s}", "wh_what_time": "What time = hvilket klokkeslæt. {s}", "wh_how_often": "How often = hvor ofte. {s}",
    "wh_how_long": "How long = hvor længe. {s}",
    # prepositioner
    "pt_at": "at med klokkeslæt og faste tidspunkter (at night, at the weekend): {s}",
    "pt_on": "on med dage og datoer: {s}", "pt_in": "in med måneder, år, årstider og deler af dagen: {s}",
    "pp_place": "Ordet som passer til stedet er ”{w}”.",
    # continuous
    "prog": "Present continuous: am/is/are + -ing for noget som foregår akkurat nu. {s}",
    "ing_spell": "{w} → {form}. Stum -e falder væk, -ie bliver -y, efter kort betonet vokal fordobles konsonanten.",
    "prog_q": "Spørgsmål: am/is/are før subjektet: {s}", "prog_neg": "Benægtende: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "”{sig}” viser at det sker nu → present continuous.",
    "sop_hab": "”{sig}” viser at det sker regelmæssig → present simple.",
    # dåtid
    "was_were": "Past simple af be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Regelmæssigt verbum: læg til -ed ({w} → {form}). {s}", "past_irr": "Uregelmæssigt verbum: {w} → {form}. {s}",
    "past_neg": "Benægtende i past simple: didn’t + infinitiv. {s}", "past_q": "Spørgsmål i past simple: Did + infinitiv. {s}",
    "past_prog": "Past continuous (was/were + -ing) for den længere handling som foregik: {s}",
    "when_while_when": "when indleder oftest den korte, pludselige handling: {s}",
    "when_while_while": "while indleder den længere handling som foregik: {s}",
    # some / any, much / many
    "sa_pos": "some i bekræftende sætninger: {s}", "sa_neg": "any i benægtende sætninger: {s}", "sa_q": "any i spørgsmål: {s}",
    "sa_offer": "some i tilbud og høflige spørgsmål: {s}",
    "mm_count": "”{w}” kan tælles → many.", "mm_unc": "”{w}” kan ikke tælles → much.",
    "mm_lot": "I bekræftende sætninger siger man oftest a lot of: a lot of {w}.",
    "fl_count": "”{w}” er tælleligt → (a) few. a few = nogle, few = få.", "fl_unc": "”{w}” er ikke tælleligt → (a) little. a little = lidt, little = lidt (næsten ingenting).",
    # komparation
    "comp_short": "Kort adjektiv: -er. {w} → {form}.", "comp_y": "Konsonant + y bliver -ier: {w} → {form}.",
    "comp_double": "Kort vokal + konsonant: fordobling konsonanten: {w} → {form}.", "comp_e": "Slutter på -e: kun -r: {w} → {form}.",
    "comp_long": "Langt adjektiv: more + adjektiv: {w} → {form}.", "comp_irr": "Uregelmæssig: {w} → {form}.",
    "sup_short": "Kort adjektiv: the …-est. {w} → {form}.", "sup_y": "Konsonant + y bliver -iest: {w} → {form}.",
    "sup_double": "Kort vokal + konsonant: fordobling konsonanten: {w} → {form}.", "sup_e": "Slutter på -e: kun -st: {w} → {form}.",
    "sup_long": "Langt adjektiv: the most + adjektiv: {w} → {form}.", "sup_irr": "Uregelmæssig: {w} → {form}.",
    "than": "Ved sammenligning hedder ”end” than (ikke then): {s}", "as_as": "”lige … som” hedder as … as: {s}",
    # framtid
    "going_to": "going to for planer: am/is/are going to + infinitiv. {s}",
    "going_sign": "Man ser allerede nu at det vil ske → going to.",
    "will_pred": "will for forudsigelser: {s}", "will_offer": "will for spontane tilbud: {s}",
    "will_spont": "will for beslutninger man tager der og da: {s}", "will_promise": "will for løfter: {s}", "will_fact": "will for fakta i fremtiden: {s}",
    "fut_arr": "Present continuous for bestemte planer i fremtiden: {s}",
    "fut_timetable": "Present simple for køreplaner og faste tider: {s}",
    # pronomen
    "obj_pron": "Her står objektsformen ”{form}” for ”{w}”.", "poss_pron": "”{form}” står alene (uden substantiv): It’s {det} {w} → It’s {form}.",
    "reflex": "Refleksivt pronomen: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + participium ({w} → {form}). {s}",
    "pp_irr": "Uregelmæssigt verbum: {w} – {p} – {form}.",
    "since": "since + tidspunkt (siden når?): since {w}. {s}", "for": "for + tidsperiode (hvor længe?): for {w}. {s}",
    "adv_ever": "ever = nogensinde (i spørgsmål): {s}", "adv_never": "never = aldrig: {s}", "adv_already": "already = allerede: {s}",
    "adv_yet_q": "yet = endnu / allerede (i spørgsmål, sidst i sætningen): {s}", "adv_yet_neg": "not … yet = ikke endnu: {s}", "adv_just": "just = netop: {s}",
    "pop_past": "”{sig}” angiver et afsluttet tidspunkt i fortiden → past simple.",
    "pop_perf": "”{sig}” er et signalord for present perfect.",
    "ppp": "Present perfect continuous for noget som har foregået frem til nu: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + participium) for det som havde sket før noget andet: {s}",
    # villkorsbisatser
    "if1_if": "If-sætning type 1: i if-sætningen står present simple (ikke will): {s}",
    "if1_main": "If-sætning type 1: i hovedsætningen står will + infinitiv: {s}",
    "if2_if": "If-sætning type 2: i if-sætningen står past simple: {s}", "if2_main": "If-sætning type 2: i hovedsætningen står would + infinitiv: {s}",
    "if3_if": "If-sætning type 3: i if-sætningen står past perfect (had + participium): {s}",
    "if3_main": "If-sætning type 3: i hovedsætningen står would have + participium: {s}",
    # adverb
    "adv_ly": "Adverbiet siger hvordan nogle gør noget: {w} → {form}.", "adv_irr": "Uregelmæssigt adverbium: {w} → {form}.",
    "aoa_link": "Efter be, look, feel, taste, smell står adjektiv: {s}",
    "aoa_verb": "Adverbiet beskriver et verbum: {s}", "aoa_noun": "Før et substantiv står adjektiv: {s}",
    # relativsatser
    "rel_person": "who for personer: {s}", "rel_thing": "which for ting og dyr: {s}", "rel_whose": "whose = hvis: {s}",
    "rel_place": "where for steder: {s}",
    "contact_ok": "Relativpronomenet er objekt her og kan udelades: {s}",
    "contact_no": "Relativpronomenet er subjekt her og kan ikke udelades: {s}",
    # modala verb
    "mod_mustnt": "mustn’t = skal ikke / må ikke lov til (forbud): {s}", "mod_donthave": "don’t have to = behøver ikke: {s}", "mod_must": "must = skal: {s}",
    "mod_can_perm": "Can/May I …? = Kan jeg få …? / Får jeg lov til …? {s}", "mod_neednt": "needn’t = behøver ikke: {s}",
    "mod_have_to": "have to/has to = skal: {s}", "mod_could": "could = kunne (fortid af can): {s}", "mod_had_to": "had to = måtte: {s}",
    "mod_should": "should = burde / bør (råd): {s}", "mod_shouldnt": "shouldn’t = burde ikke / bør ikke: {s}",
    "mod_be_able": "Erstatningsform for can i fremtiden: will be able to. {s}", "mod_be_able_past": "Erstatningsform for ”kunne, klarede”: was/were able to. {s}",
    "mod_cant": "can’t = kan ikke: {s}", "mod_not_allowed": "not be allowed to = ikke få lov til: {s}", "mod_be_allowed": "Erstatningsform for ”få lov til” i fremtiden: will be allowed to. {s}",
    # passiv
    "pass_pres": "Passiv i present simple: am/is/are + participium. {s}", "pass_past": "Passiv i past simple: was/were + participium. {s}",
    "pass_fut": "Passiv i fremtid: will be + participium. {s}", "pass_prog": "Passiv i present continuous: am/is/are being + participium. {s}",
    "pass_perf": "Passiv i present perfect: has/have been + participium. {s}", "pass_mod": "Passiv med modalt verbum: modalt verbum + be + participium. {s}",
    "pass_pastprog": "Passiv i past continuous: was/were being + participium. {s}", "pass_pastperf": "Passiv i past perfect: had been + participium. {s}",
    "pass_rule": "Objektet bliver subjekt, verbet står i samme tid (be + participium), og den som gør handlingen kommer efter by: {s}",
    # indirekt tal
    "rs_is_was": "Tidsforskydning: am/is → was. Byt pronomen. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Indirekte spørgsmål: ordstilling som i en påstand (subjekt før verbum), ja/nej-spørgsmål med if. {s}",
    "rs_cmd": "Indirekte opfordringer: told + person + to + infinitiv, forbud med not to. {s}",
    # gerund / infinitiv
    "gerund_verb": "Efter ”{w}” står gerundium (-ing): {s}", "inf_verb": "Efter ”{w}” står to + infinitiv: {s}",
    "gerund_prep": "Efter en præposition (her ”{w}”) står gerundium: {s}",
    # question tags
    "tag_pos": "Bekræftende sætning → benægtende question tag med samme hjælpeverber: {s}",
    "tag_neg": "Benægtende sætning → bekræftende question tag: {s}", "tag_special": "Undtagelse: {s}",
    # sambandsord
    "link_reason": "because = fordi: {s}", "link_contrast": "but = men: {s}", "link_although": "although/even though = selvom (+ sætning): {s}",
    "link_however": "However = alligevel, derimod (i begyndelsen af sætningen, med komma): {s}", "link_despite": "despite = på trods af (+ substantiv eller -ing): {s}",
    "link_result": "so = så / derfor: {s}", "link_or": "or = eller: {s}", "link_therefore": "Therefore = derfor: {s}",
    "link_whereas": "whereas = mens (kontrast): {s}", "link_so_that": "so that = så: {s}", "link_then": "Then = derefter: {s}",
    "link_moreover": "Moreover = desuden: {s}", "link_unless": "unless = med mindre: {s}",
    "word_order": "Ordstilling: subjekt – verbum – objekt – sted – tid: {s}",
    # artiklar
    "art_general": "I generelle påstande står ingen artikel: {s}", "art_general_pl": "Generel påstand i flertal uden artikel: {s}",
    "art_unique": "the for noget som det kun findes én af: {s}", "art_sport": "Før sportsgrene står ingen artikel: {s}",
    "art_instrument": "Før musikinstrumenter står the: {s}", "art_institution": "go to school, be in hospital – uden artikel: {s}",
    "art_specific": "the for noget bestemt som begge kender til: {s}", "art_job": "Før erhverv står a/an: {s}", "art_meal": "Før måltider står ingen artikel: {s}",
    "art_river": "Åer har the: {s}", "art_country": "De fleste lande står uden artikel: {s}", "art_country_the": "the med land som har States, Kingdom eller Republic: {s}",
    # tal, datum, tid, pengar
    "num": "{n} = {w}", "ord": "{n} = {w}. Undtagelse: first, second, third, fifth, ninth, twelfth.",
    "date": "Datoer siger man med ordenstal: {s}", "days_list": "Ugedagene: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Månederne: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Ugedage og måneder skrives med stort bogstav på engelsk: {w}.",
    "time_oclock": "Hel time: … o’clock.", "time_half": "OBS: half past three = halv fire (3.30).",
    "time_qtr": "quarter past = kvart over, quarter to = kvart i.", "time_5": "Frem til halv: … past, efter halv: … to.",
    "price": "Pris: {s}",
    # ordförråd
    "v_to_en": "Hvordan siger man ”{w}” på engelsk?", "v_to_l1": "Hvad betyder ”{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Hvilket ord passer ikke ind?", "v_odd_e": "”{w}” hører til emnet {g}, de andre til emnet {g2}.",
    "v_group": "Hvilket emne hører ”{w}” til?", "v_group_e": "{w} = {tr} (emnet {g})",
    "v_spell": "Hvordan staver man ”{tr}” rigtig på engelsk?", "v_spell_e": "Rigtig er ”{w}” ({tr}).",
    # läsa, dialoger, situationer
    "read": "Læs teksten og svar på spørgsmålet:", "rd_e": "I teksten står det: ”{s}”", "rd_true": "Kun denne sætning stemmer med teksten.",
    "rd_text": "Svaret står i teksten.",
    "dia": "Hvilket svar passer?", "dia_e": "Til ”{a}” passer: ”{b}”",
    "sit_q": "{s} Hvad siger du?", "sit_e": "Rigtig er: ”{s}” {why}",
    "sit_cola": "Du er på en café og vil have en cola.", "sit_late": "Du kommer for sent til timen.",
    "sit_way_station": "Du spørger en kvinde om vejen til stationen.", "sit_price": "Du vil vide hvad noget koster.",
    "sit_name": "Du vil vide hvad et nyt barn hedder.", "sit_repeat": "Du hørte det ikke og beder om at få høre det igen.",
    "sit_spell": "Du vil vide hvordan et ord staves.", "sit_help": "Du behøver hjælp og beder om det.",
    "sit_birthday": "Din ven fylder år i dag.", "sit_toilet": "Du leder efter toilettet.",
    "sit_open_window": "Det er varmt. Du vil spørge om du kan åbne vinduet.", "sit_understand": "Du forstår ikke et spørgsmål.",
    "sit_meet": "Du rammer nogle for første gang og hilser.", "sit_thanks": "Du takker hjertelig.",
    "sit_weather": "Du spørger hvordan vejret er i dag.", "sit_hungry": "Du siger at du er sulten.", "sit_cold_room": "Du siger at du fryser.",
    "sit_age": "Du siger at du er tretten år.", "sit_like_better": "Du siger at du hellere drikker te end kaffe.",
    "sit_look_forward": "Du skriver at du glæder dig til at træffe din penneven.", "sit_borrow": "Du vil låne cyklen til din ven.",
    "sit_since_years": "Du siger at du har boet her i tre år.", "sit_become": "Du siger at du vil blive dyrlæge.",
    "sit_get_present": "Du fortæller at du fik en cykel i fødselsdagsgave.", "sit_mobile": "Du vil låne mobilen til en ven en lille stund.",
    "sit_ticket": "Du køber en enkeltbillet til London.", "sit_menu": "I vil se menukortet på restauranten.",
    "sit_cheaper": "Noget i butikken er for dyrt. Du spørger efter noget billigere.", "sit_ill": "Du siger at du ikke har det godt.",
    "sit_agree": "Du siger at du er enig med nogle.", "sit_opinion": "Du siger at du synes ideen er super.",
    "sit_wait": "Du beder nogle høflig om at vente lidt.",
    "why_cola": "Med please bliver spørgsmålet høfligt.", "why_name": "”How are you called?” er oversat ord for ord fra dansk (Hvad hedder du?).",
    "why_price": "Hvad koster …? = How much is …? Ordstillingen ”How much costs …” er forkert.",
    "why_weather": "Det hedder What’s the weather like? (ikke How … lige).", "why_hungry": "På engelsk: I’m hungry.",
    "why_cold_room": "På engelsk: I’m cold (ikke ”I freeze”).", "why_age": "Alder siger man med be + years old: I’m thirteen (years old). ”I am thirteen years” er ikke rigtig.",
    "why_like_better": "prefer … to … = foretrække … foran ….", "why_look_forward": "Efter look forward to står -ing.",
    "why_borrow": "borrow = låne (af nogle), lend = låne ud (til nogle).", "why_since_years": "i tre år (frem til nu) = for + present perfect.",
    "why_become": "Før et erhverv står a/an: become a ved (på dansk uden artikel: blive dyrlæge).",
    "why_get_present": "Et afsluttet tidspunkt (din fødselsdag) → past simple: I got.",
    "why_mobile": "mobil = mobile (phone).", "why_menu": "menu = menu, ikke card.",
    "why_agree": "Det hedder I agree (uden am).", "why_opinion": "”jeg synes / efter min mening” = in my opinion.",
    "why_ill": "Det hedder I don’t feel well (uden me).", "why_thanks": "Thank you very much er den almindelige form.",
    "why_meet": "meet = træffe, meat = kød.", "why_understand": "Benægtende med don’t: I don’t understand.",
    "v_colour_q": "Hvilken farve er det?", "v_what_is": "Hvad hedder det på engelsk?", "v_weather_q": "Hvordan er vejret?", "v_pic_label": "bild",
}

THEME = {"colours": "farger", "school": "skolsaker", "animals": "djur", "family": "familj", "body": "kroppen", "food": "mad og drikke",
         "clothes": "tøj", "weather": "vejr", "seasons": "årstider", "house": "hemmet", "free_time": "fritid og sport",
         "town": "i byen", "transport": "fordon", "jobs": "yrken", "feelings": "følelser", "subjects": "skolefag",
         "routine": "dagens rutiner", "holidays": "ferie og rejser", "media": "medier og teknologi", "environment": "miljø",
         "health": "helse", "shopping": "handla", "verbs_basic": "aktiviteter", "adjectives": "egenskaper",
         "work": "arbejde og erhverv", "society": "samfund og politik", "technology": "videnskab og teknologi"}

SV = {
    # work
    "job application": "jobbansökan", "interview": "anställningsintervju", "CV": "cv", "salary": "månedsløn", "experience": "erfarenhet",
    "colleague": "kollega", "boss": "chef", "employee": "anställd", "part-time job": "deltidsjob / fritidsjob",
    "full-time job": "heltidsjobb", "skills": "färdigheter", "career": "karriär", "work experience": "praktik (arbejdsuge)",
    "training": "utbildning", "company": "selskap", "office": "kontor", "apply": "søge (job)", "earn": "tjene", "unemployed": "arbetslös",
    "qualifications": "meriter / behörighet",
    # society
    "government": "regering", "election": "val", "vote": "stemme", "law": "lag", "rights": "rettigheter", "poverty": "fattigdom",
    "equality": "jämlikhet", "democracy": "demokrati", "citizen": "medborgare", "volunteer": "frivillig",
    "charity": "välgörenhetsorganisation", "community": "gemenskap / lokalsamhälle", "protest": "protest", "opinion": "mening",
    "discrimination": "diskriminering", "tolerance": "tolerans", "freedom of speech": "yttrandefrihet", "politician": "politiker",
    # technology
    "invention": "uppfinning", "research": "forskning", "scientist": "forskare", "artificial intelligence": "kunstig intelligens (AI)",
    "robot": "robot", "data": "data / opgaver", "privacy": "integritet", "device": "apparat / enhed", "experiment": "experiment", "discovery": "oppdagelse",
    "software": "programvara", "network": "nettverk", "cyberbullying": "nettmobbing", "fake news": "falske nyheder", "online banking": "internetbank",
    "screen time": "skjermtid", "virtual reality": "virtuel virkelighed", "update": "uppdatering",
    # colours
    "red": "rød", "blue": "blå", "green": "grøn", "yellow": "gul", "orange": "orange", "purple": "lila", "pink": "rosa", "brown": "brun",
    "black": "svart", "white": "vit", "grey": "grå",
    # school
    "pen": "blyant (blæk)", "pencil": "blyertspenna", "rubber": "suddgummi", "ruler": "linjal", "book": "bok", "exercise book": "skrivhäfte",
    "schoolbag": "skolväska", "pencil case": "pennfodral", "desk": "skolbänk", "chair": "stol", "board": "tavla",
    "scissors": "sax", "glue": "lim", "sharpener": "blyantspisser", "classroom": "klassrum", "teacher": "lærer",
    "timetable": "schema", "felt tip": "tuschpenna", "calculator": "kalkulator", "dictionary": "ordbok",
    # animals
    "dog": "hund", "cat": "katt", "horse": "hest", "cow": "ko", "pig": "gris", "sheep": "får", "mouse": "mus",
    "rabbit": "kanin", "bird": "fugl", "fish": "fisk", "duck": "anka", "frog": "groda", "lion": "lejon", "tiger": "tiger",
    "elephant": "elefant", "monkey": "apa", "giraffe": "giraff", "snake": "orm", "bear": "bjørn", "guinea pig": "marsvin",
    "hamster": "hamster", "chicken": "höna", "bee": "bi", "butterfly": "sommerfugl", "squirrel": "ekorre", "owl": "uggla",
    # family
    "mother": "mamma", "father": "pappa", "sister": "syster", "brother": "bror", "grandmother": "mormor / farmor",
    "grandfather": "morfar / farfar", "aunt": "tante / faster", "uncle": "onkel / onkel", "cousin": "kusin", "parents": "foreldre",
    "son": "son", "daughter": "dotter", "baby": "bebis", "grandparents": "far- og morföräldrar", "twins": "tvillingar",
    # body
    "head": "huvud", "hair": "hår", "eye": "øje", "ear": "øre", "nose": "näsa", "mouth": "mun", "tooth": "tand",
    "arm": "arm", "hand": "hand", "finger": "finger", "leg": "ben", "foot": "fot", "knee": "knä", "back": "rygg",
    "stomach": "mage", "neck": "nacke / hals", "shoulder": "axel", "face": "ansikte", "toe": "tå",
    # food
    "bread": "brød", "butter": "smør", "cheese": "ost", "milk": "melk", "water": "vatten", "juice": "juice",
    "apple": "eple", "banana": "banan", "orange juice": "apelsinjuice", "egg": "egg", "potato": "potatis",
    "carrot": "morot", "tomato": "tomat", "rice": "ris", "cake": "kage / kage", "chocolate": "choklad", "ice cream": "glass",
    "sandwich": "smörgås", "soup": "soppa", "tea": "te", "sausage": "korv", "salad": "sallad", "strawberry": "jordgubbe",
    "honey": "honung", "jam": "sylt", "pasta": "pasta", "biscuit": "kex", "pear": "pære", "grapes": "vindruvor",
    "onion": "lök", "meat": "kød", "sweets": "godis",
    # clothes
    "T-shirt": "t-shirt", "jumper": "trøje", "trousers": "byxor", "jeans": "jeans", "skirt": "kjol", "dress": "klänning",
    "shoes": "skor", "socks": "strumpor", "jacket": "jacka", "coat": "kappa / rock", "hat": "hatt", "cap": "keps",
    "scarf": "halsduk", "gloves": "handskar", "boots": "stövlar / kängor", "shorts": "shorts", "shirt": "skjorta",
    "pyjamas": "pyjamas", "trainers": "gympaskor", "swimsuit": "baddräkt",
    # weather, seasons
    "sunny": "soligt", "rainy": "regnigt", "snowy": "snöigt", "windy": "blåsigt", "cloudy": "molnigt", "foggy": "dimmigt", "stormy": "stormigt",
    "hot": "varmt (hedt)", "cold": "kallt", "warm": "varmt", "rain": "regn", "snow": "sne", "wind": "vind", "cloud": "moln",
    "thunderstorm": "tordenvejr", "rainbow": "regnbue",
    "spring": "forår", "summer": "sommar", "autumn": "efterår", "winter": "vinter",
    # house
    "kitchen": "køkken", "bathroom": "badrum", "bedroom": "sovrum", "living room": "vardagsrum", "garden": "have",
    "hall": "hall", "stairs": "trappa", "window": "vindu", "door": "dør", "wall": "vegg", "floor": "golv", "roof": "tak",
    "garage": "garage", "bed": "seng", "sofa": "soffa", "table": "bord", "cupboard": "skap", "wardrobe": "garderob",
    "shelf": "hylla", "lamp": "lampa", "fridge": "køleskab", "cooker": "spis", "shower": "dusch", "bath": "badkar",
    "armchair": "fåtölj", "carpet": "matta",
    # free time
    "football": "fotboll", "tennis": "tennis", "swimming": "simning", "riding": "ridning", "reading": "lesing", "dancing": "dans",
    "painting": "målning", "cycling": "cykling", "skating": "skridskoåkning / rullskridskor", "chess": "schack", "guitar": "gitarr", "piano": "piano",
    "drums": "trummor", "basketball": "basket", "hockey": "hockey", "volleyball": "volleyboll", "judo": "judo", "climbing": "klättring",
    "gymnastics": "gymnastik", "skiing": "skidåkning",
    # town
    "station": "station", "bus stop": "busshållplats", "supermarket": "mataffär", "baker’s": "bageri", "library": "bibliotek",
    "museum": "museum", "hospital": "sjukhus", "police station": "polisstation", "post office": "postkontor", "cinema": "bio",
    "park": "park", "church": "kyrka", "swimming pool": "simhall", "café": "café", "bank": "bank", "sports centre": "sporthall",
    "shopping centre": "köpcentrum", "bridge": "bro", "street": "gata", "zoo": "djurpark", "town hall": "stadshus",
    "chemist’s": "apotek",
    # transport
    "car": "bil", "bus": "buss", "train": "tog", "bike": "cykel", "plane": "flygplan", "ship": "fartyg",
    "underground": "tunnelbana", "taxi": "taxi", "tram": "spårvagn", "motorbike": "motorcykel", "lorry": "lastbil", "boat": "båd",
    "helicopter": "helikopter", "scooter": "løbehjul / scooter",
    # jobs
    "doctor": "lege", "nurse": "sjuksköterska", "police officer": "polis",
    "firefighter": "brandman", "vet": "dyrlege", "farmer": "bonde",
    "cook": "kock", "baker": "bagare", "shop assistant": "butiksbiträde", "pilot": "pilot",
    "bus driver": "busschaufför", "mechanic": "mekaniker", "hairdresser": "frisör",
    "waiter": "tjener", "engineer": "ingenjör", "artist": "konstnär", "journalist": "journalist",
    "dentist": "tandläkare", "lawyer": "advokat",
    # feelings
    "happy": "glad", "sad": "ledsen", "angry": "arg", "tired": "træt", "hungry": "hungrig", "thirsty": "tørst", "bored": "som kæder sig",
    "excited": "förväntansfull / uppspelt", "scared": "redd", "nervous": "nervös", "proud": "stolt", "surprised": "förvånad", "worried": "orolig",
    "lonely": "ensam",
    # subjects
    "maths": "matte", "English": "engelska", "German": "tyska", "art": "bild", "music": "musik", "PE": "idræt og sundhed", "history": "historia",
    "geography": "geografi", "biology": "biologi", "chemistry": "kemi", "physics": "fysik", "French": "franska", "RE": "religion",
    "drama": "drama", "computing": "programmering / it",
    # routine
    "get up": "stige op", "get dressed": "klæd på sig", "have breakfast": "spise morgenmad", "go to school": "gå til skolen", "have lunch": "spise lunch",
    "do homework": "gøre lektier", "watch TV": "se på tv", "go to bed": "gå og lægge sig", "brush your teeth": "børste tænderne", "have a shower": "duscha",
    "tidy your room": "rydde op rummet", "feed the cat": "made katten", "walk the dog": "gå ud med hunden", "make your bed": "rede seng sengen",
    "have dinner": "spise middag",
    # holidays
    "beach": "strand", "sea": "hav", "mountain": "berg", "river": "flod / at", "lake": "sø", "forest": "skog", "island": "ö",
    "tent": "telt", "suitcase": "resväska", "passport": "pass", "ticket": "biljett", "map": "karta", "hotel": "hotell",
    "campsite": "camping", "sightseeing": "sightseeing", "souvenir": "souvenir", "sunglasses": "solglasögon", "postcard": "vykort",
    # media
    "smartphone": "smartphone / mobil", "laptop": "bærbar computer", "screen": "skjerm", "keyboard": "tangentbord", "app": "app", "website": "webbplats",
    "password": "passord", "message": "meddelande", "download": "laste ned", "charger": "laddare", "headphones": "hodetelefoner",
    "social media": "sociale medier", "selfie": "selfie", "printer": "skrivare", "search engine": "søgemaskine", "battery": "batteri",
    # environment
    "pollution": "forurensninger", "rubbish": "affald / affald", "recycling": "gjenvinning", "climate change": "klimaendringer", "energy": "energi",
    "waste": "affald / spild", "plastic": "plast", "solar power": "solenergi", "flood": "översvämning", "drought": "torka",
    "environment": "miljø", "protect": "skydda", "wind farm": "vindkraftspark", "greenhouse gas": "drivhusgass", "deforestation": "skogsskövling",
    "endangered species": "truet af udryddelse art", "public transport": "kollektivtrafik", "renewable energy": "vedvarende energi",
    # health
    "headache": "huvudvärk", "a cold": "en forkølelse", "fever": "feber", "cough": "hosta", "sore throat": "ondt i halsen",
    "medicine": "medicin", "appointment": "tid (hos lægen)", "injury": "skada", "stomach ache": "ondt i maven", "plaster": "plaster",
    "temperature": "temperatur / feber", "toothache": "tandvärk", "healthy": "rask / nyttig", "ill": "sjuk",
    # shopping
    "price": "pris", "cheap": "billig", "expensive": "dyr", "receipt": "kvitto", "size": "storlek", "try on": "prova",
    "change": "veksel", "sale": "rea", "cash": "kontanter", "credit card": "kreditkort", "customer": "kund",
    "changing room": "provrum", "discount": "rabatt", "pay": "betala", "queue": "kø",
    # verbs
    "run": "springa", "jump": "hoppa", "swim": "simma", "sing": "sjunga", "dance": "dansa", "read": "lese", "write": "skriva", "draw": "rita",
    "eat": "spise", "drink": "dricka", "sleep": "sova", "play": "legetøj / spille", "listen": "lyssna", "speak": "tala", "open": "åbne",
    "close": "lukke", "help": "hjelpe", "buy": "købe", "ride": "ride / rejse", "climb": "klättra",
    # adjectives
    "big": "stor", "small": "liten", "old": "gammal", "new": "ny", "young": "ung", "long": "lang", "short": "kort", "fast": "snabb", "slow": "langsom",
    "easy": "let (enkel)", "difficult": "vanskelig", "loud": "högljudd", "quiet": "tyst", "clean": "ren", "dirty": "smutsig",
    "full": "full", "empty": "tom", "heavy": "tung", "light": "let (vægt)", "strong": "stark", "weak": "svag", "friendly": "vennlig", "funny": "rolig",
    # pictures
    "flower": "blomma", "ball": "boll", "cup": "kopp", "star": "stjerne", "moon": "måne", "umbrella": "paraply", "tree": "tre",
    "house": "hus", "heart": "hjerte", "button": "knapp",
}

# falska vänner: (svenskt ord, rätt engelska, falsk vän, den falska vännens betydelse)
FALSE_FRIENDS = [
    ("eventuellt", "possibly", "eventually", "til sidst"), ("aktuell", "current", "actual", "virkelig, faktisk"), ("sensibel", "sensitive", "sensible", "fornuftig"),
    ("gift (äktenskap)", "married", "gift", "present"), ("chef", "boss", "chef", "kock"), ("semester", "holiday", "semester", "termin"),
    ("glass", "ice cream", "glass", "glas"), ("fabrik", "factory", "fabric", "tyg"), ("kind (ansigt)", "cheek", "kind", "snäll"),
    ("brav", "well-behaved", "brave", "modig"), ("rock (stykke tøj)", "coat", "rock", "sten, klippe"), ("novell", "short story", "novel", "roman"),
    ("prøve (i skolen)", "test", "prove", "bevisa"), ("biljon", "trillion", "billion", "miljard"), ("konkurrent", "competitor", "concurrent", "samtidig"),
    ("genial", "brilliant", "genial", "venlig, hyggelig"), 
    ("sympatisk", "nice / likeable", "sympathetic", "medkännande"), ("öm", "sore / tender", "um", "eh (tøven)"),
    ("blankett", "form", "blanket", "filt"), ("vaktmästare", "caretaker", "warden", "uppsyningsman"),
    ("behagelig (doven)", "lazy", "comfortable", "behagelig (dejlig)"), ("ordinär", "ordinary", "ordinal", "ordningstal"),
    ("dekoration", "decoration", "deck", "dekk"),
    ("hem", "home", "hem", "fåll"), ("handla", "go shopping", "handle", "hantera"), ("gymnasium", "upper secondary school", "gymnasium", "idrottshall"),
    ("tid", "time", "tide", "tidvatten"), ("rar", "sweet", "rare", "sjelden"), ("stol", "chair", "stool", "pall"), ("butik (butik)", "shop", "affair", "butik (kærlighed, hændelse)"),
    ("barn", "child", "barn", "lada"), ("brand", "fire", "brand", "varumärke"), ("vrist", "ankle", "wrist", "handled"),
    ("kostym", "suit", "costume", "maskeraddräkt"), ("sky (sovs)", "gravy", "sky", "himmel"), ("dam (vand)", "pond", "dam", "fördämning"),
    ("lav (gruppe)", "team", "lag", "fördröjning"), ("ful", "ugly", "full", "fuld, målt"), ("tillfälle", "occasion", "coincidence", "slump"), 
]
FALSE_FRIENDS = [r for r in FALSE_FRIENDS if r[0] not in ("öm", "ordinär", "dekoration", "tillfälle", "vaktmästare", "behagelig (doven)")]

# phrasal verbs: betydelse på svenska
PHRASAL_L1 = {
    "look after": "tag vare på", "give up": "give op", "find out": "finde ud af", "put on": "røre ved sig", "take off": "tag af sig",
    "turn on": "sætte på", "turn off": "slukke", "look up": "slå op (i en ordbog)", "get on with": "komme enige med",
    "run out of": "få slut på", "come across": "træffe finde", "set off": "give sig af", "pick up": "hente (nogle)",
    "look forward to": "se frem imod", "grow up": "vokse op", "break down": "gå i stykker (bil)", "fill in": "udfylde", "go on": "fortsette",
    "wake up": "vakna", "get up": "stige op", "sit down": "sætte sig", "call back": "ringe tilbage", "throw away": "kaste",
    "put off": "skubbe op", "carry on": "fortsette", "show off": "prale, vise op sig", "make up": "finde på", "check in": "checka in",
    "turn down": "sænke (lyden)", "look for": "lede efter",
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
    ("become", "I’d like to become a ved.", ["I’d like to become ved.", "I want become a ved.", "I will become ved."]),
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
    "phrasal_q": "Udfyld phrasal verbet ({de}):", "phrasal": "{w} = {de}. Partiklen ændrer betydningen: {s}",
    "wf_noun": "Hvilket substantiv hører sammen med ”{w}”?", "wf_adj": "Hvilket adjektiv hører sammen med ”{w}”?", "wf_opp": "Hvad er det modsatte af ”{w}”?",
    "wf_person": "Hvad hedder personen som hører sammen med ”{w}”?",
    "wf_e_noun": "{w} → {form}. Substantiv dannes ofte med -tion, -ment, -ness, -ity, -dom, -ship eller -hood.",
    "wf_e_adj": "{w} → {form}. Adjektiv dannes ofte med -grim, -ous, -able, -al eller -y.",
    "wf_e_opp": "{w} → {form}. Modsætninger dannes med un-, in-, im-, il-, ir-, dis- eller mis-; hvilket præfiks som passer, skal man lære.",
    "wf_e_person": "{w} → {form}. Personer dannes med -er, -or, -ist eller -ian.",
    "part_q": "Hvilken sætning med participium betyder det samme? ”{s}”",
    "part_pres": "Aktiv betydning (who is … / who …): præsens participium (-ing): {s}",
    "part_past": "Passiv betydning (which was … / which are …): perfektum participium (tredje form): {s}",
    "part_adv": "Ledsætningen bliver en -ing-form når begge dele har samme subjekt (benægtende: Not + -ing): {s}",
    "part_adv_perf": "Det som skete først (after he had …): Having + participium: {s}",
    "coll": "Fast ordforbindelse (kollokation) som man lærer som en helhed: {s}",
    "wish_now": "Ønske om nutiden: I wish + past simple (med be ofte were): {s}",
    "wish_past": "Fortrydelse over fortiden: I wish + past perfect (had + participium): {s}",
    "wish_would": "Irritation over det andet gør: I wish + would + infinitiv: {s}",
    "report_time": "Indirekte tale: {d}",
    "rs_time": "I indirekte tale ændres ofte tids- og stedsudtryk: {w} → {form}.",
    "formal_q": "Hvilken formulering passer i et formelt brev eller e-post?",
    "formal_greet": "Formel hilsen når man ikke ved navnet: {s}",
    "formal_close_ff": "Efter ”Dear Sir or Madam” slutter man med ”Yours faithfully”: {s}",
    "formal_close_s": "Efter ”Dear Mr/Ms …” (med navn) slutter man med ”Yours sincerely”: {s}",
    "formal_purpose": "Formålet med brevet angiver man høflig og i hele sætninger: {s}",
    "formal_end": "Typisk formel afslutning: {s}",
    "formal_request": "Høflig forespørgsel med would/could i stedet for en opfordring: {s}",
    "formal_decline": "Et høfligt nej med ”I am afraid …” og uden korte former: {s}",
    "formal_thanks": "Formel tak med henvisning til brevet: {s}",
    "formal_complain": "Saglig klage uden uhøflige ord: {s}",
    "formal_attach": "Formel henvisning til et bilag: {s}",
    "formal_apology": "Formel undskyldning med ”apologise”: {s}",
    "formal_offer": "Formelt tilbud om at svare på spørgsmål: {s}",
    "err_since_for": "since med et tidspunkt, for med en tidsperiode; ”i tre år (frem til nu)” → present perfect: {s}",
    "err_look_forward": "look forward to + -ing (to er en præposition her): {s}",
    "err_good_at": "good at = dygtig til: {s}", "err_past": "Med yesterday står past simple; efter did kommer infinitiven: {s}",
    "err_ps_neg": "he/she/it: doesn’t + infinitiv (uden -s): {s}", "err_there_are": "”det er” = there is/there are; people er flertal: {s}",
    "err_interested": "interested in = interesseret i (interesting = interessant): {s}", "err_discuss": "discuss står uden about: {s}",
    "err_age": "Alder: I’m 15 (years old) – years old hører sammen, ”I am 15 years” er ikke nok: {s}", "err_if1": "I if-sætningen står ikke will: {s}",
    "err_word_order": "Ordstilling: subjekt – verbum – objekt/sted – måde – tid; ingen omvendt ordstilling efter tidsudtryk: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "Ved sammenligning står than (ikke as eller then): {s}", "err_news": "news er ental på engelsk: {s}",
    "err_information": "information har ikke flertal og ingen artikel a: {s}", "err_advice": "advice har ikke flertal; ”et råd” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = være vandt til: {s}", "err_everybody": "everybody tager verbum i ental: {s}",
    "err_agree": "agree er et verbum, altså uden am: I agree with you: {s}", "err_make_let": "make/let + person + infinitiv uden to: {s}",
    "err_want_you": "want + person + to + infinitiv (ikke want that): {s}", "err_afraid": "afraid of = bange for: {s}",
    "err_depend": "depend on = afhænge af: {s}", "err_enjoy": "enjoy behøver et objekt; om sig selv: enjoy yourself: {s}",
    "err_any": "Engelsk har ingen dobbelt nægtelse: don’t … any: {s}", "err_lend": "lend = låne ud, borrow = låne (af nogle): {s}",
    "err_people": "people er flertal: people are: {s}", "err_job": "Før erhverv kræver engelsk a/an (dansk har ingen artikel): {s}",
    "err_since_when": "”siden når?” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (lytte til): {s}", "err_wait": "wait for (vente på): {s}",
    "err_say_tell": "tell + person; say uden person: {s}", "err_ago": "”for … siden” = … ago, uden for, med past simple: {s}",
    "err_hair": "hair er utælleligt (håret): {s}", "err_furniture": "furniture er utælleligt (møbler): {s}",
    "err_homework": "homework er utælleligt (lektier): {s}", "err_married": "”gift med” = married to: {s}",
    "err_arrive": "arrive at (et sted) / arrive in (en by, et land): {s}", "err_possessive": "Med kropsdele bruger engelsk ejestedord: {s}",
    "mperf_must": "must have + participium = skal have … (sikker gæt om fortiden): {s}",
    "mperf_cant": "can’t have + participium = kan ikke have … (umuligt): {s}",
    "mperf_might": "might/may have + participium = kan have … (måske): {s}",
    "mperf_should": "should have + participium = burde have … (kritik, fortrydelse): {s}",
    "mperf_shouldnt": "shouldn’t have + participium = burde ikke have …: {s}",
    "mperf_could": "could have + participium = kunne have … (mulighed som ikke blev brugt): {s}",
    "num_sum": "Regn på engelsk:", "num_sum_e": "{s} – på engelsk: {w}",
    "err_when_as": "For en periode i fortiden (”da jeg var …”) bruger man when: {s}",
})

T.update({
    "adv_choose": "Hvilken sætning er rigtig?",
    "rv_q": "Gengive med en passende rapporterende verbum: {d}",
    "pr_q": "Omdanner til passiv med rapporterende verbum: {d}",
    "inv": "Står en benægtende eller begrænsende ord (never, rarely, little, at no time, under no circumstances …) først i sætningen, bliver ordstillingen som i et spørgsmål (hjælpeverber før subjektet): {s}",
    "inv_only": "Efter Only then / Only when / Only by / Not until i begyndelsen får hovedsætningen samme ordstilling som et spørgsmål: {s}",
    "inv_notonly": "Not only først: hjælpeverber før subjektet, derefter but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect med omvendt ordstilling (knap … før): {s}",
    "inv_so": "So + adjektiv først: verbum før subjektet, derefter that: {s}",
    "inv_cond": "Formel betingelsessætning uden if: Had, Should eller Were først: {s}",
    "cleft_it": "Fremhævning med It is/was … that/who (cleft sentence): det led du vil fremhæve, står efter It is/was: {s}",
    "cleft_what": "Fremhævning med What/All …, derefter is/was: Det jeg behøver, er … = What I need is …: {s}",
    "mixed_pn": "Blandet betingelsessætning: betingelser i fortiden (if + past perfect), følge nu (would + infinitiv): {s}",
    "mixed_np": "Blandet betingelsessætning: varig betingelser nu (if + past simple), følge i fortiden (would have + participium): {s}",
    "unreal_time": "It’s (high/about) time + subjekt + past simple = det er høj tid at …: {s}",
    "unreal_rather": "I’d rather + anden person + past simple = jeg vil hellere at du …: {s}",
    "unreal_rather_self": "I’d rather + infinitiv (uden to) når det gælder et selv: {s}",
    "unreal_better": "had better (’d better) + infinitiv uden to = det er bedst at du …: {s}",
    "unreal_asif": "as if / as though + past simple (nu) eller past perfect (før) for noget som ikke passer: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple for en tænkt situation, derefter would: {s}",
    "fperf": "Future perfect (will have + participium): før et tidspunkt i fremtiden er noget klart, ofte med by: {s}",
    "fprog": "Future continuous (will be + -ing): ved et tidspunkt i fremtiden foregår noget: {s}",
    "rv_ing": "deny, admit, suggest + -ing-form: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + infinitiv: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + person + (not) to + infinitiv: {s}",
    "rv_prep": "Verb + preposition (apologise for, accuse of, congratulate on, insist on, dream of) + -ing-form: {s}",
    "rv_that": "complain, claim + that + tidsforskydning (past simple → past perfect): {s}",
    "pr_inf": "Personlig passiv med rapporterende verbum: subjekt + is said/believed/expected + to + infinitiv (samtidig eller senere): {s}",
    "pr_perf": "Hvis hændelsen skete før udtalen eller tanken: to have + participium (passiv: to have been + participium): {s}",
    "pr_prog": "For noget som foregår: to be + -ing: {s}",
    "pr_it": "Upersonlig passiv: It is said/thought/known that … (man siger at …): {s}",
    "dc_contrast": "Modsætning: however, on the other hand, whereas: {s}",
    "dc_add": "Tillæg: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Følge: as a result, therefore, so: {s}",
    "dc_cause": "Årsag: because, since + sætning; because of, due to + substantiv: {s}",
    "dc_concession": "Indrømmelse: although, even though + sætning; despite, in spite of + substantiv; nevertheless som sætningsadverbium: {s}",
    "dc_example": "Eksempel: for example, for instance, such as: {s}",
    "dc_conclusion": "Afslutning: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Formål: so that + sætning, in order to + infinitiv: {s}",
    "dc_condition": "Betingelser: unless (= if not), provided that: {s}",
})
THEME.update({"global": "globalisering og migration", "economy": "økonomi og finans"})
SV.update({
    "globalisation": "globalisering", "migration": "migration", "refugee": "flykting", "immigrant": "invandrare",
    "asylum": "asyl", "border": "grens", "citizenship": "medborgarskap", "human rights": "menneskelige rettigheder",
    "developing country": "utvecklingsland", "inequality": "ojämlikhet", "free trade": "frihandel", "multinational company": "multinationalt selskab",
    "cultural diversity": "kulturelt mangfoldighed", "identity": "identitet", "integration": "integration", "prejudice": "fordom",
    "minority": "minoritet", "emigrate": "emigrera", "native speaker": "modersmåls- brugere", "heritage": "kulturarv",
    "economy": "ekonomi", "inflation": "inflation", "unemployment": "arbejdsløshed", "tax": "skatt", "income": "inkomst",
    "profit": "vinst", "debt": "skuld", "loan": "lån", "interest rate": "rente", "budget": "budget",
    "consumer": "konsument", "supply and demand": "udbud og efterspørgsel", "market": "marknad", "investment": "investering",
    "shareholder": "aktieägare", "recession": "lågkonjunktur", "wage": "timeløn / løn", "economic growth": "økonomisk vækst",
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


import en_da_data as _D
_D.patch(globals())
