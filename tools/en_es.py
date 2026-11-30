# -*- coding: utf-8 -*-
"""
Language pack: español (España) for the English generators (en_core, en_vocab, en_read).
Instrucciones y explicaciones en español de España, se habla de tú, frases cortas. Comillas “ … ”.
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # instrucciones
    "fill": "Completa:", "fill_neg": "Completa con la forma negativa:", "fill_q": "Completa la pregunta:", "fill_fact": "Completa:",
    "fill_wh": "¿Qué palabra interrogativa falta?", "fill_plural": "Completa con el plural de “{w}”:", "fill_tag": "Completa con la question tag:",
    "fill_article": "Completa con el artículo:", "no_article": "sin artículo",
    "which_right": "¿Qué oración es correcta?", "which_q": "¿Qué pregunta es correcta?", "which_order": "¿Qué oración tiene el orden correcto?",
    "answer": "¿Qué respuesta es adecuada?", "ff_to_en": "¿Cómo se dice “{w}” en inglés?", "ff_to_l1": "¿Qué significa la palabra inglesa “{w}”?",
    "ff_e": "“{w}” = {good}. Falso amigo: {false} significa “{l1f}”.", "ff_e2": "{w} = “{l1f}”. Falso amigo: “{l1}” en inglés se dice {good}.",
    "which_word": "¿Qué palabra corresponde a la definición?", "look": "Mira la imagen:", "what_time": "¿Qué hora es?",
    "plural": "¿Cuál es el plural de “{w}”?", "he_form": "¿Cuál es la forma de “{w}” con he, she e it?",
    "ing_form": "¿Cuál es la forma en -ing de “{w}”?", "past_of": "¿Cuál es el simple past de “{w}”?",
    "pp_of": "¿Cuál es el participio pasado (tercera forma) de “{w}”?", "comp_of": "¿Cuál es el comparativo de “{w}”?",
    "sup_of": "¿Cuál es el superlativo de “{w}”?", "a_an_q": "¿Qué forma es correcta?",
    "num_word": "¿Cómo se escribe {n} en inglés?", "word_num": "¿Qué número es “{w}”?", "ord_word": "¿Cómo se escribe {n} con letras?",
    "ord_short": "¿Cuál es la abreviatura de “{w}”?", "say_date": "¿Cómo se dice la fecha {d} en inglés?", "say_price": "¿Cómo se dice {n}?",
    "day_after": "¿Qué día va después de {w}?", "month_after": "¿Qué mes va después de {w}?", "month_n": "¿Cómo se llama el mes número {n} del año?",
    "spell_right": "¿Qué palabra está bien escrita?", "to_passive": "¿Cómo se dice esta oración en voz pasiva? “{s}”",
    "report": "{n} dice: “{d}”", "report_q": "{n} pregunta: “{d}”", "report_cmd": "{n} dice: “{d}”",
    "near": "cerca", "far": "más lejos", "plural_w": "plural", "singular_w": "singular",
    # be, have got
    "be": "Con “{subj}” se usa “{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Negación de be: am not, isn’t, aren’t. {s}",
    "be_q": "En la pregunta, be va antes del sujeto: {s}",
    "be_short": "Respuesta corta con be: {s} Con Yes no se usa la contracción al final (Yes, I am).",
    "have_got": "Con he, she e it se dice has got; con los demás, have got: {s}",
    "have_got_neg": "Negación: hasn’t got (he, she, it); con los demás, haven’t got. {s}",
    "have_got_q": "Pregunta con have got: Has/Have va al principio y got queda después del sujeto. {s}",
    # plural
    "plural_s": "Normalmente se agrega -s: {sg} → {pl}.",
    "plural_es": "Después de s, x, ch, sh y o se agrega -es: {sg} → {pl}.",
    "plural_ies": "Consonante + y: la y cambia a -ies. {sg} → {pl}.",
    "plural_ves": "Algunas palabras en -f o -fe cambian a -ves: {sg} → {pl}.",
    "plural_irr": "Plural irregular que hay que aprender: {sg} → {pl}.",
    "plural_same": "El singular y el plural son iguales: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "“an” antes de un sonido vocálico: {s}.", "a_an_a": "“a” antes de un sonido consonante: {s}. Cuenta el sonido, no la letra.",
    # posesivos
    "poss_det": "Para “{who}” el adjetivo posesivo es “{form}”.",
    "gen_sg": "La posesión con ’s: {s}.", "gen_pl": "Con un plural en -s solo se pone el apóstrofo: {s}.", "gen_irr": "Un plural sin -s lleva ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = singular, these/those = plural; this/these = cerca, that/those = más lejos)",
    # present simple
    "ps_3sg": "He, she, it: ¡no olvides la -s! {s}",
    "ps_base": "Con {subj} el verbo va sin -s: {s}",
    "ps_spell": "{w} → {form}. Después de s, x, ch, sh, o: -es. Consonante + y: -ies.",
    "ps_neg": "Negación en present simple: doesn’t (he, she, it) o don’t + forma base. {s}",
    "ps_q": "Pregunta en present simple con Does (he, she, it) o Do + forma base: {s}",
    "ps_short": "Respuesta corta con do/does: {s}",
    "freq": "Los adverbios de frecuencia van antes del verbo: {s}",
    "freq_be": "Con be (am, is, are) el adverbio de frecuencia va después: {s}",
    # can
    "can_fact": "{s}", "can_form": "Después de can: forma base, sin to y sin -s: {s}",
    "can_q": "Pregunta con can: can va al principio, sin do: {s}", "can_short": "Respuesta corta con can: {s}",
    # palabras interrogativas
    "wh_what": "What = qué, cuál. {s}", "wh_where": "Where = dónde. {s}", "wh_when": "When = cuándo. {s}", "wh_who": "Who = quién. {s}",
    "wh_why": "Why = por qué. La respuesta suele empezar con Because. {s}", "wh_how": "How = cómo. {s}", "wh_how_old": "How old = cuántos años. {s}",
    "wh_how_many": "How many = cuántos (contable). {s}", "wh_how_much": "How much = cuánto / cuánto cuesta. {s}", "wh_whose": "Whose = de quién. {s}",
    "wh_which": "Which = cuál (entre varias opciones). {s}", "wh_what_time": "What time = a qué hora. {s}", "wh_how_often": "How often = con qué frecuencia. {s}",
    "wh_how_long": "How long = cuánto tiempo. {s}",
    # preposiciones
    "pt_at": "at para la hora y momentos precisos (at night, at the weekend): {s}",
    "pt_on": "on para los días y las fechas: {s}", "pt_in": "in para los meses, los años, las estaciones y las partes del día: {s}",
    "pp_place": "La palabra correcta para el lugar es “{w}”.",
    # present continuous
    "prog": "Present continuous: am/is/are + -ing para una acción que está pasando. {s}",
    "ing_spell": "{w} → {form}. La -e muda se cae, -ie cambia a -y y después de una vocal corta acentuada se duplica la consonante.",
    "prog_q": "Pregunta: am/is/are antes del sujeto: {s}", "prog_neg": "Negación: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "“{sig}” indica que la acción está pasando → present continuous.",
    "sop_hab": "“{sig}” indica un hábito → present simple.",
    # pasado
    "was_were": "Simple past de be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Verbo regular: se agrega -ed ({w} → {form}). {s}", "past_irr": "Verbo irregular: {w} → {form}. {s}",
    "past_neg": "Negación en simple past: didn’t + forma base. {s}", "past_q": "Pregunta en simple past: Did + forma base. {s}",
    "past_prog": "Past continuous (was/were + -ing) para la acción larga que estaba pasando: {s}",
    "when_while_when": "when suele introducir la acción corta y repentina: {s}",
    "when_while_while": "while introduce la acción larga que estaba pasando: {s}",
    # some / any, much / many
    "sa_pos": "some en oraciones afirmativas: {s}", "sa_neg": "any en oraciones negativas: {s}", "sa_q": "any en preguntas: {s}",
    "sa_offer": "some cuando ofreces o pides algo: {s}",
    "mm_count": "“{w}” es contable → many.", "mm_unc": "“{w}” no es contable → much.",
    "mm_lot": "En oraciones afirmativas se dice más bien a lot of: a lot of {w}.",
    "fl_count": "“{w}” es contable → (a) few. a few = algunos, few = pocos.", "fl_unc": "“{w}” no es contable → (a) little. a little = un poco de, little = poco.",
    # comparativos
    "comp_short": "Adjetivo corto: -er. {w} → {form}.", "comp_y": "Consonante + y cambia a -ier: {w} → {form}.",
    "comp_double": "Vocal corta + consonante: se duplica la consonante: {w} → {form}.", "comp_e": "Termina en -e: solo se agrega -r: {w} → {form}.",
    "comp_long": "Adjetivo largo: more + adjetivo: {w} → {form}.", "comp_irr": "Irregular: {w} → {form}.",
    "sup_short": "Adjetivo corto: the …-est. {w} → {form}.", "sup_y": "Consonante + y cambia a -iest: {w} → {form}.",
    "sup_double": "Vocal corta + consonante: se duplica la consonante: {w} → {form}.", "sup_e": "Termina en -e: solo se agrega -st: {w} → {form}.",
    "sup_long": "Adjetivo largo: the most + adjetivo: {w} → {form}.", "sup_irr": "Irregular: {w} → {form}.",
    "than": "En la comparación, “que” se dice than (no then): {s}", "as_as": "“tan … como” se dice as … as: {s}",
    # futuro
    "going_to": "going to para un plan: am/is/are going to + forma base. {s}",
    "going_sign": "Ya se ve ahora que va a pasar → going to.",
    "will_pred": "will para una predicción: {s}", "will_offer": "will para ofrecerte a hacer algo: {s}",
    "will_spont": "will para una decisión que tomas en el momento: {s}", "will_promise": "will para una promesa: {s}", "will_fact": "will para un hecho futuro: {s}",
    "fut_arr": "Present continuous para una cita ya acordada: {s}",
    "fut_timetable": "Present simple para horarios y programas fijos: {s}",
    # pronombres
    "obj_pron": "Para “{w}” el pronombre de objeto es “{form}”.", "poss_pron": "“{form}” se usa solo (sin sustantivo): It’s {det} {w} → It’s {form}.",
    "reflex": "Pronombre reflexivo: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + participio pasado ({w} → {form}). {s}",
    "pp_irr": "Verbo irregular: {w} – {p} – {form}.",
    "since": "since + momento de inicio (¿desde cuándo?): since {w}. {s}", "for": "for + duración (¿desde hace cuánto?): for {w}. {s}",
    "adv_ever": "ever = alguna vez (en preguntas): {s}", "adv_never": "never = nunca (oración negativa): {s}", "adv_already": "already = ya: {s}",
    "adv_yet_q": "yet = ya (en preguntas, al final): {s}", "adv_yet_neg": "not … yet = todavía no: {s}", "adv_just": "just = acabar de: {s}",
    "pop_past": "“{sig}” indica un momento preciso del pasado → simple past.",
    "pop_perf": "“{sig}” es una señal del present perfect.",
    "ppp": "Present perfect continuous para una acción que sigue hasta ahora: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + participio pasado) para lo que había pasado antes: {s}",
    # condicionales
    "if1_if": "Condicional tipo 1: después de if se usa el present simple (no will): {s}",
    "if1_main": "Condicional tipo 1: en la oración principal will + forma base: {s}",
    "if2_if": "Condicional tipo 2: después de if se usa el simple past: {s}", "if2_main": "Condicional tipo 2: en la oración principal would + forma base: {s}",
    "if3_if": "Condicional tipo 3: después de if se usa el past perfect (had + participio pasado): {s}",
    "if3_main": "Condicional tipo 3: en la oración principal would have + participio pasado: {s}",
    # adverbios
    "adv_ly": "El adverbio dice cómo se hace algo: {w} → {form}.", "adv_irr": "Adverbio irregular: {w} → {form}.",
    "aoa_link": "Después de verbos como be, look, feel, taste, smell se usa el adjetivo: {s}",
    "aoa_verb": "El adverbio describe un verbo: {s}", "aoa_noun": "Antes de un sustantivo se usa el adjetivo: {s}",
    # relativas
    "rel_person": "who para personas: {s}", "rel_thing": "which para cosas y animales: {s}", "rel_whose": "whose = cuyo, cuya (+ sustantivo): {s}",
    "rel_place": "where para lugares: {s}",
    "contact_ok": "Aquí el pronombre relativo es objeto: se puede quitar. {s}",
    "contact_no": "Aquí el pronombre relativo es sujeto: no se puede quitar. {s}",
    # modales
    "mod_mustnt": "mustn’t = prohibición (no se debe): {s}", "mod_donthave": "don’t have to = no es obligatorio: {s}", "mod_must": "must = deber: {s}",
    "mod_can_perm": "Can/May I …? = ¿Puedo …? {s}", "mod_neednt": "needn’t = no hace falta: {s}",
    "mod_have_to": "have to/has to = tener que (obligación): {s}", "mod_could": "could = podía, sabía (pasado de can): {s}", "mod_had_to": "had to = tuvo que, tenía que: {s}",
    "mod_should": "should = debería (consejo): {s}", "mod_shouldnt": "shouldn’t = no debería: {s}",
    "mod_be_able": "En futuro, can se convierte en will be able to: {s}", "mod_be_able_past": "Para algo que lograste hacer en el pasado: was/were able to. {s}",
    "mod_cant": "can’t = no poder: {s}", "mod_not_allowed": "not be allowed to = no tener permiso de: {s}", "mod_be_allowed": "En futuro, “tener permiso”: will be allowed to. {s}",
    # voz pasiva
    "pass_pres": "Pasiva en presente: am/is/are + participio pasado. {s}", "pass_past": "Pasiva en simple past: was/were + participio pasado. {s}",
    "pass_fut": "Pasiva en futuro: will be + participio pasado. {s}", "pass_prog": "Pasiva en present continuous: am/is/are being + participio pasado. {s}",
    "pass_perf": "Pasiva en present perfect: has/have been + participio pasado. {s}", "pass_mod": "Pasiva con un modal: modal + be + participio pasado. {s}",
    "pass_pastprog": "Pasiva en past continuous: was/were being + participio pasado. {s}", "pass_pastperf": "Pasiva en past perfect: had been + participio pasado. {s}",
    "pass_rule": "El objeto pasa a ser sujeto, be va en el mismo tiempo y después el participio pasado; quien hace la acción se introduce con by: {s}",
    # estilo indirecto
    "rs_is_was": "Cambio de tiempos: am/is → was. Se ajustan los pronombres. {s}", "rs_pres_past": "Present simple → simple past. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Simple past → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Pregunta indirecta: orden de oración afirmativa (sujeto antes del verbo); en las preguntas de sí/no se usa if. {s}",
    "rs_cmd": "Orden en estilo indirecto: told + persona + to + forma base; prohibición con not to. {s}",
    # gerundio / infinitivo
    "gerund_verb": "Después de “{w}” se usa la forma en -ing: {s}", "inf_verb": "Después de “{w}” se usa to + forma base: {s}",
    "gerund_prep": "Después de una preposición (aquí “{w}”) se usa la forma en -ing: {s}",
    # question tags
    "tag_pos": "Oración afirmativa → question tag negativa con el mismo auxiliar: {s}",
    "tag_neg": "Oración negativa → question tag afirmativa: {s}", "tag_special": "Caso especial: {s}",
    # conectores
    "link_reason": "because = porque: {s}", "link_contrast": "but = pero: {s}", "link_although": "although/even though = aunque (+ oración): {s}",
    "link_however": "However = sin embargo (al inicio, con coma): {s}", "link_despite": "despite = a pesar de (+ sustantivo o -ing): {s}",
    "link_result": "so = así que, por eso: {s}", "link_or": "or = o: {s}", "link_therefore": "Therefore = por lo tanto: {s}",
    "link_whereas": "whereas = mientras que (contraste): {s}", "link_so_that": "so that = para que: {s}", "link_then": "Then = luego, después: {s}",
    "link_moreover": "Moreover = además: {s}", "link_unless": "unless = a menos que: {s}",
    "word_order": "Orden de las palabras: sujeto – verbo – objeto – lugar – tiempo: {s}",
    # artículos
    "art_general": "Para una idea general no se usa artículo: {s}", "art_general_pl": "Al hablar en general en plural, sin artículo: {s}",
    "art_unique": "the para algo único: {s}", "art_sport": "Sin artículo antes de un deporte: {s}",
    "art_instrument": "the antes de un instrumento musical: {s}", "art_institution": "go to school, be in hospital: sin artículo: {s}",
    "art_specific": "the para algo específico que ya se conoce: {s}", "art_job": "a/an antes de una profesión: {s}", "art_meal": "Sin artículo antes de las comidas del día: {s}",
    "art_river": "Los ríos llevan the: {s}", "art_country": "La mayoría de los países van sin artículo: {s}", "art_country_the": "the con los países que llevan States, Kingdom o Republic: {s}",
    # números, fechas, horas, dinero
    "num": "{n} = {w}", "ord": "{n} = {w}. Excepciones: first, second, third, fifth, ninth, twelfth.",
    "date": "La fecha se dice con un número ordinal: {s}", "days_list": "Los días: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Los meses: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "En inglés los días y los meses se escriben con mayúscula: {w}.",
    "time_oclock": "Hora exacta: … o’clock.", "time_half": "Ojo: half past three = las tres y media (3:30).",
    "time_qtr": "quarter past = y cuarto, quarter to = menos cuarto.", "time_5": "Hasta la media: … past; después: … to.",
    "price": "Los precios: {s}",
    # vocabulario
    "v_to_en": "¿Cómo se dice “{w}” en inglés?", "v_to_l1": "¿Qué significa “{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "¿Qué palabra no pertenece al grupo?", "v_odd_e": "“{w}” es del tema {g}; las demás, del tema {g2}.",
    "v_group": "¿A qué tema pertenece “{w}”?", "v_group_e": "{w} = {tr} (tema {g})",
    "v_spell": "¿Cómo se escribe correctamente “{tr}” en inglés?", "v_spell_e": "Se escribe “{w}” ({tr}).",
    # lectura, diálogos, situaciones
    "read": "Lee el texto y contesta la pregunta:", "rd_e": "El texto dice: “{s}”", "rd_true": "Solo esta oración coincide con el texto.",
    "rd_text": "La respuesta está en el texto.",
    "dia": "¿Qué respuesta es adecuada?", "dia_e": "A “{a}” se contesta: “{b}”",
    "sit_q": "{s} ¿Qué dices?", "sit_e": "La respuesta correcta es: “{s}” {why}",
    "sit_cola": "Estás en una cafetería y quieres un refresco de cola.", "sit_late": "Llegas tarde a clase.",
    "sit_way_station": "Le preguntas a una señora cómo llegar a la estación.", "sit_price": "Quieres saber cuánto cuesta algo.",
    "sit_name": "Quieres saber cómo se llama un compañero nuevo.", "sit_repeat": "No entendiste y pides que lo repitan.",
    "sit_spell": "Quieres saber cómo se escribe una palabra.", "sit_help": "Necesitas ayuda y la pides.",
    "sit_birthday": "Hoy es el cumpleaños de tu amiga.", "sit_toilet": "Buscas el baño.",
    "sit_open_window": "Hace calor. Preguntas si puedes abrir la ventana.", "sit_understand": "No entiendes una pregunta.",
    "sit_meet": "Conoces a una persona y la saludas.", "sit_thanks": "Das muchas gracias.",
    "sit_weather": "Preguntas cómo está el clima hoy.", "sit_hungry": "Dices que tienes hambre.", "sit_cold_room": "Dices que tienes frío.",
    "sit_age": "Dices que tienes trece años.", "sit_like_better": "Dices que prefieres el té al café.",
    "sit_look_forward": "Escribes que tienes muchas ganas de conocer a tu amiga por correspondencia.", "sit_borrow": "Quieres que tu amigo te preste su bici.",
    "sit_since_years": "Dices que vives aquí desde hace tres años.", "sit_become": "Dices que quieres ser veterinario.",
    "sit_get_present": "Cuentas que te regalaron una bici en tu cumpleaños.", "sit_mobile": "Quieres usar un momento el móvil de un amigo.",
    "sit_ticket": "Compras un billete de ida a Londres.", "sit_menu": "En el restaurante quieren ver el menú.",
    "sit_cheaper": "En una tienda algo está muy caro. Preguntas por algo más barato.", "sit_ill": "Dices que no te sientes bien.",
    "sit_agree": "Dices que estás de acuerdo.", "sit_opinion": "Dices que, en tu opinión, la idea es buenísima.",
    "sit_wait": "Le pides amablemente a alguien que espere un momento.",
    "why_cola": "Con please la petición es amable.", "why_name": "“How do you call yourself?” es una traducción palabra por palabra de “¿Cómo te llamas?”.",
    "why_price": "“costar”: How much is …? El orden “How much costs …” es incorrecto.",
    "why_weather": "Se dice What’s the weather like? (no How … like).", "why_hungry": "En inglés: I’m hungry (no “I have hunger”).",
    "why_cold_room": "En inglés se “es” frío: I’m cold.", "why_age": "La edad se dice con be: I’m thirteen (years old), no “I have thirteen years”.",
    "why_like_better": "prefer … to … = preferir … a ….", "why_look_forward": "Después de look forward to se usa la forma en -ing.",
    "why_borrow": "borrow = pedir prestado, lend = prestar.", "why_since_years": "desde hace + duración = for, con el present perfect.",
    "why_become": "Antes de una profesión el inglés pone a/an: become a vet.", "why_get_present": "“Me regalaron” = I got a present, no “I had”.",
    "why_mobile": "En inglés británico el móvil es mobile (phone); en Estados Unidos, cell phone. “cellular” no se usa así.", "why_menu": "El menú del restaurante = the menu (a card = una tarjeta).",
    "why_agree": "agree es un verbo: I agree (sin am).", "why_opinion": "“en mi opinión” = in my opinion.",
    "why_ill": "Se dice I don’t feel well (sin me).", "why_thanks": "Thank you very much es la fórmula habitual.",
    "why_meet": "meet = conocer, encontrarse; meat = la carne.", "why_understand": "Negación con don’t: I don’t understand.",
    "v_colour_q": "¿De qué color es?", "v_what_is": "¿Cómo se dice en inglés?", "v_weather_q": "¿Cómo está el clima?", "v_pic_label": "imagen",
}

T.update({
    "phrasal_q": "Completa con el phrasal verb ({de}):", "phrasal": "{w} = {de}. La partícula cambia el significado del verbo: {s}",
    "wf_noun": "¿Qué sustantivo corresponde a “{w}”?", "wf_adj": "¿Qué adjetivo corresponde a “{w}”?", "wf_opp": "¿Cuál es lo contrario de “{w}”?",
    "wf_person": "¿Cómo se llama la persona que corresponde a “{w}”?",
    "wf_e_noun": "{w} → {form}. Los sustantivos se forman a menudo con -tion, -ment, -ness, -ity, -dom, -ship o -hood.",
    "wf_e_adj": "{w} → {form}. Los adjetivos se forman a menudo con -ful, -ous, -able, -al o -y.",
    "wf_e_opp": "{w} → {form}. Lo contrario se forma con un-, in-, im-, il-, ir-, dis- o mis-; el prefijo correcto se aprende.",
    "wf_e_person": "{w} → {form}. Los nombres de persona se forman con -er, -or, -ist o -ian.",
    "part_q": "¿Qué oración con participio significa lo mismo? “{s}”",
    "part_pres": "Sentido activo (who is … / who …): participio presente (-ing): {s}",
    "part_past": "Sentido pasivo (which was … / which are …): participio pasado: {s}",
    "part_adv": "La oración subordinada se convierte en una forma en -ing cuando las dos partes tienen el mismo sujeto (negación: Not + -ing): {s}",
    "part_adv_perf": "Acción anterior (after he had …): Having + participio pasado: {s}",
    "coll": "Expresión fija (colocación) que se aprende completa: {s}",
    "wish_now": "Deseo sobre el presente: I wish + simple past (con be, a menudo were): {s}",
    "wish_past": "Arrepentimiento sobre el pasado: I wish + past perfect (had + participio pasado): {s}",
    "wish_would": "Molestia por lo que hace otra persona: I wish + would + forma base: {s}",
    "report_time": "Estilo indirecto: {d}",
    "rs_time": "En estilo indirecto las palabras de tiempo y lugar suelen cambiar: {w} → {form}.",
    "formal_q": "¿Qué fórmula es adecuada en una carta o un correo formal?",
    "formal_greet": "Saludo formal cuando no sabes el nombre: {s}",
    "formal_close_ff": "Después de “Dear Sir or Madam” se cierra con “Yours faithfully”: {s}",
    "formal_close_s": "Después de “Dear Mr/Ms …” (con el apellido) se cierra con “Yours sincerely”: {s}",
    "formal_purpose": "Se indica con amabilidad y de forma completa el motivo de la carta: {s}",
    "formal_end": "Frase de cierre formal habitual: {s}",
    "formal_request": "Petición amable con would/could en lugar de una orden: {s}",
    "formal_decline": "Rechazo amable con “I am afraid …” y sin contracciones: {s}",
    "formal_thanks": "Agradecimiento formal que menciona la carta recibida: {s}",
    "formal_complain": "Queja objetiva, sin palabras groseras: {s}",
    "formal_attach": "Forma formal de mencionar un archivo adjunto: {s}",
    "formal_apology": "Disculpa formal con “apologise”: {s}",
    "formal_offer": "Ofrecimiento formal de contestar preguntas: {s}",
    "err_since_for": "“desde hace” + duración = for, con el present perfect (no el presente); since + momento de inicio: {s}",
    "err_look_forward": "look forward to + -ing (aquí to es una preposición): {s}",
    "err_good_at": "“bueno para / en” = good at: {s}", "err_past": "Con yesterday se usa el simple past; después de did, la forma base: {s}",
    "err_ps_neg": "he/she/it: doesn’t + forma base (sin -s): {s}", "err_there_are": "“hay” = there is/there are; people es plural: {s}",
    "err_interested": "“interesado en” = interested in (interesting = interesante): {s}", "err_discuss": "discuss va sin about (“discutir sobre”): {s}",
    "err_age": "La edad se dice con be: I’m 15 (years old), no “I have 15 years”: {s}", "err_if1": "Después de if no se usa will: {s}",
    "err_word_order": "Orden de las palabras: sujeto – verbo – objeto/lugar – modo – tiempo; no se separa el verbo de su objeto: {s}",
    "err_explain": "explain something to somebody (no “explain me”): {s}",
    "err_than": "En la comparación “que” = than (no as ni then): {s}", "err_news": "news en inglés es singular: {s}",
    "err_information": "information no tiene plural y no lleva a: {s}", "err_advice": "advice no tiene plural; “un consejo” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = estar acostumbrado a: {s}", "err_everybody": "everybody lleva el verbo en singular: {s}",
    "err_agree": "agree es un verbo, así que sin am: I agree with you: {s}", "err_make_let": "make/let + persona + forma base, sin to: {s}",
    "err_want_you": "want + persona + to + forma base (no “want that”): {s}", "err_afraid": "“tener miedo de” = be afraid of: {s}",
    "err_depend": "“depender de” = depend on (no of ni from): {s}", "err_enjoy": "enjoy necesita un objeto; “divertirse” = enjoy yourself: {s}",
    "err_any": "En inglés no hay doble negación: don’t … any: {s}", "err_lend": "lend = prestar, borrow = pedir prestado: {s}",
    "err_people": "people es plural: people are: {s}", "err_job": "Antes de una profesión el inglés pone a/an: {s}",
    "err_since_when": "“¿desde cuándo?” = How long have you … ? (present perfect): {s}",
    "err_listen": "listen to (escuchar a alguien / algo): {s}", "err_wait": "wait for (esperar a alguien): {s}",
    "err_say_tell": "tell + persona; say sin persona: {s}", "err_adj_plural": "En inglés el adjetivo no tiene plural: {s}",
    "err_adj_place": "El adjetivo va antes del sustantivo: {s}", "err_ago": "“hace” + duración (pasado) = … ago, con el simple past: {s}",
    "err_hair": "hair no es contable (el pelo): {s}", "err_furniture": "furniture no es contable (los muebles): {s}",
    "err_homework": "homework no es contable (los deberes): {s}", "err_married": "“casado con” = married to: {s}",
    "err_arrive": "arrive at (un lugar preciso) / arrive in (una ciudad, un país): {s}", "err_possessive": "Con las partes del cuerpo el inglés usa el posesivo: {s}",
    "mperf_must": "must have + participio pasado = debe haber … (deducción casi segura sobre el pasado): {s}",
    "mperf_cant": "can’t have + participio pasado = no puede haber … (es imposible): {s}",
    "mperf_might": "might/may have + participio pasado = tal vez … : {s}",
    "mperf_should": "should have + participio pasado = debería haber … (reproche, arrepentimiento): {s}",
    "mperf_shouldnt": "shouldn’t have + participio pasado = no debería haber … : {s}",
    "mperf_could": "could have + participio pasado = podría haber … (posibilidad que no ocurrió): {s}",
    "num_sum": "Calcula en inglés:", "num_sum_e": "{s}: en inglés, {w}",
    "err_when_as": "“cuando” en el pasado = when: {s}",
    "err_make_do": "“hacer los deberes / cometer un error” = do homework / make a mistake: {s}",
})

T.update({
    "adv_choose": "¿Qué oración es correcta?",
    "rv_q": "Repórtalo con el verbo introductorio correcto: {d}",
    "pr_q": "Pásalo a voz pasiva con un verbo de opinión: {d}",
    "inv": "Después de una palabra negativa o restrictiva al inicio (never, rarely, little, at no time, under no circumstances…) se invierte el orden como en una pregunta (auxiliar antes del sujeto): {s}",
    "inv_only": "Después de Only then / Only when / Only by / Not until al inicio, la oración principal toma el orden de pregunta: {s}",
    "inv_notonly": "Not only al inicio: auxiliar antes del sujeto y luego but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect con inversión (apenas … cuando): {s}",
    "inv_so": "So + adjetivo al inicio: verbo antes del sujeto y luego that: {s}",
    "inv_cond": "Condición formal sin if: Had, Should o Were al inicio: {s}",
    "cleft_it": "Oración hendida con It is/was … that/who: lo que se resalta va después de It is/was (fue … quien / lo que): {s}",
    "cleft_what": "Oración hendida con What/All … más is/was: lo que necesito es… = What I need is…: {s}",
    "mixed_pn": "Condicional mixta: condición en el pasado (if + past perfect), consecuencia en el presente (would + forma base): {s}",
    "mixed_np": "Condicional mixta: condición permanente en el presente (if + simple past), consecuencia en el pasado (would have + participio pasado): {s}",
    "unreal_time": "It’s (high/about) time + sujeto + simple past = ya es hora de que…: {s}",
    "unreal_rather": "I’d rather + otra persona + simple past = preferiría que tú…: {s}",
    "unreal_rather_self": "I’d rather + forma base (sin to) cuando hablas de ti: {s}",
    "unreal_better": "had better (’d better) + forma base sin to = más vale que…: {s}",
    "unreal_asif": "as if / as though + simple past (presente) o past perfect (pasado) para algo que no es cierto: {s}",
    "unreal_suppose": "Suppose / Imagine + simple past para una situación imaginaria, luego would: {s}",
    "fperf": "Future perfect (will have + participio pasado): la acción habrá terminado antes de un momento futuro, a menudo con by: {s}",
    "fprog": "Future continuous (will be + -ing): la acción estará pasando en un momento del futuro: {s}",
    "rv_ing": "deny, admit, suggest + forma en -ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + forma base: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + persona + (not) to + forma base: {s}",
    "rv_prep": "Verbo + preposición (apologise for, accuse of, congratulate on, insist on, dream of) + forma en -ing: {s}",
    "rv_that": "complain, claim + that + cambio de tiempos (simple past → past perfect): {s}",
    "pr_inf": "Pasiva con un verbo de opinión: sujeto + is said/believed/expected + to + forma base (al mismo tiempo o futuro): {s}",
    "pr_perf": "Si el hecho es anterior se usa to have + participio pasado (en pasiva: to have been + participio pasado): {s}",
    "pr_prog": "Para una acción en curso: to be + -ing: {s}",
    "pr_it": "Construcción impersonal: It is said/thought/known that… (se dice que…): {s}",
    "dc_contrast": "Contraste: however, on the other hand, whereas: {s}",
    "dc_add": "Adición: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Consecuencia: as a result, therefore, so: {s}",
    "dc_cause": "Causa: because, since + oración; because of, due to + sustantivo: {s}",
    "dc_concession": "Concesión: although, even though + oración; despite, in spite of + sustantivo; nevertheless al inicio: {s}",
    "dc_example": "Ejemplo: for example, for instance, such as: {s}",
    "dc_conclusion": "Conclusión: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Finalidad: so that + oración, in order to + forma base: {s}",
    "dc_condition": "Condición: unless (= if not), provided that: {s}",
})

THEME = {"colours": "los colores", "school": "los útiles escolares", "animals": "los animales", "family": "la familia", "body": "el cuerpo", "food": "la comida y las bebidas",
         "clothes": "la ropa", "weather": "el clima", "seasons": "las estaciones", "house": "la casa", "free_time": "el tiempo libre y los deportes",
         "town": "la ciudad", "transport": "los medios de transporte", "jobs": "las profesiones", "feelings": "las emociones", "subjects": "las materias",
         "routine": "el día a día", "holidays": "las vacaciones y los viajes", "media": "los medios y la tecnología", "environment": "el medio ambiente",
         "health": "la salud", "shopping": "las compras", "verbs_basic": "las acciones", "adjectives": "los adjetivos",
         "work": "el trabajo", "society": "la sociedad y la política", "technology": "la ciencia y la tecnología",
         "global": "la globalización y la migración", "economy": "la economía y las finanzas"}

ES = {
    # work
    "job application": "la solicitud de empleo", "interview": "la entrevista de trabajo", "CV": "el currículum", "salary": "el sueldo", "experience": "la experiencia",
    "colleague": "el/la colega", "boss": "el jefe / la jefa", "employee": "el empleado / la empleada", "part-time job": "el trabajo a tiempo parcial",
    "full-time job": "el trabajo a jornada completa", "skills": "las habilidades", "career": "la carrera profesional", "work experience": "las prácticas en empresa",
    "training": "la formación", "company": "la empresa", "office": "la oficina", "apply": "presentar una solicitud", "earn": "ganar (dinero)", "unemployed": "en paro",
    "qualifications": "los estudios y certificados",
    # society
    "government": "el gobierno", "election": "las elecciones", "vote": "votar", "law": "la ley", "rights": "los derechos", "poverty": "la pobreza",
    "equality": "la igualdad", "democracy": "la democracia", "citizen": "el ciudadano / la ciudadana", "volunteer": "el voluntario / la voluntaria",
    "charity": "la organización benéfica", "community": "la comunidad", "protest": "la manifestación", "opinion": "la opinión",
    "discrimination": "la discriminación", "tolerance": "la tolerancia", "freedom of speech": "la libertad de expresión", "politician": "el político / la política",
    # technology
    "invention": "el invento", "research": "la investigación", "scientist": "el científico / la científica", "artificial intelligence": "la inteligencia artificial",
    "robot": "el robot", "data": "los datos", "privacy": "la privacidad", "device": "el dispositivo", "experiment": "el experimento", "discovery": "el descubrimiento",
    "software": "el software", "network": "la red", "cyberbullying": "el ciberacoso", "fake news": "las noticias falsas", "online banking": "la banca online",
    "screen time": "el tiempo de pantalla", "virtual reality": "la realidad virtual", "update": "la actualización",
    # colours
    "red": "rojo", "blue": "azul", "green": "verde", "yellow": "amarillo", "orange": "naranja", "purple": "morado", "pink": "rosa", "brown": "marrón",
    "black": "negro", "white": "blanco", "grey": "gris",
    # school
    "pen": "el bolígrafo", "pencil": "el lápiz", "rubber": "la goma", "ruler": "la regla", "book": "el libro", "exercise book": "el cuaderno",
    "schoolbag": "la mochila", "pencil case": "el estuche", "desk": "el pupitre", "chair": "la silla", "board": "la pizarra",
    "scissors": "las tijeras", "glue": "el pegamento", "sharpener": "el sacapuntas", "classroom": "el aula", "teacher": "el profesor / la profesora",
    "timetable": "el horario", "felt tip": "el rotulador", "calculator": "la calculadora", "dictionary": "el diccionario",
    # animals
    "dog": "el perro", "cat": "el gato", "horse": "el caballo", "cow": "la vaca", "pig": "el cerdo", "sheep": "la oveja", "mouse": "el ratón",
    "rabbit": "el conejo", "bird": "el pájaro", "fish": "el pez", "duck": "el pato", "frog": "la rana", "lion": "el león", "tiger": "el tigre",
    "elephant": "el elefante", "monkey": "el mono", "giraffe": "la jirafa", "snake": "la serpiente", "bear": "el oso", "guinea pig": "la cobaya",
    "hamster": "el hámster", "chicken": "la gallina", "bee": "la abeja", "butterfly": "la mariposa", "squirrel": "la ardilla", "owl": "el búho",
    # family
    "mother": "la madre", "father": "el padre", "sister": "la hermana", "brother": "el hermano", "grandmother": "la abuela",
    "grandfather": "el abuelo", "aunt": "la tía", "uncle": "el tío", "cousin": "el primo / la prima", "parents": "los padres",
    "son": "el hijo", "daughter": "la hija", "baby": "el bebé", "grandparents": "los abuelos", "twins": "los gemelos",
    # body
    "head": "la cabeza", "hair": "el pelo", "eye": "el ojo", "ear": "la oreja", "nose": "la nariz", "mouth": "la boca", "tooth": "el diente",
    "arm": "el brazo", "hand": "la mano", "finger": "el dedo", "leg": "la pierna", "foot": "el pie", "knee": "la rodilla", "back": "la espalda",
    "stomach": "la barriga", "neck": "el cuello", "shoulder": "el hombro", "face": "la cara", "toe": "el dedo del pie",
    # food
    "bread": "el pan", "butter": "la mantequilla", "cheese": "el queso", "milk": "la leche", "water": "el agua", "juice": "el zumo",
    "apple": "la manzana", "banana": "el plátano", "orange juice": "el zumo de naranja", "egg": "el huevo", "potato": "la patata",
    "carrot": "la zanahoria", "tomato": "el tomate", "rice": "el arroz", "cake": "la tarta", "chocolate": "el chocolate", "ice cream": "el helado",
    "sandwich": "el sándwich", "soup": "la sopa", "tea": "el té", "sausage": "la salchicha", "salad": "la ensalada", "strawberry": "la fresa",
    "honey": "la miel", "jam": "la mermelada", "pasta": "la pasta", "biscuit": "la galleta", "pear": "la pera", "grapes": "las uvas",
    "onion": "la cebolla", "meat": "la carne", "sweets": "los dulces",
    # clothes
    "T-shirt": "la camiseta", "jumper": "el jersey", "trousers": "el pantalón", "jeans": "los vaqueros", "skirt": "la falda", "dress": "el vestido",
    "shoes": "los zapatos", "socks": "los calcetines", "jacket": "la chaqueta", "coat": "el abrigo", "hat": "el sombrero", "cap": "la gorra",
    "scarf": "la bufanda", "gloves": "los guantes", "boots": "las botas", "shorts": "los pantalones cortos", "shirt": "la camisa",
    "pyjamas": "el pijama", "trainers": "las zapatillas de deporte", "swimsuit": "el bañador",
    # weather, seasons
    "sunny": "soleado", "rainy": "lluvioso", "snowy": "nevado", "windy": "con mucho viento", "cloudy": "nublado", "foggy": "con niebla", "stormy": "con tormenta",
    "hot": "muy caluroso", "cold": "frío", "warm": "templado, cálido", "rain": "la lluvia", "snow": "la nieve", "wind": "el viento", "cloud": "la nube",
    "thunderstorm": "la tormenta eléctrica", "rainbow": "el arcoíris",
    "spring": "la primavera", "summer": "el verano", "autumn": "el otoño", "winter": "el invierno",
    # house
    "kitchen": "la cocina", "bathroom": "el baño", "bedroom": "el dormitorio", "living room": "la sala", "garden": "el jardín",
    "hall": "el recibidor", "stairs": "las escaleras", "window": "la ventana", "door": "la puerta", "wall": "la pared", "floor": "el suelo", "roof": "el techo",
    "garage": "el garaje", "bed": "la cama", "sofa": "el sofá", "table": "la mesa", "cupboard": "el armario de la cocina", "wardrobe": "el armario ropero",
    "shelf": "el estante", "lamp": "la lámpara", "fridge": "la nevera", "cooker": "la placa de cocina", "shower": "la ducha", "bath": "la bañera",
    "armchair": "el sillón", "carpet": "la alfombra",
    # free time
    "football": "el fútbol", "tennis": "el tenis", "swimming": "la natación", "riding": "la equitación", "reading": "la lectura", "dancing": "el baile",
    "painting": "la pintura", "cycling": "el ciclismo", "skating": "el patinaje", "chess": "el ajedrez", "guitar": "la guitarra", "piano": "el piano",
    "drums": "la batería (instrumento)", "basketball": "el baloncesto", "hockey": "el hockey", "volleyball": "el voleibol", "judo": "el judo", "climbing": "la escalada",
    "gymnastics": "la gimnasia", "skiing": "el esquí",
    # town
    "station": "la estación", "bus stop": "la parada de autobús", "supermarket": "el supermercado", "baker’s": "la panadería", "library": "la biblioteca",
    "museum": "el museo", "hospital": "el hospital", "police station": "la comisaría", "post office": "la oficina de correos", "cinema": "el cine",
    "park": "el parque", "church": "la iglesia", "swimming pool": "la piscina", "café": "la cafetería", "bank": "el banco", "sports centre": "el polideportivo",
    "shopping centre": "el centro comercial", "bridge": "el puente", "street": "la calle", "zoo": "el zoológico", "town hall": "el ayuntamiento",
    "chemist’s": "la farmacia",
    # transport
    "car": "el coche", "bus": "el autobús", "train": "el tren", "bike": "la bici", "plane": "el avión", "ship": "el barco",
    "underground": "el metro", "taxi": "el taxi", "tram": "el tranvía", "motorbike": "la moto", "lorry": "el camión", "boat": "la barca",
    "helicopter": "el helicóptero", "scooter": "el patinete",
    # jobs
    "doctor": "el doctor / la doctora", "nurse": "el enfermero / la enfermera", "police officer": "el policía / la policía",
    "firefighter": "el bombero / la bombera", "vet": "el veterinario / la veterinaria", "farmer": "el agricultor / la agricultora",
    "cook": "el cocinero / la cocinera", "baker": "el panadero / la panadera", "shop assistant": "el vendedor / la vendedora", "pilot": "el/la piloto",
    "bus driver": "el conductor / la conductora de autobús", "mechanic": "el mecánico", "hairdresser": "el peluquero / la peluquera",
    "waiter": "el camarero / la camarera", "engineer": "el ingeniero / la ingeniera", "artist": "el/la artista", "journalist": "el/la periodista",
    "dentist": "el/la dentista", "lawyer": "el abogado / la abogada",
    # feelings
    "happy": "feliz", "sad": "triste", "angry": "enfadado", "tired": "cansado", "hungry": "con hambre", "thirsty": "con sed", "bored": "aburrido",
    "excited": "emocionado", "scared": "asustado", "nervous": "nervioso", "proud": "orgulloso", "surprised": "sorprendido", "worried": "preocupado",
    "lonely": "solo (que se siente solo)",
    # subjects
    "maths": "las matemáticas", "English": "el inglés", "German": "el alemán", "art": "las artes", "music": "la música", "PE": "educación física", "history": "la historia",
    "geography": "la geografía", "biology": "la biología", "chemistry": "la química", "physics": "la física", "French": "el francés", "RE": "la religión",
    "drama": "el teatro", "computing": "la informática",
    # routine
    "get up": "levantarse", "get dressed": "vestirse", "have breakfast": "desayunar", "go to school": "ir a la escuela", "have lunch": "comer (a mediodía)",
    "do homework": "hacer los deberes", "watch TV": "ver la tele", "go to bed": "irse a la cama", "brush your teeth": "lavarse los dientes", "have a shower": "ducharse",
    "tidy your room": "ordenar tu habitación", "feed the cat": "darle de comer al gato", "walk the dog": "sacar a pasear al perro", "make your bed": "hacer la cama",
    "have dinner": "cenar",
    # holidays
    "beach": "la playa", "sea": "el mar", "mountain": "la montaña", "river": "el río", "lake": "el lago", "forest": "el bosque", "island": "la isla",
    "tent": "la tienda de campaña", "suitcase": "la maleta", "passport": "el pasaporte", "ticket": "el billete", "map": "el mapa", "hotel": "el hotel",
    "campsite": "el campamento", "sightseeing": "el turismo, los paseos", "souvenir": "el recuerdo", "sunglasses": "las gafas de sol", "postcard": "la postal",
    # media
    "smartphone": "el smartphone, el móvil", "laptop": "el portátil", "screen": "la pantalla", "keyboard": "el teclado", "app": "la aplicación", "website": "la página web",
    "password": "la contraseña", "message": "el mensaje", "download": "descargar", "charger": "el cargador", "headphones": "los auriculares",
    "social media": "las redes sociales", "selfie": "el selfi", "printer": "la impresora", "search engine": "el buscador", "battery": "la batería",
    # environment
    "pollution": "la contaminación", "rubbish": "la basura", "recycling": "el reciclaje", "climate change": "el cambio climático", "energy": "la energía",
    "waste": "el desperdicio, los residuos", "plastic": "el plástico", "solar power": "la energía solar", "flood": "la inundación", "drought": "la sequía",
    "environment": "el medio ambiente", "protect": "proteger", "wind farm": "el parque eólico", "greenhouse gas": "el gas de efecto invernadero", "deforestation": "la deforestación",
    "endangered species": "la especie en peligro de extinción", "public transport": "el transporte público", "renewable energy": "la energía renovable",
    # health
    "headache": "el dolor de cabeza", "a cold": "un resfriado", "fever": "la fiebre", "cough": "la tos", "sore throat": "el dolor de garganta",
    "medicine": "la medicina", "appointment": "la cita", "injury": "la lesión", "stomach ache": "el dolor de estómago", "plaster": "la tirita",
    "temperature": "la temperatura, la fiebre", "toothache": "el dolor de muelas", "healthy": "sano", "ill": "enfermo",
    # shopping
    "price": "el precio", "cheap": "barato", "expensive": "caro", "receipt": "el tique de compra", "size": "la talla", "try on": "probarse (ropa)",
    "change": "el cambio, la vuelta", "sale": "las rebajas", "cash": "el efectivo", "credit card": "la tarjeta de crédito", "customer": "el/la cliente",
    "changing room": "el probador", "discount": "el descuento", "pay": "pagar", "queue": "la cola",
    # verbs
    "run": "correr", "jump": "saltar", "swim": "nadar", "sing": "cantar", "dance": "bailar", "read": "leer", "write": "escribir", "draw": "dibujar",
    "eat": "comer", "drink": "beber", "sleep": "dormir", "play": "jugar", "listen": "escuchar", "speak": "hablar", "open": "abrir",
    "close": "cerrar", "help": "ayudar", "buy": "comprar", "ride": "montar (a caballo, en bici)", "climb": "escalar, trepar",
    # adjectives
    "big": "grande", "small": "pequeño", "old": "viejo", "new": "nuevo", "young": "joven", "long": "largo", "short": "corto", "fast": "rápido", "slow": "lento",
    "easy": "fácil", "difficult": "difícil", "loud": "ruidoso, fuerte", "quiet": "tranquilo, callado", "clean": "limpio", "dirty": "sucio",
    "full": "lleno", "empty": "vacío", "heavy": "pesado", "light": "ligero", "strong": "fuerte", "weak": "débil", "friendly": "amable", "funny": "gracioso",
    # pictures
    "flower": "la flor", "ball": "la pelota", "cup": "la taza", "star": "la estrella", "moon": "la luna", "umbrella": "el paraguas", "tree": "el árbol",
    "house": "la casa", "heart": "el corazón", "button": "el botón",
    # global
    "globalisation": "la globalización", "migration": "la migración", "refugee": "el refugiado / la refugiada", "immigrant": "el inmigrante / la inmigrante",
    "asylum": "el asilo", "border": "la frontera", "citizenship": "la ciudadanía", "human rights": "los derechos humanos",
    "developing country": "el país en desarrollo", "inequality": "la desigualdad", "free trade": "el libre comercio", "multinational company": "la empresa multinacional",
    "cultural diversity": "la diversidad cultural", "identity": "la identidad", "integration": "la integración", "prejudice": "el prejuicio",
    "minority": "la minoría", "emigrate": "emigrar", "native speaker": "el/la hablante nativo", "heritage": "el patrimonio cultural",
    # economy
    "economy": "la economía", "inflation": "la inflación", "unemployment": "el desempleo", "tax": "el impuesto", "income": "el ingreso",
    "profit": "el beneficio", "debt": "la deuda", "loan": "el préstamo", "interest rate": "el tipo de interés", "budget": "el presupuesto",
    "consumer": "el consumidor / la consumidora", "supply and demand": "la oferta y la demanda", "market": "el mercado", "investment": "la inversión",
    "shareholder": "el/la accionista", "recession": "la recesión", "wage": "el salario", "economic growth": "el crecimiento económico",
    "industry": "la industria", "bankruptcy": "la quiebra",
}

# falsos amigos: (palabra en español, inglés correcto, falso amigo, significado del falso amigo)
FALSE_FRIENDS = [
    ("actualmente", "currently / at the moment", "actually", "en realidad"), ("una librería", "bookshop", "library", "una biblioteca"),
    ("eventualmente", "occasionally / possibly", "eventually", "al final"), ("sensible", "sensitive", "sensible", "sensato, razonable"),
    ("embarazada", "pregnant", "embarrassed", "avergonzado, cortado"), ("la carpeta", "folder", "carpet", "la alfombra"),
    ("el éxito", "success", "exit", "la salida"), ("realizar", "carry out / do", "realize", "darse cuenta"),
    ("asistir a", "attend", "assist", "ayudar"), ("la lectura", "reading", "lecture", "una conferencia, una clase en la universidad"),
    ("molestar", "bother / annoy", "molest", "abusar de alguien"), ("una fábrica", "factory", "fabric", "una tela"),
    ("el pariente", "relative", "parent", "el padre o la madre"), ("constipado", "having a cold", "constipated", "estreñido"),
    ("la discusión", "argument", "discussion", "una conversación sobre un tema"), ("pretender", "intend / try", "pretend", "fingir"),
    ("educado", "polite", "educated", "con estudios"), ("la recordación", "memory", "record", "un registro, un disco"),
    ("la firma", "signature", "firm", "una empresa"), ("largo", "long", "large", "grande"),
    ("la cuestión", "issue / matter", "question", "una pregunta"), ("un suceso", "event", "success", "un éxito"),
    ("la ropa", "clothes", "rope", "una cuerda"), ("el colegio", "school", "college", "la universidad, el instituto superior"),
    ("la sopa", "soup", "soap", "el jabón"), ("introducir", "insert / put in", "introduce", "presentar (a una persona)"),
    ("recordar", "remember", "record", "grabar"), ("compromiso", "commitment", "compromise", "un acuerdo en el que cada uno cede"),
    ("la parada", "stop", "parade", "un desfile"), ("una advertencia", "warning", "advertisement", "un anuncio"),
    ("la casualidad", "chance / coincidence", "casualty", "una víctima, un herido"), ("el campo", "countryside / field", "camp", "un campamento"),
    ("una novela", "novel", "novel", "una novela"),
]
FALSE_FRIENDS = [x for x in FALSE_FRIENDS if x[2] and x[1] != x[2] and x[0] not in ("una novela", "la recordación")]

# phrasal verbs: significado en español
PHRASAL_L1 = {
    "look after": "cuidar a", "give up": "rendirse, dejar de", "find out": "averiguar", "put on": "ponerse (ropa)", "take off": "quitarse",
    "turn on": "encender", "turn off": "apagar", "look up": "buscar (en el diccionario)", "get on with": "llevarse bien con",
    "run out of": "quedarse sin", "come across": "encontrarse con", "set off": "salir de viaje", "pick up": "recoger",
    "look forward to": "tener muchas ganas de", "grow up": "crecer", "break down": "averiarse", "fill in": "rellenar (un formulario)", "go on": "seguir",
    "wake up": "despertarse", "get up": "levantarse", "sit down": "sentarse", "call back": "devolver la llamada", "throw away": "tirar",
    "put off": "posponer", "carry on": "continuar", "show off": "presumir", "make up": "inventar", "check in": "facturar, hacer el check-in",
    "turn down": "bajar (el volumen)", "look for": "buscar",
}

# errores típicos de hispanohablantes: (oración correcta, [incorrectas], clave de la explicación)
ERR = [("I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."], "since_for"),
       ("I am looking forward to seeing you.", ["I am looking forward to see you.", "I look forward to see you.", "I am looking forward seeing you."], "look_forward"),
       ("She is good at maths.", ["She is good in maths.", "She is good for maths.", "She is good on maths."], "good_at"),
       ("I didn’t see him yesterday.", ["I haven’t seen him yesterday.", "I didn’t saw him yesterday.", "I have not see him yesterday."], "past"),
       ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not likes fish."], "ps_neg"),
       ("There are a lot of people here.", ["There is a lot of people here.", "There are a lot of peoples here.", "It has a lot of people here."], "there_are"),
       ("I’m interested in history.", ["I’m interesting in history.", "I’m interested on history.", "I’m interesting on history."], "interested"),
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
       ("I’m afraid of spiders.", ["I have fear of spiders.", "I’m afraid to spiders.", "I have afraid of spiders."], "afraid"),
       ("It depends on the weather.", ["It depends of the weather.", "It depends from the weather.", "It depends in the weather."], "depend"),
       ("I don’t have any money.", ["I don’t have no money.", "I have any money.", "I don’t have some money."], "any"),
       ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can I lend your pen?", "Can you borrow your pen to me?"], "lend"),
       ("The people are very friendly.", ["The people is very friendly.", "The peoples are very friendly.", "The people is very friendlys."], "people"),
       ("My mother is a nurse.", ["My mother is nurse.", "My mother is the nurse.", "My mother is an nurse."], "job"),
       ("I’m listening to music.", ["I’m listening music.", "I’m listening at music.", "I’m hearing to music."], "listen"),
       ("We are waiting for the bus.", ["We are waiting the bus.", "We are hoping the bus.", "We are waiting to the bus."], "wait"),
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

# situaciones: mismas claves que en_read.Read.SIT; errores típicos de hispanohablantes
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I am a cola, please.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I have late.", "You are late.", "Excuse me, I am delay."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much are you?"]),
    ("name", "What’s your name?", ["How do you call yourself?", "How are you called yourself?", "What is your call?"]),
    ("repeat", "Could you say that again, please?", ["Can you repeat again, please?", "Say it new!", "What do you want to say with that?"]),
    ("spell", "How do you spell that?", ["How do you write that in letters?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["Good birthday!", "Happy anniversary!", "Happy cumpleaños!"]),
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
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I have many wishes to see you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Can you lend your bike me?"]),
    ("since_years", "I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I’d like to be vet."]),
    ("get_present", "I got a bike for my birthday.", ["I had a bike for my birthday.", "They gave me a bike in my birthday.", "I got a bike in my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your cellular?", "Can I use your portable phone?", "Can I take your laptop phone?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A ticket of only going for London, please.", "A ticket go to London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the letter, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something less expensive than?", "Is there more cheap?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel me bad.", "I am not well feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I am of your opinion."]),
    ("opinion", "In my opinion, it’s a great idea.", ["According to me, it’s a great idea.", "In my advice, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you hope a moment?", "You can wait a moment!"]),
]

# diálogos: respuesta adaptada a España
DIA_FIX = {"I’m from Germany.": "I’m from Spain."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "es"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return ES.get(w)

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
        from tw_common import clock as _clock
        return _clock(h % 12 or 12, m, 170, label="reloj de agujas")

    def label_svg(self, svg):
        return svg


P = Pack()
