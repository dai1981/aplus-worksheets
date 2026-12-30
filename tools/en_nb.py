# -*- coding: utf-8 -*-
"""
Language pack: svenska (Sverige) for the English generators (en_core, en_vocab, en_read).
Instruktioner och förklaringar på svenska, du-tilltal, korta meningar. Citattecken ”…”.
Grammatiktermer som i svenska läromedel: present simple, present continuous, past simple, present perfect …
"""

T = {
    # instruktioner
    "fill": "Fyll inn:", "fill_neg": "Fyll inn nektende form:", "fill_q": "Fyll inn spørsmålet:", "fill_fact": "Fyll inn:",
    "fill_wh": "Hvilket spørreord mangler?", "fill_plural": "Fyll inn flertall av ”{w}”:", "fill_tag": "Fyll inn question tag:",
    "fill_article": "Fyll inn artikkelen:", "no_article": "ingen artikkel",
    "which_right": "Hvilken setning er riktig?", "which_q": "Hvilket spørsmål er riktig?", "which_order": "I hvilken setning er ordstillingen riktig?",
    "answer": "Hvilket svar passer?", "ff_to_en": "Hvordan sier man ”{w}” på engelsk?", "ff_to_l1": "Hva betyr det engelske ordet ”{w}”?",
    "ff_e": "”{w}” = {good}. Falsk venn: {false} betyr ”{l1f}”.", "ff_e2": "{w} = ”{l1f}”. Falsk venn: ”{l1}” heter {good} på engelsk.",
    "which_word": "Hvilket ord passer til forklaringen?", "look": "Se på bildet:", "what_time": "Hva er klokken?",
    "plural": "Hva er flertall av ”{w}”?", "he_form": "Hvilken form har ”{w}” med he, she og it?",
    "ing_form": "Hva er -ing-formen av ”{w}”?", "past_of": "Hva er past simple av ”{w}”?",
    "pp_of": "Hva er perfektum partisipp (tredje form) av ”{w}”?", "comp_of": "Hva er komparativ av ”{w}”?",
    "sup_of": "Hva er superlativ av ”{w}”?", "a_an_q": "Hvilken form er riktig?",
    "num_word": "Hvordan skriver man {n} på engelsk?", "word_num": "Hvilket tall er ”{w}”?", "ord_word": "Hvordan skriver man {n} med bokstaver?",
    "ord_short": "Hvordan forkorter man ”{w}”?", "say_date": "Hvordan sier man datoen {d} på engelsk?", "say_price": "Hvordan sier man {n}?",
    "day_after": "Hvilken dag kommer etter {w}?", "month_after": "Hvilken måned kommer etter {w}?", "month_n": "Hva heter måned nummer {n} på året?",
    "spell_right": "Hvilket ord er riktig stavet?", "to_passive": "Hvordan blir setningen i passiv form? ”{s}”",
    "report": "{n} sier: ”{d}”", "report_q": "{n} spør: ”{d}”", "report_cmd": "{n} sier: ”{d}”",
    "near": "nære", "far": "lengre bort", "plural_w": "plural", "singular_w": "singular",
    # be, have got
    "be": "Til ”{subj}” hører ”{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Nektende form av be: am not, isn’t, aren’t. {s}",
    "be_q": "I spørsmål står formen av be først: {s}",
    "be_short": "Kortsvar med be: {s} Etter Yes brukes ingen kortform sist (Yes, I am).",
    "have_got": "Med he, she og it heter det has got, ellers have got: {s}",
    "have_got_neg": "Nektende: hasn’t got (he, she, it), ellers haven’t got. {s}",
    "have_got_q": "Spørsmål med have got: Has/Have først, got står etter subjektet. {s}",
    # plural
    "plural_s": "Oftest legger man til -s: {sg} → {pl}.",
    "plural_es": "Etter s, x, ch, sh og o legger man til -es: {sg} → {pl}.",
    "plural_ies": "Konsonant + y: y blir -ies. {sg} → {pl}.",
    "plural_ves": "Noen ord på -f eller -fe får -ves: {sg} → {pl}.",
    "plural_irr": "Uregelmessig flertall som man må lære seg: {sg} → {pl}.",
    "plural_same": "Entall og flertall er like: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "”an” står før en vokallyd: {s}.", "a_an_a": "”a” står før en konsonantlyd: {s}. Det er lyden som telles, ikke bokstaven.",
    # ägande
    "poss_det": "Til ”{who}” hører eiendomspronomenet ”{form}”.",
    "gen_sg": "Eieform med ’s: {s}.", "gen_pl": "Ved flertall på -s skriver man bare apostrof: {s}.", "gen_irr": "Flertall uten -s får ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = entall, these/those = flertall; this/these = nær, that/those = lengre bort)",
    # present simple
    "ps_3sg": "He, she, it – glem ikke s: {s}",
    "ps_base": "Med {subj} har verbet ikke noe -s: {s}",
    "ps_spell": "{w} → {form}. Etter s, x, ch, sh, o: -es. Konsonant + y: -ies.",
    "ps_neg": "Nektende i present simple: doesn’t (he, she, it), ellers don’t + infinitiv. {s}",
    "ps_q": "Spørsmål i present simple med Does (he, she, it) eller Do + infinitiv: {s}",
    "ps_short": "Kortsvar med do/does: {s}",
    "freq": "Frekvensadverb står før hovedverbet: {s}",
    "freq_be": "Etter be (am, is, are) står frekvensadverbet etter verbet: {s}",
    # can
    "can_fact": "{s}", "can_form": "Etter can kommer infinitiven uten to og uten -s: {s}",
    "can_q": "Spørsmål med can: Can først, uten do: {s}", "can_short": "Kortsvar med can: {s}",
    # frågeord
    "wh_what": "What = hva. {s}", "wh_where": "Where = hvor. {s}", "wh_when": "When = når. {s}", "wh_who": "Who = hvem. {s}",
    "wh_why": "Why = hvorfor. Svaret begynner ofte med Because. {s}", "wh_how": "How = hvordan. {s}", "wh_how_old": "How old = hvor gammel. {s}",
    "wh_how_many": "How many = hvor mange (tellelig). {s}", "wh_how_much": "How much = hvor mye / hva koster. {s}", "wh_whose": "Whose = hvem sin. {s}",
    "wh_which": "Which = hvilken (av flere). {s}", "wh_what_time": "What time = hvilket klokkeslett. {s}", "wh_how_often": "How often = hvor ofte. {s}",
    "wh_how_long": "How long = hvor lenge. {s}",
    # prepositioner
    "pt_at": "at med klokkeslett og faste tidspunkter (at night, at the weekend): {s}",
    "pt_on": "on med dager og datoer: {s}", "pt_in": "in med måneder, år, årstider og deler av dagen: {s}",
    "pp_place": "Ordet som passer til stedet er ”{w}”.",
    # continuous
    "prog": "Present continuous: am/is/are + -ing for noe som pågår akkurat nå. {s}",
    "ing_spell": "{w} → {form}. Stum -e faller bort, -ie blir -y, etter kort trykksterk vokal dobles konsonanten.",
    "prog_q": "Spørsmål: am/is/are før subjektet: {s}", "prog_neg": "Nektende: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "”{sig}” viser at det skjer nå → present continuous.",
    "sop_hab": "”{sig}” viser at det skjer regelmessig → present simple.",
    # dåtid
    "was_were": "Past simple av be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Regelmessig verb: legg til -ed ({w} → {form}). {s}", "past_irr": "Uregelmessig verb: {w} → {form}. {s}",
    "past_neg": "Nektende i past simple: didn’t + infinitiv. {s}", "past_q": "Spørsmål i past simple: Did + infinitiv. {s}",
    "past_prog": "Past continuous (was/were + -ing) for den lengre handlingen som pågikk: {s}",
    "when_while_when": "when innleder oftest den korte, plutselige handlingen: {s}",
    "when_while_while": "while innleder den lengre handlingen som pågikk: {s}",
    # some / any, much / many
    "sa_pos": "some i bekreftende setninger: {s}", "sa_neg": "any i nektende setninger: {s}", "sa_q": "any i spørsmål: {s}",
    "sa_offer": "some i tilbud og høflige spørsmål: {s}",
    "mm_count": "”{w}” kan telles → many.", "mm_unc": "”{w}” kan ikke telles → much.",
    "mm_lot": "I bekreftende setninger sier man oftest a lot of: a lot of {w}.",
    "fl_count": "”{w}” er tellelig → (a) few. a few = noen, few = få.", "fl_unc": "”{w}” er ikke tellelig → (a) little. a little = litt, little = lite (nesten ingenting).",
    # komparation
    "comp_short": "Kort adjektiv: -er. {w} → {form}.", "comp_y": "Konsonant + y blir -ier: {w} → {form}.",
    "comp_double": "Kort vokal + konsonant: doble konsonanten: {w} → {form}.", "comp_e": "Slutter på -e: bare -r: {w} → {form}.",
    "comp_long": "Langt adjektiv: more + adjektiv: {w} → {form}.", "comp_irr": "Uregelmessig: {w} → {form}.",
    "sup_short": "Kort adjektiv: the …-est. {w} → {form}.", "sup_y": "Konsonant + y blir -iest: {w} → {form}.",
    "sup_double": "Kort vokal + konsonant: doble konsonanten: {w} → {form}.", "sup_e": "Slutter på -e: bare -st: {w} → {form}.",
    "sup_long": "Langt adjektiv: the most + adjektiv: {w} → {form}.", "sup_irr": "Uregelmessig: {w} → {form}.",
    "than": "Ved sammenligning heter ”enn” than (ikke then): {s}", "as_as": "”like … som” heter as … as: {s}",
    # framtid
    "going_to": "going to for planer: am/is/are going to + infinitiv. {s}",
    "going_sign": "Man ser allerede nå at det kommer til å skje → going to.",
    "will_pred": "will for forutsigelser: {s}", "will_offer": "will for spontane tilbud: {s}",
    "will_spont": "will for beslutninger man tar der og da: {s}", "will_promise": "will for løfter: {s}", "will_fact": "will for fakta i framtiden: {s}",
    "fut_arr": "Present continuous for bestemte planer i framtiden: {s}",
    "fut_timetable": "Present simple for rutetabeller og faste tider: {s}",
    # pronomen
    "obj_pron": "Her står objektsformen ”{form}” for ”{w}”.", "poss_pron": "”{form}” står alene (uten substantiv): It’s {det} {w} → It’s {form}.",
    "reflex": "Refleksivt pronomen: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + partisipp ({w} → {form}). {s}",
    "pp_irr": "Uregelmessig verb: {w} – {p} – {form}.",
    "since": "since + tidspunkt (siden når?): since {w}. {s}", "for": "for + tidsperiode (hvor lenge?): for {w}. {s}",
    "adv_ever": "ever = noensinne (i spørsmål): {s}", "adv_never": "never = aldri: {s}", "adv_already": "already = allerede: {s}",
    "adv_yet_q": "yet = ennå / allerede (i spørsmål, sist i setningen): {s}", "adv_yet_neg": "not … yet = ikke ennå: {s}", "adv_just": "just = nettopp: {s}",
    "pop_past": "”{sig}” angir et avsluttet tidspunkt i fortiden → past simple.",
    "pop_perf": "”{sig}” er et signalord for present perfect.",
    "ppp": "Present perfect continuous for noe som har pågått fram til nå: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + partisipp) for det som hadde skjedd før noe annet: {s}",
    # villkorsbisatser
    "if1_if": "If-setning type 1: i if-setningen står present simple (ikke will): {s}",
    "if1_main": "If-setning type 1: i hovedsetningen står will + infinitiv: {s}",
    "if2_if": "If-setning type 2: i if-setningen står past simple: {s}", "if2_main": "If-setning type 2: i hovedsetningen står would + infinitiv: {s}",
    "if3_if": "If-setning type 3: i if-setningen står past perfect (had + partisipp): {s}",
    "if3_main": "If-setning type 3: i hovedsetningen står would have + partisipp: {s}",
    # adverb
    "adv_ly": "Adverbet sier hvordan noen gjør noe: {w} → {form}.", "adv_irr": "Uregelmessig adverb: {w} → {form}.",
    "aoa_link": "Etter be, look, feel, taste, smell står adjektiv: {s}",
    "aoa_verb": "Adverbet beskriver et verb: {s}", "aoa_noun": "Før et substantiv står adjektiv: {s}",
    # relativsatser
    "rel_person": "who for personer: {s}", "rel_thing": "which for ting og dyr: {s}", "rel_whose": "whose = hvis: {s}",
    "rel_place": "where for steder: {s}",
    "contact_ok": "Relativpronomenet er objekt her og kan utelates: {s}",
    "contact_no": "Relativpronomenet er subjekt her og kan ikke utelates: {s}",
    # modala verb
    "mod_mustnt": "mustn’t = må ikke / får ikke lov til (forbud): {s}", "mod_donthave": "don’t have to = trenger ikke: {s}", "mod_must": "must = må: {s}",
    "mod_can_perm": "Can/May I …? = Kan jeg få …? / Får jeg lov til …? {s}", "mod_neednt": "needn’t = trenger ikke: {s}",
    "mod_have_to": "have to/has to = må: {s}", "mod_could": "could = kunne (fortid av can): {s}", "mod_had_to": "had to = måtte: {s}",
    "mod_should": "should = burde / bør (råd): {s}", "mod_shouldnt": "shouldn’t = burde ikke / bør ikke: {s}",
    "mod_be_able": "Erstatningsform for can i framtiden: will be able to. {s}", "mod_be_able_past": "Erstatningsform for ”kunne, klarte”: was/were able to. {s}",
    "mod_cant": "can’t = kan ikke: {s}", "mod_not_allowed": "not be allowed to = ikke få lov til: {s}", "mod_be_allowed": "Erstatningsform for ”få lov til” i framtiden: will be allowed to. {s}",
    # passiv
    "pass_pres": "Passiv i present simple: am/is/are + partisipp. {s}", "pass_past": "Passiv i past simple: was/were + partisipp. {s}",
    "pass_fut": "Passiv i framtid: will be + partisipp. {s}", "pass_prog": "Passiv i present continuous: am/is/are being + partisipp. {s}",
    "pass_perf": "Passiv i present perfect: has/have been + partisipp. {s}", "pass_mod": "Passiv med modalt verb: modalt verb + be + partisipp. {s}",
    "pass_pastprog": "Passiv i past continuous: was/were being + partisipp. {s}", "pass_pastperf": "Passiv i past perfect: had been + partisipp. {s}",
    "pass_rule": "Objektet blir subjekt, verbet står i samme tid (be + partisipp), og den som gjør handlingen kommer etter by: {s}",
    # indirekt tal
    "rs_is_was": "Tidsforskyvning: am/is → was. Bytt pronomen. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Indirekte spørsmål: ordstilling som i en påstand (subjekt før verb), ja/nei-spørsmål med if. {s}",
    "rs_cmd": "Indirekte oppfordringer: told + person + to + infinitiv, forbud med not to. {s}",
    # gerund / infinitiv
    "gerund_verb": "Etter ”{w}” står gerundium (-ing): {s}", "inf_verb": "Etter ”{w}” står to + infinitiv: {s}",
    "gerund_prep": "Etter en preposisjon (her ”{w}”) står gerundium: {s}",
    # question tags
    "tag_pos": "Bekreftende setning → nektende question tag med samme hjelpeverb: {s}",
    "tag_neg": "Nektende setning → bekreftende question tag: {s}", "tag_special": "Unntak: {s}",
    # sambandsord
    "link_reason": "because = fordi: {s}", "link_contrast": "but = men: {s}", "link_although": "although/even though = selv om (+ setning): {s}",
    "link_however": "However = likevel, derimot (i begynnelsen av setningen, med komma): {s}", "link_despite": "despite = til tross for (+ substantiv eller -ing): {s}",
    "link_result": "so = så / derfor: {s}", "link_or": "or = eller: {s}", "link_therefore": "Therefore = derfor: {s}",
    "link_whereas": "whereas = mens (kontrast): {s}", "link_so_that": "so that = slik at: {s}", "link_then": "Then = deretter: {s}",
    "link_moreover": "Moreover = dessuten: {s}", "link_unless": "unless = med mindre: {s}",
    "word_order": "Ordstilling: subjekt – verb – objekt – sted – tid: {s}",
    # artiklar
    "art_general": "I generelle påstander står ingen artikkel: {s}", "art_general_pl": "Generell påstand i flertall uten artikkel: {s}",
    "art_unique": "the for noe som det bare finnes én av: {s}", "art_sport": "Før sporter står ingen artikkel: {s}",
    "art_instrument": "Før musikkinstrumenter står the: {s}", "art_institution": "go to school, be in hospital – uten artikkel: {s}",
    "art_specific": "the for noe bestemt som begge kjenner til: {s}", "art_job": "Før yrker står a/an: {s}", "art_meal": "Før måltider står ingen artikkel: {s}",
    "art_river": "Elver har the: {s}", "art_country": "De fleste land står uten artikkel: {s}", "art_country_the": "the med land som har States, Kingdom eller Republic: {s}",
    # tal, datum, tid, pengar
    "num": "{n} = {w}", "ord": "{n} = {w}. Unntak: first, second, third, fifth, ninth, twelfth.",
    "date": "Datoer sier man med ordenstall: {s}", "days_list": "Ukedagene: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Månedene: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Ukedager og måneder skrives med stor bokstav på engelsk: {w}.",
    "time_oclock": "Hel time: … o’clock.", "time_half": "Obs: half past three = halv fire (3.30).",
    "time_qtr": "quarter past = kvart over, quarter to = kvart på.", "time_5": "Fram til halv: … past, etter halv: … to.",
    "price": "Pris: {s}",
    # ordförråd
    "v_to_en": "Hvordan sier man ”{w}” på engelsk?", "v_to_l1": "Hva betyr ”{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Hvilket ord passer ikke inn?", "v_odd_e": "”{w}” hører til temaet {g}, de andre til temaet {g2}.",
    "v_group": "Hvilket tema hører ”{w}” til?", "v_group_e": "{w} = {tr} (temaet {g})",
    "v_spell": "Hvordan staver man ”{tr}” riktig på engelsk?", "v_spell_e": "Riktig er ”{w}” ({tr}).",
    # läsa, dialoger, situationer
    "read": "Les teksten og svar på spørsmålet:", "rd_e": "I teksten står det: ”{s}”", "rd_true": "Bare denne setningen stemmer med teksten.",
    "rd_text": "Svaret står i teksten.",
    "dia": "Hvilket svar passer?", "dia_e": "Til ”{a}” passer: ”{b}”",
    "sit_q": "{s} Hva sier du?", "sit_e": "Riktig er: ”{s}” {why}",
    "sit_cola": "Du er på en kafé og vil ha en cola.", "sit_late": "Du kommer for sent til timen.",
    "sit_way_station": "Du spør en kvinne om veien til stasjonen.", "sit_price": "Du vil vite hva noe koster.",
    "sit_name": "Du vil vite hva et nytt barn heter.", "sit_repeat": "Du hørte det ikke og ber om å få høre det igjen.",
    "sit_spell": "Du vil vite hvordan et ord staves.", "sit_help": "Du trenger hjelp og ber om det.",
    "sit_birthday": "Vennen din fyller år i dag.", "sit_toilet": "Du leter etter toalettet.",
    "sit_open_window": "Det er varmt. Du vil spørre om du kan åpne vinduet.", "sit_understand": "Du forstår ikke et spørsmål.",
    "sit_meet": "Du treffer noen for første gang og hilser.", "sit_thanks": "Du takker hjertelig.",
    "sit_weather": "Du spør hvordan været er i dag.", "sit_hungry": "Du sier at du er sulten.", "sit_cold_room": "Du sier at du fryser.",
    "sit_age": "Du sier at du er tretten år.", "sit_like_better": "Du sier at du heller drikker te enn kaffe.",
    "sit_look_forward": "Du skriver at du gleder deg til å treffe brevvennen din.", "sit_borrow": "Du vil låne sykkelen til vennen din.",
    "sit_since_years": "Du sier at du har bodd her i tre år.", "sit_become": "Du sier at du vil bli dyrlege.",
    "sit_get_present": "Du forteller at du fikk en sykkel i bursdagsgave.", "sit_mobile": "Du vil låne mobilen til en venn en liten stund.",
    "sit_ticket": "Du kjøper en enveisbillett til London.", "sit_menu": "Dere vil se menyen på restauranten.",
    "sit_cheaper": "Noe i butikken er for dyrt. Du spør etter noe billigere.", "sit_ill": "Du sier at du ikke har det bra.",
    "sit_agree": "Du sier at du er enig med noen.", "sit_opinion": "Du sier at du synes ideen er kjempebra.",
    "sit_wait": "Du ber noen høflig om å vente litt.",
    "why_cola": "Med please blir spørsmålet høflig.", "why_name": "”How are you called?” er oversatt ord for ord fra norsk (Hva heter du?).",
    "why_price": "Hva koster …? = How much is …? Ordstillingen ”How much costs …” er feil.",
    "why_weather": "Det heter What’s the weather like? (ikke How … like).", "why_hungry": "På engelsk: I’m hungry.",
    "why_cold_room": "På engelsk: I’m cold (ikke ”I freeze”).", "why_age": "Alder sier man med be + years old: I’m thirteen (years old). ”I am thirteen years” er ikke riktig.",
    "why_like_better": "prefer … to … = foretrekke … framfor ….", "why_look_forward": "Etter look forward to står -ing.",
    "why_borrow": "borrow = låne (av noen), lend = låne ut (til noen).", "why_since_years": "i tre år (fram til nå) = for + present perfect.",
    "why_become": "Før et yrke står a/an: become a vet (på norsk uten artikkel: bli dyrlege).",
    "why_get_present": "Et avsluttet tidspunkt (bursdagen din) → past simple: I got.",
    "why_mobile": "mobil = mobile (phone).", "why_menu": "meny = menu, ikke card.",
    "why_agree": "Det heter I agree (uten am).", "why_opinion": "”jeg synes / etter min mening” = in my opinion.",
    "why_ill": "Det heter I don’t feel well (uten me).", "why_thanks": "Thank you very much er den vanlige formen.",
    "why_meet": "meet = treffe, meat = kjøtt.", "why_understand": "Nektende med don’t: I don’t understand.",
    "v_colour_q": "Hvilken farge er det?", "v_what_is": "Hva heter det på engelsk?", "v_weather_q": "Hvordan er været?", "v_pic_label": "bild",
}

THEME = {"colours": "farger", "school": "skolsaker", "animals": "djur", "family": "familj", "body": "kroppen", "food": "mat og drikke",
         "clothes": "klær", "weather": "vær", "seasons": "årstider", "house": "hemmet", "free_time": "fritid og sport",
         "town": "i byen", "transport": "fordon", "jobs": "yrken", "feelings": "følelser", "subjects": "skolefag",
         "routine": "dagens rutiner", "holidays": "ferie og reiser", "media": "medier og teknologi", "environment": "miljø",
         "health": "helse", "shopping": "handla", "verbs_basic": "aktiviteter", "adjectives": "egenskaper",
         "work": "arbeid og yrke", "society": "samfunn og politikk", "technology": "vitenskap og teknologi"}

SV = {
    # work
    "job application": "jobbansökan", "interview": "anställningsintervju", "CV": "cv", "salary": "månedslønn", "experience": "erfarenhet",
    "colleague": "kollega", "boss": "chef", "employee": "anställd", "part-time job": "deltidsjobb / extrajobb",
    "full-time job": "heltidsjobb", "skills": "färdigheter", "career": "karriär", "work experience": "praktik (arbeidsuke)",
    "training": "utbildning", "company": "selskap", "office": "kontor", "apply": "søke (jobb)", "earn": "tjene", "unemployed": "arbetslös",
    "qualifications": "meriter / behörighet",
    # society
    "government": "regering", "election": "val", "vote": "stemme", "law": "lag", "rights": "rettigheter", "poverty": "fattigdom",
    "equality": "jämlikhet", "democracy": "demokrati", "citizen": "medborgare", "volunteer": "frivillig",
    "charity": "välgörenhetsorganisation", "community": "gemenskap / lokalsamhälle", "protest": "protest", "opinion": "mening",
    "discrimination": "diskriminering", "tolerance": "tolerans", "freedom of speech": "yttrandefrihet", "politician": "politiker",
    # technology
    "invention": "uppfinning", "research": "forskning", "scientist": "forskare", "artificial intelligence": "kunstig intelligens (AI)",
    "robot": "robot", "data": "data / oppgaver", "privacy": "integritet", "device": "apparat / enhet", "experiment": "experiment", "discovery": "oppdagelse",
    "software": "programvara", "network": "nettverk", "cyberbullying": "nettmobbing", "fake news": "falske nyheter", "online banking": "internetbank",
    "screen time": "skjermtid", "virtual reality": "virtuell virkelighet", "update": "uppdatering",
    # colours
    "red": "rød", "blue": "blå", "green": "grønn", "yellow": "gul", "orange": "orange", "purple": "lila", "pink": "rosa", "brown": "brun",
    "black": "svart", "white": "vit", "grey": "grå",
    # school
    "pen": "blyant (blekk)", "pencil": "blyertspenna", "rubber": "suddgummi", "ruler": "linjal", "book": "bok", "exercise book": "skrivhäfte",
    "schoolbag": "skolväska", "pencil case": "pennfodral", "desk": "skolbänk", "chair": "stol", "board": "tavla",
    "scissors": "sax", "glue": "lim", "sharpener": "blyantspisser", "classroom": "klassrum", "teacher": "lærer",
    "timetable": "schema", "felt tip": "tuschpenna", "calculator": "kalkulator", "dictionary": "ordbok",
    # animals
    "dog": "hund", "cat": "katt", "horse": "hest", "cow": "ko", "pig": "gris", "sheep": "får", "mouse": "mus",
    "rabbit": "kanin", "bird": "fugl", "fish": "fisk", "duck": "anka", "frog": "groda", "lion": "lejon", "tiger": "tiger",
    "elephant": "elefant", "monkey": "apa", "giraffe": "giraff", "snake": "orm", "bear": "björn", "guinea pig": "marsvin",
    "hamster": "hamster", "chicken": "höna", "bee": "bi", "butterfly": "sommerfugl", "squirrel": "ekorre", "owl": "uggla",
    # family
    "mother": "mamma", "father": "pappa", "sister": "syster", "brother": "bror", "grandmother": "mormor / farmor",
    "grandfather": "morfar / farfar", "aunt": "tante / faster", "uncle": "onkel / onkel", "cousin": "kusin", "parents": "foreldre",
    "son": "son", "daughter": "dotter", "baby": "bebis", "grandparents": "far- og morföräldrar", "twins": "tvillingar",
    # body
    "head": "huvud", "hair": "hår", "eye": "øye", "ear": "öra", "nose": "näsa", "mouth": "mun", "tooth": "tand",
    "arm": "arm", "hand": "hand", "finger": "finger", "leg": "ben", "foot": "fot", "knee": "knä", "back": "rygg",
    "stomach": "mage", "neck": "nacke / hals", "shoulder": "axel", "face": "ansikte", "toe": "tå",
    # food
    "bread": "brød", "butter": "smør", "cheese": "ost", "milk": "melk", "water": "vatten", "juice": "juice",
    "apple": "eple", "banana": "banan", "orange juice": "apelsinjuice", "egg": "egg", "potato": "potatis",
    "carrot": "morot", "tomato": "tomat", "rice": "ris", "cake": "kake / kake", "chocolate": "choklad", "ice cream": "glass",
    "sandwich": "smörgås", "soup": "soppa", "tea": "te", "sausage": "korv", "salad": "sallad", "strawberry": "jordgubbe",
    "honey": "honung", "jam": "sylt", "pasta": "pasta", "biscuit": "kex", "pear": "pære", "grapes": "vindruvor",
    "onion": "lök", "meat": "kjøtt", "sweets": "godis",
    # clothes
    "T-shirt": "t-shirt", "jumper": "trøye", "trousers": "byxor", "jeans": "jeans", "skirt": "kjol", "dress": "klänning",
    "shoes": "skor", "socks": "strumpor", "jacket": "jacka", "coat": "kappa / rock", "hat": "hatt", "cap": "keps",
    "scarf": "halsduk", "gloves": "handskar", "boots": "stövlar / kängor", "shorts": "shorts", "shirt": "skjorta",
    "pyjamas": "pyjamas", "trainers": "gympaskor", "swimsuit": "baddräkt",
    # weather, seasons
    "sunny": "soligt", "rainy": "regnigt", "snowy": "snöigt", "windy": "blåsigt", "cloudy": "molnigt", "foggy": "dimmigt", "stormy": "stormigt",
    "hot": "varmt (hett)", "cold": "kallt", "warm": "varmt", "rain": "regn", "snow": "snø", "wind": "vind", "cloud": "moln",
    "thunderstorm": "tordenvær", "rainbow": "regnbue",
    "spring": "vår", "summer": "sommar", "autumn": "høst", "winter": "vinter",
    # house
    "kitchen": "kök", "bathroom": "badrum", "bedroom": "sovrum", "living room": "vardagsrum", "garden": "trädgård",
    "hall": "hall", "stairs": "trappa", "window": "vindu", "door": "dør", "wall": "vegg", "floor": "golv", "roof": "tak",
    "garage": "garage", "bed": "seng", "sofa": "soffa", "table": "bord", "cupboard": "skap", "wardrobe": "garderob",
    "shelf": "hylla", "lamp": "lampa", "fridge": "kjøleskap", "cooker": "spis", "shower": "dusch", "bath": "badkar",
    "armchair": "fåtölj", "carpet": "matta",
    # free time
    "football": "fotboll", "tennis": "tennis", "swimming": "simning", "riding": "ridning", "reading": "lesing", "dancing": "dans",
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
    "car": "bil", "bus": "buss", "train": "tog", "bike": "cykel", "plane": "flygplan", "ship": "fartyg",
    "underground": "tunnelbana", "taxi": "taxi", "tram": "spårvagn", "motorbike": "motorcykel", "lorry": "lastbil", "boat": "båt",
    "helicopter": "helikopter", "scooter": "sparkesykkel / skoter",
    # jobs
    "doctor": "lege", "nurse": "sjuksköterska", "police officer": "polis",
    "firefighter": "brandman", "vet": "dyrlege", "farmer": "bonde",
    "cook": "kock", "baker": "bagare", "shop assistant": "butiksbiträde", "pilot": "pilot",
    "bus driver": "busschaufför", "mechanic": "mekaniker", "hairdresser": "frisör",
    "waiter": "servitør", "engineer": "ingenjör", "artist": "konstnär", "journalist": "journalist",
    "dentist": "tandläkare", "lawyer": "advokat",
    # feelings
    "happy": "glad", "sad": "ledsen", "angry": "arg", "tired": "trøtt", "hungry": "hungrig", "thirsty": "tørst", "bored": "som kjeder seg",
    "excited": "förväntansfull / uppspelt", "scared": "redd", "nervous": "nervös", "proud": "stolt", "surprised": "förvånad", "worried": "orolig",
    "lonely": "ensam",
    # subjects
    "maths": "matte", "English": "engelska", "German": "tyska", "art": "bild", "music": "musik", "PE": "idrett og helse", "history": "historia",
    "geography": "geografi", "biology": "biologi", "chemistry": "kemi", "physics": "fysik", "French": "franska", "RE": "religion",
    "drama": "drama", "computing": "programmering / datakunskap",
    # routine
    "get up": "stige opp", "get dressed": "kle på seg", "have breakfast": "spise frokost", "go to school": "gå til skolen", "have lunch": "spise lunch",
    "do homework": "gjøre lekser", "watch TV": "se på tv", "go to bed": "gå og legge seg", "brush your teeth": "børste tennene", "have a shower": "duscha",
    "tidy your room": "städa rommet", "feed the cat": "mata katten", "walk the dog": "gå ut med hunden", "make your bed": "bädda sengen",
    "have dinner": "spise middag",
    # holidays
    "beach": "strand", "sea": "hav", "mountain": "berg", "river": "flod / å", "lake": "innsjø", "forest": "skog", "island": "ö",
    "tent": "telt", "suitcase": "resväska", "passport": "pass", "ticket": "biljett", "map": "karta", "hotel": "hotell",
    "campsite": "camping", "sightseeing": "sightseeing", "souvenir": "souvenir", "sunglasses": "solglasögon", "postcard": "vykort",
    # media
    "smartphone": "smartphone / mobil", "laptop": "bärbar datamaskin", "screen": "skjerm", "keyboard": "tangentbord", "app": "app", "website": "webbplats",
    "password": "passord", "message": "meddelande", "download": "laste ned", "charger": "laddare", "headphones": "hodetelefoner",
    "social media": "sosiale medier", "selfie": "selfie", "printer": "skrivare", "search engine": "søkemotor", "battery": "batteri",
    # environment
    "pollution": "forurensninger", "rubbish": "søppel / søppel", "recycling": "gjenvinning", "climate change": "klimaendringer", "energy": "energi",
    "waste": "avfall / slöseri", "plastic": "plast", "solar power": "solenergi", "flood": "översvämning", "drought": "torka",
    "environment": "miljø", "protect": "skydda", "wind farm": "vindkraftspark", "greenhouse gas": "drivhusgass", "deforestation": "skogsskövling",
    "endangered species": "utrydningstruet art", "public transport": "kollektivtrafik", "renewable energy": "fornybar energi",
    # health
    "headache": "huvudvärk", "a cold": "en forkjølelse", "fever": "feber", "cough": "hosta", "sore throat": "vondt i halsen",
    "medicine": "medicin", "appointment": "tid (hos legen)", "injury": "skada", "stomach ache": "vondt i magen", "plaster": "plaster",
    "temperature": "temperatur / feber", "toothache": "tandvärk", "healthy": "frisk / nyttig", "ill": "sjuk",
    # shopping
    "price": "pris", "cheap": "billig", "expensive": "dyr", "receipt": "kvitto", "size": "storlek", "try on": "prova",
    "change": "veksel", "sale": "rea", "cash": "kontanter", "credit card": "kreditkort", "customer": "kund",
    "changing room": "provrum", "discount": "rabatt", "pay": "betala", "queue": "kø",
    # verbs
    "run": "springa", "jump": "hoppa", "swim": "simma", "sing": "sjunga", "dance": "dansa", "read": "lese", "write": "skriva", "draw": "rita",
    "eat": "spise", "drink": "dricka", "sleep": "sova", "play": "leke / spille", "listen": "lyssna", "speak": "tala", "open": "åpne",
    "close": "lukke", "help": "hjelpe", "buy": "kjøpe", "ride": "rida / reise", "climb": "klättra",
    # adjectives
    "big": "stor", "small": "liten", "old": "gammal", "new": "ny", "young": "ung", "long": "lang", "short": "kort", "fast": "snabb", "slow": "langsom",
    "easy": "lett (enkel)", "difficult": "vanskelig", "loud": "högljudd", "quiet": "tyst", "clean": "ren", "dirty": "smutsig",
    "full": "full", "empty": "tom", "heavy": "tung", "light": "lett (vekt)", "strong": "stark", "weak": "svag", "friendly": "vennlig", "funny": "rolig",
    # pictures
    "flower": "blomma", "ball": "boll", "cup": "kopp", "star": "stjerne", "moon": "måne", "umbrella": "paraply", "tree": "tre",
    "house": "hus", "heart": "hjerte", "button": "knapp",
}

# falska vänner: (svenskt ord, rätt engelska, falsk vän, den falska vännens betydelse)
FALSE_FRIENDS = [
    ("eventuellt", "possibly", "eventually", "til slutt"), ("aktuell", "current", "actual", "virkelig, faktisk"), ("sensibel", "sensitive", "sensible", "fornuftig"),
    ("gift (äktenskap)", "married", "gift", "present"), ("chef", "boss", "chef", "kock"), ("semester", "holiday", "semester", "termin"),
    ("glass", "ice cream", "glass", "glas"), ("fabrik", "factory", "fabric", "tyg"), ("kind (ansikt)", "cheek", "kind", "snäll"),
    ("brav", "well-behaved", "brave", "modig"), ("rock (plagg)", "coat", "rock", "stein, klippe"), ("novell", "short story", "novel", "roman"),
    ("prøve (på skolen)", "test", "prove", "bevisa"), ("biljon", "trillion", "billion", "miljard"), ("konkurrent", "competitor", "concurrent", "samtidig"),
    ("genial", "brilliant", "genial", "vennlig, gemytlig"), 
    ("sympatisk", "nice / likeable", "sympathetic", "medkännande"), ("öm", "sore / tender", "um", "eh (nøling)"),
    ("blankett", "form", "blanket", "filt"), ("vaktmästare", "caretaker", "warden", "uppsyningsman"),
    ("behagelig (lat)", "lazy", "comfortable", "behagelig (skön)"), ("ordinär", "ordinary", "ordinal", "ordningstal"),
    ("dekoration", "decoration", "deck", "dekk"),
    ("hem", "home", "hem", "fåll"), ("handla", "go shopping", "handle", "hantera"), ("gymnasium", "upper secondary school", "gymnasium", "idrottshall"),
    ("tid", "time", "tide", "tidvatten"), ("rar", "sweet", "rare", "sjelden"), ("stol", "chair", "stool", "pall"), ("butikk (butikk)", "shop", "affair", "butikk (kärlek, hendelse)"),
    ("barn", "child", "barn", "lada"), ("brand", "fire", "brand", "varumärke"), ("vrist", "ankle", "wrist", "handled"),
    ("kostym", "suit", "costume", "maskeraddräkt"), ("sky (sås)", "gravy", "sky", "himmel"), ("dam (vann)", "pond", "dam", "fördämning"),
    ("lag (gruppe)", "team", "lag", "fördröjning"), ("ful", "ugly", "full", "full, målt"), ("tillfälle", "occasion", "coincidence", "slump"), 
]
FALSE_FRIENDS = [r for r in FALSE_FRIENDS if r[0] not in ("öm", "ordinär", "dekoration", "tillfälle", "vaktmästare", "behagelig (lat)")]

# phrasal verbs: betydelse på svenska
PHRASAL_L1 = {
    "look after": "ta vare på", "give up": "gi opp", "find out": "finne ut", "put on": "ta på seg", "take off": "ta av seg",
    "turn on": "sette på", "turn off": "slå av", "look up": "slå opp (i en ordbok)", "get on with": "komme överens med",
    "run out of": "få slutt på", "come across": "råka finne", "set off": "gi seg av", "pick up": "hente (noen)",
    "look forward to": "se fram imot", "grow up": "vokse opp", "break down": "gå i stykker (bil)", "fill in": "fylle inn", "go on": "fortsette",
    "wake up": "vakna", "get up": "stige opp", "sit down": "sette seg", "call back": "ringe tilbake", "throw away": "kaste",
    "put off": "skyve opp", "carry on": "fortsette", "show off": "skryta, vise opp seg", "make up": "finne på", "check in": "checka in",
    "turn down": "senke (lyden)", "look for": "lete etter",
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
    "phrasal_q": "Fyll inn phrasal verbet ({de}):", "phrasal": "{w} = {de}. Partikkelen endrer betydningen: {s}",
    "wf_noun": "Hvilket substantiv hører sammen med ”{w}”?", "wf_adj": "Hvilket adjektiv hører sammen med ”{w}”?", "wf_opp": "Hva er det motsatte av ”{w}”?",
    "wf_person": "Hva heter personen som hører sammen med ”{w}”?",
    "wf_e_noun": "{w} → {form}. Substantiv dannes ofte med -tion, -ment, -ness, -ity, -dom, -ship eller -hood.",
    "wf_e_adj": "{w} → {form}. Adjektiv dannes ofte med -ful, -ous, -able, -al eller -y.",
    "wf_e_opp": "{w} → {form}. Motsetninger dannes med un-, in-, im-, il-, ir-, dis- eller mis-; hvilket prefiks som passer, må man lære seg.",
    "wf_e_person": "{w} → {form}. Personer dannes med -er, -or, -ist eller -ian.",
    "part_q": "Hvilken setning med partisipp betyr det samme? ”{s}”",
    "part_pres": "Aktiv betydning (who is … / who …): presens partisipp (-ing): {s}",
    "part_past": "Passiv betydning (which was … / which are …): perfektum partisipp (tredje form): {s}",
    "part_adv": "Leddsetningen blir en -ing-form når begge delene har samme subjekt (nektende: Not + -ing): {s}",
    "part_adv_perf": "Det som skjedde først (after he had …): Having + partisipp: {s}",
    "coll": "Fast ordforbindelse (kollokasjon) som man lærer som en helhet: {s}",
    "wish_now": "Ønske om nåtiden: I wish + past simple (med be ofte were): {s}",
    "wish_past": "Anger over fortiden: I wish + past perfect (had + partisipp): {s}",
    "wish_would": "Irritasjon over det andre gjør: I wish + would + infinitiv: {s}",
    "report_time": "Indirekte tale: {d}",
    "rs_time": "I indirekte tale endres ofte tids- og stedsuttrykk: {w} → {form}.",
    "formal_q": "Hvilken formulering passer i et formelt brev eller e-post?",
    "formal_greet": "Formell hilsen når man ikke vet navnet: {s}",
    "formal_close_ff": "Etter ”Dear Sir or Madam” slutter man med ”Yours faithfully”: {s}",
    "formal_close_s": "Etter ”Dear Mr/Ms …” (med navn) slutter man med ”Yours sincerely”: {s}",
    "formal_purpose": "Formålet med brevet angir man høflig og i hele setninger: {s}",
    "formal_end": "Typisk formell avslutning: {s}",
    "formal_request": "Høflig forespørsel med would/could i stedet for en oppfordring: {s}",
    "formal_decline": "Et høflig nei med ”I am afraid …” og uten kortformer: {s}",
    "formal_thanks": "Formell takk med henvisning til brevet: {s}",
    "formal_complain": "Saklig klage uten uhøflige ord: {s}",
    "formal_attach": "Formell henvisning til et vedlegg: {s}",
    "formal_apology": "Formell unnskyldning med ”apologise”: {s}",
    "formal_offer": "Formelt tilbud om å svare på spørsmål: {s}",
    "err_since_for": "since med et tidspunkt, for med en tidsperiode; ”i tre år (fram til nå)” → present perfect: {s}",
    "err_look_forward": "look forward to + -ing (to er en preposisjon her): {s}",
    "err_good_at": "good at = flink til: {s}", "err_past": "Med yesterday står past simple; etter did kommer infinitiven: {s}",
    "err_ps_neg": "he/she/it: doesn’t + infinitiv (uten -s): {s}", "err_there_are": "”det er” = there is/there are; people er flertall: {s}",
    "err_interested": "interested in = interessert i (interesting = interessant): {s}", "err_discuss": "discuss står uten about: {s}",
    "err_age": "Alder: I’m 15 (years old) – years old hører sammen, ”I am 15 years” rekker ikke: {s}", "err_if1": "I if-setningen står ikke will: {s}",
    "err_word_order": "Ordstilling: subjekt – verb – objekt/sted – måte – tid; ingen omvendt ordstilling etter tidsuttrykk: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "Ved sammenligning står than (ikke as eller then): {s}", "err_news": "news er entall på engelsk: {s}",
    "err_information": "informasjon har ikke flertall og ingen artikkel a: {s}", "err_advice": "advice har ikke flertall; ”et råd” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = være vant til: {s}", "err_everybody": "everybody tar verb i entall: {s}",
    "err_agree": "agree er et verb, altså uten am: I agree with you: {s}", "err_make_let": "make/let + person + infinitiv uten to: {s}",
    "err_want_you": "want + person + to + infinitiv (ikke want that): {s}", "err_afraid": "afraid of = redd for: {s}",
    "err_depend": "depend on = avhenge av: {s}", "err_enjoy": "enjoy trenger et objekt; om seg selv: enjoy yourself: {s}",
    "err_any": "Engelsk har ingen dobbel nektelse: don’t … any: {s}", "err_lend": "lend = låne ut, borrow = låne (av noen): {s}",
    "err_people": "people er flertall: people are: {s}", "err_job": "Før yrker krever engelsk a/an (norsk har ingen artikkel): {s}",
    "err_since_when": "”siden når?” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (lytte til): {s}", "err_wait": "wait for (vente på): {s}",
    "err_say_tell": "tell + person; say uten person: {s}", "err_ago": "”for … siden” = … ago, uten for, med past simple: {s}",
    "err_hair": "hair er utellelig (håret): {s}", "err_furniture": "furniture er utellelig (møbler): {s}",
    "err_homework": "homework er utellelig (lekser): {s}", "err_married": "”gift med” = married to: {s}",
    "err_arrive": "arrive at (et sted) / arrive in (en by, et land): {s}", "err_possessive": "Med kroppsdeler bruker engelsk eiendomspronomen: {s}",
    "mperf_must": "must have + partisipp = må ha … (sikker gjetning om fortiden): {s}",
    "mperf_cant": "can’t have + partisipp = kan ikke ha … (umulig): {s}",
    "mperf_might": "might/may have + partisipp = kan ha … (kanskje): {s}",
    "mperf_should": "should have + partisipp = burde ha … (kritikk, anger): {s}",
    "mperf_shouldnt": "shouldn’t have + partisipp = burde ikke ha …: {s}",
    "mperf_could": "could have + partisipp = kunne ha … (mulighet som ikke ble brukt): {s}",
    "num_sum": "Regn på engelsk:", "num_sum_e": "{s} – på engelsk: {w}",
    "err_when_as": "For en periode i fortiden (”da jeg var …”) bruker man when: {s}",
})

T.update({
    "adv_choose": "Hvilken setning er riktig?",
    "rv_q": "Gjengi med et passende rapporterende verb: {d}",
    "pr_q": "Gjør om til passiv med rapporterende verb: {d}",
    "inv": "Står et nektende eller begrensende ord (never, rarely, little, at no time, under no circumstances …) først i setningen, blir ordstillingen som i et spørsmål (hjelpeverb før subjektet): {s}",
    "inv_only": "Etter Only then / Only when / Only by / Not until i begynnelsen får hovedsetningen samme ordstilling som et spørsmål: {s}",
    "inv_notonly": "Not only først: hjelpeverb før subjektet, deretter but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect med omvendt ordstilling (knapt … før): {s}",
    "inv_so": "So + adjektiv først: verb før subjektet, deretter that: {s}",
    "inv_cond": "Formell vilkårssetning uten if: Had, Should eller Were først: {s}",
    "cleft_it": "Framheving med It is/was … that/who (cleft sentence): det leddet du vil framheve, står etter It is/was: {s}",
    "cleft_what": "Framheving med What/All …, deretter is/was: Det jeg trenger, er … = What I need is …: {s}",
    "mixed_pn": "Blandet vilkårssetning: vilkår i fortiden (if + past perfect), følge nå (would + infinitiv): {s}",
    "mixed_np": "Blandet vilkårssetning: varig vilkår nå (if + past simple), følge i fortiden (would have + partisipp): {s}",
    "unreal_time": "It’s (high/about) time + subjekt + past simple = det er høy tid å …: {s}",
    "unreal_rather": "I’d rather + annen person + past simple = jeg vil heller at du …: {s}",
    "unreal_rather_self": "I’d rather + infinitiv (uten to) når det gjelder en selv: {s}",
    "unreal_better": "had better (’d better) + infinitiv uten to = det er best at du …: {s}",
    "unreal_asif": "as if / as though + past simple (nå) eller past perfect (før) for noe som ikke stemmer: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple for en tenkt situasjon, deretter would: {s}",
    "fperf": "Future perfect (will have + partisipp): før et tidspunkt i framtiden er noe klart, ofte med by: {s}",
    "fprog": "Future continuous (will be + -ing): ved et tidspunkt i framtiden pågår noe: {s}",
    "rv_ing": "deny, admit, suggest + -ing-form: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + infinitiv: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + person + (not) to + infinitiv: {s}",
    "rv_prep": "Verb + preposition (apologise for, accuse of, congratulate on, insist on, dream of) + -ing-form: {s}",
    "rv_that": "complain, claim + that + tidsforskyvning (past simple → past perfect): {s}",
    "pr_inf": "Personlig passiv med rapporterende verb: subjekt + is said/believed/expected + to + infinitiv (samtidig eller senere): {s}",
    "pr_perf": "Hvis hendelsen skjedde før uttalelsen eller tanken: to have + partisipp (passiv: to have been + partisipp): {s}",
    "pr_prog": "For noe som pågår: to be + -ing: {s}",
    "pr_it": "Upersonlig passiv: It is said/thought/known that … (man sier at …): {s}",
    "dc_contrast": "Motsetning: however, on the other hand, whereas: {s}",
    "dc_add": "Tillegg: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Følge: as a result, therefore, so: {s}",
    "dc_cause": "Årsak: because, since + setning; because of, due to + substantiv: {s}",
    "dc_concession": "Innrømmelse: although, even though + setning; despite, in spite of + substantiv; nevertheless som setningsadverb: {s}",
    "dc_example": "Eksempel: for example, for instance, such as: {s}",
    "dc_conclusion": "Avslutning: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Formål: so that + setning, in order to + infinitiv: {s}",
    "dc_condition": "Vilkår: unless (= if not), provided that: {s}",
})
THEME.update({"global": "globalisering og migrasjon", "economy": "økonomi og finans"})
SV.update({
    "globalisation": "globalisering", "migration": "migration", "refugee": "flykting", "immigrant": "invandrare",
    "asylum": "asyl", "border": "grens", "citizenship": "medborgarskap", "human rights": "menneskelige rettigheter",
    "developing country": "utvecklingsland", "inequality": "ojämlikhet", "free trade": "frihandel", "multinational company": "multinationellt selskap",
    "cultural diversity": "kulturelt mangfold", "identity": "identitet", "integration": "integration", "prejudice": "fordom",
    "minority": "minoritet", "emigrate": "emigrera", "native speaker": "morsmåls- brukere", "heritage": "kulturarv",
    "economy": "ekonomi", "inflation": "inflation", "unemployment": "arbeidsløshet", "tax": "skatt", "income": "inkomst",
    "profit": "vinst", "debt": "skuld", "loan": "lån", "interest rate": "rente", "budget": "budget",
    "consumer": "konsument", "supply and demand": "utbud og efterfrågan", "market": "marknad", "investment": "investering",
    "shareholder": "aktieägare", "recession": "lågkonjunktur", "wage": "timlön / lønn", "economic growth": "økonomisk vekst",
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


import en_nb_data as _D
_D.patch(globals())
