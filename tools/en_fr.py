# -*- coding: utf-8 -*-
"""
Language pack: français (France) for the English generators (en_core, en_vocab, en_read).
Consignes et explications en français, on tutoie l’élève, phrases courtes.
Guillemets « … » et espaces insécables avant : ; ? ! (typographie française, ajoutées par t()).
"""
import re
from ws_common import svg_wrap  # noqa: F401

NB = " "

T = {
    # consignes
    "fill": "Complète :", "fill_neg": "Complète avec la forme négative :", "fill_q": "Complète la question :", "fill_fact": "Complète :",
    "fill_wh": "Quel mot interrogatif manque ?", "fill_plural": "Complète avec le pluriel de « {w} » :", "fill_tag": "Complète avec le question tag :",
    "fill_article": "Complète avec l’article :", "no_article": "pas d’article",
    "which_right": "Quelle phrase est correcte ?", "which_q": "Quelle question est correcte ?", "which_order": "Quelle phrase a le bon ordre des mots ?",
    "answer": "Quelle réponse convient ?", "ff_to_en": "Comment dit-on « {w} » en anglais ?", "ff_to_l1": "Que veut dire le mot anglais « {w} » ?",
    "ff_e": "« {w} » = {good}. Faux ami : {false} veut dire « {l1f} ».", "ff_e2": "{w} = « {l1f} ». Faux ami : « {l1} » se dit {good} en anglais.",
    "which_word": "Quel mot correspond à la définition ?", "look": "Regarde l’image :", "what_time": "Quelle heure est-il ?",
    "plural": "Quel est le pluriel de « {w} » ?", "he_form": "Quelle est la forme de « {w} » avec he, she et it ?",
    "ing_form": "Quelle est la forme en -ing de « {w} » ?", "past_of": "Quelle est la forme au prétérit (simple past) de « {w} » ?",
    "pp_of": "Quel est le participe passé (3e forme) de « {w} » ?", "comp_of": "Quel est le comparatif de « {w} » ?",
    "sup_of": "Quel est le superlatif de « {w} » ?", "a_an_q": "Quelle forme est correcte ?",
    "num_word": "Comment écrit-on {n} en anglais ?", "word_num": "Quel nombre est « {w} » ?", "ord_word": "Comment écrit-on {n} en toutes lettres ?",
    "ord_short": "Quelle est l’abréviation de « {w} » ?", "say_date": "Comment dit-on la date {d} en anglais ?", "say_price": "Comment dit-on {n} ?",
    "day_after": "Quel jour vient après {w} ?", "month_after": "Quel mois vient après {w} ?", "month_n": "Comment s’appelle le {n}e mois de l’année ?",
    "spell_right": "Quel mot est bien écrit ?", "to_passive": "Comment dit-on cette phrase au passif ? « {s} »",
    "report": "{n} dit : « {d} »", "report_q": "{n} demande : « {d} »", "report_cmd": "{n} dit : « {d} »",
    "near": "proche", "far": "plus loin", "plural_w": "pluriel", "singular_w": "singulier",
    # be, have got
    "be": "Avec « {subj} », on utilise « {form} » : {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Négation de be : am not, isn’t, aren’t. {s}",
    "be_q": "Dans une question, be se place devant le sujet : {s}",
    "be_short": "Réponse courte avec be : {s} Avec Yes, pas de contraction à la fin (Yes, I am).",
    "have_got": "Avec he, she et it, on dit has got ; sinon have got : {s}",
    "have_got_neg": "Négation : hasn’t got (he, she, it), sinon haven’t got. {s}",
    "have_got_q": "Question avec have got : Has/Have se place devant, got reste après le sujet. {s}",
    # pluriel
    "plural_s": "En général, on ajoute -s : {sg} → {pl}.",
    "plural_es": "Après s, x, ch, sh et o, on ajoute -es : {sg} → {pl}.",
    "plural_ies": "Consonne + y : le y devient -ies. {sg} → {pl}.",
    "plural_ves": "Certains mots en -f ou -fe font -ves : {sg} → {pl}.",
    "plural_irr": "Pluriel irrégulier à apprendre : {sg} → {pl}.",
    "plural_same": "Le singulier et le pluriel sont identiques : one {sg}, two {pl}.",
    # a / an
    "a_an_an": "« an » devant un son voyelle : {s}.", "a_an_a": "« a » devant un son consonne : {s}. C’est le son qui compte, pas la lettre.",
    # possessifs
    "poss_det": "Pour « {who} », le déterminant possessif est « {form} ».",
    "gen_sg": "La possession avec ’s : {s}.", "gen_pl": "Au pluriel en -s, on met seulement l’apostrophe : {s}.", "gen_irr": "Un pluriel sans -s prend ’s : {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = singulier, these/those = pluriel ; this/these = proche, that/those = plus loin)",
    # présent simple
    "ps_3sg": "He, she, it : n’oublie pas le -s ! {s}",
    "ps_base": "Avec {subj}, le verbe reste sans -s : {s}",
    "ps_spell": "{w} → {form}. Après s, x, ch, sh, o : -es. Consonne + y : -ies.",
    "ps_neg": "Négation au présent simple : doesn’t (he, she, it), sinon don’t + base verbale. {s}",
    "ps_q": "Question au présent simple avec Does (he, she, it) ou Do + base verbale : {s}",
    "ps_short": "Réponse courte avec do/does : {s}",
    "freq": "Les adverbes de fréquence se placent devant le verbe : {s}",
    "freq_be": "Avec be (am, is, are), l’adverbe de fréquence se place après : {s}",
    # can
    "can_fact": "{s}", "can_form": "Après can : la base verbale, sans to et sans -s : {s}",
    "can_q": "Question avec can : can se place devant, sans do : {s}", "can_short": "Réponse courte avec can : {s}",
    # mots interrogatifs
    "wh_what": "What = que, quoi, quel. {s}", "wh_where": "Where = où. {s}", "wh_when": "When = quand. {s}", "wh_who": "Who = qui. {s}",
    "wh_why": "Why = pourquoi. La réponse commence souvent par Because. {s}", "wh_how": "How = comment. {s}", "wh_how_old": "How old = quel âge. {s}",
    "wh_how_many": "How many = combien (dénombrable). {s}", "wh_how_much": "How much = combien / combien ça coûte. {s}", "wh_whose": "Whose = à qui. {s}",
    "wh_which": "Which = lequel / laquelle (parmi un choix). {s}", "wh_what_time": "What time = à quelle heure. {s}", "wh_how_often": "How often = à quelle fréquence. {s}",
    "wh_how_long": "How long = combien de temps. {s}",
    # prépositions
    "pt_at": "at pour les heures et les moments précis (at night, at the weekend) : {s}",
    "pt_on": "on pour les jours et les dates : {s}", "pt_in": "in pour les mois, les années, les saisons et les moments de la journée : {s}",
    "pp_place": "Le mot qui convient pour la position est « {w} ».",
    # forme progressive
    "prog": "Présent en be + -ing : am/is/are + -ing pour une action en cours. {s}",
    "ing_spell": "{w} → {form}. Le -e muet tombe, -ie devient -y, après une voyelle courte accentuée on double la consonne.",
    "prog_q": "Question : am/is/are devant le sujet : {s}", "prog_neg": "Négation : am not, isn’t, aren’t + -ing : {s}",
    "sop_now": "« {sig} » montre que l’action est en cours → be + -ing.",
    "sop_hab": "« {sig} » montre une habitude → présent simple.",
    # passé
    "was_were": "Prétérit de be : was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Verbe régulier : on ajoute -ed ({w} → {form}). {s}", "past_irr": "Verbe irrégulier : {w} → {form}. {s}",
    "past_neg": "Négation au prétérit : didn’t + base verbale. {s}", "past_q": "Question au prétérit : Did + base verbale. {s}",
    "past_prog": "Prétérit en be + -ing (was/were + -ing) pour l’action longue qui était en cours : {s}",
    "when_while_when": "when introduit en général l’action courte et soudaine : {s}",
    "when_while_while": "while introduit l’action longue qui était en cours : {s}",
    # some / any, much / many
    "sa_pos": "some dans une phrase affirmative : {s}", "sa_neg": "any dans une phrase négative : {s}", "sa_q": "any dans une question : {s}",
    "sa_offer": "some quand on propose ou demande quelque chose : {s}",
    "mm_count": "« {w} » est dénombrable → many.", "mm_unc": "« {w} » est indénombrable → much.",
    "mm_lot": "Dans une phrase affirmative, on dit plutôt a lot of : a lot of {w}.",
    "fl_count": "« {w} » est dénombrable → (a) few. a few = quelques, few = peu de.", "fl_unc": "« {w} » est indénombrable → (a) little. a little = un peu de, little = peu de.",
    # comparaison
    "comp_short": "Adjectif court : -er. {w} → {form}.", "comp_y": "Consonne + y devient -ier : {w} → {form}.",
    "comp_double": "Voyelle courte + consonne : on double la consonne : {w} → {form}.", "comp_e": "Finit par -e : on ajoute seulement -r : {w} → {form}.",
    "comp_long": "Adjectif long : more + adjectif : {w} → {form}.", "comp_irr": "Irrégulier : {w} → {form}.",
    "sup_short": "Adjectif court : the …-est. {w} → {form}.", "sup_y": "Consonne + y devient -iest : {w} → {form}.",
    "sup_double": "Voyelle courte + consonne : on double la consonne : {w} → {form}.", "sup_e": "Finit par -e : on ajoute seulement -st : {w} → {form}.",
    "sup_long": "Adjectif long : the most + adjectif : {w} → {form}.", "sup_irr": "Irrégulier : {w} → {form}.",
    "than": "Dans une comparaison, « que » se dit than (pas then) : {s}", "as_as": "« aussi … que » se dit as … as : {s}",
    # futur
    "going_to": "going to pour un projet : am/is/are going to + base verbale. {s}",
    "going_sign": "On voit déjà maintenant que cela va arriver → going to.",
    "will_pred": "will pour une prévision : {s}", "will_offer": "will pour proposer spontanément : {s}",
    "will_spont": "will pour une décision prise sur le moment : {s}", "will_promise": "will pour une promesse : {s}", "will_fact": "will pour un fait à venir : {s}",
    "fut_arr": "be + -ing pour un rendez-vous déjà fixé : {s}",
    "fut_timetable": "Présent simple pour les horaires et les programmes fixes : {s}",
    # pronoms
    "obj_pron": "Pour « {w} », le pronom complément est « {form} ».", "poss_pron": "« {form} » s’emploie seul (sans nom) : It’s {det} {w} → It’s {form}.",
    "reflex": "Pronom réfléchi : {form}. {s}",
    # present perfect
    "presperf": "Present perfect : have/has + participe passé ({w} → {form}). {s}",
    "pp_irr": "Verbe irrégulier : {w} – {p} – {form}.",
    "since": "since + point de départ (depuis quand ?) : since {w}. {s}", "for": "for + durée (depuis combien de temps ?) : for {w}. {s}",
    "adv_ever": "ever = déjà, un jour (dans une question) : {s}", "adv_never": "never = jamais : {s}", "adv_already": "already = déjà : {s}",
    "adv_yet_q": "yet = déjà (dans une question, en fin de phrase) : {s}", "adv_yet_neg": "not … yet = pas encore : {s}", "adv_just": "just = venir de : {s}",
    "pop_past": "« {sig} » indique un moment précis du passé → prétérit (simple past).",
    "pop_perf": "« {sig} » est un indice du present perfect.",
    "ppp": "Present perfect en be + -ing pour une action qui dure jusqu’à maintenant : have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + participe passé) pour ce qui s’était passé avant : {s}",
    # conditionnelles
    "if1_if": "Condition de type 1 : après if, on met le présent simple (pas will) : {s}",
    "if1_main": "Condition de type 1 : dans la principale, will + base verbale : {s}",
    "if2_if": "Condition de type 2 : après if, on met le prétérit : {s}", "if2_main": "Condition de type 2 : dans la principale, would + base verbale : {s}",
    "if3_if": "Condition de type 3 : après if, on met le past perfect (had + participe passé) : {s}",
    "if3_main": "Condition de type 3 : dans la principale, would have + participe passé : {s}",
    # adverbes
    "adv_ly": "L’adverbe dit comment on fait quelque chose : {w} → {form}.", "adv_irr": "Adverbe irrégulier : {w} → {form}.",
    "aoa_link": "Après des verbes comme be, look, feel, taste, smell, on met l’adjectif : {s}",
    "aoa_verb": "L’adverbe décrit un verbe : {s}", "aoa_noun": "Devant un nom, on met l’adjectif : {s}",
    # relatives
    "rel_person": "who pour les personnes : {s}", "rel_thing": "which pour les choses et les animaux : {s}", "rel_whose": "whose = dont (+ nom), à qui : {s}",
    "rel_place": "where pour les lieux : {s}",
    "contact_ok": "Ici, le pronom relatif est complément : on peut l’omettre. {s}",
    "contact_no": "Ici, le pronom relatif est sujet : on ne peut pas l’omettre. {s}",
    # modaux
    "mod_mustnt": "mustn’t = interdiction (il ne faut pas) : {s}", "mod_donthave": "don’t have to = ce n’est pas obligatoire : {s}", "mod_must": "must = devoir, il faut : {s}",
    "mod_can_perm": "Can/May I …? = Est-ce que je peux … ? {s}", "mod_neednt": "needn’t = ce n’est pas la peine : {s}",
    "mod_have_to": "have to/has to = devoir (obligation) : {s}", "mod_could": "could = pouvait, savait (passé de can) : {s}", "mod_had_to": "had to = a dû, devait : {s}",
    "mod_should": "should = devrait (conseil) : {s}", "mod_shouldnt": "shouldn’t = ne devrait pas : {s}",
    "mod_be_able": "Au futur, can devient will be able to : {s}", "mod_be_able_past": "Pour une capacité réussie au passé : was/were able to. {s}",
    "mod_cant": "can’t = ne pas pouvoir : {s}", "mod_not_allowed": "not be allowed to = ne pas avoir le droit de : {s}", "mod_be_allowed": "Au futur, « avoir le droit » : will be allowed to. {s}",
    # passif
    "pass_pres": "Passif au présent : am/is/are + participe passé. {s}", "pass_past": "Passif au prétérit : was/were + participe passé. {s}",
    "pass_fut": "Passif au futur : will be + participe passé. {s}", "pass_prog": "Passif en be + -ing : am/is/are being + participe passé. {s}",
    "pass_perf": "Passif au present perfect : has/have been + participe passé. {s}", "pass_mod": "Passif avec un modal : modal + be + participe passé. {s}",
    "pass_pastprog": "Passif au prétérit en be + -ing : was/were being + participe passé. {s}", "pass_pastperf": "Passif au past perfect : had been + participe passé. {s}",
    "pass_rule": "Le complément devient sujet, be se met au même temps, suivi du participe passé ; l’agent est introduit par by : {s}",
    # discours indirect
    "rs_is_was": "Concordance des temps : am/is → was. On adapte les pronoms. {s}", "rs_pres_past": "Présent simple → prétérit. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Prétérit → past perfect. {s}", "rs_prog": "be + -ing au présent → was/were + -ing. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Question indirecte : ordre de la phrase affirmative (sujet avant verbe) ; pour une question fermée, on utilise if. {s}",
    "rs_cmd": "Ordre au discours indirect : told + personne + to + base verbale ; interdiction avec not to. {s}",
    # gérondif / infinitif
    "gerund_verb": "Après « {w} », on met la forme en -ing : {s}", "inf_verb": "Après « {w} », on met to + base verbale : {s}",
    "gerund_prep": "Après une préposition (ici « {w} »), on met la forme en -ing : {s}",
    # question tags
    "tag_pos": "Phrase affirmative → question tag négatif avec le même auxiliaire : {s}",
    "tag_neg": "Phrase négative → question tag affirmatif : {s}", "tag_special": "Cas particulier : {s}",
    # mots de liaison
    "link_reason": "because = parce que : {s}", "link_contrast": "but = mais : {s}", "link_although": "although/even though = bien que (+ proposition) : {s}",
    "link_however": "However = cependant (en début de phrase, avec une virgule) : {s}", "link_despite": "despite = malgré (+ nom ou -ing) : {s}",
    "link_result": "so = donc, alors : {s}", "link_or": "or = ou : {s}", "link_therefore": "Therefore = par conséquent : {s}",
    "link_whereas": "whereas = alors que (opposition) : {s}", "link_so_that": "so that = pour que, afin que : {s}", "link_then": "Then = ensuite, puis : {s}",
    "link_moreover": "Moreover = de plus : {s}", "link_unless": "unless = à moins que, sauf si : {s}",
    "word_order": "Ordre des mots : sujet – verbe – complément – lieu – temps : {s}",
    # articles
    "art_general": "Pour une idée générale, pas d’article : {s}", "art_general_pl": "Généralité au pluriel, sans article : {s}",
    "art_unique": "the pour une chose unique : {s}", "art_sport": "Pas d’article devant un sport : {s}",
    "art_instrument": "the devant un instrument de musique : {s}", "art_institution": "go to school, be in hospital : sans article : {s}",
    "art_specific": "the pour une chose précise que l’on connaît : {s}", "art_job": "a/an devant un métier : {s}", "art_meal": "Pas d’article devant un repas : {s}",
    "art_river": "Les fleuves prennent the : {s}", "art_country": "La plupart des pays s’emploient sans article : {s}", "art_country_the": "the avec les pays qui contiennent States, Kingdom ou Republic : {s}",
    # nombres, dates, heure, argent
    "num": "{n} = {w}", "ord": "{n} = {w}. Exceptions : first, second, third, fifth, ninth, twelfth.",
    "date": "On dit la date avec un ordinal : {s}", "days_list": "Les jours : Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Les mois : January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "En anglais, les jours et les mois prennent une majuscule : {w}.",
    "time_oclock": "Heure pile : … o’clock.", "time_half": "Attention : half past three = trois heures et demie (3 h 30).",
    "time_qtr": "quarter past = et quart, quarter to = moins le quart.", "time_5": "Jusqu’à la demie : … past ; après : … to.",
    "price": "Les prix : {s}",
    # vocabulaire
    "v_to_en": "Comment dit-on « {w} » en anglais ?", "v_to_l1": "Que veut dire « {w} » ?", "v_means": "{w} = {tr}",
    "v_odd": "Quel mot n’est pas de la même famille ?", "v_odd_e": "« {w} » appartient au thème {g}, les autres au thème {g2}.",
    "v_group": "À quel thème appartient « {w} » ?", "v_group_e": "{w} = {tr} (thème {g})",
    "v_spell": "Comment écrit-on correctement « {tr} » en anglais ?", "v_spell_e": "La bonne orthographe est « {w} » ({tr}).",
    # lecture, dialogues, situations
    "read": "Lis le texte et réponds à la question :", "rd_e": "Le texte dit : « {s} »", "rd_true": "Seule cette phrase correspond au texte.",
    "rd_text": "La réponse se trouve dans le texte.",
    "dia": "Quelle réponse convient ?", "dia_e": "À « {a} », on répond : « {b} »",
    "sit_q": "{s} Que dis-tu ?", "sit_e": "La bonne réponse est : « {s} » {why}",
    "sit_cola": "Tu es au café et tu veux un coca.", "sit_late": "Tu arrives en retard en cours.",
    "sit_way_station": "Tu demandes à une dame le chemin de la gare.", "sit_price": "Tu veux savoir combien coûte quelque chose.",
    "sit_name": "Tu veux savoir comment s’appelle un nouvel élève.", "sit_repeat": "Tu n’as pas compris et tu demandes de répéter.",
    "sit_spell": "Tu veux savoir comment s’écrit un mot.", "sit_help": "Tu as besoin d’aide et tu en demandes.",
    "sit_birthday": "C’est l’anniversaire de ton amie aujourd’hui.", "sit_toilet": "Tu cherches les toilettes.",
    "sit_open_window": "Il fait chaud. Tu demandes si tu peux ouvrir la fenêtre.", "sit_understand": "Tu ne comprends pas une question.",
    "sit_meet": "Tu fais la connaissance de quelqu’un et tu le salues.", "sit_thanks": "Tu remercies chaleureusement.",
    "sit_weather": "Tu demandes quel temps il fait aujourd’hui.", "sit_hungry": "Tu dis que tu as faim.", "sit_cold_room": "Tu dis que tu as froid.",
    "sit_age": "Tu dis que tu as treize ans.", "sit_like_better": "Tu dis que tu préfères le thé au café.",
    "sit_look_forward": "Tu écris que tu as hâte de voir ta correspondante.", "sit_borrow": "Tu veux emprunter le vélo de ton ami.",
    "sit_since_years": "Tu dis que tu habites ici depuis trois ans.", "sit_become": "Tu dis que tu veux devenir vétérinaire.",
    "sit_get_present": "Tu racontes que tu as eu un vélo pour ton anniversaire.", "sit_mobile": "Tu veux utiliser le portable d’un ami un instant.",
    "sit_ticket": "Tu achètes un billet aller simple pour Londres.", "sit_menu": "Au restaurant, vous voulez voir la carte.",
    "sit_cheaper": "Dans un magasin, c’est trop cher. Tu demandes quelque chose de moins cher.", "sit_ill": "Tu dis que tu ne te sens pas bien.",
    "sit_agree": "Tu dis que tu es d’accord.", "sit_opinion": "Tu dis qu’à ton avis, l’idée est géniale.",
    "sit_wait": "Tu demandes poliment à quelqu’un d’attendre un instant.",
    "why_cola": "Avec please, la demande est polie.", "why_name": "« How do you call yourself? » est traduit mot à mot du français.",
    "why_price": "« coûter » : How much is …? L’ordre « How much costs … » est faux.",
    "why_weather": "On dit What’s the weather like? (pas How … like).", "why_hungry": "En anglais : I’m hungry (et non « I have hunger »).",
    "why_cold_room": "En anglais, on « est » froid : I’m cold.", "why_age": "L’âge se dit avec be : I’m thirteen (years old), et non « I have thirteen years ».",
    "why_like_better": "prefer … to … = préférer … à ….", "why_look_forward": "Après look forward to, on met la forme en -ing.",
    "why_borrow": "borrow = emprunter, lend = prêter.", "why_since_years": "depuis + durée = for, avec le present perfect.",
    "why_become": "Devant un métier, l’anglais met a/an : become a vet.", "why_get_present": "« J’ai eu un cadeau » = I got a present, pas « I had ».",
    "why_mobile": "« portable » n’est pas un téléphone en anglais : mobile (phone).", "why_menu": "La carte du restaurant = the menu (a card = une carte à jouer, une carte postale).",
    "why_agree": "agree est un verbe : I agree (sans am).", "why_opinion": "« à mon avis » = in my opinion.",
    "why_ill": "On dit I don’t feel well (sans me).", "why_thanks": "Thank you very much est la formule habituelle.",
    "why_meet": "meet = rencontrer, meat = la viande.", "why_understand": "Négation avec don’t : I don’t understand.",
    "v_colour_q": "Quelle est cette couleur ?", "v_what_is": "Comment dit-on cela en anglais ?", "v_weather_q": "Quel temps fait-il ?", "v_pic_label": "image",
}

T.update({
    "phrasal_q": "Complète avec le verbe à particule ({de}) :", "phrasal": "{w} = {de}. La particule change le sens du verbe : {s}",
    "wf_noun": "Quel nom correspond à « {w} » ?", "wf_adj": "Quel adjectif correspond à « {w} » ?", "wf_opp": "Quel est le contraire de « {w} » ?",
    "wf_person": "Comment s’appelle la personne qui correspond à « {w} » ?",
    "wf_e_noun": "{w} → {form}. Les noms se forment souvent avec -tion, -ment, -ness, -ity, -dom, -ship ou -hood.",
    "wf_e_adj": "{w} → {form}. Les adjectifs se forment souvent avec -ful, -ous, -able, -al ou -y.",
    "wf_e_opp": "{w} → {form}. Le contraire se forme avec un-, in-, im-, il-, ir-, dis- ou mis- ; le bon préfixe s’apprend.",
    "wf_e_person": "{w} → {form}. Les noms de personnes se forment avec -er, -or, -ist ou -ian.",
    "part_q": "Quelle phrase avec un participe a le même sens ? « {s} »",
    "part_pres": "Sens actif (who is … / who …) : participe présent (-ing) : {s}",
    "part_past": "Sens passif (which was … / which are …) : participe passé : {s}",
    "part_adv": "La subordonnée devient une forme en -ing quand les deux parties ont le même sujet (négation : Not + -ing) : {s}",
    "part_adv_perf": "Action antérieure (after he had …) : Having + participe passé : {s}",
    "coll": "Expression figée (collocation) à apprendre en bloc : {s}",
    "wish_now": "Souhait sur le présent : I wish + prétérit (souvent were avec be) : {s}",
    "wish_past": "Regret sur le passé : I wish + past perfect (had + participe passé) : {s}",
    "wish_would": "Agacement face au comportement de quelqu’un : I wish + would + base verbale : {s}",
    "report_time": "Discours indirect : {d}",
    "rs_time": "Au discours indirect, les indications de temps et de lieu changent souvent : {w} → {form}.",
    "formal_q": "Quelle formule convient dans une lettre ou un e-mail formel ?",
    "formal_greet": "Formule d’appel formelle quand on ne connaît pas le nom : {s}",
    "formal_close_ff": "Après « Dear Sir or Madam », on termine par « Yours faithfully » : {s}",
    "formal_close_s": "Après « Dear Mr/Ms … » (avec un nom), on termine par « Yours sincerely » : {s}",
    "formal_purpose": "On indique poliment et complètement la raison du courrier : {s}",
    "formal_end": "Phrase de conclusion formelle habituelle : {s}",
    "formal_request": "Demande polie avec would/could au lieu d’un ordre : {s}",
    "formal_decline": "Refus poli avec « I am afraid … » et sans contraction : {s}",
    "formal_thanks": "Remerciement formel qui renvoie au courrier reçu : {s}",
    "formal_complain": "Réclamation objective, sans mots impolis : {s}",
    "formal_attach": "Mention formelle d’une pièce jointe : {s}",
    "formal_apology": "Excuses formelles avec « apologise » : {s}",
    "formal_offer": "Proposition formelle de répondre aux questions : {s}",
    "err_since_for": "« depuis » + durée = for, avec le present perfect (pas le présent) ; since + point de départ : {s}",
    "err_look_forward": "look forward to + -ing (to est ici une préposition) : {s}",
    "err_good_at": "« bon en » = good at : {s}", "err_past": "Avec yesterday, on met le prétérit ; après did, la base verbale : {s}",
    "err_ps_neg": "he/she/it : doesn’t + base verbale (sans -s) : {s}", "err_there_are": "« il y a » = there is/there are ; people est un pluriel : {s}",
    "err_interested": "« intéressé par » = interested in (interesting = intéressant) : {s}", "err_discuss": "discuss s’emploie sans about (« discuter de ») : {s}",
    "err_age": "L’âge se dit avec be : I’m 15 (years old), et non « I have 15 years » : {s}", "err_if1": "Après if, pas de will : {s}",
    "err_word_order": "Ordre des mots : sujet – verbe – complément/lieu – manière – temps ; on ne sépare pas le verbe de son complément : {s}",
    "err_explain": "explain something to somebody (pas « explain me ») : {s}",
    "err_than": "Dans une comparaison, « que » = than (pas as ni then) : {s}", "err_news": "news est singulier en anglais : {s}",
    "err_information": "information n’a pas de pluriel et ne prend pas a : {s}", "err_advice": "advice n’a pas de pluriel ; « un conseil » = a piece of advice : {s}",
    "err_used_to": "be used to + -ing = être habitué à : {s}", "err_everybody": "everybody se construit avec un verbe au singulier : {s}",
    "err_agree": "agree est un verbe, donc pas de am : I agree with you : {s}", "err_make_let": "make/let + personne + base verbale, sans to : {s}",
    "err_want_you": "want + personne + to + base verbale (pas « want that ») : {s}", "err_afraid": "« avoir peur de » = be afraid of : {s}",
    "err_depend": "« dépendre de » = depend on : {s}", "err_enjoy": "enjoy a besoin d’un complément ; « bien s’amuser » = enjoy yourself : {s}",
    "err_any": "Pas de double négation en anglais : don’t … any : {s}", "err_lend": "lend = prêter, borrow = emprunter : {s}",
    "err_people": "people est un pluriel : people are : {s}", "err_job": "Devant un métier, l’anglais met a/an : {s}",
    "err_since_when": "« depuis quand ? » = How long have you … ? (present perfect) : {s}",
    "err_listen": "listen to (écouter quelqu’un/quelque chose) : {s}", "err_wait": "wait for (attendre quelqu’un) : {s}",
    "err_say_tell": "tell + personne ; say sans personne : {s}", "err_adj_plural": "En anglais, l’adjectif ne s’accorde pas : {s}",
    "err_adj_place": "L’adjectif se place devant le nom : {s}", "err_ago": "« il y a » + durée (passé) = … ago, avec le prétérit : {s}",
    "err_hair": "hair est indénombrable (les cheveux) : {s}", "err_furniture": "furniture est indénombrable (les meubles) : {s}",
    "err_homework": "homework est indénombrable (les devoirs) : {s}", "err_married": "« marié à » = married to : {s}",
    "err_arrive": "arrive at (un lieu précis) / arrive in (une ville, un pays) : {s}", "err_possessive": "Avec les parties du corps, l’anglais met le possessif : {s}",
    "mperf_must": "must have + participe passé = a dû … (déduction presque sûre sur le passé) : {s}",
    "mperf_cant": "can’t have + participe passé = n’a pas pu … (c’est impossible) : {s}",
    "mperf_might": "might/may have + participe passé = a peut-être … : {s}",
    "mperf_should": "should have + participe passé = aurait dû … (reproche, regret) : {s}",
    "mperf_shouldnt": "shouldn’t have + participe passé = n’aurait pas dû … : {s}",
    "mperf_could": "could have + participe passé = aurait pu … (possibilité non réalisée) : {s}",
    "num_sum": "Calcule en anglais :", "num_sum_e": "{s} : en anglais, {w}",
    "err_when_as": "« quand » dans le passé = when : {s}",
})

THEME = {"colours": "les couleurs", "school": "le matériel scolaire", "animals": "les animaux", "family": "la famille", "body": "le corps", "food": "la nourriture et les boissons",
         "clothes": "les vêtements", "weather": "la météo", "seasons": "les saisons", "house": "la maison", "free_time": "les loisirs et le sport",
         "town": "la ville", "transport": "les transports", "jobs": "les métiers", "feelings": "les émotions", "subjects": "les matières scolaires",
         "routine": "la journée", "holidays": "les vacances et les voyages", "media": "les médias et la technologie", "environment": "l’environnement",
         "health": "la santé", "shopping": "les achats", "verbs_basic": "les actions", "adjectives": "les adjectifs",
         "work": "le travail", "society": "la société et la politique", "technology": "les sciences et la technologie"}

FR = {
    # work
    "job application": "la candidature", "interview": "l’entretien d’embauche", "CV": "le CV", "salary": "le salaire", "experience": "l’expérience",
    "colleague": "le/la collègue", "boss": "le/la patron(ne)", "employee": "l’employé(e)", "part-time job": "le travail à temps partiel / le petit boulot",
    "full-time job": "l’emploi à temps plein", "skills": "les compétences", "career": "la carrière", "work experience": "le stage en entreprise",
    "training": "la formation", "company": "l’entreprise", "office": "le bureau", "apply": "postuler", "earn": "gagner (de l’argent)", "unemployed": "au chômage",
    "qualifications": "les diplômes / les qualifications",
    # society
    "government": "le gouvernement", "election": "l’élection", "vote": "voter", "law": "la loi", "rights": "les droits", "poverty": "la pauvreté",
    "equality": "l’égalité", "democracy": "la démocratie", "citizen": "le citoyen / la citoyenne", "volunteer": "le/la bénévole",
    "charity": "l’association caritative", "community": "la communauté", "protest": "la manifestation", "opinion": "l’opinion / l’avis",
    "discrimination": "la discrimination", "tolerance": "la tolérance", "freedom of speech": "la liberté d’expression", "politician": "l’homme / la femme politique",
    # technology
    "invention": "l’invention", "research": "la recherche", "scientist": "le/la scientifique", "artificial intelligence": "l’intelligence artificielle",
    "robot": "le robot", "data": "les données", "privacy": "la vie privée", "device": "l’appareil", "experiment": "l’expérience (scientifique)", "discovery": "la découverte",
    "software": "le logiciel", "network": "le réseau", "cyberbullying": "le cyberharcèlement", "fake news": "les fausses informations", "online banking": "la banque en ligne",
    "screen time": "le temps d’écran", "virtual reality": "la réalité virtuelle", "update": "la mise à jour",
    # colours
    "red": "rouge", "blue": "bleu", "green": "vert", "yellow": "jaune", "orange": "orange", "purple": "violet", "pink": "rose", "brown": "marron",
    "black": "noir", "white": "blanc", "grey": "gris",
    # school
    "pen": "le stylo", "pencil": "le crayon", "rubber": "la gomme", "ruler": "la règle", "book": "le livre", "exercise book": "le cahier",
    "schoolbag": "le cartable", "pencil case": "la trousse", "desk": "le bureau / la table", "chair": "la chaise", "board": "le tableau",
    "scissors": "les ciseaux", "glue": "la colle", "sharpener": "le taille-crayon", "classroom": "la salle de classe", "teacher": "le professeur / la maîtresse",
    "timetable": "l’emploi du temps", "felt tip": "le feutre", "calculator": "la calculatrice", "dictionary": "le dictionnaire",
    # animals
    "dog": "le chien", "cat": "le chat", "horse": "le cheval", "cow": "la vache", "pig": "le cochon", "sheep": "le mouton", "mouse": "la souris",
    "rabbit": "le lapin", "bird": "l’oiseau", "fish": "le poisson", "duck": "le canard", "frog": "la grenouille", "lion": "le lion", "tiger": "le tigre",
    "elephant": "l’éléphant", "monkey": "le singe", "giraffe": "la girafe", "snake": "le serpent", "bear": "l’ours", "guinea pig": "le cochon d’Inde",
    "hamster": "le hamster", "chicken": "la poule", "bee": "l’abeille", "butterfly": "le papillon", "squirrel": "l’écureuil", "owl": "la chouette",
    # family
    "mother": "la mère", "father": "le père", "sister": "la sœur", "brother": "le frère", "grandmother": "la grand-mère",
    "grandfather": "le grand-père", "aunt": "la tante", "uncle": "l’oncle", "cousin": "le cousin / la cousine", "parents": "les parents",
    "son": "le fils", "daughter": "la fille (enfant)", "baby": "le bébé", "grandparents": "les grands-parents", "twins": "les jumeaux",
    # body
    "head": "la tête", "hair": "les cheveux", "eye": "l’œil", "ear": "l’oreille", "nose": "le nez", "mouth": "la bouche", "tooth": "la dent",
    "arm": "le bras", "hand": "la main", "finger": "le doigt", "leg": "la jambe", "foot": "le pied", "knee": "le genou", "back": "le dos",
    "stomach": "le ventre", "neck": "le cou", "shoulder": "l’épaule", "face": "le visage", "toe": "l’orteil",
    # food
    "bread": "le pain", "butter": "le beurre", "cheese": "le fromage", "milk": "le lait", "water": "l’eau", "juice": "le jus",
    "apple": "la pomme", "banana": "la banane", "orange juice": "le jus d’orange", "egg": "l’œuf", "potato": "la pomme de terre",
    "carrot": "la carotte", "tomato": "la tomate", "rice": "le riz", "cake": "le gâteau", "chocolate": "le chocolat", "ice cream": "la glace",
    "sandwich": "le sandwich", "soup": "la soupe", "tea": "le thé", "sausage": "la saucisse", "salad": "la salade", "strawberry": "la fraise",
    "honey": "le miel", "jam": "la confiture", "pasta": "les pâtes", "biscuit": "le biscuit", "pear": "la poire", "grapes": "le raisin",
    "onion": "l’oignon", "meat": "la viande", "sweets": "les bonbons",
    # clothes
    "T-shirt": "le tee-shirt", "jumper": "le pull", "trousers": "le pantalon", "jeans": "le jean", "skirt": "la jupe", "dress": "la robe",
    "shoes": "les chaussures", "socks": "les chaussettes", "jacket": "la veste", "coat": "le manteau", "hat": "le chapeau", "cap": "la casquette",
    "scarf": "l’écharpe", "gloves": "les gants", "boots": "les bottes", "shorts": "le short", "shirt": "la chemise",
    "pyjamas": "le pyjama", "trainers": "les baskets", "swimsuit": "le maillot de bain",
    # weather, seasons
    "sunny": "ensoleillé", "rainy": "pluvieux", "snowy": "enneigé", "windy": "venteux", "cloudy": "nuageux", "foggy": "brumeux", "stormy": "orageux",
    "hot": "très chaud", "cold": "froid", "warm": "chaud, doux", "rain": "la pluie", "snow": "la neige", "wind": "le vent", "cloud": "le nuage",
    "thunderstorm": "l’orage", "rainbow": "l’arc-en-ciel",
    "spring": "le printemps", "summer": "l’été", "autumn": "l’automne", "winter": "l’hiver",
    # house
    "kitchen": "la cuisine", "bathroom": "la salle de bains", "bedroom": "la chambre", "living room": "le salon", "garden": "le jardin",
    "hall": "l’entrée", "stairs": "l’escalier", "window": "la fenêtre", "door": "la porte", "wall": "le mur", "floor": "le sol", "roof": "le toit",
    "garage": "le garage", "bed": "le lit", "sofa": "le canapé", "table": "la table", "cupboard": "le placard", "wardrobe": "l’armoire",
    "shelf": "l’étagère", "lamp": "la lampe", "fridge": "le réfrigérateur", "cooker": "la cuisinière", "shower": "la douche", "bath": "la baignoire",
    "armchair": "le fauteuil", "carpet": "le tapis",
    # free time
    "football": "le football", "tennis": "le tennis", "swimming": "la natation", "riding": "l’équitation", "reading": "la lecture", "dancing": "la danse",
    "painting": "la peinture", "cycling": "le vélo", "skating": "le patin / le roller", "chess": "les échecs", "guitar": "la guitare", "piano": "le piano",
    "drums": "la batterie", "basketball": "le basket", "hockey": "le hockey", "volleyball": "le volley", "judo": "le judo", "climbing": "l’escalade",
    "gymnastics": "la gymnastique", "skiing": "le ski",
    # town
    "station": "la gare", "bus stop": "l’arrêt de bus", "supermarket": "le supermarché", "baker’s": "la boulangerie", "library": "la bibliothèque",
    "museum": "le musée", "hospital": "l’hôpital", "police station": "le commissariat", "post office": "la poste", "cinema": "le cinéma",
    "park": "le parc", "church": "l’église", "swimming pool": "la piscine", "café": "le café", "bank": "la banque", "sports centre": "le centre sportif",
    "shopping centre": "le centre commercial", "bridge": "le pont", "street": "la rue", "zoo": "le zoo", "town hall": "la mairie",
    "chemist’s": "la pharmacie",
    # transport
    "car": "la voiture", "bus": "le bus", "train": "le train", "bike": "le vélo", "plane": "l’avion", "ship": "le navire",
    "underground": "le métro", "taxi": "le taxi", "tram": "le tramway", "motorbike": "la moto", "lorry": "le camion", "boat": "le bateau",
    "helicopter": "l’hélicoptère", "scooter": "la trottinette",
    # jobs
    "doctor": "le médecin", "nurse": "l’infirmier / l’infirmière", "police officer": "le policier / la policière",
    "firefighter": "le pompier", "vet": "le/la vétérinaire", "farmer": "l’agriculteur / l’agricultrice",
    "cook": "le cuisinier / la cuisinière", "baker": "le boulanger / la boulangère", "shop assistant": "le vendeur / la vendeuse", "pilot": "le/la pilote",
    "bus driver": "le conducteur / la conductrice de bus", "mechanic": "le/la mécanicien(ne)", "hairdresser": "le coiffeur / la coiffeuse",
    "waiter": "le serveur", "engineer": "l’ingénieur(e)", "artist": "l’artiste", "journalist": "le/la journaliste",
    "dentist": "le/la dentiste", "lawyer": "l’avocat(e)",
    # feelings
    "happy": "heureux", "sad": "triste", "angry": "en colère", "tired": "fatigué", "hungry": "affamé (avoir faim)", "thirsty": "assoiffé (avoir soif)", "bored": "qui s’ennuie",
    "excited": "tout excité, impatient", "scared": "effrayé", "nervous": "nerveux", "proud": "fier", "surprised": "surpris", "worried": "inquiet",
    "lonely": "seul (qui se sent seul)",
    # subjects
    "maths": "les maths", "English": "l’anglais", "German": "l’allemand", "art": "les arts plastiques", "music": "la musique", "PE": "l’EPS (le sport)", "history": "l’histoire",
    "geography": "la géographie", "biology": "les SVT (la biologie)", "chemistry": "la chimie", "physics": "la physique", "French": "le français", "RE": "l’enseignement religieux",
    "drama": "le théâtre", "computing": "l’informatique",
    # routine
    "get up": "se lever", "get dressed": "s’habiller", "have breakfast": "prendre le petit déjeuner", "go to school": "aller à l’école", "have lunch": "déjeuner",
    "do homework": "faire ses devoirs", "watch TV": "regarder la télé", "go to bed": "aller se coucher", "brush your teeth": "se brosser les dents", "have a shower": "prendre une douche",
    "tidy your room": "ranger sa chambre", "feed the cat": "nourrir le chat", "walk the dog": "promener le chien", "make your bed": "faire son lit",
    "have dinner": "dîner",
    # holidays
    "beach": "la plage", "sea": "la mer", "mountain": "la montagne", "river": "la rivière, le fleuve", "lake": "le lac", "forest": "la forêt", "island": "l’île",
    "tent": "la tente", "suitcase": "la valise", "passport": "le passeport", "ticket": "le billet", "map": "la carte (géographique)", "hotel": "l’hôtel",
    "campsite": "le camping", "sightseeing": "la visite touristique", "souvenir": "le souvenir (objet)", "sunglasses": "les lunettes de soleil", "postcard": "la carte postale",
    # media
    "smartphone": "le smartphone", "laptop": "l’ordinateur portable", "screen": "l’écran", "keyboard": "le clavier", "app": "l’application", "website": "le site internet",
    "password": "le mot de passe", "message": "le message", "download": "télécharger", "charger": "le chargeur", "headphones": "le casque (audio)",
    "social media": "les réseaux sociaux", "selfie": "le selfie", "printer": "l’imprimante", "search engine": "le moteur de recherche", "battery": "la batterie",
    # environment
    "pollution": "la pollution", "rubbish": "les déchets, les ordures", "recycling": "le recyclage", "climate change": "le changement climatique", "energy": "l’énergie",
    "waste": "le gaspillage, les déchets", "plastic": "le plastique", "solar power": "l’énergie solaire", "flood": "l’inondation", "drought": "la sécheresse",
    "environment": "l’environnement", "protect": "protéger", "wind farm": "le parc éolien", "greenhouse gas": "le gaz à effet de serre", "deforestation": "la déforestation",
    "endangered species": "l’espèce menacée", "public transport": "les transports en commun", "renewable energy": "l’énergie renouvelable",
    # health
    "headache": "le mal de tête", "a cold": "un rhume", "fever": "la fièvre", "cough": "la toux", "sore throat": "le mal de gorge",
    "medicine": "le médicament", "appointment": "le rendez-vous", "injury": "la blessure", "stomach ache": "le mal de ventre", "plaster": "le pansement",
    "temperature": "la température, la fièvre", "toothache": "le mal de dents", "healthy": "en bonne santé, sain", "ill": "malade",
    # shopping
    "price": "le prix", "cheap": "bon marché", "expensive": "cher", "receipt": "le ticket de caisse", "size": "la taille", "try on": "essayer (un vêtement)",
    "change": "la monnaie", "sale": "les soldes", "cash": "les espèces, le liquide", "credit card": "la carte bancaire", "customer": "le client / la cliente",
    "changing room": "la cabine d’essayage", "discount": "la réduction", "pay": "payer", "queue": "la file d’attente",
    # verbs
    "run": "courir", "jump": "sauter", "swim": "nager", "sing": "chanter", "dance": "danser", "read": "lire", "write": "écrire", "draw": "dessiner",
    "eat": "manger", "drink": "boire", "sleep": "dormir", "play": "jouer", "listen": "écouter", "speak": "parler", "open": "ouvrir",
    "close": "fermer", "help": "aider", "buy": "acheter", "ride": "monter (à cheval, à vélo)", "climb": "grimper",
    # adjectives
    "big": "grand, gros", "small": "petit", "old": "vieux", "new": "nouveau, neuf", "young": "jeune", "long": "long", "short": "court", "fast": "rapide", "slow": "lent",
    "easy": "facile", "difficult": "difficile", "loud": "bruyant, fort", "quiet": "calme, silencieux", "clean": "propre", "dirty": "sale",
    "full": "plein", "empty": "vide", "heavy": "lourd", "light": "léger", "strong": "fort", "weak": "faible", "friendly": "aimable, sympathique", "funny": "drôle",
    # pictures
    "flower": "la fleur", "ball": "le ballon", "cup": "la tasse", "star": "l’étoile", "moon": "la lune", "umbrella": "le parapluie", "tree": "l’arbre",
    "house": "la maison", "heart": "le cœur", "button": "le bouton",
}

# faux amis : (mot français, bon mot anglais, faux ami, sens du faux ami)
FALSE_FRIENDS = [
    ("actuellement", "currently / at the moment", "actually", "en fait"), ("une librairie", "bookshop", "library", "une bibliothèque"),
    ("éventuellement", "possibly", "eventually", "finalement"), ("sensible", "sensitive", "sensible", "raisonnable"),
    ("le collège", "secondary school", "college", "l’université, l’établissement d’études supérieures"), ("une journée", "day", "journey", "un voyage, un trajet"),
    ("un coin", "corner", "coin", "une pièce de monnaie"), ("une lecture", "reading", "lecture", "un cours magistral, une conférence"),
    ("rester", "stay", "rest", "se reposer"), ("assister à", "attend", "assist", "aider"), ("attendre", "wait", "attend", "assister à"),
    ("une déception", "disappointment", "deception", "une tromperie"), ("sympathique", "nice / friendly", "sympathetic", "compatissant"),
    ("le raisin", "grapes", "raisin", "le raisin sec"), ("une veste", "jacket", "vest", "un maillot de corps, un débardeur"),
    ("une cave", "cellar", "cave", "une grotte"), ("la monnaie (rendue)", "change", "money", "l’argent"), ("blesser", "hurt / injure", "bless", "bénir"),
    ("une affiche", "poster", "affair", "une liaison, une affaire"), ("un car", "coach", "car", "une voiture"),
    ("une phrase", "sentence", "phrase", "une expression, un groupe de mots"), ("un stage", "work placement", "stage", "une scène (de théâtre), une étape"),
    ("large", "wide", "large", "grand"), ("demander", "ask", "demand", "exiger"), ("un médecin", "doctor", "medicine", "un médicament"),
    ("la chance", "luck", "chance", "l’occasion, la possibilité"), ("un roman", "novel", "Roman", "romain"), ("une figure (visage)", "face", "figure", "un chiffre, une silhouette"),
    ("un délai", "deadline / time limit", "delay", "un retard"),
    ("les habits", "clothes", "habits", "les habitudes"), ("un agenda", "diary / planner", "agenda", "l’ordre du jour"),
    ("une prune", "plum", "prune", "un pruneau"), ("contrôler", "check", "control", "maîtriser, diriger"), ("un parent (de la famille)", "relative", "parent", "le père ou la mère"),
]

# verbes à particule : sens en français
PHRASAL_L1 = {
    "look after": "s’occuper de", "give up": "abandonner", "find out": "découvrir", "put on": "mettre (un vêtement)", "take off": "enlever",
    "turn on": "allumer", "turn off": "éteindre", "look up": "chercher (dans un dictionnaire)", "get on with": "bien s’entendre avec",
    "run out of": "ne plus avoir de", "come across": "tomber sur", "set off": "partir, se mettre en route", "pick up": "aller chercher",
    "look forward to": "avoir hâte de", "grow up": "grandir", "break down": "tomber en panne", "fill in": "remplir", "go on": "continuer",
    "wake up": "se réveiller", "get up": "se lever", "sit down": "s’asseoir", "call back": "rappeler", "throw away": "jeter",
    "put off": "reporter", "carry on": "continuer", "show off": "frimer", "make up": "inventer", "check in": "s’enregistrer",
    "turn down": "baisser (le son)", "look for": "chercher",
}

# erreurs fréquentes des francophones : (phrase correcte, [fausses], clé de l’explication)
ERR = [("I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."], "since_for"),
       ("I am looking forward to seeing you.", ["I am looking forward to see you.", "I look forward to see you.", "I am looking forward seeing you."], "look_forward"),
       ("She is good at maths.", ["She is good in maths.", "She is strong in maths.", "She is good on maths."], "good_at"),
       ("I didn’t see him yesterday.", ["I haven’t seen him yesterday.", "I didn’t saw him yesterday.", "I have not see him yesterday."], "past"),
       ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not likes fish."], "ps_neg"),
       ("There are a lot of people here.", ["There is a lot of people here.", "There are a lot of peoples here.", "It has a lot of people here."], "there_are"),
       ("I’m interested in history.", ["I’m interesting in history.", "I’m interested by history.", "I’m interesting by history."], "interested"),
       ("We discussed the problem.", ["We discussed about the problem.", "We discussed of the problem.", "We have discussed about the problem."], "discuss"),
       ("I’m 15 years old.", ["I have 15 years.", "I am 15 years.", "I have 15 years old."], "age"),
       ("If it rains, we will stay at home.", ["If it will rain, we will stay at home.", "If it rains, we stay at home tomorrow.", "If it would rain, we will stay at home."], "if1"),
       ("I play tennis every Saturday.", ["I play every Saturday tennis.", "Every Saturday I play to tennis.", "I every Saturday play tennis."], "word_order"),
       ("She explained the problem to me.", ["She explained me the problem.", "She explained to me the problem.", "She has explained me the problem."], "explain"),
       ("My brother is older than me.", ["My brother is older that me.", "My brother is more old than me.", "My brother is older then me."], "than"),
       ("The news is good.", ["The news are good.", "The newses are good.", "The new is good."], "news"),
       ("I need some information.", ["I need some informations.", "I need an information.", "I need many informations."], "information"),
       ("He gave me some good advice.", ["He gave me some good advices.", "He gave me a good advice.", "He gave me many advices."], "advice"),
       ("Everybody knows the answer.", ["Everybody know the answer.", "Everybody are knowing the answer.", "Everybodys know the answer."], "everybody"),
       ("I agree with you.", ["I am agree with you.", "I am agree.", "I’m agreeing you."], "agree"),
       ("He made me laugh.", ["He made me to laugh.", "He made me laughing.", "He made that I laughed."], "make_let"),
       ("I want you to come.", ["I want that you come.", "I want you come.", "I want that you will come."], "want_you"),
       ("How long have you known her?", ["Since when do you know her?", "How long do you know her?", "Since how long do you know her?"], "since_when"),
       ("I’m afraid of spiders.", ["I have fear of spiders.", "I’m afraid from spiders.", "I have afraid of spiders."], "afraid"),
       ("It depends on the weather.", ["It depends of the weather.", "It depends from the weather.", "It depends about the weather."], "depend"),
       ("I don’t have any money.", ["I don’t have no money.", "I have any money.", "I don’t have some money."], "any"),
       ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can I lend your pen?", "Can you borrow your pen to me?"], "lend"),
       ("The people are very friendly.", ["The people is very friendly.", "The peoples are very friendly.", "The people is very friendlys."], "people"),
       ("My mother is a nurse.", ["My mother is nurse.", "My mother is the nurse.", "My mother is an nurse."], "job"),
       ("I’m listening to music.", ["I’m listening music.", "I’m listening at music.", "I’m hearing to music."], "listen"),
       ("We are waiting for the bus.", ["We are waiting the bus.", "We are attending the bus.", "We are waiting after the bus."], "wait"),
       ("She told me the truth.", ["She said me the truth.", "She told to me the truth.", "She said to me the truth."], "say_tell"),
       ("They are very nice girls.", ["They are very nices girls.", "They are girls very nice.", "They are very nice girl."], "adj_plural"),
       ("I bought a red car.", ["I bought a car red.", "I bought a reds car.", "I bought one car red."], "adj_place"),
       ("I met her two years ago.", ["I met her there are two years.", "I have met her two years ago.", "I met her since two years."], "ago"),
       ("She has long hair.", ["She has long hairs.", "She has a long hair.", "She have long hairs."], "hair"),
       ("We bought some new furniture.", ["We bought some new furnitures.", "We bought a new furniture.", "We bought many new furnitures."], "furniture"),
       ("I have a lot of homework tonight.", ["I have a lot of homeworks tonight.", "I have many homeworks tonight.", "I have a homework tonight."], "homework"),
       ("She is married to a doctor.", ["She is married with a doctor.", "She is married a doctor.", "She is married at a doctor."], "married"),
       ("We arrived in London at six.", ["We arrived to London at six.", "We arrived at London at six.", "We arrived London at six."], "arrive"),
       ("He broke his arm.", ["He broke the arm.", "He broke him arm.", "He broke the his arm."], "possessive"),
       ("I’m used to getting up early.", ["I’m used to get up early.", "I use to getting up early.", "I’m using to get up early."], "used_to")]

# situations : mêmes clés que en_read.Read.SIT ; fautes typiques des francophones
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I am a cola, please.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m in late.", "You are late.", "Excuse me, I have late."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much are you?"]),
    ("name", "What’s your name?", ["How do you call yourself?", "How are you called yourself?", "What is your call?"]),
    ("repeat", "Could you say that again, please?", ["Can you repeat again, please?", "Say it new!", "What do you want to say with that?"]),
    ("spell", "How do you spell that?", ["How do you write that in letters?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["Good birthday!", "Happy anniversary!", "Joyful birthday!"]),
    ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where are the WC-room?", "Where can I make toilet?", "Toilet is where?"]),
    ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "I make the window open."]),
    ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I am not understanding you never.", "Sorry, I understand not."]),
    ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
    ("thanks", "Thank you very much.", ["Thank you very well.", "Many thanks very.", "Please very much."]),
    ("weather", "What’s the weather like today?", ["How is the weather like today?", "What time is it today?", "What does the weather today?"]),
    ("hungry", "I’m hungry.", ["I have hunger.", "I have hungry.", "I make hungry."]),
    ("cold_room", "I’m cold.", ["I have cold.", "It is me cold.", "I have the cold."]),
    ("age", "I’m thirteen years old.", ["I have thirteen years.", "I have thirteen years old.", "I’m thirteen old years."]),
    ("like_better", "I prefer tea to coffee.", ["I prefer tea than coffee.", "I like tea more that coffee.", "I prefer the tea to the coffee."]),
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I’m in a hurry to see you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Can you lend your bike me?"]),
    ("since_years", "I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I’d like to do vet."]),
    ("get_present", "I got a bike for my birthday.", ["I had a bike for my birthday.", "I have had a bike to my birthday.", "I got a bike at my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your portable?", "Can I use your portable phone?", "Can I take your laptop phone?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A simple ticket for London, please.", "A ticket go to London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the card, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something less expensive than?", "Is there more cheap?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel me bad.", "I am not well feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I am of your opinion."]),
    ("opinion", "In my opinion, it’s a great idea.", ["At my opinion, it’s a great idea.", "In my advice, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you attend a moment?", "You can wait a moment!"]),
]

# dialogues : réponse adaptée à la France
DIA_FIX = {"I’m from Germany.": "I’m from France."}


def fp(t):
    t = re.sub(r" ([:;?!»])", NB + r"\1", t)
    t = t.replace("« ", "«" + NB)
    return t


T.update({
    "adv_choose": "Quelle phrase est correcte ?",
    "rv_q": "Rapporte avec le verbe introducteur qui convient : {d}",
    "pr_q": "Mets au passif avec un verbe de rapport : {d}",
    "inv": "Après un mot négatif ou restrictif en tête de phrase (never, rarely, little, at no time, under no circumstances…), on fait l’inversion comme dans une question (auxiliaire avant le sujet) : {s}",
    "inv_only": "Après Only then / Only when / Only by / Not until en tête de phrase, la proposition principale prend l’ordre de la question : {s}",
    "inv_notonly": "Not only en tête de phrase : auxiliaire avant le sujet, puis but … also : {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect avec inversion (à peine … que) : {s}",
    "inv_so": "So + adjectif en tête de phrase : verbe avant le sujet, puis that : {s}",
    "inv_cond": "Condition soutenue sans if : Had, Should ou Were en tête de phrase : {s}",
    "cleft_it": "Mise en relief avec It is/was … that/who : l’élément mis en valeur se place après It is/was (c’est … qui/que) : {s}",
    "cleft_what": "Mise en relief avec What/All … suivi de is/was : ce dont j’ai besoin, c’est… = What I need is… : {s}",
    "mixed_pn": "Conditionnelle mixte : condition dans le passé (if + past perfect), conséquence dans le présent (would + base verbale) : {s}",
    "mixed_np": "Conditionnelle mixte : condition permanente au présent (if + prétérit), conséquence dans le passé (would have + participe passé) : {s}",
    "unreal_time": "It’s (high/about) time + sujet + prétérit = il est grand temps que… : {s}",
    "unreal_rather": "I’d rather + autre personne + prétérit = je préférerais que tu… : {s}",
    "unreal_rather_self": "I’d rather + base verbale (sans to) quand il s’agit de soi-même : {s}",
    "unreal_better": "had better (’d better) + base verbale sans to = tu ferais mieux de… : {s}",
    "unreal_asif": "as if / as though + prétérit (présent) ou past perfect (passé) pour une chose qui n’est pas vraie : {s}",
    "unreal_suppose": "Suppose / Imagine + prétérit pour une situation imaginaire, puis would : {s}",
    "fperf": "Futur antérieur (will have + participe passé) : l’action sera terminée avant un moment du futur, souvent avec by : {s}",
    "fprog": "Futur progressif (will be + -ing) : l’action sera en cours à un moment du futur : {s}",
    "rv_ing": "deny, admit, suggest + forme en -ing : {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + base verbale : {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + personne + (not) to + base verbale : {s}",
    "rv_prep": "Verbe + préposition (apologise for, accuse of, congratulate on, insist on, dream of) + forme en -ing : {s}",
    "rv_that": "complain, claim + that + concordance des temps (prétérit → past perfect) : {s}",
    "pr_inf": "Passif avec un verbe de rapport : sujet + is said/believed/expected + to + base verbale (simultané ou futur) : {s}",
    "pr_perf": "Si l’événement est antérieur, on utilise to have + participe passé (au passif : to have been + participe passé) : {s}",
    "pr_prog": "Pour une action en cours : to be + -ing : {s}",
    "pr_it": "Tournure impersonnelle : It is said/thought/known that… (on dit que…) : {s}",
    "dc_contrast": "Opposition : however, on the other hand, whereas : {s}",
    "dc_add": "Addition : furthermore, moreover, in addition, what is more : {s}",
    "dc_result": "Conséquence : as a result, therefore, so : {s}",
    "dc_cause": "Cause : because, since + proposition ; because of, due to + nom : {s}",
    "dc_concession": "Concession : although, even though + proposition ; despite, in spite of + nom ; nevertheless en début de phrase : {s}",
    "dc_example": "Exemple : for example, for instance, such as : {s}",
    "dc_conclusion": "Conclusion : in conclusion, all things considered, to sum up : {s}",
    "dc_purpose": "But : so that + proposition, in order to + base verbale : {s}",
    "dc_condition": "Condition : unless (= if not), provided that : {s}",
})
THEME.update({"global": "la mondialisation et les migrations", "economy": "l’économie et la finance"})
FR.update({
    "globalisation": "la mondialisation", "migration": "la migration", "refugee": "le réfugié / la réfugiée", "immigrant": "l’immigré / l’immigrée",
    "asylum": "l’asile", "border": "la frontière", "citizenship": "la citoyenneté", "human rights": "les droits de l’homme",
    "developing country": "le pays en développement", "inequality": "l’inégalité", "free trade": "le libre-échange", "multinational company": "la multinationale",
    "cultural diversity": "la diversité culturelle", "identity": "l’identité", "integration": "l’intégration", "prejudice": "le préjugé",
    "minority": "la minorité", "emigrate": "émigrer", "native speaker": "le locuteur natif / la locutrice native", "heritage": "le patrimoine",
    "economy": "l’économie", "inflation": "l’inflation", "unemployment": "le chômage", "tax": "l’impôt", "income": "le revenu",
    "profit": "le bénéfice", "debt": "la dette", "loan": "le prêt", "interest rate": "le taux d’intérêt", "budget": "le budget",
    "consumer": "le consommateur / la consommatrice", "supply and demand": "l’offre et la demande", "market": "le marché", "investment": "l’investissement",
    "shareholder": "l’actionnaire", "recession": "la récession", "wage": "le salaire horaire", "economic growth": "la croissance économique",
    "industry": "l’industrie", "bankruptcy": "la faillite",
})


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "fr"
    T = T

    def t(self, k, **kw):
        s = T[k]
        s = s.format(**kw) if kw else s
        return fp(s)

    def word(self, w):
        return FR.get(w)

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
        from fr_common import horloge
        return horloge(h % 12 or 12, m)

    def label_svg(self, svg):
        return svg


P = Pack()
