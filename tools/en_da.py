# -*- coding: utf-8 -*-
"""
Language pack: svenska (Sverige) for the English generators (en_core, en_vocab, en_read).
Instruktioner och förklaringar på svenska, du-tilltal, korta meningar. Citattecken ”…”.
Grammatiktermer som i svenska läromedel: present simple, present continuous, past simple, present perfect …
"""

T = {
    # instruktioner
    "fill": "Udfyld:", "fill_neg": "Udfyld nægtende form:", "fill_q": "Udfyld spørgsmålet:", "fill_fact": "Udfyld:",
    "fill_wh": "Hvilket spørgsmålsord har ikke?", "fill_plural": "Udfyld plural af ”{w}”:", "fill_tag": "Udfyld question tag:",
    "fill_article": "Udfyld artiklen:", "no_article": "ingen artikel",
    "which_right": "Hvilken sætning er rigtig?", "which_q": "Hvilket spørgsmål er rigtigt?", "which_order": "I hvilken sætning er ordstillingen rigtig?",
    "answer": "Hvilket svar passer?", "ff_to_en": "Hvordan siger man ”{w}” på engelsk?", "ff_to_l1": "Hvad betyder det engelske ord ”{w}”?",
    "ff_e": "”{w}” = {good}. Falsk ven: {false} betyder ”{l1f}”.", "ff_e2": "{w} = ”{l1f}”. Falsk ven: ”{l1}” hedder {good} på engelsk.",
    "which_word": "Hvilket ord passer til forklaringen?", "look": "Se på billedet:", "what_time": "Hvad er uret?",
    "plural": "Hvad er plural af ”{w}”?", "he_form": "Hvilken form har ”{w}” med he, she og it?",
    "ing_form": "Hvad er -ing-formen af ”{w}”?", "past_of": "Hvad er past simple af ”{w}”?",
    "pp_of": "Hvad er participium (tredje formen) af ”{w}”?", "comp_of": "Hvad er komparativ af ”{w}”?",
    "sup_of": "Hvad er superlativ af ”{w}”?", "a_an_q": "Hvilken form er rigtig?",
    "num_word": "Hvordan skriver man {n} på engelsk?", "word_num": "Hvilket tal er ”{w}”?", "ord_word": "Hvordan skriver man {n} med bogstaver?",
    "ord_short": "Hvordan forkorter man ”{w}”?", "say_date": "Hvordan siger man datoen {d} på engelsk?", "say_price": "Hvordan siger man {n}?",
    "day_after": "Hvilken dag kommer efter {w}?", "month_after": "Hvilken måned kommer efter {w}?", "month_n": "Hvad hedder måned nummer {n} på året?",
    "spell_right": "Hvilket ord er rigtigt stavet?", "to_passive": "Hvordan bliver sætningen i passiv form? ”{s}”",
    "report": "{n} siger: ”{d}”", "report_q": "{n} spørger: ”{d}”", "report_cmd": "{n} siger: ”{d}”",
    "near": "nær", "far": "længere væk", "plural_w": "plural", "singular_w": "singular",
    # be, have got
    "be": "Til ”{subj}” hører ”{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Nægtende form af be: am not, isn’t, aren’t. {s}",
    "be_q": "I spørgsmål står formen af be først: {s}",
    "be_short": "Kortsvar med be: {s} Etter Yes bruges ingen kortform sidst (Yes, I am).",
    "have_got": "Med he, she og it hedder det has got, ellers have got: {s}",
    "have_got_neg": "Nægtende: hasn’t got (he, she, it), ellers haven’t got. {s}",
    "have_got_q": "Spørgsmål med have got: Has/Have først, got står igen efter subjektet. {s}",
    # plural
    "plural_s": "Oftest lægger man til -s: {sg} → {pl}.",
    "plural_es": "Efter s, x, ch, sh og o lægger man til -svulm: {sg} → {pl}.",
    "plural_ies": "Konsonant + y: y bliver -ies. {sg} → {pl}.",
    "plural_ves": "Vise ord på-f eller-fe får -ves: {sg} → {pl}.",
    "plural_irr": "Uregelmessig plural som man skal lære sig: {sg} → {pl}.",
    "plural_same": "Singular og plural er ens: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "”an” står før en vokallyd: {s}.", "a_an_a": "”a” står før en konsonantlyd: {s}. Det er den lyd der tælles, ikke bogstavet.",
    # ägande
    "poss_det": "Til ”{who}” hører possessive pronomenet ”{form}”.",
    "gen_sg": "Ejeform med 's: {s}.", "gen_pl": "Ved plural på -s skriver man kun apostrof: {s}.", "gen_irr": "Plural uden -s får 's: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = singular, these/those = plural; this/these = nære, that/those = længere væk)",
    # present simple
    "ps_3sg": "He, she, it – glem ikke s: {s}",
    "ps_base": "Med {subj} har verbet intet -s: {s}",
    "ps_spell": "{w} → {form}. Efter s, x, ch, sh, o: -svulm. Konsonant + y: -ies.",
    "ps_neg": "Nektende i present simple: doesn’t (he, she, it), ellers don’t + grundform. {s}",
    "ps_q": "Spørgsmål i present simple med Does (he, she, it) eller Do + grundform: {s}",
    "ps_short": "Kortsvar med do/does: {s}",
    "freq": "Frekvensbiord står før hovedverbet: {s}",
    "freq_be": "Efter be (am, is, are) står frekvensbiordet efter verbet: {s}",
    # can
    "can_fact": "{s}", "can_form": "Efter can kommer grundformen uden to og uden -s: {s}",
    "can_q": "Spørgsmål med can: Can først, uden do: {s}", "can_short": "Kortsvar med can: {s}",
    # frågeord
    "wh_what": "What = hvad. {s}", "wh_where": "Where = var/hvor. {s}", "wh_when": "When = når. {s}", "wh_who": "Who = hvem. {s}",
    "wh_why": "Why = hvorfor. Svaret starter ofte med Because. {s}", "wh_how": "How = hvordan. {s}", "wh_how_old": "How old = hvor gammel. {s}",
    "wh_how_many": "How many = hvor mange (tellbart). {s}", "wh_how_much": "How much = hvor meget / hvad koste. {s}", "wh_whose": "Whose = vems. {s}",
    "wh_which": "Which = hvilken (af flere). {s}", "wh_what_time": "What time = hvilken tid. {s}", "wh_how_often": "How often = hvor ofte. {s}",
    "wh_how_long": "How long = hvor længe. {s}",
    # prepositioner
    "pt_at": "at med klokkeslæt og faste tidspunkt (at night, at the weekend): {s}",
    "pt_on": "on med dage og dato: {s}", "pt_in": "in med måneder, år, årstider og dele af dagen: {s}",
    "pp_place": "Ordet, der passer til pladsen er ”{w}”.",
    # continuous
    "prog": "Present continuous: am/is/are + -ing for noget som pågår netop nu. {s}",
    "ing_spell": "{w} → {form}. Stumt-e falder bort, -ie bliver -y, efter kort betonet vokal dobles konsonanten.",
    "prog_q": "Spørge: am/is/are før subjektet: {s}", "prog_neg": "Nægtende: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "”{sig}” viser, at der sker nu → present continuous.",
    "sop_hab": "”{sig}” viser, at der sker regelmæssigt → present simple.",
    # dåtid
    "was_were": "Past simple af be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Regelmæssigt verbum: kun lide til -ed ({w} → {form}). {s}", "past_irr": "Uregelmæssigt verbum: {w} → {form}. {s}",
    "past_neg": "Nektende i past simple: didn’t + grundform. {s}", "past_q": "Spørgsmål i past simple: Did + grundform. {s}",
    "past_prog": "Past continuous (was/were + -ing) for den længere handling, der pågik: {s}",
    "when_while_when": "when starter oftest den korte, pludselige handlingen: {s}",
    "when_while_while": "while starter den længere handling, der pågik: {s}",
    # some / any, much / many
    "sa_pos": "some i jakende sætninger: {s}", "sa_neg": "any i nægtende sætninger: {s}", "sa_q": "any i spørgsmål: {s}",
    "sa_offer": "some i tilbud og høflige spørgsmål: {s}",
    "mm_count": "”{w}” går, at regne → many.", "mm_unc": "”{w}” går ikke at regne → much.",
    "mm_lot": "I jakende sætninger siger man oftest a lot of: a lot of {w}.",
    "fl_count": "”{w}” er tellbart → (a) few. a few = nogen, few = få.", "fl_unc": "”{w}” er ikke tellbart → (a) little. a little = lidt, little = lidt (næsten intet).",
    # komparation
    "comp_short": "Kort adjektiv: -er. {w} → {form}.", "comp_y": "Konsonant + y bliver -ier: {w} → {form}.",
    "comp_double": "Kort vokal + konsonant: dubbelteckna konsonanten: {w} → {form}.", "comp_e": "Slutter på-e: kun -r: {w} → {form}.",
    "comp_long": "Langt adjektiv: more + adjektiv: {w} → {form}.", "comp_irr": "Uregelmæssigt: {w} → {form}.",
    "sup_short": "Kort adjektiv: the …-svulmet. {w} → {form}.", "sup_y": "Konsonant + y bliver -iest: {w} → {form}.",
    "sup_double": "Kort vokal + konsonant: dubbelteckna konsonanten: {w} → {form}.", "sup_e": "Slutter på-e: kun -st: {w} → {form}.",
    "sup_long": "Langt adjektiv: the most + adjektiv: {w} → {form}.", "sup_irr": "Uregelmæssigt: {w} → {form}.",
    "than": "Ved sammenligning hedder ”end” than (ikke then): {s}", "as_as": "”lige … som” hedder as … as: {s}",
    # framtid
    "going_to": "going to for planer: am/is/are going to + grundform. {s}",
    "going_sign": "Man ser allerede nu at der kommer at ske → going to.",
    "will_pred": "will for prognoser: {s}", "will_offer": "will for spontane tilbud: {s}",
    "will_spont": "will for vedtagelse, som man fatter netop da: {s}", "will_promise": "will for løfter: {s}", "will_fact": "will for fakta i fremtiden: {s}",
    "fut_arr": "Present continuous for bestemte planer i fremtiden: {s}",
    "fut_timetable": "Present simple for køreplaner og faste tider: {s}",
    # pronomen
    "obj_pron": "Her står objektformen ”{form}” for ”{w}”.", "poss_pron": "”{form}” står ensomt (uden navneord): It’s {det} {w} → It’s {form}.",
    "reflex": "Refleksivt pronomen: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + participium ({w} → {form}). {s}",
    "pp_irr": "Uregelmæssigt verbum: {w} – {p} – {form}.",
    "since": "since + tidspunkt (derefter når?): since {w}. {s}", "for": "for + tidsperiode (hvor længe?): for {w}. {s}",
    "adv_ever": "ever = nogensinde (i spørgsmål): {s}", "adv_never": "never = aldrig: {s}", "adv_already": "already = allerede: {s}",
    "adv_yet_q": "yet = end / endnu (i spørgsmål, sidst i sætningen): {s}", "adv_yet_neg": "not … yet = ikke end: {s}", "adv_just": "netop = præcis: {s}",
    "pop_past": "”{sig}” angiver et sluttet tidspunkt i det forløbne → past simple.",
    "pop_perf": "”{sig}” er et signalord for present perfect.",
    "ppp": "Present perfect continuous for noget som har pågået frem til nu: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + participium) for det som havde sket føder noget andet: {s}",
    # villkorsbisatser
    "if1_if": "If-sætning type 1: i if-sætningen står present simple (ikke will): {s}",
    "if1_main": "If-sætning type 1: i hovedsætningen står will + grundform: {s}",
    "if2_if": "If-sætning type 2: i if-sætningen står past simple: {s}", "if2_main": "If-sætning type 2: i hovedsætningen står would + grundform: {s}",
    "if3_if": "If-sætning type 3: i if-sætningen står past perfect (had + participium): {s}",
    "if3_main": "If-sætning type 3: i hovedsætningen står would have + participium: {s}",
    # adverb
    "adv_ly": "Biordet siger hvordan nogle gør noget: {w} → {form}.", "adv_irr": "Uregelmæssigt biord: {w} → {form}.",
    "aoa_link": "Efter be, look, feel, taste, smell står adjektiv: {s}",
    "aoa_verb": "Biordet beskriver et verbum: {s}", "aoa_noun": "Før et navneord står adjektiv: {s}",
    # relativsatser
    "rel_person": "who for personer: {s}", "rel_thing": "which for ting og dyr: {s}", "rel_whose": "whose = som: {s}",
    "rel_place": "where for pladser: {s}",
    "contact_ok": "Relativpronomenet er objekt her og kan udelades: {s}",
    "contact_no": "Relativpronomenet er subjekt her og kan ikke udelades: {s}",
    # modala verb
    "mod_mustnt": "mustn’t = får ikke (forbud): {s}", "mod_donthave": "don’t have to = behøver ikke: {s}", "mod_must": "must = skal: {s}",
    "mod_can_perm": "Can/May I …? = Får jeg …? {s}", "mod_neednt": "needn’t = behøver ikke: {s}",
    "mod_have_to": "have to/has to = skal: {s}", "mod_could": "could = kunne (datid af can): {s}", "mod_had_to": "had to = var tvungen, at: {s}",
    "mod_should": "should = burde (råd): {s}", "mod_shouldnt": "shouldn’t = burde ikke: {s}",
    "mod_be_able": "Erstatningsform for can i fremtiden: will be able to. {s}", "mod_be_able_past": "Erstatningsform for kunne ”, blive lykkes”: was/were able to. {s}",
    "mod_cant": "can’t = kan ikke: {s}", "mod_not_allowed": "not be allowed to = får ikke: {s}", "mod_be_allowed": "Erstatningsform for ”få” i fremtiden: will be allowed to. {s}",
    # passiv
    "pass_pres": "Passiv i present simple: am/is/are + participium. {s}", "pass_past": "Passiv i past simple: was/were + participium. {s}",
    "pass_fut": "Passiv i fremtid: will be + participium. {s}", "pass_prog": "Passiv i present continuous: am/is/are being + participium. {s}",
    "pass_perf": "Passiv i present perfect: has/have been + participium. {s}", "pass_mod": "Passiv med modalt verbum: modalt verbum + be + participium. {s}",
    "pass_pastprog": "Passiv i past continuous: was/were being + participium. {s}", "pass_pastperf": "Passiv i past perfect: had been + participium. {s}",
    "pass_rule": "Objektet bliver subjekt, verbet står i samme tid som be + participium, den som gør handlingen kommer efter by: {s}",
    # indirekt tal
    "rs_is_was": "Tidsændring: am/is → was. Byt pronomen. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Indirekte spørgsmål: ordstilling som i en påstand (subjekt før verbum), ja/nej-spørgsmål med if. {s}",
    "rs_cmd": "Indirekte opfordring: told + person + to + grundform, forbud med not to. {s}",
    # gerund / infinitiv
    "gerund_verb": "Efter ”{w}” står gerundium (-ing): {s}", "inf_verb": "Efter ”{w}” står to + grundeform: {s}",
    "gerund_prep": "Efter en præposition (her ”{w}”) står gerundium: {s}",
    # question tags
    "tag_pos": "Jakånd sætning → nægtende question tag med samme hjælpverbum: {s}",
    "tag_neg": "Nægtende sætning → jakende question tag: {s}", "tag_special": "Undtagelse: {s}",
    # sambandsord
    "link_reason": "because = fordi: {s}", "link_contrast": "but = men: {s}", "link_although": "although/even though = selvom/trods at (+ sætning): {s}",
    "link_however": "However = dog, derimod (i begyndelsen af sætningen, med kommaer): {s}", "link_despite": "despite = trods (+ navneord eller -ing): {s}",
    "link_result": "so = så / derfor: {s}", "link_or": "or = eller: {s}", "link_therefore": "Therefore = derfor: {s}",
    "link_whereas": "whereas = mens (kontrast): {s}", "link_so_that": "so that = så, at: {s}", "link_then": "Then = derefter: {s}",
    "link_moreover": "Moreover = desuden: {s}", "link_unless": "unless = om ikke: {s}",
    "word_order": "Ordstilling: subjekt – verbum – objekt – plads – tid: {s}",
    # artiklar
    "art_general": "I generelle påstande står ingen artikel: {s}", "art_general_pl": "Generel påstand i plural uden artikel: {s}",
    "art_unique": "the for noget som det kun findes en af: {s}", "art_sport": "Før sporte står ingen artikel: {s}",
    "art_instrument": "Før musikinstrument står the: {s}", "art_institution": "go to school, be in hospital – uden artikel: {s}",
    "art_specific": "the for noget bestemt som begge ved til: {s}", "art_job": "Før arbejder står a/an: {s}", "art_meal": "Før måltid står ingen artikel: {s}",
    "art_river": "Floder har the: {s}", "art_country": "De fleste lande står uden artikel: {s}", "art_country_the": "the med land, der har States, Kingdom eller Republic: {s}",
    # tal, datum, tid, pengar
    "num": "{n} = {w}", "ord": "{n} = {w}. Undtagelse: first, second, third, fifth, ninth, twelfth.",
    "date": "Dato siger man med ordenstal: {s}", "days_list": "Ugedagene: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Månederne: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Ugedage og måneder skrives med stort bogstav på engelsk: {w}.",
    "time_oclock": "Hel time: … o’clock.", "time_half": "Obs: half past three = halv firer (3.30).",
    "time_qtr": "quarter past = kvart over, quarter to = kvart i.", "time_5": "Frem til halv: … past, derefter: … to.",
    "price": "Pris: {s}",
    # ordförråd
    "v_to_en": "Hvordan siger man ”{w}” på engelsk?", "v_to_l1": "Hvad betyder ”{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Hvilket ord passer ikke in?", "v_odd_e": "”{w}” hører til temaet {g}, de andre til temaet {g2}.",
    "v_group": "Hvilket tema hører ”{w}” til?", "v_group_e": "{w} = {tr} (temaet {g})",
    "v_spell": "Hvordan staver man ”{tr}” rigtigt på engelsk?", "v_spell_e": "Rigtigt er ”{w}” ({tr}).",
    # läsa, dialoger, situationer
    "read": "Læs teksten og svare på spørgsmålet:", "rd_e": "I teksten står det: ”{s}”", "rd_true": "Kun denne sætning stemmer med teksten.",
    "rd_text": "Svaret står i teksten.",
    "dia": "Hvilket svar passer?", "dia_e": "Til ”{a}” passer: ”{b}”",
    "sit_q": "{s} Hvad siger du?", "sit_e": "Rigtigt er: ”{s}” {why}",
    "sit_cola": "Du er på en café og vil have en cola.", "sit_late": "Du kommer for sent til lektionen.",
    "sit_way_station": "Du spørger en kvinde om vejen til stationen.", "sit_price": "Du vil vide hvad noget koster.",
    "sit_name": "Du vil vide hvad et nyt barn hedder.", "sit_repeat": "Du hørte ikke og beder om at få høre det igen.",
    "sit_spell": "Du vil vide hvordan et ord staves.", "sit_help": "Du behøver hjælp og beder om det.",
    "sit_birthday": "Din ven har fødselsdag i dag.", "sit_toilet": "Du leder efter toilettet.",
    "sit_open_window": "Det er varmt. Du vil spørge om du får åbne vinduet.", "sit_understand": "Du forstår ikke et spørgsmål.",
    "sit_meet": "Du træffer nogen for første gangen og hilser.", "sit_thanks": "Du takker så meget.",
    "sit_weather": "Du spørger hvordan vejret er i dag.", "sit_hungry": "Du siger, at du er hungrig.", "sit_cold_room": "Du siger, at du fryser.",
    "sit_age": "Du siger, at du er tretten år.", "sit_like_better": "Du siger, at du heller drikker te end kaffe.",
    "sit_look_forward": "Du skriver, at du ser frem imod at træffe din brevven.", "sit_borrow": "Du vil låne din ven cykel.",
    "sit_since_years": "Du siger, at du har boet her i tre år.", "sit_become": "Du siger, at du vil blive veterinær.",
    "sit_get_present": "Du fortæller, at du fik en cykel i fødselsdagsgave.", "sit_mobile": "Du vil låne en ven mobil en stund.",
    "sit_ticket": "Du køber en enkelbiljett til London.", "sit_menu": "I vil se menuen på restauranten.",
    "sit_cheaper": "Nogen i butikken er for dyrt. Du spørger efter noget billigere.", "sit_ill": "Du siger, at du ikke går godt.",
    "sit_agree": "Du siger, at du holder med nogen.", "sit_opinion": "Du siger, at du tykker, at ideen er meget god.",
    "sit_wait": "Du beder nogen høfligt at vente en stund.",
    "why_cola": "Med please bliver spørgsmålet høfligt.", "why_name": "”How are you called?” er oversat ord for ord fra dansk (Hvad hedder du?).",
    "why_price": "Hvad koster …? = How much is …? Ordstillingen ”How much costs …” er fejl.",
    "why_weather": "Det hedder What’s the weather lige? (ikke How … lige).", "why_hungry": "På engelsk: I’m hungry.",
    "why_cold_room": "På engelsk: I’m cold (ikke ”I freeze”).", "why_age": "Alder siger man med be + years old: I’m thirteen (years old). ”I am thirteen years” rækker ikke.",
    "why_like_better": "prefer … to … = foredrag … foran ….", "why_look_forward": "Efter look forward to står -ing.",
    "why_borrow": "borrow = låne (af nogen), lend = låne ud (til nogen).", "why_since_years": "i tre år (frem til nu) = for + present perfect.",
    "why_become": "Før et arbejde står a/an: become a ved (på dansk uden artikel: bliv veterinær).",
    "why_get_present": "Et sluttet tidspunkt (din fødselsdag) → past simple: I got.",
    "why_mobile": "mobil = mobile (phone).", "why_menu": "menu = menu, ikke card.",
    "why_agree": "Det hedder I agree (uden am).", "why_opinion": "”jeg tykker / ifølge mig” = in my opinion.",
    "why_ill": "Det hedder I don’t feel well (uden me).", "why_thanks": "Thank you very much er den almindelige form.",
    "why_meet": "meet = træffe, meat = kød.", "why_understand": "Nægtende med don’t: I don’t understand.",
    "v_colour_q": "Hvilken farve er der?", "v_what_is": "Hvad hedder det på engelsk?", "v_weather_q": "Hvordan er vejret?", "v_pic_label": "bild",
}

THEME = {"colours": "farger", "school": "skolsaker", "animals": "djur", "family": "familj", "body": "kroppen", "food": "mad og drik",
         "clothes": "tøj", "weather": "vejr", "seasons": "årstider", "house": "hemmet", "free_time": "fritid og spurt",
         "town": "i byen", "transport": "fordon", "jobs": "yrken", "feelings": "følelser", "subjects": "skolefag",
         "routine": "dagens rutiner", "holidays": "ferie og rejser", "media": "medier og teknologi", "environment": "miljø",
         "health": "helse", "shopping": "handla", "verbs_basic": "aktiviteter", "adjectives": "egenskaper",
         "work": "arbejde og arbejde", "society": "samfund og politik", "technology": "videnskab og teknologi"}

SV = {
    # work
    "job application": "arbeidssøknad", "interview": "ansettelsesintervju", "CV": "cv", "salary": "månedsløn", "experience": "erfarenhet",
    "colleague": "kollega", "boss": "chef", "employee": "ansatt", "part-time job": "deltidsarbejde / extrajobb",
    "full-time job": "heltidsjobb", "skills": "teker", "career": "karriere", "work experience": "praksis (prao)",
    "training": "utbildning", "company": "selskap", "office": "kontor", "apply": "søge (arbejde)", "earn": "tjene", "unemployed": "arbejdsløs",
    "qualifications": "meriter / kompetence",
    # society
    "government": "regering", "election": "val", "vote": "røste", "law": "lag", "rights": "rettigheter", "poverty": "fattigdom",
    "equality": "likeverd", "democracy": "demokrati", "citizen": "medborgare", "volunteer": "frivillig",
    "charity": "veldedighetorganisasjon", "community": "fællesskab / lokalsamfund", "protest": "protest", "opinion": "mening",
    "discrimination": "diskriminering", "tolerance": "tolerans", "freedom of speech": "yttrandefrihet", "politician": "politiker",
    # technology
    "invention": "uppfinning", "research": "forskning", "scientist": "forskare", "artificial intelligence": "artificiell intelligens (AI)",
    "robot": "robot", "data": "data / opgaver", "privacy": "integritet", "device": "apparat / enhed", "experiment": "experiment", "discovery": "oppdaget",
    "software": "programvara", "network": "nettverk", "cyberbullying": "nettmobbing", "fake news": "falske nyheder", "online banking": "internetbank",
    "screen time": "skjermtid", "virtual reality": "virtuel realitet", "update": "uppdatering",
    # colours
    "red": "rød", "blue": "blå", "green": "grøn", "yellow": "gul", "orange": "orange", "purple": "lila", "pink": "rosa", "brown": "brun",
    "black": "svart", "white": "vit", "grey": "grå",
    # school
    "pen": "pen (blæk)", "pencil": "blyertspenna", "rubber": "suddgummi", "ruler": "linjal", "book": "bok", "exercise book": "skrivhäfte",
    "schoolbag": "skulleveske", "pencil case": "pennfodral", "desk": "skullesofa", "chair": "stol", "board": "tavla",
    "scissors": "sax", "glue": "lim", "sharpener": "blyantspisser", "classroom": "klassrum", "teacher": "lærer",
    "timetable": "schema", "felt tip": "tuschpenna", "calculator": "kalkulator", "dictionary": "ordbok",
    # animals
    "dog": "hund", "cat": "katt", "horse": "hest", "cow": "ko", "pig": "gris", "sheep": "får", "mouse": "mus",
    "rabbit": "kanin", "bird": "fugl", "fish": "fisk", "duck": "anka", "frog": "groda", "lion": "lejon", "tiger": "tiger",
    "elephant": "elefant", "monkey": "apa", "giraffe": "giraff", "snake": "orm", "bear": "bjørn", "guinea pig": "marsvin",
    "hamster": "hamster", "chicken": "høne", "bee": "bi", "butterfly": "sommerfugl", "squirrel": "ekorre", "owl": "uggla",
    # family
    "mother": "mamma", "father": "pappa", "sister": "syster", "brother": "bror", "grandmother": "mormor / farmor",
    "grandfather": "bedstefar / bedstefar", "aunt": "tante / faster", "uncle": "morbror / onkel", "cousin": "kusin", "parents": "foreldre",
    "son": "son", "daughter": "dotter", "baby": "bebis", "grandparents": "besteforeldre", "twins": "tvillingar",
    # body
    "head": "huvud", "hair": "hår", "eye": "øje", "ear": "øre", "nose": "nese", "mouth": "mun", "tooth": "tand",
    "arm": "arm", "hand": "hand", "finger": "finger", "leg": "ben", "foot": "fot", "knee": "kne", "back": "rygg",
    "stomach": "mage", "neck": "nakke / glattes", "shoulder": "axel", "face": "ansikte", "toe": "tå",
    # food
    "bread": "brød", "butter": "smør", "cheese": "ost", "milk": "melk", "water": "vatten", "juice": "juice",
    "apple": "eple", "banana": "banan", "orange juice": "apelsinjuice", "egg": "egg", "potato": "potatis",
    "carrot": "morot", "tomato": "tomat", "rice": "ris", "cake": "lagkage / kage", "chocolate": "choklad", "ice cream": "glass",
    "sandwich": "smørrebrød", "soup": "soppa", "tea": "te", "sausage": "korv", "salad": "sallad", "strawberry": "jordgubbe",
    "honey": "honung", "jam": "sylt", "pasta": "pasta", "biscuit": "kex", "pear": "pære", "grapes": "vindruvor",
    "onion": "løg", "meat": "kød", "sweets": "godis",
    # clothes
    "T-shirt": "t-shirt", "jumper": "trøje", "trousers": "byxor", "jeans": "jeans", "skirt": "kjol", "dress": "kjole",
    "shoes": "skor", "socks": "strumpor", "jacket": "jacka", "coat": "kappa / rock", "hat": "hatt", "cap": "keps",
    "scarf": "halsduk", "gloves": "handskar", "boots": "støvler / støvletter", "shorts": "shorts", "shirt": "skjorta",
    "pyjamas": "pyjamas", "trainers": "gympaskor", "swimsuit": "badtøj",
    # weather, seasons
    "sunny": "soligt", "rainy": "regnigt", "snowy": "snehvidt", "windy": "forblæst", "cloudy": "molnigt", "foggy": "dimmigt", "stormy": "stormigt",
    "hot": "varmt (hedt)", "cold": "kallt", "warm": "varmt", "rain": "regn", "snow": "sne", "wind": "vind", "cloud": "moln",
    "thunderstorm": "tordnevær", "rainbow": "regnbue",
    "spring": "forår", "summer": "sommar", "autumn": "efterår", "winter": "vinter",
    # house
    "kitchen": "køkken", "bathroom": "badrum", "bedroom": "sovrum", "living room": "vardagsrum", "garden": "hage",
    "hall": "hall", "stairs": "trappa", "window": "vindu", "door": "dør", "wall": "vegg", "floor": "golv", "roof": "tak",
    "garage": "garage", "bed": "seng", "sofa": "soffa", "table": "bord", "cupboard": "skap", "wardrobe": "garderob",
    "shelf": "hylla", "lamp": "lampa", "fridge": "køleskab", "cooker": "spis", "shower": "dusch", "bath": "badkar",
    "armchair": "lenestol", "carpet": "matta",
    # free time
    "football": "fotboll", "tennis": "tennis", "swimming": "simning", "riding": "ridning", "reading": "lesning", "dancing": "dans",
    "painting": "maleri", "cycling": "cykling", "skating": "skøjteløb / rulleskøjter", "chess": "schack", "guitar": "gitarr", "piano": "piano",
    "drums": "trummor", "basketball": "basket", "hockey": "hockey", "volleyball": "volleyboll", "judo": "judo", "climbing": "klyv",
    "gymnastics": "gymnastik", "skiing": "skisport",
    # town
    "station": "station", "bus stop": "busseholdeplass", "supermarket": "matbutikk", "baker’s": "bageri", "library": "bibliotek",
    "museum": "museum", "hospital": "sjukhus", "police station": "polisstation", "post office": "postkontor", "cinema": "bio",
    "park": "park", "church": "kyrka", "swimming pool": "simhall", "café": "café", "bank": "bank", "sports centre": "sporthall",
    "shopping centre": "købecenter", "bridge": "bro", "street": "gata", "zoo": "djurpark", "town hall": "stadshus",
    "chemist’s": "apotek",
    # transport
    "car": "bil", "bus": "buss", "train": "tog", "bike": "cykel", "plane": "flygplan", "ship": "fartyg",
    "underground": "tunnelbana", "taxi": "taxi", "tram": "trikk", "motorbike": "motorcykel", "lorry": "lastbil", "boat": "båd",
    "helicopter": "helikopter", "scooter": "løbehjul / scooter",
    # jobs
    "doctor": "lege", "nurse": "sykepleier", "police officer": "polis",
    "firefighter": "brandman", "vet": "veterinær", "farmer": "bonde",
    "cook": "kock", "baker": "bagare", "shop assistant": "butikkhjelp", "pilot": "pilot",
    "bus driver": "bussesjåfør", "mechanic": "mekaniker", "hairdresser": "frisør",
    "waiter": "servitør", "engineer": "ingeniør", "artist": "artist", "journalist": "journalist",
    "dentist": "tannlege", "lawyer": "advokat",
    # feelings
    "happy": "glad", "sad": "ledsen", "angry": "arg", "tired": "træt", "hungry": "hungrig", "thirsty": "tørst", "bored": "blasert",
    "excited": "spent / uppspelt", "scared": "redd", "nervous": "nervøs", "proud": "stolt", "surprised": "undret", "worried": "orolig",
    "lonely": "ensam",
    # subjects
    "maths": "matte", "English": "engelska", "German": "tyska", "art": "bild", "music": "musik", "PE": "idræt og sundhed", "history": "historia",
    "geography": "geografi", "biology": "biologi", "chemistry": "kemi", "physics": "fysik", "French": "franska", "RE": "religion",
    "drama": "drama", "computing": "programmering / dataviden",
    # routine
    "get up": "stige op", "get dressed": "påklæd sig", "have breakfast": "spise morgenmad", "go to school": "gå til skolen", "have lunch": "spise frokost",
    "do homework": "gøre opgaver", "watch TV": "se på tv", "go to bed": "gå og lægge sig", "brush your teeth": "børste tænderne", "have a shower": "duscha",
    "tidy your room": "dryssede rummet", "feed the cat": "mate katten", "walk the dog": "gå ud med hunden", "make your bed": "rede sengen",
    "have dinner": "spise middag",
    # holidays
    "beach": "strand", "sea": "hav", "mountain": "berg", "river": "flod / at", "lake": "sø", "forest": "skog", "island": "ö",
    "tent": "telt", "suitcase": "koffert", "passport": "pass", "ticket": "biljett", "map": "karta", "hotel": "hotell",
    "campsite": "camping", "sightseeing": "sightseeing", "souvenir": "souvenir", "sunglasses": "soleglasøyne", "postcard": "vykort",
    # media
    "smartphone": "smartphone / mobil", "laptop": "bærbar computer", "screen": "skjerm", "keyboard": "tangentbord", "app": "app", "website": "webbplats",
    "password": "passord", "message": "meddelande", "download": "downloade", "charger": "laddare", "headphones": "telefonrør",
    "social media": "sociale medier", "selfie": "selfie", "printer": "skrivare", "search engine": "søgemaskine", "battery": "batteri",
    # environment
    "pollution": "forurensinger", "rubbish": "skrab / rask", "recycling": "ombruk", "climate change": "klimaendringer", "energy": "energi",
    "waste": "rask / sløseri", "plastic": "plast", "solar power": "solenergi", "flood": "flom", "drought": "torka",
    "environment": "miljø", "protect": "skydda", "wind farm": "vindkraftspark", "greenhouse gas": "drivhusgass", "deforestation": "avskoging",
    "endangered species": "utrotningshotad art", "public transport": "kollektivtrafik", "renewable energy": "fornybar energi",
    # health
    "headache": "hovedverk", "a cold": "en forkølelse", "fever": "feber", "cough": "hosta", "sore throat": "ondt i halsen",
    "medicine": "medicin", "appointment": "tid (hos lægen)", "injury": "skada", "stomach ache": "ondt i maven", "plaster": "plaster",
    "temperature": "temperatur / feber", "toothache": "tannverk", "healthy": "rask / nyttigt", "ill": "sjuk",
    # shopping
    "price": "pris", "cheap": "billig", "expensive": "dyr", "receipt": "kvitto", "size": "storlek", "try on": "prova",
    "change": "veksel", "sale": "rea", "cash": "kontanter", "credit card": "kreditkort", "customer": "kund",
    "changing room": "provrum", "discount": "rabatt", "pay": "betala", "queue": "kø",
    # verbs
    "run": "springa", "jump": "hoppa", "swim": "simma", "sing": "sjunga", "dance": "dansa", "read": "lese", "write": "skriva", "draw": "rita",
    "eat": "spise", "drink": "dricka", "sleep": "sova", "play": "læge / spille", "listen": "lyssna", "speak": "tala", "open": "åbne",
    "close": "stenge", "help": "hjelpe", "buy": "købe", "ride": "ride / tage", "climb": "klatre",
    # adjectives
    "big": "stor", "small": "liten", "old": "gammal", "new": "ny", "young": "ung", "long": "lang", "short": "kort", "fast": "snabb", "slow": "langsom",
    "easy": "let (enkel)", "difficult": "vanskelig", "loud": "højlydt", "quiet": "tyst", "clean": "ren", "dirty": "smutsig",
    "full": "full", "empty": "tom", "heavy": "tung", "light": "let (vægt)", "strong": "stark", "weak": "svag", "friendly": "vennlig", "funny": "rolig",
    # pictures
    "flower": "blomma", "ball": "boll", "cup": "kopp", "star": "stjerne", "moon": "måne", "umbrella": "paraply", "tree": "tre",
    "house": "hus", "heart": "hjerte", "button": "knapp",
}

# falska vänner: (svenskt ord, rätt engelska, falsk vän, den falska vännens betydelse)
FALSE_FRIENDS = [
    ("eventuellt", "possibly", "eventually", "til slut"), ("aktuell", "current", "actual", "virkelig, faktisk"), ("sensibel", "sensitive", "sensible", "fornuftig"),
    ("gift (ægteskab)", "married", "gift", "present"), ("chef", "boss", "chef", "kock"), ("semester", "holiday", "semester", "termin"),
    ("glass", "ice cream", "glass", "glas"), ("fabrik", "factory", "fabric", "tyg"), ("kind (ansigt)", "cheek", "kind", "glatt"),
    ("brav", "well-behaved", "brave", "modig"), ("rock (tøj)", "coat", "rock", "sten, klippe"), ("novell", "short story", "novel", "roman"),
    ("prøve (i skolen)", "test", "prove", "bevisa"), ("biljon", "trillion", "billion", "miljard"), ("konkurrent", "competitor", "concurrent", "samtidig"),
    ("genial", "brilliant", "genial", "venligt, gemytligt"), 
    ("sympatisk", "nice / likeable", "sympathetic", "medviteånd"), ("sår", "sore / tender", "um", "eh (tvivl)"),
    ("blankett", "form", "blanket", "filt"), ("kelner", "caretaker", "warden", "uppsyningsman"),
    ("bekvem (lad)", "lazy", "comfortable", "bekvem (skøn)"), ("ordinær", "ordinary", "ordinal", "ordningstal"),
    ("dekoration", "decoration", "deck", "dekk"),
    ("hem", "home", "hem", "fåll"), ("handla", "go shopping", "handle", "hantera"), ("gymnasium", "upper secondary school", "gymnasium", "idrottshall"),
    ("tid", "time", "tide", "tidvatten"), ("rar", "sweet", "rare", "sjeldent"), ("stol", "chair", "stool", "pall"), ("butik (butik)", "shop", "affair", "butik (kærlighed, hændelse)"),
    ("barn", "child", "barn", "lada"), ("brand", "fire", "brand", "varemerke"), ("vrist", "ankle", "wrist", "handled"),
    ("kostym", "suit", "costume", "maskeradbunad"), ("sky (sås)", "gravy", "sky", "himmel"), ("dam (vand)", "pond", "dam", "demning"),
    ("lag (gruppe)", "team", "lag", "forsinkelse"), ("ful", "ugly", "full", "fuld, målt"), ("tidspunkt", "occasion", "coincidence", "slump"), 
]
FALSE_FRIENDS = [r for r in FALSE_FRIENDS if r[0] not in ("sår", "ordinær", "dekoration", "tidspunkt", "kelner", "bekvem (lad)")]

# phrasal verbs: betydelse på svenska
PHRASAL_L1 = {
    "look after": "tag hånd om", "give up": "giv op", "find out": "tag rede på", "put on": "tag på sig", "take off": "tag af sig",
    "turn on": "starte", "turn off": "slå af", "look up": "slå op (i en ordbog)", "get on with": "komme samstemmige med",
    "run out of": "få slut på", "come across": "komme finne", "set off": "giv sig af", "pick up": "hente (nogen)",
    "look forward to": "se frem imod", "grow up": "øgning op", "break down": "gå sønder (bil)", "fill in": "utfylle", "go on": "fortsette",
    "wake up": "vakna", "get up": "stige op", "sit down": "sætte sig", "call back": "ringe tilbage", "throw away": "kaste",
    "put off": "skubbe op", "carry on": "fortsette", "show off": "skryde, vise op sig", "make up": "finne på", "check in": "se in",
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
    ("become", "I’d lige to become a ved.", ["I’d lige to become ved.", "I want become a ved.", "I will become ved."]),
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
    "wf_noun": "Hvilket navneord hører sammen med ”{w}”?", "wf_adj": "Hvilket adjektiv hører sammen med ”{w}”?", "wf_opp": "Hvad er modsætningen til ”{w}”?",
    "wf_person": "Hvad hedder personen, der hører sammen med ”{w}”?",
    "wf_e_noun": "{w} → {form}. Navneord dannes ofte med -tion, -ment, -ness, -ity, -dom, -ship eller -hood.",
    "wf_e_adj": "{w} → {form}. Adjektiv dannes ofte med -ful, -ous, -able, -al eller -y.",
    "wf_e_opp": "{w} → {form}. Modsætning dannes med un-, in-, im-, il-, ir-, dis- eller mis-; hvilket præfiks, der passer skal man lære sig.",
    "wf_e_person": "{w} → {form}. Personer dannes med -er, -or, -ist eller -ian.",
    "part_q": "Hvilken sætning med participium betyder samme ting? ”{s}”",
    "part_pres": "Aktiv betydning (who is … / who …): præsens participium (-ing): {s}",
    "part_past": "Passiv betydning (which was … / which are …): perfekt participium (tredje formen): {s}",
    "part_adv": "Bisetningen bliver en -ing-form når begge dele har samme subjekt (nægtende: Not + -ing): {s}",
    "part_adv_perf": "Det som skete først (after he had …): Having + participium: {s}",
    "coll": "Fast ordforbindelse (kollokation) som man lærer sig som en helhed: {s}",
    "wish_now": "Ønske om nuet: I wish + past simple (med be ofte were): {s}",
    "wish_past": "Dufte over det forløbne: I wish + past perfect (had + participium): {s}",
    "wish_would": "Irritation over hvad nogen anden gør: I wish + would + grundform: {s}",
    "report_time": "Indirekte tale: {d}",
    "rs_time": "I indirekte tale ændres ofte tids- og pladsudtryk: {w} → {form}.",
    "formal_q": "Hvilken ordlyd passer i et formelt brev eller mail?",
    "formal_greet": "Formel hilsen, når man ikke ved navnet: {s}",
    "formal_close_ff": "Efter ”Dear Sir or Madam” slutter man med ”Yours faithfully”: {s}",
    "formal_close_s": "Efter ”Dear Mr/M's …” (med navn) slutter man med ”Yours sincerely”: {s}",
    "formal_purpose": "Formålet med brevet angiver man høfligt og i hele sætninger: {s}",
    "formal_end": "Typisk formel afslutning: {s}",
    "formal_request": "Høfligt krav med would/could i stedet for en opfordring: {s}",
    "formal_decline": "Høfligt nej med ”I am afraid …” og uden kortformer: {s}",
    "formal_thanks": "Formel tak med henvisning til brevet: {s}",
    "formal_complain": "Saglig klage uden grove ord: {s}",
    "formal_attach": "Formel henvisning til et appendiks: {s}",
    "formal_apology": "Formel undskyldning med ”apologise”: {s}",
    "formal_offer": "Formelt tilbud om at svare på spørgsmål: {s}",
    "err_since_for": "since med et tidspunkt, for med en tidsperiode; ”i tre år (frem til nu)” → present perfect: {s}",
    "err_look_forward": "look forward to + -ing (to er en præposition her): {s}",
    "err_good_at": "good at = godt på: {s}", "err_past": "Med yesterday står past simple; efter did kommer grundformen: {s}",
    "err_ps_neg": "he/she/it: doesn’t + grundform (uden -s): {s}", "err_there_are": "”det er” = there is/there are; people er plural: {s}",
    "err_interested": "interested in = interesseret af (interesting = interessant): {s}", "err_discuss": "discuss står uden about: {s}",
    "err_age": "Alder: I’m 15 (years old) – years old hører sammen, ”I am 15 years” rækker ikke: {s}", "err_if1": "I if-sætningen står ikke will: {s}",
    "err_word_order": "Ordstilling: subjekt – verbum – objekt/plads – måde – tid; ingen omvendt ordstilling efter tidsudtryk: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "Ved sammenligning står than (ikke as eller then): {s}", "err_news": "news er singular på engelsk: {s}",
    "err_information": "information har ingen plural og ingen artikel a: {s}", "err_advice": "advice har ingen plural; ”et råd” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = være van ved: {s}", "err_everybody": "everybody tager verb i singular: {s}",
    "err_agree": "agree er et verbum, altså uden am: I agree with you: {s}", "err_make_let": "make/let + person + grundform uden to: {s}",
    "err_want_you": "want + person + to + grundeform (ikke want that): {s}", "err_afraid": "afraid of = bange for: {s}",
    "err_depend": "depend on = bero på: {s}", "err_enjoy": "enjoy behøver et objekt; om sig selv: enjoy yourself: {s}",
    "err_any": "Engelsk har ingen dobbelt negation: don’t … any: {s}", "err_lend": "lend = låne ud, borrow = låne (af nogen): {s}",
    "err_people": "people er plural: people are: {s}", "err_job": "Før arbejder kræver engelsk a/an (dansk har ingen artikel): {s}",
    "err_since_when": "”derefter når?” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (lytte på): {s}", "err_wait": "wait for (vente på): {s}",
    "err_say_tell": "tell + person; say uden person: {s}", "err_ago": "”for… derefter” = … ago, uden for, med past simple: {s}",
    "err_hair": "hair er utellbart (håret): {s}", "err_furniture": "furniture er utellbart (møbler): {s}",
    "err_homework": "homework er utellbart (opgaver): {s}", "err_married": "”giftede med” = married to: {s}",
    "err_arrive": "arrive at (en plads) / arrive in (en by, et land): {s}", "err_possessive": "Med kropsdele bruger engelsk possessivt pronomen: {s}",
    "mperf_must": "must have + participium = skal have … (sikkert gæt om det forløbne): {s}",
    "mperf_cant": "can’t have + participium = kan ikke have … (umuligt): {s}",
    "mperf_might": "might/may have + participium = kan have … (måske): {s}",
    "mperf_should": "should have + participium = burde have … (kritik, anger): {s}",
    "mperf_shouldnt": "shouldn’t have + participium = burde ikke have …: {s}",
    "mperf_could": "could have + participium = kunne have … (anledning, som ikke blev brugt): {s}",
    "num_sum": "Udregn på engelsk:", "num_sum_e": "{s} – på engelsk: {w}",
    "err_when_as": "For en periode i det forløbne (”når jeg var …”) bruger man when: {s}",
})

T.update({
    "adv_choose": "Hvilken sætning er rigtig?",
    "rv_q": "Gengiv med et passende rapporterende verbum: {d}",
    "pr_q": "Gør om til passiv med rapporterende verbum: {d}",
    "inv": "Står et nægtende eller begrænsende ord (never, rarely, little, at no time, under no circumstances …) først i sætningen, får man spørgsmålsordstilling (hjælpverbum før subjektet): {s}",
    "inv_only": "Efter Only then / Only when / Only by / Not until i begyndelse får hovedsætningen spørgsmålsordstilling: {s}",
    "inv_notonly": "Not only først: hjælpverbum før subjektet, derefter but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect med omvendt ordstilling (knapt … før): {s}",
    "inv_so": "So + adjektiv først: verbum før subjektet, derefter that: {s}",
    "inv_cond": "Formelt betingelsessætning uden if: Had, Should eller Were først: {s}",
    "cleft_it": "Betoning med It is/was … that/who (cleft sentence): det betonede led står efter It is/was: {s}",
    "cleft_what": "Betoning med What/All …, derefter is/was: Det jeg behøver er … = What I need is …: {s}",
    "mixed_pn": "Blandede betingelsessætning: vilkår i det forløpte (if + past perfect), fulgt nu (would + grundform): {s}",
    "mixed_np": "Blandede betingelsessætning: bestående vilkår nu (if + past simple), fulgt i det forløpte (would have + participium): {s}",
    "unreal_time": "It’s (high/about) time + subjekt + past simple = det er høj tid, at …: {s}",
    "unreal_rather": "I’d rather + anden person + past simple = jeg skulle heller ville, at du …: {s}",
    "unreal_rather_self": "I’d rather + grundform (uden to) når der gælder en selv: {s}",
    "unreal_better": "had better (’d better) + grundform uden to = det er bedst, at du …: {s}",
    "unreal_asif": "as if / as though + past simple (nu) eller past perfect (før) for noget som ikke stemmer: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple for en tænkt situation, derefter would: {s}",
    "fperf": "Future perfect (will have + participium): før et tidspunkt i fremtiden er noget klart, ofte med by: {s}",
    "fprog": "Future continuous (will be + -ing): ved et tidspunkt i fremtiden pågår noget: {s}",
    "rv_ing": "deny, admit, suggest + -ing-form: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + grundform: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + person + (not) to + grundform: {s}",
    "rv_prep": "Verb + preposition (apologise for, accuse of, congratulate on, insist on, dream of) + -ing-form: {s}",
    "rv_that": "complain, claim + that + tidsendring (past simple → past perfect): {s}",
    "pr_inf": "Personligt passivum med rapporterende verbum: subjekt + is said/believed/expected + to + grundform (samtidigt eller senere): {s}",
    "pr_perf": "Om hændelsen skete før selve udtalelsen eller tænkningen: to have + participium (passivum: to have been + participium): {s}",
    "pr_prog": "For noget som pågår: to be + -ing: {s}",
    "pr_it": "Upersonligt passivum: It is said/thought/known that … (man siger, at …): {s}",
    "dc_contrast": "Modsætning: however, on the other hand, whereas: {s}",
    "dc_add": "Tillæg: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Fulgt: as a result, therefore, so: {s}",
    "dc_cause": "Årsag: because, since + sætning; because of, due to + navneord: {s}",
    "dc_concession": "Tilladelse: although, even though + sætning; despite, in spite of + navneord; nevertheless som stakkelbiord: {s}",
    "dc_example": "Eksempel: for example, for instance, such as: {s}",
    "dc_conclusion": "Afslutning: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Formål: so that + sætning, in order to + grundform: {s}",
    "dc_condition": "Vilkår: unless (= if not), provided that: {s}",
})
THEME.update({"global": "globalisering og migration", "economy": "økonomi og finans"})
SV.update({
    "globalisation": "globalisering", "migration": "migration", "refugee": "flykting", "immigrant": "invandrare",
    "asylum": "asyl", "border": "grens", "citizenship": "medborgarskap", "human rights": "menneskelige rettigheder",
    "developing country": "utvecklingsland", "inequality": "ulikhet", "free trade": "frihandel", "multinational company": "multinationalt selskab",
    "cultural diversity": "kulturel mangfoldighed", "identity": "identitet", "integration": "integration", "prejudice": "fordom",
    "minority": "minoritet", "emigrate": "emigrera", "native speaker": "indfødt taler", "heritage": "kulturarv",
    "economy": "ekonomi", "inflation": "inflation", "unemployment": "arbejdsløshed", "tax": "skatt", "income": "inkomst",
    "profit": "vinst", "debt": "skuld", "loan": "længe", "interest rate": "rente", "budget": "budget",
    "consumer": "konsument", "supply and demand": "udbud og efterspørgsel", "market": "marknad", "investment": "investering",
    "shareholder": "aktionær", "recession": "lågkonjunktur", "wage": "timeløn / løn", "economic growth": "økonomisk tilvekst",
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
