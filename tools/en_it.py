# -*- coding: utf-8 -*-
"""
Language pack: italiano (Italia) for the English generators (en_core, en_vocab, en_read).
Consegne e spiegazioni in italiano, si dà del tu all’alunno, frasi brevi. Virgolette « … » senza spazi.
"""
import re
from ws_common import svg_wrap  # noqa: F401

T = {
    # consegne
    "fill": "Completa:", "fill_neg": "Completa con la forma negativa:", "fill_q": "Completa la domanda:", "fill_fact": "Completa:",
    "fill_wh": "Quale parola interrogativa manca?", "fill_plural": "Completa con il plurale di «{w}»:", "fill_tag": "Completa con la question tag:",
    "fill_article": "Completa con l’articolo:", "no_article": "nessun articolo",
    "which_right": "Quale frase è corretta?", "which_q": "Quale domanda è corretta?", "which_order": "Quale frase ha l’ordine delle parole giusto?",
    "answer": "Quale risposta va bene?", "ff_to_en": "Come si dice «{w}» in inglese?", "ff_to_l1": "Che cosa significa la parola inglese «{w}»?",
    "ff_e": "«{w}» = {good}. Falso amico: {false} significa «{l1f}».", "ff_e2": "{w} = «{l1f}». Falso amico: «{l1}» in inglese si dice {good}.",
    "which_word": "Quale parola corrisponde alla definizione?", "look": "Guarda l’immagine:", "what_time": "Che ore sono?",
    "plural": "Qual è il plurale di «{w}»?", "he_form": "Qual è la forma di «{w}» con he, she e it?",
    "ing_form": "Qual è la forma in -ing di «{w}»?", "past_of": "Qual è il simple past di «{w}»?",
    "pp_of": "Qual è il participio passato (terza forma) di «{w}»?", "comp_of": "Qual è il comparativo di «{w}»?",
    "sup_of": "Qual è il superlativo di «{w}»?", "a_an_q": "Quale forma è corretta?",
    "num_word": "Come si scrive {n} in inglese?", "word_num": "Quale numero è «{w}»?", "ord_word": "Come si scrive {n} in lettere?",
    "ord_short": "Qual è l’abbreviazione di «{w}»?", "say_date": "Come si dice la data {d} in inglese?", "say_price": "Come si dice {n}?",
    "day_after": "Quale giorno viene dopo {w}?", "month_after": "Quale mese viene dopo {w}?", "month_n": "Come si chiama il {n}° mese dell’anno?",
    "spell_right": "Quale parola è scritta bene?", "to_passive": "Come si dice questa frase al passivo? «{s}»",
    "report": "{n} dice: «{d}»", "report_q": "{n} chiede: «{d}»", "report_cmd": "{n} dice: «{d}»",
    "near": "vicino", "far": "più lontano", "plural_w": "plurale", "singular_w": "singolare",
    # be, have got
    "be": "Con «{subj}» si usa «{form}»: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Negazione di be: am not, isn’t, aren’t. {s}",
    "be_q": "Nella domanda, be va prima del soggetto: {s}",
    "be_short": "Risposta breve con be: {s} Con Yes non si usa la forma contratta alla fine (Yes, I am).",
    "have_got": "Con he, she e it si dice has got; altrimenti have got: {s}",
    "have_got_neg": "Negazione: hasn’t got (he, she, it), altrimenti haven’t got. {s}",
    "have_got_q": "Domanda con have got: Has/Have va all’inizio, got resta dopo il soggetto. {s}",
    # plurale
    "plural_s": "Di solito si aggiunge -s: {sg} → {pl}.",
    "plural_es": "Dopo s, x, ch, sh e o si aggiunge -es: {sg} → {pl}.",
    "plural_ies": "Consonante + y: la y diventa -ies. {sg} → {pl}.",
    "plural_ves": "Alcune parole in -f o -fe fanno -ves: {sg} → {pl}.",
    "plural_irr": "Plurale irregolare da imparare: {sg} → {pl}.",
    "plural_same": "Singolare e plurale sono uguali: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "«an» davanti a un suono vocalico: {s}.", "a_an_a": "«a» davanti a un suono consonantico: {s}. Conta il suono, non la lettera.",
    # possessivi
    "poss_det": "Per «{who}» l’aggettivo possessivo è «{form}».",
    "gen_sg": "Il possesso con ’s: {s}.", "gen_pl": "Con il plurale in -s si mette solo l’apostrofo: {s}.", "gen_irr": "Un plurale senza -s prende ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = singolare, these/those = plurale; this/these = vicino, that/those = più lontano)",
    # present simple
    "ps_3sg": "He, she, it: non dimenticare la -s! {s}",
    "ps_base": "Con {subj} il verbo resta senza -s: {s}",
    "ps_spell": "{w} → {form}. Dopo s, x, ch, sh, o: -es. Consonante + y: -ies.",
    "ps_neg": "Negazione al present simple: doesn’t (he, she, it), altrimenti don’t + forma base. {s}",
    "ps_q": "Domanda al present simple con Does (he, she, it) o Do + forma base: {s}",
    "ps_short": "Risposta breve con do/does: {s}",
    "freq": "Gli avverbi di frequenza vanno prima del verbo: {s}",
    "freq_be": "Con be (am, is, are) l’avverbio di frequenza va dopo: {s}",
    # can
    "can_fact": "{s}", "can_form": "Dopo can: forma base, senza to e senza -s: {s}",
    "can_q": "Domanda con can: can va all’inizio, senza do: {s}", "can_short": "Risposta breve con can: {s}",
    # parole interrogative
    "wh_what": "What = che cosa, quale. {s}", "wh_where": "Where = dove. {s}", "wh_when": "When = quando. {s}", "wh_who": "Who = chi. {s}",
    "wh_why": "Why = perché. La risposta comincia spesso con Because. {s}", "wh_how": "How = come. {s}", "wh_how_old": "How old = quanti anni. {s}",
    "wh_how_many": "How many = quanti (numerabile). {s}", "wh_how_much": "How much = quanto / quanto costa. {s}", "wh_whose": "Whose = di chi. {s}",
    "wh_which": "Which = quale (tra più possibilità). {s}", "wh_what_time": "What time = a che ora. {s}", "wh_how_often": "How often = quanto spesso. {s}",
    "wh_how_long": "How long = quanto tempo. {s}",
    # preposizioni
    "pt_at": "at per le ore e i momenti precisi (at night, at the weekend): {s}",
    "pt_on": "on per i giorni e le date: {s}", "pt_in": "in per i mesi, gli anni, le stagioni e le parti della giornata: {s}",
    "pp_place": "La parola giusta per la posizione è «{w}».",
    # present continuous
    "prog": "Present continuous: am/is/are + -ing per un’azione in corso. {s}",
    "ing_spell": "{w} → {form}. La -e muta cade, -ie diventa -y, dopo una vocale breve accentata si raddoppia la consonante.",
    "prog_q": "Domanda: am/is/are prima del soggetto: {s}", "prog_neg": "Negazione: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "«{sig}» mostra che l’azione è in corso → present continuous.",
    "sop_hab": "«{sig}» mostra un’abitudine → present simple.",
    # passato
    "was_were": "Simple past di be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Verbo regolare: si aggiunge -ed ({w} → {form}). {s}", "past_irr": "Verbo irregolare: {w} → {form}. {s}",
    "past_neg": "Negazione al simple past: didn’t + forma base. {s}", "past_q": "Domanda al simple past: Did + forma base. {s}",
    "past_prog": "Past continuous (was/were + -ing) per l’azione lunga che era in corso: {s}",
    "when_while_when": "when introduce di solito l’azione breve e improvvisa: {s}",
    "when_while_while": "while introduce l’azione lunga che era in corso: {s}",
    # some / any, much / many
    "sa_pos": "some nelle frasi affermative: {s}", "sa_neg": "any nelle frasi negative: {s}", "sa_q": "any nelle domande: {s}",
    "sa_offer": "some quando offri o chiedi qualcosa: {s}",
    "mm_count": "«{w}» è numerabile → many.", "mm_unc": "«{w}» non è numerabile → much.",
    "mm_lot": "Nelle frasi affermative si dice piuttosto a lot of: a lot of {w}.",
    "fl_count": "«{w}» è numerabile → (a) few. a few = alcuni, few = pochi.", "fl_unc": "«{w}» non è numerabile → (a) little. a little = un po’ di, little = poco.",
    # comparativi
    "comp_short": "Aggettivo corto: -er. {w} → {form}.", "comp_y": "Consonante + y diventa -ier: {w} → {form}.",
    "comp_double": "Vocale breve + consonante: si raddoppia la consonante: {w} → {form}.", "comp_e": "Finisce in -e: si aggiunge solo -r: {w} → {form}.",
    "comp_long": "Aggettivo lungo: more + aggettivo: {w} → {form}.", "comp_irr": "Irregolare: {w} → {form}.",
    "sup_short": "Aggettivo corto: the …-est. {w} → {form}.", "sup_y": "Consonante + y diventa -iest: {w} → {form}.",
    "sup_double": "Vocale breve + consonante: si raddoppia la consonante: {w} → {form}.", "sup_e": "Finisce in -e: si aggiunge solo -st: {w} → {form}.",
    "sup_long": "Aggettivo lungo: the most + aggettivo: {w} → {form}.", "sup_irr": "Irregolare: {w} → {form}.",
    "than": "Nel paragone, «di/che» si dice than (non then): {s}", "as_as": "«tanto … quanto» si dice as … as: {s}",
    # futuro
    "going_to": "going to per un progetto: am/is/are going to + forma base. {s}",
    "going_sign": "Si vede già adesso che succederà → going to.",
    "will_pred": "will per una previsione: {s}", "will_offer": "will per offrirsi spontaneamente: {s}",
    "will_spont": "will per una decisione presa al momento: {s}", "will_promise": "will per una promessa: {s}", "will_fact": "will per un fatto futuro: {s}",
    "fut_arr": "Present continuous per un appuntamento già fissato: {s}",
    "fut_timetable": "Present simple per orari e programmi fissi: {s}",
    # pronomi
    "obj_pron": "Per «{w}» il pronome complemento è «{form}».", "poss_pron": "«{form}» si usa da solo (senza nome): It’s {det} {w} → It’s {form}.",
    "reflex": "Pronome riflessivo: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + participio passato ({w} → {form}). {s}",
    "pp_irr": "Verbo irregolare: {w} – {p} – {form}.",
    "since": "since + momento d’inizio (da quando?): since {w}. {s}", "for": "for + durata (da quanto tempo?): for {w}. {s}",
    "adv_ever": "ever = mai, qualche volta (nelle domande): {s}", "adv_never": "never = mai (frase negativa): {s}", "adv_already": "already = già: {s}",
    "adv_yet_q": "yet = già (nelle domande, alla fine): {s}", "adv_yet_neg": "not … yet = non ancora: {s}", "adv_just": "just = appena: {s}",
    "pop_past": "«{sig}» indica un momento preciso del passato → simple past.",
    "pop_perf": "«{sig}» è un segnale del present perfect.",
    "ppp": "Present perfect continuous per un’azione che continua fino a ora: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + participio passato) per ciò che era successo prima: {s}",
    # periodi ipotetici
    "if1_if": "Periodo ipotetico di tipo 1: dopo if si usa il present simple (non will): {s}",
    "if1_main": "Periodo ipotetico di tipo 1: nella principale will + forma base: {s}",
    "if2_if": "Periodo ipotetico di tipo 2: dopo if si usa il simple past: {s}", "if2_main": "Periodo ipotetico di tipo 2: nella principale would + forma base: {s}",
    "if3_if": "Periodo ipotetico di tipo 3: dopo if si usa il past perfect (had + participio passato): {s}",
    "if3_main": "Periodo ipotetico di tipo 3: nella principale would have + participio passato: {s}",
    # avverbi
    "adv_ly": "L’avverbio dice come si fa qualcosa: {w} → {form}.", "adv_irr": "Avverbio irregolare: {w} → {form}.",
    "aoa_link": "Dopo verbi come be, look, feel, taste, smell si usa l’aggettivo: {s}",
    "aoa_verb": "L’avverbio descrive un verbo: {s}", "aoa_noun": "Davanti a un nome si usa l’aggettivo: {s}",
    # relative
    "rel_person": "who per le persone: {s}", "rel_thing": "which per le cose e gli animali: {s}", "rel_whose": "whose = il cui, di cui (+ nome): {s}",
    "rel_place": "where per i luoghi: {s}",
    "contact_ok": "Qui il pronome relativo è complemento: si può togliere. {s}",
    "contact_no": "Qui il pronome relativo è soggetto: non si può togliere. {s}",
    # modali
    "mod_mustnt": "mustn’t = divieto (non si deve): {s}", "mod_donthave": "don’t have to = non è obbligatorio: {s}", "mod_must": "must = dovere: {s}",
    "mod_can_perm": "Can/May I …? = Posso …? {s}", "mod_neednt": "needn’t = non c’è bisogno: {s}",
    "mod_have_to": "have to/has to = dovere (obbligo): {s}", "mod_could": "could = poteva, sapeva (passato di can): {s}", "mod_had_to": "had to = ha dovuto, doveva: {s}",
    "mod_should": "should = dovrebbe (consiglio): {s}", "mod_shouldnt": "shouldn’t = non dovrebbe: {s}",
    "mod_be_able": "Al futuro, can diventa will be able to: {s}", "mod_be_able_past": "Per una capacità riuscita nel passato: was/were able to. {s}",
    "mod_cant": "can’t = non potere: {s}", "mod_not_allowed": "not be allowed to = non avere il permesso di: {s}", "mod_be_allowed": "Al futuro, «avere il permesso»: will be allowed to. {s}",
    # passivo
    "pass_pres": "Passivo al presente: am/is/are + participio passato. {s}", "pass_past": "Passivo al simple past: was/were + participio passato. {s}",
    "pass_fut": "Passivo al futuro: will be + participio passato. {s}", "pass_prog": "Passivo al present continuous: am/is/are being + participio passato. {s}",
    "pass_perf": "Passivo al present perfect: has/have been + participio passato. {s}", "pass_mod": "Passivo con un modale: modale + be + participio passato. {s}",
    "pass_pastprog": "Passivo al past continuous: was/were being + participio passato. {s}", "pass_pastperf": "Passivo al past perfect: had been + participio passato. {s}",
    "pass_rule": "Il complemento oggetto diventa soggetto, be va allo stesso tempo, poi il participio passato; il complemento d’agente si introduce con by: {s}",
    # discorso indiretto
    "rs_is_was": "Concordanza dei tempi: am/is → was. Si adattano i pronomi. {s}", "rs_pres_past": "Present simple → simple past. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Simple past → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Domanda indiretta: ordine della frase affermativa (soggetto prima del verbo); per le domande sì/no si usa if. {s}",
    "rs_cmd": "Ordine nel discorso indiretto: told + persona + to + forma base; divieto con not to. {s}",
    # gerundio / infinito
    "gerund_verb": "Dopo «{w}» si usa la forma in -ing: {s}", "inf_verb": "Dopo «{w}» si usa to + forma base: {s}",
    "gerund_prep": "Dopo una preposizione (qui «{w}») si usa la forma in -ing: {s}",
    # question tags
    "tag_pos": "Frase affermativa → question tag negativa con lo stesso ausiliare: {s}",
    "tag_neg": "Frase negativa → question tag affermativa: {s}", "tag_special": "Caso particolare: {s}",
    # connettivi
    "link_reason": "because = perché: {s}", "link_contrast": "but = ma: {s}", "link_although": "although/even though = sebbene, anche se (+ frase): {s}",
    "link_however": "However = tuttavia (a inizio frase, con la virgola): {s}", "link_despite": "despite = nonostante (+ nome o -ing): {s}",
    "link_result": "so = quindi, così: {s}", "link_or": "or = o, oppure: {s}", "link_therefore": "Therefore = perciò, di conseguenza: {s}",
    "link_whereas": "whereas = mentre (contrasto): {s}", "link_so_that": "so that = affinché, in modo che: {s}", "link_then": "Then = poi, dopo: {s}",
    "link_moreover": "Moreover = inoltre: {s}", "link_unless": "unless = a meno che, se non: {s}",
    "word_order": "Ordine delle parole: soggetto – verbo – complemento – luogo – tempo: {s}",
    # articoli
    "art_general": "Per un’idea generale non si usa l’articolo: {s}", "art_general_pl": "Discorso generale al plurale, senza articolo: {s}",
    "art_unique": "the per una cosa unica: {s}", "art_sport": "Niente articolo davanti a uno sport: {s}",
    "art_instrument": "the davanti a uno strumento musicale: {s}", "art_institution": "go to school, be in hospital: senza articolo: {s}",
    "art_specific": "the per una cosa precisa che si conosce: {s}", "art_job": "a/an davanti a una professione: {s}", "art_meal": "Niente articolo davanti ai pasti: {s}",
    "art_river": "I fiumi prendono the: {s}", "art_country": "La maggior parte dei paesi si usa senza articolo: {s}", "art_country_the": "the con i paesi che contengono States, Kingdom o Republic: {s}",
    # numeri, date, ore, soldi
    "num": "{n} = {w}", "ord": "{n} = {w}. Eccezioni: first, second, third, fifth, ninth, twelfth.",
    "date": "La data si dice con un ordinale: {s}", "days_list": "I giorni: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "I mesi: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "In inglese giorni e mesi si scrivono con la maiuscola: {w}.",
    "time_oclock": "Ora esatta: … o’clock.", "time_half": "Attenzione: half past three = le tre e mezza (3:30).",
    "time_qtr": "quarter past = e un quarto, quarter to = meno un quarto.", "time_5": "Fino alla mezza: … past; dopo: … to.",
    "price": "I prezzi: {s}",
    # lessico
    "v_to_en": "Come si dice «{w}» in inglese?", "v_to_l1": "Che cosa significa «{w}»?", "v_means": "{w} = {tr}",
    "v_odd": "Quale parola non appartiene al gruppo?", "v_odd_e": "«{w}» appartiene al tema {g}, le altre al tema {g2}.",
    "v_group": "A quale tema appartiene «{w}»?", "v_group_e": "{w} = {tr} (tema {g})",
    "v_spell": "Come si scrive correttamente «{tr}» in inglese?", "v_spell_e": "La grafia giusta è «{w}» ({tr}).",
    # lettura, dialoghi, situazioni
    "read": "Leggi il testo e rispondi alla domanda:", "rd_e": "Il testo dice: «{s}»", "rd_true": "Solo questa frase corrisponde al testo.",
    "rd_text": "La risposta si trova nel testo.",
    "dia": "Quale risposta va bene?", "dia_e": "A «{a}» si risponde: «{b}»",
    "sit_q": "{s} Che cosa dici?", "sit_e": "La risposta giusta è: «{s}» {why}",
    "sit_cola": "Sei al bar e vuoi una coca-cola.", "sit_late": "Arrivi in ritardo a lezione.",
    "sit_way_station": "Chiedi a una signora la strada per la stazione.", "sit_price": "Vuoi sapere quanto costa qualcosa.",
    "sit_name": "Vuoi sapere come si chiama un nuovo compagno.", "sit_repeat": "Non hai capito e chiedi di ripetere.",
    "sit_spell": "Vuoi sapere come si scrive una parola.", "sit_help": "Hai bisogno di aiuto e lo chiedi.",
    "sit_birthday": "Oggi è il compleanno della tua amica.", "sit_toilet": "Cerchi il bagno.",
    "sit_open_window": "Fa caldo. Chiedi se puoi aprire la finestra.", "sit_understand": "Non capisci una domanda.",
    "sit_meet": "Conosci una persona e la saluti.", "sit_thanks": "Ringrazi tanto.",
    "sit_weather": "Chiedi che tempo fa oggi.", "sit_hungry": "Dici che hai fame.", "sit_cold_room": "Dici che hai freddo.",
    "sit_age": "Dici che hai tredici anni.", "sit_like_better": "Dici che preferisci il tè al caffè.",
    "sit_look_forward": "Scrivi che non vedi l’ora di incontrare la tua amica di penna.", "sit_borrow": "Vuoi prendere in prestito la bici del tuo amico.",
    "sit_since_years": "Dici che abiti qui da tre anni.", "sit_become": "Dici che vuoi diventare veterinario.",
    "sit_get_present": "Racconti che hai ricevuto una bici per il compleanno.", "sit_mobile": "Vuoi usare per un attimo il cellulare di un amico.",
    "sit_ticket": "Compri un biglietto di sola andata per Londra.", "sit_menu": "Al ristorante volete vedere il menù.",
    "sit_cheaper": "In un negozio è troppo caro. Chiedi qualcosa di meno caro.", "sit_ill": "Dici che non ti senti bene.",
    "sit_agree": "Dici che sei d’accordo.", "sit_opinion": "Dici che secondo te l’idea è fantastica.",
    "sit_wait": "Chiedi gentilmente a qualcuno di aspettare un attimo.",
    "why_cola": "Con please la richiesta è gentile.", "why_name": "«How do you call yourself?» è tradotto parola per parola dall’italiano.",
    "why_price": "«costare»: How much is …? L’ordine «How much costs …» è sbagliato.",
    "why_weather": "Si dice What’s the weather like? (non How … like).", "why_hungry": "In inglese: I’m hungry (non «I have hunger»).",
    "why_cold_room": "In inglese si «è» freddi: I’m cold.", "why_age": "L’età si dice con be: I’m thirteen (years old), non «I have thirteen years».",
    "why_like_better": "prefer … to … = preferire … a ….", "why_look_forward": "Dopo look forward to si usa la forma in -ing.",
    "why_borrow": "borrow = prendere in prestito, lend = prestare.", "why_since_years": "da + durata = for, con il present perfect.",
    "why_become": "Davanti a una professione l’inglese mette a/an: become a vet.", "why_get_present": "«Ho ricevuto un regalo» = I got a present, non «I had».",
    "why_mobile": "In inglese il telefonino è mobile (phone); «cellular» non si usa così.", "why_menu": "Il menù del ristorante = the menu (a card = una carta, un biglietto).",
    "why_agree": "agree è un verbo: I agree (senza am).", "why_opinion": "«secondo me» = in my opinion.",
    "why_ill": "Si dice I don’t feel well (senza me).", "why_thanks": "Thank you very much è la formula abituale.",
    "why_meet": "meet = incontrare, meat = la carne.", "why_understand": "Negazione con don’t: I don’t understand.",
    "v_colour_q": "Che colore è?", "v_what_is": "Come si dice in inglese?", "v_weather_q": "Che tempo fa?", "v_pic_label": "immagine",
}

T.update({
    "phrasal_q": "Completa con il phrasal verb ({de}):", "phrasal": "{w} = {de}. La particella cambia il significato del verbo: {s}",
    "wf_noun": "Quale nome corrisponde a «{w}»?", "wf_adj": "Quale aggettivo corrisponde a «{w}»?", "wf_opp": "Qual è il contrario di «{w}»?",
    "wf_person": "Come si chiama la persona che corrisponde a «{w}»?",
    "wf_e_noun": "{w} → {form}. I nomi si formano spesso con -tion, -ment, -ness, -ity, -dom, -ship o -hood.",
    "wf_e_adj": "{w} → {form}. Gli aggettivi si formano spesso con -ful, -ous, -able, -al o -y.",
    "wf_e_opp": "{w} → {form}. Il contrario si forma con un-, in-, im-, il-, ir-, dis- o mis-; il prefisso giusto si impara.",
    "wf_e_person": "{w} → {form}. I nomi di persona si formano con -er, -or, -ist o -ian.",
    "part_q": "Quale frase con un participio ha lo stesso significato? «{s}»",
    "part_pres": "Significato attivo (who is … / who …): participio presente (-ing): {s}",
    "part_past": "Significato passivo (which was … / which are …): participio passato: {s}",
    "part_adv": "La subordinata diventa una forma in -ing quando le due parti hanno lo stesso soggetto (negazione: Not + -ing): {s}",
    "part_adv_perf": "Azione precedente (after he had …): Having + participio passato: {s}",
    "coll": "Espressione fissa (collocazione) da imparare in blocco: {s}",
    "wish_now": "Desiderio sul presente: I wish + simple past (spesso were con be): {s}",
    "wish_past": "Rimpianto sul passato: I wish + past perfect (had + participio passato): {s}",
    "wish_would": "Fastidio per il comportamento di qualcuno: I wish + would + forma base: {s}",
    "report_time": "Discorso indiretto: {d}",
    "rs_time": "Nel discorso indiretto le indicazioni di tempo e di luogo cambiano spesso: {w} → {form}.",
    "formal_q": "Quale formula va bene in una lettera o in un’e-mail formale?",
    "formal_greet": "Saluto iniziale formale quando non si conosce il nome: {s}",
    "formal_close_ff": "Dopo «Dear Sir or Madam» si chiude con «Yours faithfully»: {s}",
    "formal_close_s": "Dopo «Dear Mr/Ms …» (con il nome) si chiude con «Yours sincerely»: {s}",
    "formal_purpose": "Si indica con gentilezza e per intero il motivo della lettera: {s}",
    "formal_end": "Frase di chiusura formale abituale: {s}",
    "formal_request": "Richiesta gentile con would/could invece di un ordine: {s}",
    "formal_decline": "Rifiuto gentile con «I am afraid …» e senza forme contratte: {s}",
    "formal_thanks": "Ringraziamento formale che si riferisce alla lettera ricevuta: {s}",
    "formal_complain": "Reclamo oggettivo, senza parole scortesi: {s}",
    "formal_attach": "Indicazione formale di un allegato: {s}",
    "formal_apology": "Scuse formali con «apologise»: {s}",
    "formal_offer": "Offerta formale di rispondere alle domande: {s}",
    "err_since_for": "«da» + durata = for, con il present perfect (non il presente); since + momento d’inizio: {s}",
    "err_look_forward": "look forward to + -ing (qui to è una preposizione): {s}",
    "err_good_at": "«bravo in» = good at: {s}", "err_past": "Con yesterday si usa il simple past; dopo did la forma base: {s}",
    "err_ps_neg": "he/she/it: doesn’t + forma base (senza -s): {s}", "err_there_are": "«c’è / ci sono» = there is/there are; people è plurale: {s}",
    "err_interested": "«interessato a» = interested in (interesting = interessante): {s}", "err_discuss": "discuss si usa senza about («discutere di»): {s}",
    "err_age": "L’età si dice con be: I’m 15 (years old), non «I have 15 years»: {s}", "err_if1": "Dopo if non si usa will: {s}",
    "err_word_order": "Ordine delle parole: soggetto – verbo – complemento/luogo – modo – tempo; non si separa il verbo dal complemento: {s}",
    "err_explain": "explain something to somebody (non «explain me»): {s}",
    "err_than": "Nel paragone «di/che» = than (non as né then): {s}", "err_news": "news in inglese è singolare: {s}",
    "err_information": "information non ha il plurale e non prende a: {s}", "err_advice": "advice non ha il plurale; «un consiglio» = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = essere abituato a: {s}", "err_everybody": "everybody vuole il verbo al singolare: {s}",
    "err_agree": "agree è un verbo, quindi niente am: I agree with you: {s}", "err_make_let": "make/let + persona + forma base, senza to: {s}",
    "err_want_you": "want + persona + to + forma base (non «want that»): {s}", "err_afraid": "«avere paura di» = be afraid of: {s}",
    "err_depend": "«dipendere da» = depend on (non from): {s}", "err_enjoy": "enjoy vuole un complemento; «divertirsi» = enjoy yourself: {s}",
    "err_any": "In inglese non c’è la doppia negazione: don’t … any: {s}", "err_lend": "lend = prestare, borrow = prendere in prestito: {s}",
    "err_people": "people è plurale: people are: {s}", "err_job": "Davanti a una professione l’inglese mette a/an: {s}",
    "err_since_when": "«da quanto tempo?» = How long have you … ? (present perfect): {s}",
    "err_listen": "listen to (ascoltare qualcuno/qualcosa): {s}", "err_wait": "wait for (aspettare qualcuno): {s}",
    "err_say_tell": "tell + persona; say senza persona: {s}", "err_adj_plural": "In inglese l’aggettivo non si accorda: {s}",
    "err_adj_place": "L’aggettivo va prima del nome: {s}", "err_ago": "«fa» + durata (passato) = … ago, con il simple past: {s}",
    "err_hair": "hair non è numerabile (i capelli): {s}", "err_furniture": "furniture non è numerabile (i mobili): {s}",
    "err_homework": "homework non è numerabile (i compiti): {s}", "err_married": "«sposato con» = married to: {s}",
    "err_arrive": "arrive at (un luogo preciso) / arrive in (una città, un paese): {s}", "err_possessive": "Con le parti del corpo l’inglese usa il possessivo: {s}",
    "mperf_must": "must have + participio passato = deve aver … (deduzione quasi sicura sul passato): {s}",
    "mperf_cant": "can’t have + participio passato = non può aver … (è impossibile): {s}",
    "mperf_might": "might/may have + participio passato = forse ha … : {s}",
    "mperf_should": "should have + participio passato = avrebbe dovuto … (rimprovero, rimpianto): {s}",
    "mperf_shouldnt": "shouldn’t have + participio passato = non avrebbe dovuto … : {s}",
    "mperf_could": "could have + participio passato = avrebbe potuto … (possibilità non realizzata): {s}",
    "num_sum": "Calcola in inglese:", "num_sum_e": "{s}: in inglese, {w}",
    "err_when_as": "«quando» nel passato = when: {s}",
    "err_make_do": "«fare i compiti / fare un errore» = do homework / make a mistake: {s}",
})

T.update({
    "adv_choose": "Quale frase è corretta?",
    "rv_q": "Riferisci con il verbo introduttivo giusto: {d}",
    "pr_q": "Volgi al passivo con un verbo dichiarativo: {d}",
    "inv": "Dopo una parola negativa o restrittiva a inizio frase (never, rarely, little, at no time, under no circumstances…) si fa l’inversione come nelle domande (ausiliare prima del soggetto): {s}",
    "inv_only": "Dopo Only then / Only when / Only by / Not until a inizio frase, la principale prende l’ordine della domanda: {s}",
    "inv_notonly": "Not only a inizio frase: ausiliare prima del soggetto, poi but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect con inversione (non appena … che): {s}",
    "inv_so": "So + aggettivo a inizio frase: verbo prima del soggetto, poi that: {s}",
    "inv_cond": "Condizione formale senza if: Had, Should o Were a inizio frase: {s}",
    "cleft_it": "Frase scissa con It is/was … that/who: l’elemento messo in rilievo va dopo It is/was (è … che): {s}",
    "cleft_what": "Frase scissa con What/All … seguito da is/was: ciò di cui ho bisogno è… = What I need is…: {s}",
    "mixed_pn": "Periodo ipotetico misto: condizione nel passato (if + past perfect), conseguenza nel presente (would + forma base): {s}",
    "mixed_np": "Periodo ipotetico misto: condizione permanente nel presente (if + simple past), conseguenza nel passato (would have + participio passato): {s}",
    "unreal_time": "It’s (high/about) time + soggetto + simple past = è ora che…: {s}",
    "unreal_rather": "I’d rather + altra persona + simple past = preferirei che tu…: {s}",
    "unreal_rather_self": "I’d rather + forma base (senza to) quando si parla di sé: {s}",
    "unreal_better": "had better (’d better) + forma base senza to = faresti meglio a…: {s}",
    "unreal_asif": "as if / as though + simple past (presente) o past perfect (passato) per una cosa che non è vera: {s}",
    "unreal_suppose": "Suppose / Imagine + simple past per una situazione immaginaria, poi would: {s}",
    "fperf": "Future perfect (will have + participio passato): l’azione sarà finita prima di un momento futuro, spesso con by: {s}",
    "fprog": "Future continuous (will be + -ing): l’azione sarà in corso in un momento del futuro: {s}",
    "rv_ing": "deny, admit, suggest + forma in -ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + forma base: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + persona + (not) to + forma base: {s}",
    "rv_prep": "Verbo + preposizione (apologise for, accuse of, congratulate on, insist on, dream of) + forma in -ing: {s}",
    "rv_that": "complain, claim + that + concordanza dei tempi (simple past → past perfect): {s}",
    "pr_inf": "Passivo con un verbo dichiarativo: soggetto + is said/believed/expected + to + forma base (contemporaneo o futuro): {s}",
    "pr_perf": "Se il fatto è precedente si usa to have + participio passato (al passivo: to have been + participio passato): {s}",
    "pr_prog": "Per un’azione in corso: to be + -ing: {s}",
    "pr_it": "Costruzione impersonale: It is said/thought/known that… (si dice che…): {s}",
    "dc_contrast": "Contrasto: however, on the other hand, whereas: {s}",
    "dc_add": "Aggiunta: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Conseguenza: as a result, therefore, so: {s}",
    "dc_cause": "Causa: because, since + frase; because of, due to + nome: {s}",
    "dc_concession": "Concessione: although, even though + frase; despite, in spite of + nome; nevertheless a inizio frase: {s}",
    "dc_example": "Esempio: for example, for instance, such as: {s}",
    "dc_conclusion": "Conclusione: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Scopo: so that + frase, in order to + forma base: {s}",
    "dc_condition": "Condizione: unless (= if not), provided that: {s}",
})

THEME = {"colours": "i colori", "school": "il materiale scolastico", "animals": "gli animali", "family": "la famiglia", "body": "il corpo", "food": "il cibo e le bevande",
         "clothes": "i vestiti", "weather": "il tempo atmosferico", "seasons": "le stagioni", "house": "la casa", "free_time": "il tempo libero e lo sport",
         "town": "la città", "transport": "i mezzi di trasporto", "jobs": "i mestieri", "feelings": "le emozioni", "subjects": "le materie scolastiche",
         "routine": "la giornata", "holidays": "le vacanze e i viaggi", "media": "i media e la tecnologia", "environment": "l’ambiente",
         "health": "la salute", "shopping": "gli acquisti", "verbs_basic": "le azioni", "adjectives": "gli aggettivi",
         "work": "il lavoro", "society": "la società e la politica", "technology": "la scienza e la tecnologia",
         "global": "la globalizzazione e le migrazioni", "economy": "l’economia e la finanza"}

IT = {
    # work
    "job application": "la candidatura", "interview": "il colloquio di lavoro", "CV": "il curriculum", "salary": "lo stipendio", "experience": "l’esperienza",
    "colleague": "il/la collega", "boss": "il capo", "employee": "il dipendente", "part-time job": "il lavoro part-time / il lavoretto",
    "full-time job": "il lavoro a tempo pieno", "skills": "le competenze", "career": "la carriera", "work experience": "lo stage in azienda",
    "training": "la formazione", "company": "l’azienda", "office": "l’ufficio", "apply": "candidarsi", "earn": "guadagnare", "unemployed": "disoccupato",
    "qualifications": "i titoli di studio",
    # society
    "government": "il governo", "election": "le elezioni", "vote": "votare", "law": "la legge", "rights": "i diritti", "poverty": "la povertà",
    "equality": "l’uguaglianza", "democracy": "la democrazia", "citizen": "il cittadino / la cittadina", "volunteer": "il volontario / la volontaria",
    "charity": "l’associazione di beneficenza", "community": "la comunità", "protest": "la manifestazione", "opinion": "l’opinione",
    "discrimination": "la discriminazione", "tolerance": "la tolleranza", "freedom of speech": "la libertà di parola", "politician": "il politico / la politica",
    # technology
    "invention": "l’invenzione", "research": "la ricerca", "scientist": "lo scienziato / la scienziata", "artificial intelligence": "l’intelligenza artificiale",
    "robot": "il robot", "data": "i dati", "privacy": "la privacy", "device": "il dispositivo", "experiment": "l’esperimento", "discovery": "la scoperta",
    "software": "il software", "network": "la rete", "cyberbullying": "il cyberbullismo", "fake news": "le notizie false", "online banking": "l’home banking",
    "screen time": "il tempo davanti allo schermo", "virtual reality": "la realtà virtuale", "update": "l’aggiornamento",
    # colours
    "red": "rosso", "blue": "blu", "green": "verde", "yellow": "giallo", "orange": "arancione", "purple": "viola", "pink": "rosa", "brown": "marrone",
    "black": "nero", "white": "bianco", "grey": "grigio",
    # school
    "pen": "la penna", "pencil": "la matita", "rubber": "la gomma", "ruler": "il righello", "book": "il libro", "exercise book": "il quaderno",
    "schoolbag": "lo zaino", "pencil case": "l’astuccio", "desk": "il banco", "chair": "la sedia", "board": "la lavagna",
    "scissors": "le forbici", "glue": "la colla", "sharpener": "il temperamatite", "classroom": "l’aula", "teacher": "l’insegnante / la maestra",
    "timetable": "l’orario scolastico", "felt tip": "il pennarello", "calculator": "la calcolatrice", "dictionary": "il dizionario",
    # animals
    "dog": "il cane", "cat": "il gatto", "horse": "il cavallo", "cow": "la mucca", "pig": "il maiale", "sheep": "la pecora", "mouse": "il topo",
    "rabbit": "il coniglio", "bird": "l’uccello", "fish": "il pesce", "duck": "l’anatra", "frog": "la rana", "lion": "il leone", "tiger": "la tigre",
    "elephant": "l’elefante", "monkey": "la scimmia", "giraffe": "la giraffa", "snake": "il serpente", "bear": "l’orso", "guinea pig": "il porcellino d’India",
    "hamster": "il criceto", "chicken": "la gallina", "bee": "l’ape", "butterfly": "la farfalla", "squirrel": "lo scoiattolo", "owl": "il gufo",
    # family
    "mother": "la madre", "father": "il padre", "sister": "la sorella", "brother": "il fratello", "grandmother": "la nonna",
    "grandfather": "il nonno", "aunt": "la zia", "uncle": "lo zio", "cousin": "il cugino / la cugina", "parents": "i genitori",
    "son": "il figlio", "daughter": "la figlia", "baby": "il neonato", "grandparents": "i nonni", "twins": "i gemelli",
    # body
    "head": "la testa", "hair": "i capelli", "eye": "l’occhio", "ear": "l’orecchio", "nose": "il naso", "mouth": "la bocca", "tooth": "il dente",
    "arm": "il braccio", "hand": "la mano", "finger": "il dito", "leg": "la gamba", "foot": "il piede", "knee": "il ginocchio", "back": "la schiena",
    "stomach": "la pancia", "neck": "il collo", "shoulder": "la spalla", "face": "la faccia", "toe": "il dito del piede",
    # food
    "bread": "il pane", "butter": "il burro", "cheese": "il formaggio", "milk": "il latte", "water": "l’acqua", "juice": "il succo",
    "apple": "la mela", "banana": "la banana", "orange juice": "il succo d’arancia", "egg": "l’uovo", "potato": "la patata",
    "carrot": "la carota", "tomato": "il pomodoro", "rice": "il riso", "cake": "la torta", "chocolate": "il cioccolato", "ice cream": "il gelato",
    "sandwich": "il panino", "soup": "la minestra", "tea": "il tè", "sausage": "la salsiccia", "salad": "l’insalata", "strawberry": "la fragola",
    "honey": "il miele", "jam": "la marmellata", "pasta": "la pasta", "biscuit": "il biscotto", "pear": "la pera", "grapes": "l’uva",
    "onion": "la cipolla", "meat": "la carne", "sweets": "le caramelle",
    # clothes
    "T-shirt": "la maglietta", "jumper": "il maglione", "trousers": "i pantaloni", "jeans": "i jeans", "skirt": "la gonna", "dress": "il vestito",
    "shoes": "le scarpe", "socks": "i calzini", "jacket": "la giacca", "coat": "il cappotto", "hat": "il cappello", "cap": "il berretto",
    "scarf": "la sciarpa", "gloves": "i guanti", "boots": "gli stivali", "shorts": "i pantaloncini", "shirt": "la camicia",
    "pyjamas": "il pigiama", "trainers": "le scarpe da ginnastica", "swimsuit": "il costume da bagno",
    # weather, seasons
    "sunny": "soleggiato", "rainy": "piovoso", "snowy": "nevoso", "windy": "ventoso", "cloudy": "nuvoloso", "foggy": "nebbioso", "stormy": "tempestoso",
    "hot": "molto caldo", "cold": "freddo", "warm": "caldo, mite", "rain": "la pioggia", "snow": "la neve", "wind": "il vento", "cloud": "la nuvola",
    "thunderstorm": "il temporale", "rainbow": "l’arcobaleno",
    "spring": "la primavera", "summer": "l’estate", "autumn": "l’autunno", "winter": "l’inverno",
    # house
    "kitchen": "la cucina", "bathroom": "il bagno", "bedroom": "la camera da letto", "living room": "il soggiorno", "garden": "il giardino",
    "hall": "l’ingresso", "stairs": "le scale", "window": "la finestra", "door": "la porta", "wall": "il muro", "floor": "il pavimento", "roof": "il tetto",
    "garage": "il garage", "bed": "il letto", "sofa": "il divano", "table": "il tavolo", "cupboard": "la credenza", "wardrobe": "l’armadio",
    "shelf": "lo scaffale", "lamp": "la lampada", "fridge": "il frigorifero", "cooker": "il fornello", "shower": "la doccia", "bath": "la vasca da bagno",
    "armchair": "la poltrona", "carpet": "il tappeto",
    # free time
    "football": "il calcio", "tennis": "il tennis", "swimming": "il nuoto", "riding": "l’equitazione", "reading": "la lettura", "dancing": "la danza",
    "painting": "la pittura", "cycling": "il ciclismo", "skating": "il pattinaggio", "chess": "gli scacchi", "guitar": "la chitarra", "piano": "il pianoforte",
    "drums": "la batteria", "basketball": "la pallacanestro", "hockey": "l’hockey", "volleyball": "la pallavolo", "judo": "il judo", "climbing": "l’arrampicata",
    "gymnastics": "la ginnastica", "skiing": "lo sci",
    # town
    "station": "la stazione", "bus stop": "la fermata dell’autobus", "supermarket": "il supermercato", "baker’s": "il panificio", "library": "la biblioteca",
    "museum": "il museo", "hospital": "l’ospedale", "police station": "la questura", "post office": "l’ufficio postale", "cinema": "il cinema",
    "park": "il parco", "church": "la chiesa", "swimming pool": "la piscina", "café": "il bar", "bank": "la banca", "sports centre": "il centro sportivo",
    "shopping centre": "il centro commerciale", "bridge": "il ponte", "street": "la strada", "zoo": "lo zoo", "town hall": "il municipio",
    "chemist’s": "la farmacia",
    # transport
    "car": "la macchina", "bus": "l’autobus", "train": "il treno", "bike": "la bici", "plane": "l’aereo", "ship": "la nave",
    "underground": "la metropolitana", "taxi": "il taxi", "tram": "il tram", "motorbike": "la moto", "lorry": "il camion", "boat": "la barca",
    "helicopter": "l’elicottero", "scooter": "il monopattino",
    # jobs
    "doctor": "il medico", "nurse": "l’infermiere / l’infermiera", "police officer": "il poliziotto / la poliziotta",
    "firefighter": "il vigile del fuoco", "vet": "il veterinario / la veterinaria", "farmer": "l’agricoltore / l’agricoltrice",
    "cook": "il cuoco / la cuoca", "baker": "il fornaio / la fornaia", "shop assistant": "il commesso / la commessa", "pilot": "il/la pilota",
    "bus driver": "l’autista di autobus", "mechanic": "il meccanico", "hairdresser": "il parrucchiere / la parrucchiera",
    "waiter": "il cameriere", "engineer": "l’ingegnere", "artist": "l’artista", "journalist": "il/la giornalista",
    "dentist": "il/la dentista", "lawyer": "l’avvocato / l’avvocata",
    # feelings
    "happy": "felice", "sad": "triste", "angry": "arrabbiato", "tired": "stanco", "hungry": "affamato (avere fame)", "thirsty": "assetato (avere sete)", "bored": "annoiato",
    "excited": "emozionato, entusiasta", "scared": "spaventato", "nervous": "nervoso", "proud": "orgoglioso", "surprised": "sorpreso", "worried": "preoccupato",
    "lonely": "solo (che si sente solo)",
    # subjects
    "maths": "la matematica", "English": "l’inglese", "German": "il tedesco", "art": "arte e immagine", "music": "la musica", "PE": "educazione fisica", "history": "la storia",
    "geography": "la geografia", "biology": "la biologia", "chemistry": "la chimica", "physics": "la fisica", "French": "il francese", "RE": "la religione",
    "drama": "il teatro", "computing": "l’informatica",
    # routine
    "get up": "alzarsi", "get dressed": "vestirsi", "have breakfast": "fare colazione", "go to school": "andare a scuola", "have lunch": "pranzare",
    "do homework": "fare i compiti", "watch TV": "guardare la TV", "go to bed": "andare a letto", "brush your teeth": "lavarsi i denti", "have a shower": "fare la doccia",
    "tidy your room": "riordinare la camera", "feed the cat": "dare da mangiare al gatto", "walk the dog": "portare fuori il cane", "make your bed": "rifare il letto",
    "have dinner": "cenare",
    # holidays
    "beach": "la spiaggia", "sea": "il mare", "mountain": "la montagna", "river": "il fiume", "lake": "il lago", "forest": "la foresta", "island": "l’isola",
    "tent": "la tenda", "suitcase": "la valigia", "passport": "il passaporto", "ticket": "il biglietto", "map": "la cartina", "hotel": "l’albergo",
    "campsite": "il campeggio", "sightseeing": "la visita turistica", "souvenir": "il souvenir", "sunglasses": "gli occhiali da sole", "postcard": "la cartolina",
    # media
    "smartphone": "lo smartphone", "laptop": "il portatile", "screen": "lo schermo", "keyboard": "la tastiera", "app": "l’app", "website": "il sito internet",
    "password": "la password", "message": "il messaggio", "download": "scaricare", "charger": "il caricabatterie", "headphones": "le cuffie",
    "social media": "i social", "selfie": "il selfie", "printer": "la stampante", "search engine": "il motore di ricerca", "battery": "la batteria",
    # environment
    "pollution": "l’inquinamento", "rubbish": "i rifiuti", "recycling": "il riciclaggio", "climate change": "il cambiamento climatico", "energy": "l’energia",
    "waste": "lo spreco, i rifiuti", "plastic": "la plastica", "solar power": "l’energia solare", "flood": "l’alluvione", "drought": "la siccità",
    "environment": "l’ambiente", "protect": "proteggere", "wind farm": "il parco eolico", "greenhouse gas": "il gas serra", "deforestation": "la deforestazione",
    "endangered species": "la specie in pericolo", "public transport": "i mezzi pubblici", "renewable energy": "l’energia rinnovabile",
    # health
    "headache": "il mal di testa", "a cold": "un raffreddore", "fever": "la febbre", "cough": "la tosse", "sore throat": "il mal di gola",
    "medicine": "la medicina", "appointment": "l’appuntamento", "injury": "la ferita", "stomach ache": "il mal di pancia", "plaster": "il cerotto",
    "temperature": "la temperatura, la febbre", "toothache": "il mal di denti", "healthy": "sano", "ill": "malato",
    # shopping
    "price": "il prezzo", "cheap": "economico", "expensive": "caro", "receipt": "lo scontrino", "size": "la taglia", "try on": "provare (un vestito)",
    "change": "il resto", "sale": "i saldi", "cash": "i contanti", "credit card": "la carta di credito", "customer": "il/la cliente",
    "changing room": "il camerino", "discount": "lo sconto", "pay": "pagare", "queue": "la fila",
    # verbs
    "run": "correre", "jump": "saltare", "swim": "nuotare", "sing": "cantare", "dance": "ballare", "read": "leggere", "write": "scrivere", "draw": "disegnare",
    "eat": "mangiare", "drink": "bere", "sleep": "dormire", "play": "giocare", "listen": "ascoltare", "speak": "parlare", "open": "aprire",
    "close": "chiudere", "help": "aiutare", "buy": "comprare", "ride": "andare (a cavallo, in bici)", "climb": "arrampicarsi",
    # adjectives
    "big": "grande", "small": "piccolo", "old": "vecchio", "new": "nuovo", "young": "giovane", "long": "lungo", "short": "corto", "fast": "veloce", "slow": "lento",
    "easy": "facile", "difficult": "difficile", "loud": "rumoroso, forte", "quiet": "tranquillo, silenzioso", "clean": "pulito", "dirty": "sporco",
    "full": "pieno", "empty": "vuoto", "heavy": "pesante", "light": "leggero", "strong": "forte", "weak": "debole", "friendly": "gentile, simpatico", "funny": "divertente",
    # pictures
    "flower": "il fiore", "ball": "la palla", "cup": "la tazza", "star": "la stella", "moon": "la luna", "umbrella": "l’ombrello", "tree": "l’albero",
    "house": "la casa", "heart": "il cuore", "button": "il bottone",
    # global
    "globalisation": "la globalizzazione", "migration": "la migrazione", "refugee": "il rifugiato / la rifugiata", "immigrant": "l’immigrato / l’immigrata",
    "asylum": "l’asilo politico", "border": "il confine", "citizenship": "la cittadinanza", "human rights": "i diritti umani",
    "developing country": "il paese in via di sviluppo", "inequality": "la disuguaglianza", "free trade": "il libero scambio", "multinational company": "la multinazionale",
    "cultural diversity": "la diversità culturale", "identity": "l’identità", "integration": "l’integrazione", "prejudice": "il pregiudizio",
    "minority": "la minoranza", "emigrate": "emigrare", "native speaker": "il/la madrelingua", "heritage": "il patrimonio culturale",
    # economy
    "economy": "l’economia", "inflation": "l’inflazione", "unemployment": "la disoccupazione", "tax": "la tassa", "income": "il reddito",
    "profit": "il profitto", "debt": "il debito", "loan": "il prestito", "interest rate": "il tasso d’interesse", "budget": "il bilancio",
    "consumer": "il consumatore / la consumatrice", "supply and demand": "la domanda e l’offerta", "market": "il mercato", "investment": "l’investimento",
    "shareholder": "l’azionista", "recession": "la recessione", "wage": "la paga", "economic growth": "la crescita economica",
    "industry": "l’industria", "bankruptcy": "il fallimento",
}

# falsi amici: (parola italiana, parola inglese giusta, falso amico, significato del falso amico)
FALSE_FRIENDS = [
    ("attualmente", "currently / at the moment", "actually", "in realtà"), ("una libreria", "bookshop", "library", "una biblioteca"),
    ("eventualmente", "possibly / if necessary", "eventually", "alla fine"), ("sensibile", "sensitive", "sensible", "ragionevole, di buon senso"),
    ("il collegio", "boarding school", "college", "l’università, l’istituto superiore"), ("una camera", "room", "camera", "una macchina fotografica"),
    ("una lettura", "reading", "lecture", "una lezione universitaria, una conferenza"), ("una fabbrica", "factory", "fabric", "un tessuto"),
    ("assistere a", "attend", "assist", "aiutare"), ("annoiato", "bored", "annoyed", "infastidito"),
    ("una delusione", "disappointment", "delusion", "un’illusione, un’idea sbagliata"), ("simpatico", "nice / friendly", "sympathetic", "comprensivo, solidale"),
    ("un parente", "relative", "parent", "il genitore"), ("una morbillo", "measles", "", ""),
    ("la cantina", "cellar", "canteen", "la mensa"), ("il magazzino", "warehouse", "magazine", "una rivista"),
    ("una stampa", "print", "stamp", "un francobollo"), ("i confetti", "sugared almonds", "confetti", "i coriandoli"),
    ("una discussione", "argument / discussion", "argument", "un litigio"), ("pretendere", "demand / expect", "pretend", "fingere"),
    ("educato", "polite", "educated", "istruito"), ("morbido", "soft", "morbid", "morboso"),
    ("una firma", "signature", "firm", "un’azienda"),
    ("una lettura (di libri)", "reading", "lecture", "una conferenza"), ("il crudo", "raw", "crude", "rozzo, grezzo"),
    ("la fattoria", "farm", "factory", "la fabbrica"), ("largo", "wide", "large", "grande"), ("un argomento", "topic / subject", "argument", "un litigio"),
    ("una casualità", "chance / coincidence", "casualty", "una vittima, un ferito"),
    ("ricordare", "remember", "record", "registrare"), ("la marmellata", "jam", "marmalade", "la marmellata d’arance"),
    ("una possibilità", "chance / possibility", "chance", "un’occasione, una possibilità"), ("controllare", "check", "control", "dirigere, dominare"),
    ("la patente", "driving licence", "patent", "il brevetto"), ("una novella", "short story", "novel", "un romanzo"),
]
FALSE_FRIENDS = [x for x in FALSE_FRIENDS if x[2] and x[1] != x[2] and x[0] not in ("una lettura (di libri)", "una possibilità")]

# phrasal verbs: significato in italiano
PHRASAL_L1 = {
    "look after": "prendersi cura di", "give up": "rinunciare, smettere", "find out": "scoprire", "put on": "mettersi (un vestito)", "take off": "togliersi",
    "turn on": "accendere", "turn off": "spegnere", "look up": "cercare (nel dizionario)", "get on with": "andare d’accordo con",
    "run out of": "finire, restare senza", "come across": "imbattersi in", "set off": "partire, mettersi in viaggio", "pick up": "andare a prendere",
    "look forward to": "non vedere l’ora di", "grow up": "crescere", "break down": "guastarsi", "fill in": "compilare", "go on": "continuare",
    "wake up": "svegliarsi", "get up": "alzarsi", "sit down": "sedersi", "call back": "richiamare", "throw away": "buttare via",
    "put off": "rimandare", "carry on": "continuare", "show off": "mettersi in mostra", "make up": "inventare", "check in": "fare il check-in",
    "turn down": "abbassare (il volume)", "look for": "cercare",
}

# errori tipici degli italiani: (frase corretta, [sbagliate], chiave della spiegazione)
ERR = [("I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."], "since_for"),
       ("I am looking forward to seeing you.", ["I am looking forward to see you.", "I look forward to see you.", "I am looking forward seeing you."], "look_forward"),
       ("She is good at maths.", ["She is good in maths.", "She is strong in maths.", "She is good on maths."], "good_at"),
       ("I didn’t see him yesterday.", ["I haven’t seen him yesterday.", "I didn’t saw him yesterday.", "I have not see him yesterday."], "past"),
       ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not likes fish."], "ps_neg"),
       ("There are a lot of people here.", ["There is a lot of people here.", "There are a lot of peoples here.", "It has a lot of people here."], "there_are"),
       ("I’m interested in history.", ["I’m interesting in history.", "I’m interested to history.", "I’m interesting to history."], "interested"),
       ("We discussed the problem.", ["We discussed about the problem.", "We discussed of the problem.", "We have discussed about the problem."], "discuss"),
       ("I’m 15 years old.", ["I have 15 years.", "I am 15 years.", "I have 15 years old."], "age"),
       ("If it rains, we will stay at home.", ["If it will rain, we will stay at home.", "If it rains, we stay at home tomorrow.", "If it would rain, we will stay at home."], "if1"),
       ("I play tennis every Saturday.", ["I play every Saturday tennis.", "Every Saturday I play to tennis.", "I every Saturday play tennis."], "word_order"),
       ("She explained the problem to me.", ["She explained me the problem.", "She explained to me the problem.", "She has explained me the problem."], "explain"),
       ("My brother is older than me.", ["My brother is older of me.", "My brother is more old than me.", "My brother is older then me."], "than"),
       ("The news is good.", ["The news are good.", "The newses are good.", "The new is good."], "news"),
       ("I need some information.", ["I need some informations.", "I need an information.", "I need many informations."], "information"),
       ("He gave me some good advice.", ["He gave me some good advices.", "He gave me a good advice.", "He gave me many advices."], "advice"),
       ("Everybody knows the answer.", ["Everybody know the answer.", "Everybody are knowing the answer.", "Everybodys know the answer."], "everybody"),
       ("I agree with you.", ["I am agree with you.", "I am agree.", "I’m agreeing you."], "agree"),
       ("He made me laugh.", ["He made me to laugh.", "He made me laughing.", "He made that I laughed."], "make_let"),
       ("I want you to come.", ["I want that you come.", "I want you come.", "I want that you will come."], "want_you"),
       ("How long have you known her?", ["Since when do you know her?", "How long do you know her?", "From how long do you know her?"], "since_when"),
       ("I’m afraid of spiders.", ["I have fear of spiders.", "I’m afraid from spiders.", "I have afraid of spiders."], "afraid"),
       ("It depends on the weather.", ["It depends from the weather.", "It depends of the weather.", "It depends by the weather."], "depend"),
       ("I don’t have any money.", ["I don’t have no money.", "I have any money.", "I don’t have some money."], "any"),
       ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can I lend your pen?", "Can you borrow your pen to me?"], "lend"),
       ("The people are very friendly.", ["The people is very friendly.", "The peoples are very friendly.", "The people is very friendlys."], "people"),
       ("My mother is a nurse.", ["My mother is nurse.", "My mother is the nurse.", "My mother is an nurse."], "job"),
       ("I’m listening to music.", ["I’m listening music.", "I’m listening at music.", "I’m hearing to music."], "listen"),
       ("We are waiting for the bus.", ["We are waiting the bus.", "We are attending the bus.", "We are waiting after the bus."], "wait"),
       ("She told me the truth.", ["She said me the truth.", "She told to me the truth.", "She said to me the truth."], "say_tell"),
       ("They are very nice girls.", ["They are very nices girls.", "They are girls very nice.", "They are very nice girl."], "adj_plural"),
       ("I bought a red car.", ["I bought a car red.", "I bought a reds car.", "I bought one car red."], "adj_place"),
       ("I met her two years ago.", ["I met her two years before.", "I have met her two years ago.", "I met her since two years."], "ago"),
       ("She has long hair.", ["She has long hairs.", "She has a long hair.", "She have long hairs."], "hair"),
       ("We bought some new furniture.", ["We bought some new furnitures.", "We bought a new furniture.", "We bought many new furnitures."], "furniture"),
       ("I have a lot of homework tonight.", ["I have a lot of homeworks tonight.", "I have many homeworks tonight.", "I have a homework tonight."], "homework"),
       ("She is married to a doctor.", ["She is married with a doctor.", "She is married a doctor.", "She is married at a doctor."], "married"),
       ("We arrived in London at six.", ["We arrived to London at six.", "We arrived at London at six.", "We arrived London at six."], "arrive"),
       ("He broke his arm.", ["He broke the arm.", "He broke him arm.", "He broke the his arm."], "possessive"),
       ("I’m used to getting up early.", ["I’m used to get up early.", "I use to getting up early.", "I’m using to get up early."], "used_to"),
       ("I made a mistake in my homework.", ["I did a mistake in my homework.", "I made a mistake in my homeworks.", "I did an error in my homework."], "make_do")]

# situazioni: stesse chiavi di en_read.Read.SIT; errori tipici degli italiani
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I am a cola, please.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m in late.", "You are late.", "Excuse me, I have late."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much are you?"]),
    ("name", "What’s your name?", ["How do you call yourself?", "How are you called yourself?", "What is your call?"]),
    ("repeat", "Could you say that again, please?", ["Can you repeat again, please?", "Say it new!", "What do you want to say with that?"]),
    ("spell", "How do you spell that?", ["How do you write that in letters?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["Good birthday!", "Happy anniversary!", "Good compleanno!"]),
    ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where is the bath?", "Where can I make toilet?", "Toilet is where?"]),
    ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "I make the window open."]),
    ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I am not understanding you never.", "Sorry, I understand not."]),
    ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
    ("thanks", "Thank you very much.", ["Thank you very well.", "Many thanks very.", "Please very much."]),
    ("weather", "What’s the weather like today?", ["How is the weather like today?", "What time is it today?", "What time does it make today?"]),
    ("hungry", "I’m hungry.", ["I have hunger.", "I have hungry.", "I make hungry."]),
    ("cold_room", "I’m cold.", ["I have cold.", "It is me cold.", "I have the cold."]),
    ("age", "I’m thirteen years old.", ["I have thirteen years.", "I have thirteen years old.", "I’m thirteen old years."]),
    ("like_better", "I prefer tea to coffee.", ["I prefer tea than coffee.", "I like tea more that coffee.", "I prefer the tea to the coffee."]),
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I can’t see the hour to see you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Can you lend your bike me?"]),
    ("since_years", "I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I’d like to do the vet."]),
    ("get_present", "I got a bike for my birthday.", ["I had a bike for my birthday.", "I have had a bike to my birthday.", "I got a bike at my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your cellular?", "Can I use your portable phone?", "Can I take your laptop phone?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A ticket of only going for London, please.", "A ticket go to London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the card, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something less expensive than?", "Is there more cheap?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel me bad.", "I am not well feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I am of your opinion."]),
    ("opinion", "In my opinion, it’s a great idea.", ["According to me, it’s a great idea.", "In my advice, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you attend a moment?", "You can wait a moment!"]),
]

# dialoghi: risposta adattata all’Italia
DIA_FIX = {"I’m from Germany.": "I’m from Italy."}


def ip(t):
    return t


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "it"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return IT.get(w)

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
        from it_common import orologio
        return orologio(h % 12 or 12, m)

    def label_svg(self, svg):
        return svg


P = Pack()
