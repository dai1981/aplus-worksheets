# -*- coding: utf-8 -*-
"""
Language pack: Nederlands (Nederland) for the English generators (en_core, en_vocab, en_read).
Opdrachten en uitleg in het Nederlands, je-vorm, korte zinnen. Aanhalingstekens “…”.
Grammaticatermen zoals in Nederlandse lesmethodes: present simple, present continuous, past simple, present perfect …
"""

T = {
    # opdrachten
    "fill": "Vul in:", "fill_neg": "Vul de ontkenning in:", "fill_q": "Vul de vraag aan:", "fill_fact": "Vul in:",
    "fill_wh": "Welk vraagwoord ontbreekt?", "fill_plural": "Vul het meervoud van “{w}” in:", "fill_tag": "Vul de question tag in:",
    "fill_article": "Vul het lidwoord in:", "no_article": "geen lidwoord",
    "which_right": "Welke zin is goed?", "which_q": "Welke vraag is goed?", "which_order": "In welke zin klopt de woordvolgorde?",
    "answer": "Welk antwoord past?", "ff_to_en": "Hoe zeg je “{w}” in het Engels?", "ff_to_l1": "Wat betekent het Engelse woord “{w}”?",
    "ff_e": "“{w}” = {good}. Valse vriend: {false} betekent “{l1f}”.", "ff_e2": "{w} = “{l1f}”. Valse vriend: “{l1}” is in het Engels {good}.",
    "which_word": "Welk woord past bij de uitleg?", "look": "Kijk naar het plaatje:", "what_time": "Hoe laat is het?",
    "plural": "Wat is het meervoud van “{w}”?", "he_form": "Wat is de vorm van “{w}” bij he, she en it?",
    "ing_form": "Wat is de -ing-vorm van “{w}”?", "past_of": "Wat is de past-simple-vorm van “{w}”?",
    "pp_of": "Wat is het voltooid deelwoord (3e vorm) van “{w}”?", "comp_of": "Wat is de vergrotende trap van “{w}”?",
    "sup_of": "Wat is de overtreffende trap van “{w}”?", "a_an_q": "Welke vorm is goed?",
    "num_word": "Hoe schrijf je {n} in het Engels?", "word_num": "Welk getal is “{w}”?", "ord_word": "Hoe schrijf je {n} als woord?",
    "ord_short": "Hoe kort je “{w}” af?", "say_date": "Hoe zeg je de datum {d} in het Engels?", "say_price": "Hoe zeg je {n}?",
    "day_after": "Welke dag komt na {w}?", "month_after": "Welke maand komt na {w}?", "month_n": "Hoe heet de {n}e maand van het jaar?",
    "spell_right": "Welk woord is goed gespeld?", "to_passive": "Hoe luidt de zin in de passive (lijdende vorm)? “{s}”",
    "report": "{n} zegt: “{d}”", "report_q": "{n} vraagt: “{d}”", "report_cmd": "{n} zegt: “{d}”",
    "near": "dichtbij", "far": "verder weg", "plural_w": "meervoud", "singular_w": "enkelvoud",
    # be, have got
    "be": "Bij “{subj}” hoort “{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Ontkenning van be: am not, isn’t, aren’t. {s}",
    "be_q": "In een vraag staat de vorm van be vooraan: {s}",
    "be_short": "Kort antwoord met be: {s} Bij Yes geen korte vorm aan het eind (Yes, I am).",
    "have_got": "Bij he, she en it is het has got, anders have got: {s}",
    "have_got_neg": "Ontkenning: hasn’t got (he, she, it), anders haven’t got. {s}",
    "have_got_q": "Vragen met have got: Has/Have vooraan, got blijft achter het onderwerp. {s}",
    # meervoud
    "plural_s": "Meestal komt er -s achter: {sg} → {pl}.",
    "plural_es": "Na s, x, ch, sh en o komt er -es achter: {sg} → {pl}.",
    "plural_ies": "Medeklinker + y: de y wordt -ies. {sg} → {pl}.",
    "plural_ves": "Bij sommige woorden op -f of -fe wordt dat -ves: {sg} → {pl}.",
    "plural_irr": "Onregelmatig meervoud, dat moet je leren: {sg} → {pl}.",
    "plural_same": "Enkelvoud en meervoud zijn gelijk: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "“an” staat voor een klinkerklank: {s}.", "a_an_a": "“a” staat voor een medeklinkerklank: {s}. Het gaat om de klank, niet om de letter.",
    # bezit
    "poss_det": "Bij “{who}” hoort het bezittelijk voornaamwoord “{form}”.",
    "gen_sg": "Bezit met ’s: {s}.", "gen_pl": "Bij een meervoud op -s komt alleen de apostrof: {s}.", "gen_irr": "Een meervoud zonder -s krijgt ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = enkelvoud, these/those = meervoud; this/these = dichtbij, that/those = verder weg)",
    # present simple
    "ps_3sg": "He, she, it – de s moet erbij: {s}",
    "ps_base": "Bij {subj} blijft het werkwoord zonder -s: {s}",
    "ps_spell": "{w} → {form}. Na s, x, ch, sh, o: -es. Medeklinker + y: -ies.",
    "ps_neg": "Ontkenning in de present simple: doesn’t (he, she, it), anders don’t + hele werkwoord. {s}",
    "ps_q": "Vragen in de present simple met Does (he, she, it) of Do + hele werkwoord: {s}",
    "ps_short": "Kort antwoord met do/does: {s}",
    "freq": "Bijwoorden van frequentie staan vóór het hoofdwerkwoord: {s}",
    "freq_be": "Na be (am, is, are) staat het bijwoord van frequentie erachter: {s}",
    # can
    "can_fact": "{s}", "can_form": "Na can komt het hele werkwoord zonder to en zonder -s: {s}",
    "can_q": "Vragen met can: Can staat vooraan, zonder do: {s}", "can_short": "Kort antwoord met can: {s}",
    # vraagwoorden
    "wh_what": "What = wat. {s}", "wh_where": "Where = waar/waarheen. {s}", "wh_when": "When = wanneer. {s}", "wh_who": "Who = wie. {s}",
    "wh_why": "Why = waarom. Het antwoord begint vaak met Because. {s}", "wh_how": "How = hoe. {s}", "wh_how_old": "How old = hoe oud. {s}",
    "wh_how_many": "How many = hoeveel (telbaar). {s}", "wh_how_much": "How much = hoeveel / wat kost. {s}", "wh_whose": "Whose = van wie. {s}",
    "wh_which": "Which = welke (uit een keuze). {s}", "wh_what_time": "What time = hoe laat. {s}", "wh_how_often": "How often = hoe vaak. {s}",
    "wh_how_long": "How long = hoe lang. {s}",
    # voorzetsels
    "pt_at": "at voor tijdstippen en vaste momenten (at night, at the weekend): {s}",
    "pt_on": "on voor dagen en datums: {s}", "pt_in": "in voor maanden, jaren, seizoenen en dagdelen: {s}",
    "pp_place": "Het woord dat bij de plaats past, is “{w}”.",
    # continuous
    "prog": "Present continuous: am/is/are + -ing voor iets wat nu bezig is. {s}",
    "ing_spell": "{w} → {form}. Een stomme -e valt weg, -ie wordt -y, na een korte beklemtoonde klinker wordt de medeklinker dubbel.",
    "prog_q": "Vraag: am/is/are vóór het onderwerp: {s}", "prog_neg": "Ontkenning: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "“{sig}” laat zien: het gebeurt nu → present continuous.",
    "sop_hab": "“{sig}” laat zien: het gebeurt regelmatig → present simple.",
    # verleden tijd
    "was_were": "Past simple van be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Regelmatig werkwoord: -ed erachter ({w} → {form}). {s}", "past_irr": "Onregelmatig werkwoord: {w} → {form}. {s}",
    "past_neg": "Ontkenning in de past simple: didn’t + hele werkwoord. {s}", "past_q": "Vragen in de past simple: Did + hele werkwoord. {s}",
    "past_prog": "Past continuous (was/were + -ing) voor de langere handeling die bezig was: {s}",
    "when_while_when": "when staat meestal bij de korte, plotselinge handeling: {s}",
    "when_while_while": "while staat bij de langere handeling die bezig was: {s}",
    # some / any, much / many
    "sa_pos": "some in bevestigende zinnen: {s}", "sa_neg": "any in ontkennende zinnen: {s}", "sa_q": "any in vragen: {s}",
    "sa_offer": "some in aanbiedingen en verzoeken: {s}",
    "mm_count": "“{w}” kun je tellen → many.", "mm_unc": "“{w}” kun je niet tellen → much.",
    "mm_lot": "In bevestigende zinnen zeg je meestal a lot of: a lot of {w}.",
    "fl_count": "“{w}” is telbaar → (a) few. a few = een paar, few = weinig.", "fl_unc": "“{w}” is niet telbaar → (a) little. a little = een beetje, little = weinig.",
    # trappen van vergelijking
    "comp_short": "Kort bijvoeglijk naamwoord: -er. {w} → {form}.", "comp_y": "Medeklinker + y wordt -ier: {w} → {form}.",
    "comp_double": "Korte klinker + medeklinker: medeklinker verdubbelen: {w} → {form}.", "comp_e": "Eindigt op -e: alleen -r: {w} → {form}.",
    "comp_long": "Lang bijvoeglijk naamwoord: more + bijvoeglijk naamwoord: {w} → {form}.", "comp_irr": "Onregelmatig: {w} → {form}.",
    "sup_short": "Kort bijvoeglijk naamwoord: the …-est. {w} → {form}.", "sup_y": "Medeklinker + y wordt -iest: {w} → {form}.",
    "sup_double": "Korte klinker + medeklinker: medeklinker verdubbelen: {w} → {form}.", "sup_e": "Eindigt op -e: alleen -st: {w} → {form}.",
    "sup_long": "Lang bijvoeglijk naamwoord: the most + bijvoeglijk naamwoord: {w} → {form}.", "sup_irr": "Onregelmatig: {w} → {form}.",
    "than": "Bij een vergelijking is “dan” than (niet then): {s}", "as_as": "“even … als” is as … as: {s}",
    # toekomst
    "going_to": "going to voor plannen: am/is/are going to + hele werkwoord. {s}",
    "going_sign": "Je ziet nu al dat het gaat gebeuren → going to.",
    "will_pred": "will voor verwachtingen over de toekomst: {s}", "will_offer": "will voor een spontaan aanbod: {s}",
    "will_spont": "will voor een spontaan besluit: {s}", "will_promise": "will voor een belofte: {s}", "will_fact": "will voor feiten in de toekomst: {s}",
    "fut_arr": "Present continuous voor vaste afspraken in de toekomst: {s}",
    "fut_timetable": "Present simple voor dienstregelingen en vaste tijden: {s}",
    # voornaamwoorden
    "obj_pron": "Voor “{w}” staat hier de objectvorm “{form}”.", "poss_pron": "“{form}” staat alleen (zonder zelfstandig naamwoord): It’s {det} {w} → It’s {form}.",
    "reflex": "Wederkerend voornaamwoord: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + voltooid deelwoord ({w} → {form}). {s}",
    "pp_irr": "Onregelmatig werkwoord: {w} – {p} – {form}.",
    "since": "since + tijdstip (sinds wanneer?): since {w}. {s}", "for": "for + tijdsduur (hoe lang?): for {w}. {s}",
    "adv_ever": "ever = ooit (in vragen): {s}", "adv_never": "never = nog nooit: {s}", "adv_already": "already = al: {s}",
    "adv_yet_q": "yet = al (in vragen, aan het eind van de zin): {s}", "adv_yet_neg": "not … yet = nog niet: {s}", "adv_just": "just = net: {s}",
    "pop_past": "“{sig}” noemt een tijdstip in het verleden → past simple.",
    "pop_perf": "“{sig}” is een signaalwoord voor de present perfect.",
    "ppp": "Present perfect continuous voor iets wat tot nu toe duurt: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + voltooid deelwoord) voor wat daarvóór al gebeurd was: {s}",
    # if-zinnen
    "if1_if": "If-zin type 1: in de if-zin staat de present simple (geen will): {s}",
    "if1_main": "If-zin type 1: in de hoofdzin staat will + hele werkwoord: {s}",
    "if2_if": "If-zin type 2: in de if-zin staat de past simple: {s}", "if2_main": "If-zin type 2: in de hoofdzin staat would + hele werkwoord: {s}",
    "if3_if": "If-zin type 3: in de if-zin staat de past perfect (had + voltooid deelwoord): {s}",
    "if3_main": "If-zin type 3: in de hoofdzin staat would have + voltooid deelwoord: {s}",
    # bijwoorden
    "adv_ly": "Het bijwoord zegt hoe iemand iets doet: {w} → {form}.", "adv_irr": "Onregelmatig bijwoord: {w} → {form}.",
    "aoa_link": "Na werkwoorden als be, look, feel, taste, smell staat het bijvoeglijk naamwoord: {s}",
    "aoa_verb": "Het bijwoord zegt iets over een werkwoord: {s}", "aoa_noun": "Vóór een zelfstandig naamwoord staat het bijvoeglijk naamwoord: {s}",
    # betrekkelijke bijzinnen
    "rel_person": "who voor personen: {s}", "rel_thing": "which voor dingen en dieren: {s}", "rel_whose": "whose = van wie / waarvan: {s}",
    "rel_place": "where voor plaatsen: {s}",
    "contact_ok": "Het betrekkelijk voornaamwoord is hier lijdend voorwerp en mag wegvallen: {s}",
    "contact_no": "Het betrekkelijk voornaamwoord is hier onderwerp en mag niet wegvallen: {s}",
    # modale werkwoorden
    "mod_mustnt": "mustn’t = niet mogen (verbod): {s}", "mod_donthave": "don’t have to = niet hoeven: {s}", "mod_must": "must = moeten: {s}",
    "mod_can_perm": "Can/May I …? = Mag ik …? {s}", "mod_neednt": "needn’t = niet hoeven: {s}",
    "mod_have_to": "have to/has to = moeten: {s}", "mod_could": "could = kon (verleden tijd van can): {s}", "mod_had_to": "had to = moest: {s}",
    "mod_should": "should = zou moeten (advies): {s}", "mod_shouldnt": "shouldn’t = zou niet moeten: {s}",
    "mod_be_able": "Vervangende vorm voor can in de toekomst: will be able to. {s}", "mod_be_able_past": "Vervangende vorm voor kon: was/were able to. {s}",
    "mod_cant": "can’t = niet kunnen: {s}", "mod_not_allowed": "not be allowed to = niet mogen: {s}", "mod_be_allowed": "Vervangende vorm voor mogen in de toekomst: will be allowed to. {s}",
    # passive
    "pass_pres": "Passive in de present simple: am/is/are + voltooid deelwoord. {s}", "pass_past": "Passive in de past simple: was/were + voltooid deelwoord. {s}",
    "pass_fut": "Passive in de toekomende tijd: will be + voltooid deelwoord. {s}", "pass_prog": "Passive in de present continuous: am/is/are being + voltooid deelwoord. {s}",
    "pass_perf": "Passive in de present perfect: has/have been + voltooid deelwoord. {s}", "pass_mod": "Passive met een modaal werkwoord: modaal werkwoord + be + voltooid deelwoord. {s}",
    "pass_pastprog": "Passive in de past continuous: was/were being + voltooid deelwoord. {s}", "pass_pastperf": "Passive in de past perfect: had been + voltooid deelwoord. {s}",
    "pass_rule": "Het lijdend voorwerp wordt onderwerp, het werkwoord blijft in dezelfde tijd als be + voltooid deelwoord, de handelende persoon komt na by: {s}",
    # reported speech
    "rs_is_was": "Tijden een stap terug: am/is → was. Pas de voornaamwoorden aan. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Indirecte vraag: woordvolgorde als in een gewone zin (onderwerp vóór werkwoord), ja/nee-vragen met if. {s}",
    "rs_cmd": "Indirect bevel of verzoek: told + persoon + to + hele werkwoord, verbod met not to. {s}",
    # gerund / infinitive
    "gerund_verb": "Na “{w}” komt de gerund (-ing): {s}", "inf_verb": "Na “{w}” komt to + hele werkwoord: {s}",
    "gerund_prep": "Na een voorzetsel (hier “{w}”) komt de gerund: {s}",
    # tags
    "tag_pos": "Bevestigende zin → ontkennende question tag met hetzelfde hulpwerkwoord: {s}",
    "tag_neg": "Ontkennende zin → bevestigende question tag: {s}", "tag_special": "Uitzondering: {s}",
    # verbindingswoorden
    "link_reason": "because = omdat: {s}", "link_contrast": "but = maar: {s}", "link_although": "although/even though = hoewel (+ zin): {s}",
    "link_however": "However = maar / echter (aan het begin van de zin, met komma): {s}", "link_despite": "despite = ondanks (+ zelfstandig naamwoord of -ing): {s}",
    "link_result": "so = dus / daarom: {s}", "link_or": "or = of: {s}", "link_therefore": "Therefore = daarom: {s}",
    "link_whereas": "whereas = terwijl (tegenstelling): {s}", "link_so_that": "so that = zodat: {s}", "link_then": "Then = dan / daarna: {s}",
    "link_moreover": "Moreover = bovendien: {s}", "link_unless": "unless = tenzij: {s}",
    "word_order": "Woordvolgorde: onderwerp – werkwoord – lijdend voorwerp – plaats – tijd: {s}",
    # lidwoorden
    "art_general": "Bij een algemene uitspraak staat er geen lidwoord: {s}", "art_general_pl": "Algemene uitspraak in het meervoud zonder lidwoord: {s}",
    "art_unique": "the voor iets wat er maar één van is: {s}", "art_sport": "Vóór sporten staat geen lidwoord: {s}",
    "art_instrument": "Vóór muziekinstrumenten staat the: {s}", "art_institution": "go to school, be in hospital – zonder lidwoord: {s}",
    "art_specific": "the voor iets bepaalds dat beide mensen kennen: {s}", "art_job": "Vóór beroepen staat a/an: {s}", "art_meal": "Vóór maaltijden staat geen lidwoord: {s}",
    "art_river": "Rivieren krijgen the: {s}", "art_country": "De meeste landen hebben geen lidwoord: {s}", "art_country_the": "the bij landen met States, Kingdom of Republic: {s}",
    # getallen, datum, tijd, geld
    "num": "{n} = {w}", "ord": "{n} = {w}. Uitzonderingen: first, second, third, fifth, ninth, twelfth.",
    "date": "De datum zeg je met een rangtelwoord: {s}", "days_list": "De dagen van de week: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "De maanden: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Dagen en maanden schrijf je in het Engels met een hoofdletter: {w}.",
    "time_oclock": "Heel uur: … o’clock.", "time_half": "Let op: half past three = half vier (3.30 uur).",
    "time_qtr": "quarter past = kwart over, quarter to = kwart voor.", "time_5": "Tot het halve uur: … past, daarna: … to.",
    "price": "Prijzen: {s}",
    # woordenschat
    "v_to_en": "Hoe zeg je “{w}” in het Engels?", "v_to_l1": "Wat betekent “{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Welk woord hoort er niet bij?", "v_odd_e": "“{w}” hoort bij het thema {g}, de andere bij het thema {g2}.",
    "v_group": "Bij welk thema hoort “{w}”?", "v_group_e": "{w} = {tr} (thema {g})",
    "v_spell": "Hoe schrijf je “{tr}” goed in het Engels?", "v_spell_e": "Goed is “{w}” ({tr}).",
    # lezen, gesprekken, situaties
    "read": "Lees de tekst en beantwoord de vraag:", "rd_e": "In de tekst staat: “{s}”", "rd_true": "Alleen deze zin past bij de tekst.",
    "rd_text": "Het antwoord staat in de tekst.",
    "dia": "Welk antwoord past?", "dia_e": "Op “{a}” past: “{b}”",
    "sit_q": "{s} Wat zeg je?", "sit_e": "Goed is: “{s}” {why}",
    "sit_cola": "Je bent in een café en wilt een cola.", "sit_late": "Je komt te laat in de les.",
    "sit_way_station": "Je vraagt een vrouw de weg naar het station.", "sit_price": "Je wilt weten wat iets kost.",
    "sit_name": "Je wilt weten hoe een nieuw kind heet.", "sit_repeat": "Je hebt iets niet verstaan en vraagt of het nog een keer gezegd kan worden.",
    "sit_spell": "Je wilt weten hoe je een woord spelt.", "sit_help": "Je hebt hulp nodig en vraagt erom.",
    "sit_birthday": "Je vriendin is vandaag jarig.", "sit_toilet": "Je zoekt het toilet.",
    "sit_open_window": "Het is warm. Je wilt vragen of je het raam open mag doen.", "sit_understand": "Je begrijpt een vraag niet.",
    "sit_meet": "Je leert iemand kennen en begroet die persoon.", "sit_thanks": "Je bedankt iemand hartelijk.",
    "sit_weather": "Je vraagt hoe het weer vandaag is.", "sit_hungry": "Je zegt dat je honger hebt.", "sit_cold_room": "Je zegt dat je het koud hebt.",
    "sit_age": "Je zegt dat je dertien jaar bent.", "sit_like_better": "Je zegt dat je thee lekkerder vindt dan koffie.",
    "sit_look_forward": "Je schrijft dat je je erop verheugt je penvriendin te zien.", "sit_borrow": "Je wilt de fiets van je vriend lenen.",
    "sit_since_years": "Je zegt dat je hier al drie jaar woont.", "sit_become": "Je zegt dat je dierenarts wilt worden.",
    "sit_get_present": "Je vertelt dat je voor je verjaardag een fiets hebt gekregen.", "sit_mobile": "Je wilt even de mobiele telefoon van een vriend gebruiken.",
    "sit_ticket": "Je koopt een enkeltje naar Londen.", "sit_menu": "Jullie willen in het restaurant de menukaart zien.",
    "sit_cheaper": "In de winkel is iets te duur. Je vraagt naar iets goedkopers.", "sit_ill": "Je zegt dat je je niet goed voelt.",
    "sit_agree": "Je zegt dat je het met iemand eens bent.", "sit_opinion": "Je zegt dat je het idee volgens jou geweldig vindt.",
    "sit_wait": "Je vraagt iemand beleefd om even te wachten.",
    "why_cola": "Met please is het verzoek beleefd.", "why_name": "“How are you called?” is letterlijk vertaald uit het Nederlands (Hoe heet je?).",
    "why_price": "Wat kost …? = How much is …? De woordvolgorde “How much costs …” is fout.",
    "why_weather": "Het is What’s the weather like? (niet How … like).", "why_hungry": "In het Engels: I’m hungry (niet “I have hunger”).",
    "why_cold_room": "In het Engels: I’m cold (niet “I have cold”).", "why_age": "Je leeftijd zeg je met be: I’m thirteen (years old).",
    "why_like_better": "prefer … to … = liever hebben dan.", "why_look_forward": "Na look forward to komt -ing.",
    "why_borrow": "borrow = lenen (van iemand), lend = uitlenen (aan iemand).", "why_since_years": "al … jaar (tot nu) = for + present perfect.",
    "why_become": "Vóór een beroep staat a/an: become a vet (in het Nederlands zonder lidwoord: dierenarts worden).",
    "why_get_present": "Een afgelopen moment (je verjaardag) → past simple: I got.",
    "why_mobile": "mobiele telefoon = mobile (phone).", "why_menu": "menukaart = menu, niet card.",
    "why_agree": "Het is I agree (zonder am).", "why_opinion": "“volgens mij / naar mijn mening” = in my opinion.",
    "why_ill": "Het is I don’t feel well (zonder me).", "why_thanks": "Thank you very much is de gewone vorm.",
    "why_meet": "meet = ontmoeten, meat = vlees.", "why_understand": "Ontkenning met don’t: I don’t understand.",
    "v_colour_q": "Welke kleur is dit?", "v_what_is": "Wat is dit in het Engels?", "v_weather_q": "Wat voor weer is het?", "v_pic_label": "plaatje",
}

THEME = {"colours": "kleuren", "school": "schoolspullen", "animals": "dieren", "family": "familie", "body": "lichaam", "food": "eten en drinken",
         "clothes": "kleding", "weather": "weer", "seasons": "seizoenen", "house": "huis", "free_time": "vrije tijd en sport",
         "town": "in de stad", "transport": "vervoer", "jobs": "beroepen", "feelings": "gevoelens", "subjects": "schoolvakken",
         "routine": "dagindeling", "holidays": "vakantie en reizen", "media": "media en techniek", "environment": "milieu",
         "health": "gezondheid", "shopping": "winkelen", "verbs_basic": "bezigheden", "adjectives": "eigenschappen",
         "work": "werk en beroep", "society": "maatschappij en politiek", "technology": "wetenschap en techniek"}

NL = {
    # work
    "job application": "de sollicitatie", "interview": "het sollicitatiegesprek", "CV": "het cv", "salary": "het salaris", "experience": "de ervaring",
    "colleague": "de collega", "boss": "de baas", "employee": "de werknemer", "part-time job": "de bijbaan / de parttimebaan",
    "full-time job": "de voltijdbaan", "skills": "de vaardigheden", "career": "de loopbaan / de carrière", "work experience": "de snuffelstage / de werkervaring",
    "training": "de opleiding", "company": "het bedrijf", "office": "het kantoor", "apply": "solliciteren", "earn": "verdienen", "unemployed": "werkloos",
    "qualifications": "de diploma’s / de kwalificaties",
    # society
    "government": "de regering", "election": "de verkiezing", "vote": "stemmen", "law": "de wet", "rights": "de rechten", "poverty": "de armoede",
    "equality": "de gelijkheid", "democracy": "de democratie", "citizen": "de burger", "volunteer": "de vrijwilliger",
    "charity": "het goede doel", "community": "de gemeenschap", "protest": "het protest", "opinion": "de mening",
    "discrimination": "de discriminatie", "tolerance": "de verdraagzaamheid", "freedom of speech": "de vrijheid van meningsuiting", "politician": "de politicus",
    # technology
    "invention": "de uitvinding", "research": "het onderzoek", "scientist": "de wetenschapper", "artificial intelligence": "de kunstmatige intelligentie",
    "robot": "de robot", "data": "de gegevens", "privacy": "de privacy", "device": "het apparaat", "experiment": "het experiment", "discovery": "de ontdekking",
    "software": "de software", "network": "het netwerk", "cyberbullying": "het digitaal pesten", "fake news": "het nepnieuws", "online banking": "het internetbankieren",
    "screen time": "de schermtijd", "virtual reality": "de virtuele werkelijkheid", "update": "de update",
    # colours
    "red": "rood", "blue": "blauw", "green": "groen", "yellow": "geel", "orange": "oranje", "purple": "paars", "pink": "roze", "brown": "bruin",
    "black": "zwart", "white": "wit", "grey": "grijs",
    # school
    "pen": "de pen", "pencil": "het potlood", "rubber": "het gum", "ruler": "de liniaal", "book": "het boek", "exercise book": "het schrift",
    "schoolbag": "de schooltas", "pencil case": "de etui", "desk": "het bureau / de tafel", "chair": "de stoel", "board": "het bord",
    "scissors": "de schaar", "glue": "de lijm", "sharpener": "de puntenslijper", "classroom": "het klaslokaal", "teacher": "de leraar / de juf / de meester",
    "timetable": "het rooster", "felt tip": "de stift", "calculator": "de rekenmachine", "dictionary": "het woordenboek",
    # animals
    "dog": "de hond", "cat": "de kat", "horse": "het paard", "cow": "de koe", "pig": "het varken", "sheep": "het schaap", "mouse": "de muis",
    "rabbit": "het konijn", "bird": "de vogel", "fish": "de vis", "duck": "de eend", "frog": "de kikker", "lion": "de leeuw", "tiger": "de tijger",
    "elephant": "de olifant", "monkey": "de aap", "giraffe": "de giraf", "snake": "de slang", "bear": "de beer", "guinea pig": "de cavia",
    "hamster": "de hamster", "chicken": "de kip", "bee": "de bij", "butterfly": "de vlinder", "squirrel": "de eekhoorn", "owl": "de uil",
    # family
    "mother": "de moeder", "father": "de vader", "sister": "de zus", "brother": "de broer", "grandmother": "de oma",
    "grandfather": "de opa", "aunt": "de tante", "uncle": "de oom", "cousin": "de neef / de nicht", "parents": "de ouders",
    "son": "de zoon", "daughter": "de dochter", "baby": "de baby", "grandparents": "de grootouders", "twins": "de tweeling",
    # body
    "head": "het hoofd", "hair": "het haar", "eye": "het oog", "ear": "het oor", "nose": "de neus", "mouth": "de mond", "tooth": "de tand",
    "arm": "de arm", "hand": "de hand", "finger": "de vinger", "leg": "het been", "foot": "de voet", "knee": "de knie", "back": "de rug",
    "stomach": "de buik", "neck": "de nek", "shoulder": "de schouder", "face": "het gezicht", "toe": "de teen",
    # food
    "bread": "het brood", "butter": "de boter", "cheese": "de kaas", "milk": "de melk", "water": "het water", "juice": "het sap",
    "apple": "de appel", "banana": "de banaan", "orange juice": "het sinaasappelsap", "egg": "het ei", "potato": "de aardappel",
    "carrot": "de wortel", "tomato": "de tomaat", "rice": "de rijst", "cake": "de taart", "chocolate": "de chocola", "ice cream": "het ijs",
    "sandwich": "de boterham", "soup": "de soep", "tea": "de thee", "sausage": "de worst", "salad": "de salade", "strawberry": "de aardbei",
    "honey": "de honing", "jam": "de jam", "pasta": "de pasta", "biscuit": "het koekje", "pear": "de peer", "grapes": "de druiven",
    "onion": "de ui", "meat": "het vlees", "sweets": "het snoep",
    # clothes
    "T-shirt": "het T-shirt", "jumper": "de trui", "trousers": "de broek", "jeans": "de spijkerbroek", "skirt": "de rok", "dress": "de jurk",
    "shoes": "de schoenen", "socks": "de sokken", "jacket": "het jack / de jas", "coat": "de (winter)jas", "hat": "de hoed", "cap": "de pet",
    "scarf": "de sjaal", "gloves": "de handschoenen", "boots": "de laarzen", "shorts": "de korte broek", "shirt": "het overhemd",
    "pyjamas": "de pyjama", "trainers": "de sportschoenen", "swimsuit": "het badpak",
    # weather, seasons
    "sunny": "zonnig", "rainy": "regenachtig", "snowy": "besneeuwd", "windy": "winderig", "cloudy": "bewolkt", "foggy": "mistig", "stormy": "stormachtig",
    "hot": "heet", "cold": "koud", "warm": "warm", "rain": "de regen", "snow": "de sneeuw", "wind": "de wind", "cloud": "de wolk",
    "thunderstorm": "het onweer", "rainbow": "de regenboog",
    "spring": "de lente", "summer": "de zomer", "autumn": "de herfst", "winter": "de winter",
    # house
    "kitchen": "de keuken", "bathroom": "de badkamer", "bedroom": "de slaapkamer", "living room": "de woonkamer", "garden": "de tuin",
    "hall": "de gang / de hal", "stairs": "de trap", "window": "het raam", "door": "de deur", "wall": "de muur", "floor": "de vloer", "roof": "het dak",
    "garage": "de garage", "bed": "het bed", "sofa": "de bank", "table": "de tafel", "cupboard": "de kast", "wardrobe": "de kledingkast",
    "shelf": "de plank", "lamp": "de lamp", "fridge": "de koelkast", "cooker": "het fornuis", "shower": "de douche", "bath": "het bad",
    "armchair": "de leunstoel", "carpet": "het tapijt",
    # free time
    "football": "voetbal", "tennis": "tennis", "swimming": "zwemmen", "riding": "paardrijden", "reading": "lezen", "dancing": "dansen",
    "painting": "schilderen", "cycling": "fietsen", "skating": "schaatsen / skeeleren", "chess": "schaken", "guitar": "de gitaar", "piano": "de piano",
    "drums": "het drumstel", "basketball": "basketbal", "hockey": "hockey", "volleyball": "volleybal", "judo": "judo", "climbing": "klimmen",
    "gymnastics": "turnen", "skiing": "skiën",
    # town
    "station": "het station", "bus stop": "de bushalte", "supermarket": "de supermarkt", "baker’s": "de bakkerij", "library": "de bibliotheek",
    "museum": "het museum", "hospital": "het ziekenhuis", "police station": "het politiebureau", "post office": "het postkantoor", "cinema": "de bioscoop",
    "park": "het park", "church": "de kerk", "swimming pool": "het zwembad", "café": "het café", "bank": "de bank (geld)", "sports centre": "het sportcentrum",
    "shopping centre": "het winkelcentrum", "bridge": "de brug", "street": "de straat", "zoo": "de dierentuin", "town hall": "het stadhuis / het gemeentehuis",
    "chemist’s": "de drogist / de apotheek",
    # transport
    "car": "de auto", "bus": "de bus", "train": "de trein", "bike": "de fiets", "plane": "het vliegtuig", "ship": "het schip",
    "underground": "de metro", "taxi": "de taxi", "tram": "de tram", "motorbike": "de motor", "lorry": "de vrachtwagen", "boat": "de boot",
    "helicopter": "de helikopter", "scooter": "de scooter / de step",
    # jobs
    "doctor": "de arts / de dokter", "nurse": "de verpleegkundige", "police officer": "de politieagent",
    "firefighter": "de brandweerman / de brandweervrouw", "vet": "de dierenarts", "farmer": "de boer / de boerin",
    "cook": "de kok", "baker": "de bakker", "shop assistant": "de verkoper / de verkoopster", "pilot": "de piloot",
    "bus driver": "de buschauffeur", "mechanic": "de monteur", "hairdresser": "de kapper",
    "waiter": "de ober", "engineer": "de ingenieur", "artist": "de kunstenaar", "journalist": "de journalist",
    "dentist": "de tandarts", "lawyer": "de advocaat",
    # feelings
    "happy": "blij", "sad": "verdrietig", "angry": "boos", "tired": "moe", "hungry": "hongerig", "thirsty": "dorstig", "bored": "verveeld",
    "excited": "opgewonden (van blijdschap)", "scared": "bang", "nervous": "zenuwachtig", "proud": "trots", "surprised": "verrast", "worried": "bezorgd",
    "lonely": "eenzaam",
    # subjects
    "maths": "wiskunde / rekenen", "English": "Engels", "German": "Duits", "art": "tekenen / kunst", "music": "muziek", "PE": "gym / lichamelijke opvoeding", "history": "geschiedenis",
    "geography": "aardrijkskunde", "biology": "biologie", "chemistry": "scheikunde", "physics": "natuurkunde", "French": "Frans", "RE": "godsdienst / levensbeschouwing",
    "drama": "drama", "computing": "informatica",
    # routine
    "get up": "opstaan", "get dressed": "je aankleden", "have breakfast": "ontbijten", "go to school": "naar school gaan", "have lunch": "lunchen",
    "do homework": "huiswerk maken", "watch TV": "tv kijken", "go to bed": "naar bed gaan", "brush your teeth": "je tanden poetsen", "have a shower": "douchen",
    "tidy your room": "je kamer opruimen", "feed the cat": "de kat eten geven", "walk the dog": "de hond uitlaten", "make your bed": "je bed opmaken",
    "have dinner": "avondeten",
    # holidays
    "beach": "het strand", "sea": "de zee", "mountain": "de berg", "river": "de rivier", "lake": "het meer", "forest": "het bos", "island": "het eiland",
    "tent": "de tent", "suitcase": "de koffer", "passport": "het paspoort", "ticket": "het kaartje", "map": "de kaart / de plattegrond", "hotel": "het hotel",
    "campsite": "de camping", "sightseeing": "de bezienswaardigheden bekijken", "souvenir": "het souvenir", "sunglasses": "de zonnebril", "postcard": "de ansichtkaart",
    # media
    "smartphone": "de smartphone", "laptop": "de laptop", "screen": "het scherm", "keyboard": "het toetsenbord", "app": "de app", "website": "de website",
    "password": "het wachtwoord", "message": "het bericht", "download": "downloaden", "charger": "de oplader", "headphones": "de koptelefoon",
    "social media": "de sociale media", "selfie": "de selfie", "printer": "de printer", "search engine": "de zoekmachine", "battery": "de accu / de batterij",
    # environment
    "pollution": "de vervuiling", "rubbish": "het afval / het vuilnis", "recycling": "het recyclen", "climate change": "de klimaatverandering", "energy": "de energie",
    "waste": "de verspilling / het afval", "plastic": "het plastic", "solar power": "de zonne-energie", "flood": "de overstroming", "drought": "de droogte",
    "environment": "het milieu", "protect": "beschermen", "wind farm": "het windmolenpark", "greenhouse gas": "het broeikasgas", "deforestation": "de ontbossing",
    "endangered species": "de bedreigde diersoort", "public transport": "het openbaar vervoer", "renewable energy": "de duurzame energie",
    # health
    "headache": "de hoofdpijn", "a cold": "een verkoudheid", "fever": "de koorts", "cough": "de hoest", "sore throat": "de keelpijn",
    "medicine": "het medicijn", "appointment": "de afspraak", "injury": "de blessure / de verwonding", "stomach ache": "de buikpijn", "plaster": "de pleister",
    "temperature": "de temperatuur / de koorts", "toothache": "de kiespijn", "healthy": "gezond", "ill": "ziek",
    # shopping
    "price": "de prijs", "cheap": "goedkoop", "expensive": "duur", "receipt": "de kassabon", "size": "de maat", "try on": "passen",
    "change": "het wisselgeld", "sale": "de uitverkoop", "cash": "het contante geld", "credit card": "de creditcard", "customer": "de klant",
    "changing room": "de paskamer", "discount": "de korting", "pay": "betalen", "queue": "de rij",
    # verbs
    "run": "rennen", "jump": "springen", "swim": "zwemmen", "sing": "zingen", "dance": "dansen", "read": "lezen", "write": "schrijven", "draw": "tekenen",
    "eat": "eten", "drink": "drinken", "sleep": "slapen", "play": "spelen", "listen": "luisteren", "speak": "spreken", "open": "openen",
    "close": "sluiten", "help": "helpen", "buy": "kopen", "ride": "rijden", "climb": "klimmen",
    # adjectives
    "big": "groot", "small": "klein", "old": "oud", "new": "nieuw", "young": "jong", "long": "lang", "short": "kort", "fast": "snel", "slow": "langzaam",
    "easy": "makkelijk", "difficult": "moeilijk", "loud": "luid", "quiet": "stil", "clean": "schoon", "dirty": "vies",
    "full": "vol", "empty": "leeg", "heavy": "zwaar", "light": "licht (gewicht)", "strong": "sterk", "weak": "zwak", "friendly": "vriendelijk", "funny": "grappig",
    # pictures
    "flower": "de bloem", "ball": "de bal", "cup": "het kopje", "star": "de ster", "moon": "de maan", "umbrella": "de paraplu", "tree": "de boom",
    "house": "het huis", "heart": "het hart", "button": "de knoop",
}

# valse vrienden: (Nederlands woord, goed Engels, valse vriend, betekenis van de valse vriend)
FALSE_FRIENDS = [
    ("eventueel", "possibly", "eventually", "uiteindelijk"), ("actueel", "current", "actual", "werkelijk"), ("braaf", "well-behaved", "brave", "dapper"),
    ("de chef", "boss", "chef", "kok"), ("sympathiek", "nice / likeable", "sympathetic", "meelevend"), ("de map", "folder", "map", "landkaart"),
    ("slim", "clever", "slim", "slank"), ("de fabriek", "factory", "fabric", "stof"), ("de brand", "fire", "brand", "merk"),
    ("de gift", "donation", "gift", "cadeau"), ("ik wil", "I want", "I will", "ik zal"), ("het recept (koken)", "recipe", "receipt", "kassabon"),
    ("controleren", "check", "control", "beheersen / besturen"),
    ("het gymnasium", "grammar school", "gymnasium", "sportzaal"), ("raar", "strange", "rare", "zeldzaam"), ("de slang", "snake", "slang", "straattaal"),
    ("de wand", "wall", "wand", "toverstaf"), ("de chips", "crisps", "chips", "patat"), ("de stage", "work placement / internship", "stage", "podium"),
    ("ordinair", "vulgar", "ordinary", "gewoon"), ("het biljoen", "trillion", "billion", "miljard"), ("de reclame", "advertisement", "reclaim", "terugeisen"),
    ("het cijfer (school)", "mark / grade", "cipher", "geheimschrift"), ("de pocket", "paperback", "pocket", "zak (in kleding)"),
    ("solliciteren", "apply (for a job)", "solicit", "werven / om iets vragen"), ("de kast", "cupboard", "cast", "gips / rolverdeling"),
    ("de bank (meubel)", "sofa", "bank", "bank (geld)"), ("de pop", "doll", "pop", "popmuziek"), ("de mening", "opinion", "meaning", "betekenis"),
    ("bekomen", "recover", "become", "worden"),
]

# phrasal verbs: betekenis in het Nederlands
PHRASAL_L1 = {
    "look after": "zorgen voor", "give up": "opgeven", "find out": "uitzoeken / ontdekken", "put on": "aantrekken", "take off": "uittrekken",
    "turn on": "aanzetten", "turn off": "uitzetten", "look up": "opzoeken (in een woordenboek)", "get on with": "goed opschieten met",
    "run out of": "door iets heen zijn", "come across": "toevallig vinden", "set off": "vertrekken / op weg gaan", "pick up": "ophalen",
    "look forward to": "zich verheugen op", "grow up": "opgroeien", "break down": "pech krijgen", "fill in": "invullen", "go on": "doorgaan",
    "wake up": "wakker worden", "get up": "opstaan", "sit down": "gaan zitten", "call back": "terugbellen", "throw away": "weggooien",
    "put off": "uitstellen", "carry on": "doorgaan", "show off": "opscheppen", "make up": "verzinnen", "check in": "inchecken",
    "turn down": "zachter zetten", "look for": "zoeken",
}

# situaties: zelfde sleutels als en_read.Read.SIT; typische fouten van Nederlandstaligen
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I get a cola.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m early.", "You are late.", "Excuse me, it’s late."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "What costs this?"]),
    ("name", "What’s your name?", ["How are you called?", "How do you call?", "Who name are you?"]),
    ("repeat", "Could you say that again, please?", ["Can you speak again, please?", "Say it new!", "What do you mean with that?"]),
    ("spell", "How do you spell that?", ["How do you letter that?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["Good birthday!", "Congratulations with your birthday!", "Happy party!"]),
    ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where is the WC-room?", "Where can I make toilet?", "Toilet is where?"]),
    ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "May I the window open?"]),
    ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I understand it not.", "Sorry, I am not understanding you never."]),
    ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
    ("thanks", "Thank you very much.", ["Thank you very well.", "Many thanks very.", "Please very much."]),
    ("weather", "What’s the weather like today?", ["How is the weather like today?", "What weather is it today?", "Is today weather?"]),
    ("hungry", "I’m hungry.", ["I have hunger.", "I am hunger.", "I make hungry."]),
    ("cold_room", "I’m cold.", ["I have it cold.", "I have cold.", "It is me cold."]),
    ("age", "I’m thirteen years old.", ["I have thirteen years.", "I am thirteen years.", "I’m thirteen old years."]),
    ("like_better", "I prefer tea to coffee.", ["I like tea more than coffee better.", "I prefer tea than coffee.", "I find tea tastier then coffee."]),
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I am rejoicing to see you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Give your bike me."]),
    ("since_years", "I have lived here for three years.", ["I live here for three years.", "I live here since three years.", "I am living here already three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I’d like to will a vet."]),
    ("get_present", "I got a bike for my birthday.", ["I have got a bike for my birthday last year.", "I have gotten a bike on my birthday last year.", "I became a bike for my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your mobiel?", "Can I use your handy?", "Can I take your telephone mobile?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A one ticket for London, please.", "A ticket alone to London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the card, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something more cheap?", "Is there cheaper?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel me bad.", "I am not good feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I give you right."]),
    ("opinion", "In my opinion, it’s a great idea.", ["After my opinion, it’s a great idea.", "In my meaning, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you await a moment?", "You can wait a moment!"]),
]

DIA_FIX = {"I’m from Germany.": "I’m from the Netherlands."}

T.update({
    "phrasal_q": "Vul het phrasal verb in ({de}):", "phrasal": "{w} = {de}. Het partikel verandert de betekenis: {s}",
    "wf_noun": "Welk zelfstandig naamwoord hoort bij “{w}”?", "wf_adj": "Welk bijvoeglijk naamwoord hoort bij “{w}”?", "wf_opp": "Wat is het tegenovergestelde van “{w}”?",
    "wf_person": "Hoe heet de persoon bij “{w}”?",
    "wf_e_noun": "{w} → {form}. Zelfstandige naamwoorden maak je vaak met -tion, -ment, -ness, -ity, -dom, -ship of -hood.",
    "wf_e_adj": "{w} → {form}. Bijvoeglijke naamwoorden maak je vaak met -ful, -ous, -able, -al of -y.",
    "wf_e_opp": "{w} → {form}. Tegenstellingen maak je met un-, in-, im-, il-, ir-, dis- of mis-; welk voorvoegsel past, moet je leren.",
    "wf_e_person": "{w} → {form}. Personen maak je met -er, -or, -ist of -ian.",
    "part_q": "Welke zin met een deelwoord betekent hetzelfde? “{s}”",
    "part_pres": "Actieve betekenis (who is … / who …): present participle (-ing): {s}",
    "part_past": "Passieve betekenis (which was … / which are …): past participle (voltooid deelwoord): {s}",
    "part_adv": "De bijzin wordt een -ing-vorm als beide delen hetzelfde onderwerp hebben (ontkenning: Not + -ing): {s}",
    "part_adv_perf": "Iets wat eerder gebeurde (after he had …): Having + voltooid deelwoord: {s}",
    "coll": "Vaste woordcombinatie (collocatie) die je als geheel leert: {s}",
    "wish_now": "Wens over nu: I wish + past simple (bij be vaak were): {s}",
    "wish_past": "Spijt over het verleden: I wish + past perfect (had + voltooid deelwoord): {s}",
    "wish_would": "Ergernis over wat een ander doet: I wish + would + hele werkwoord: {s}",
    "report_time": "Indirecte rede: {d}",
    "rs_time": "In de indirecte rede veranderen tijd- en plaatsaanduidingen vaak: {w} → {form}.",
    "formal_q": "Welke zin past in een formele brief of e-mail?",
    "formal_greet": "Formele aanhef als je de naam niet kent: {s}",
    "formal_close_ff": "Na “Dear Sir or Madam” sluit je af met “Yours faithfully”: {s}",
    "formal_close_s": "Na “Dear Mr/Ms …” (met naam) sluit je af met “Yours sincerely”: {s}",
    "formal_purpose": "De reden van je brief noem je beleefd en volledig: {s}",
    "formal_end": "Typische formele slotzin: {s}",
    "formal_request": "Beleefd verzoek met would/could in plaats van een bevel: {s}",
    "formal_decline": "Beleefd afzeggen met “I am afraid …” en zonder korte vormen: {s}",
    "formal_thanks": "Formeel bedanken met verwijzing naar de brief: {s}",
    "formal_complain": "Zakelijke klacht zonder onbeleefde woorden: {s}",
    "formal_attach": "Formele verwijzing naar een bijlage: {s}",
    "formal_apology": "Formele verontschuldiging met “apologise”: {s}",
    "formal_offer": "Formeel aanbod voor vragen: {s}",
    "err_since_for": "since staat bij een tijdstip, for bij een tijdsduur; “al … (tot nu)” → present perfect: {s}",
    "err_look_forward": "look forward to + -ing (to is hier een voorzetsel): {s}",
    "err_good_at": "good at = goed in: {s}", "err_past": "Bij yesterday staat de past simple; na did komt het hele werkwoord: {s}",
    "err_ps_neg": "he/she/it: doesn’t + hele werkwoord (zonder -s): {s}", "err_there_are": "“Er is / er zijn” = there is/there are; people is meervoud: a lot of people: {s}",
    "err_interested": "interested in = geïnteresseerd in (interesting = interessant): {s}", "err_discuss": "discuss staat zonder about: {s}",
    "err_age": "Je leeftijd zeg je met be: I’m 15 (years old): {s}", "err_if1": "In de if-zin staat geen will: {s}",
    "err_word_order": "Woordvolgorde: onderwerp – werkwoord – lijdend voorwerp/plaats – manier – tijd: {s}", "err_explain": "explain something to somebody: {s}",
    "err_than": "Bij een vergelijking staat than (niet as of then): {s}", "err_news": "news is in het Engels enkelvoud: {s}",
    "err_information": "information heeft geen meervoud en geen lidwoord a: {s}", "err_advice": "advice heeft geen meervoud; “een advies” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = gewend zijn aan: {s}", "err_everybody": "everybody heeft een werkwoord in het enkelvoud: {s}",
    "err_agree": "agree is een werkwoord, dus zonder am: I agree with you: {s}", "err_make_let": "make/let + persoon + hele werkwoord zonder to: {s}",
    "err_want_you": "want + persoon + to + hele werkwoord (niet want that): {s}", "err_afraid": "afraid of = bang voor: {s}",
    "err_depend": "depend on = afhangen van: {s}", "err_enjoy": "enjoy heeft een lijdend voorwerp nodig; over jezelf: enjoy yourself: {s}",
    "err_any": "In het Engels is er geen dubbele ontkenning: don’t … any: {s}", "err_lend": "lend = uitlenen, borrow = lenen (van iemand): {s}",
    "mperf_must": "must have + voltooid deelwoord = moet … hebben (sterk vermoeden over het verleden): {s}",
    "mperf_cant": "can’t have + voltooid deelwoord = kan niet … hebben (het is onmogelijk): {s}",
    "mperf_might": "might/may have + voltooid deelwoord = zou … kunnen hebben (misschien): {s}",
    "mperf_should": "should have + voltooid deelwoord = had … moeten (kritiek, spijt): {s}",
    "mperf_shouldnt": "shouldn’t have + voltooid deelwoord = had niet … moeten: {s}",
    "mperf_could": "could have + voltooid deelwoord = had … kunnen (kans die je niet hebt benut): {s}",
    "num_sum": "Reken in het Engels:", "num_sum_e": "{s} – in het Engels: {w}",
    "err_when_as": "Voor een periode in het verleden (“toen”) gebruik je when: {s}",
})

T.update({
    "adv_choose": "Welke zin is goed?",
    "rv_q": "Geef weer met het passende werkwoord (reporting verb): {d}",
    "pr_q": "Zet in de passive met een reporting verb: {d}",
    "inv": "Staat een ontkennend of beperkend woord (never, rarely, little, at no time, under no circumstances …) aan het begin van de zin, dan volgt de woordvolgorde van een vraag (hulpwerkwoord vóór het onderwerp): {s}",
    "inv_only": "Na Only then / Only when / Only by / Not until aan het begin van de zin heeft de hoofdzin de woordvolgorde van een vraag: {s}",
    "inv_notonly": "Not only aan het begin: hulpwerkwoord vóór het onderwerp, daarna but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect met inversie (nauwelijks … of): {s}",
    "inv_so": "So + bijvoeglijk naamwoord aan het begin: werkwoord vóór het onderwerp, daarna that: {s}",
    "inv_cond": "Formele voorwaardezin zonder if: Had, Should of Were staat vooraan: {s}",
    "cleft_it": "Nadruk met It is/was … that/who (cleft sentence): het benadrukte deel staat na It is/was: {s}",
    "cleft_what": "Nadruk met What/All …, daarna is/was: Wat ik nodig heb, is … = What I need is …: {s}",
    "mixed_pn": "Gemengde voorwaardezin: voorwaarde in het verleden (if + past perfect), gevolg nu (would + hele werkwoord): {s}",
    "mixed_np": "Gemengde voorwaardezin: blijvende voorwaarde nu (if + past simple), gevolg in het verleden (would have + voltooid deelwoord): {s}",
    "unreal_time": "It’s (high/about) time + onderwerp + past simple = het wordt hoog tijd dat …: {s}",
    "unreal_rather": "I’d rather + andere persoon + past simple = ik zou liever hebben dat je …: {s}",
    "unreal_rather_self": "I’d rather + hele werkwoord (zonder to) als het over jezelf gaat: {s}",
    "unreal_better": "had better (’d better) + hele werkwoord zonder to = je kunt beter …: {s}",
    "unreal_asif": "as if / as though + past simple (nu) of past perfect (verleden) voor iets wat niet waar is: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple voor een denkbeeldige situatie, daarna would: {s}",
    "fperf": "Future perfect (will have + voltooid deelwoord): vóór een moment in de toekomst is iets klaar, vaak met by: {s}",
    "fprog": "Future continuous (will be + -ing): op een moment in de toekomst is iets bezig: {s}",
    "rv_ing": "deny, admit, suggest + -ing-vorm: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + hele werkwoord: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + persoon + (not) to + hele werkwoord: {s}",
    "rv_prep": "Werkwoord + voorzetsel (apologise for, accuse of, congratulate on, insist on, dream of) + -ing-vorm: {s}",
    "rv_that": "complain, claim + that + tijden een stap terug (past simple → past perfect): {s}",
    "pr_inf": "Persoonlijke passive met een reporting verb: onderwerp + is said/believed/expected + to + hele werkwoord (tegelijk of later): {s}",
    "pr_perf": "Gebeurde het vóór het zeggen of denken, dan staat to have + voltooid deelwoord (passive: to have been + voltooid deelwoord): {s}",
    "pr_prog": "Voor iets wat nu bezig is: to be + -ing: {s}",
    "pr_it": "Onpersoonlijke passive: It is said/thought/known that …: {s}",
    "dc_contrast": "Tegenstelling: however, on the other hand, whereas: {s}",
    "dc_add": "Toevoeging: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Gevolg: as a result, therefore, so: {s}",
    "dc_cause": "Oorzaak: because, since + zin; because of, due to + zelfstandig naamwoord: {s}",
    "dc_concession": "Toegeving: although, even though + zin; despite, in spite of + zelfstandig naamwoord; nevertheless als zinsbijwoord: {s}",
    "dc_example": "Voorbeeld: for example, for instance, such as: {s}",
    "dc_conclusion": "Conclusie: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Doel: so that + zin, in order to + hele werkwoord: {s}",
    "dc_condition": "Voorwaarde: unless (= if not), provided that: {s}",
})
THEME.update({"global": "globalisering en migratie", "economy": "economie en financiën"})
NL.update({
    "globalisation": "de globalisering", "migration": "de migratie", "refugee": "de vluchteling", "immigrant": "de immigrant",
    "asylum": "het asiel", "border": "de grens", "citizenship": "het staatsburgerschap", "human rights": "de mensenrechten",
    "developing country": "het ontwikkelingsland", "inequality": "de ongelijkheid", "free trade": "de vrijhandel", "multinational company": "de multinational",
    "cultural diversity": "de culturele diversiteit", "identity": "de identiteit", "integration": "de integratie", "prejudice": "het vooroordeel",
    "minority": "de minderheid", "emigrate": "emigreren", "native speaker": "de moedertaalspreker", "heritage": "het (culturele) erfgoed",
    "economy": "de economie", "inflation": "de inflatie", "unemployment": "de werkloosheid", "tax": "de belasting", "income": "het inkomen",
    "profit": "de winst", "debt": "de schuld", "loan": "de lening", "interest rate": "de rente", "budget": "het budget",
    "consumer": "de consument", "supply and demand": "vraag en aanbod", "market": "de markt", "investment": "de investering",
    "shareholder": "de aandeelhouder", "recession": "de recessie", "wage": "het loon", "economic growth": "de economische groei",
    "industry": "de industrie", "bankruptcy": "het faillissement",
})


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "nl"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return NL.get(w)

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
        from nl_common import klok
        return klok(h % 12 or 12, m)

    def label_svg(self, svg):
        return svg


P = Pack()
