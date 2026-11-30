# -*- coding: utf-8 -*-
"""
Language pack: português (Brasil) for the English generators (en_core, en_vocab, en_read).
Instruções e explicações em português do Brasil, tratando o aluno por você, frases curtas. Aspas “ … ”.
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # instruções
    "fill": "Complete:", "fill_neg": "Complete com a forma negativa:", "fill_q": "Complete a pergunta:", "fill_fact": "Complete:",
    "fill_wh": "Que palavra interrogativa está faltando?", "fill_plural": "Complete com o plural de “{w}”:", "fill_tag": "Complete com a question tag:",
    "fill_article": "Complete com o artigo:", "no_article": "sem artigo",
    "which_right": "Qual frase está correta?", "which_q": "Qual pergunta está correta?", "which_order": "Qual frase está na ordem correta?",
    "answer": "Qual resposta é adequada?", "ff_to_en": "Como se diz “{w}” em inglês?", "ff_to_l1": "O que significa a palavra inglesa “{w}”?",
    "ff_e": "“{w}” = {good}. Falso cognato: {false} significa “{l1f}”.", "ff_e2": "{w} = “{l1f}”. Falso cognato: “{l1}” em inglês é {good}.",
    "which_word": "Que palavra corresponde à definição?", "look": "Observe a imagem:", "what_time": "Que horas são?",
    "plural": "Qual é o plural de “{w}”?", "he_form": "Qual é a forma de “{w}” com he, she e it?",
    "ing_form": "Qual é a forma em -ing de “{w}”?", "past_of": "Qual é o simple past de “{w}”?",
    "pp_of": "Qual é o particípio passado (terceira forma) de “{w}”?", "comp_of": "Qual é o comparativo de “{w}”?",
    "sup_of": "Qual é o superlativo de “{w}”?", "a_an_q": "Qual forma está correta?",
    "num_word": "Como se escreve {n} em inglês?", "word_num": "Que número é “{w}”?", "ord_word": "Como se escreve {n} por extenso?",
    "ord_short": "Qual é a abreviatura de “{w}”?", "say_date": "Como se diz a data {d} em inglês?", "say_price": "Como se diz {n}?",
    "day_after": "Que dia vem depois de {w}?", "month_after": "Que mês vem depois de {w}?", "month_n": "Como se chama o mês número {n} do ano?",
    "spell_right": "Qual palavra está escrita corretamente?", "to_passive": "Como fica esta frase na voz passiva? “{s}”",
    "report": "{n} diz: “{d}”", "report_q": "{n} pergunta: “{d}”", "report_cmd": "{n} diz: “{d}”",
    "near": "perto", "far": "mais longe", "plural_w": "plural", "singular_w": "singular",
    # be, have got
    "be": "Com “{subj}” usa-se “{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Negativa de be: am not, isn’t, aren’t. {s}",
    "be_q": "Na pergunta, be vem antes do sujeito: {s}",
    "be_short": "Resposta curta com be: {s} Com Yes não se usa contração no final (Yes, I am).",
    "have_got": "Com he, she e it usa-se has got; com os outros, have got: {s}",
    "have_got_neg": "Negativa: hasn’t got (he, she, it); com os outros, haven’t got. {s}",
    "have_got_q": "Pergunta com have got: Has/Have vem no começo e got fica depois do sujeito. {s}",
    # plural
    "plural_s": "Normalmente se acrescenta -s: {sg} → {pl}.",
    "plural_es": "Depois de s, x, ch, sh e o acrescenta-se -es: {sg} → {pl}.",
    "plural_ies": "Consoante + y: o y vira -ies. {sg} → {pl}.",
    "plural_ves": "Algumas palavras em -f ou -fe mudam para -ves: {sg} → {pl}.",
    "plural_irr": "Plural irregular que precisa ser decorado: {sg} → {pl}.",
    "plural_same": "O singular e o plural são iguais: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "“an” antes de som de vogal: {s}.", "a_an_a": "“a” antes de som de consoante: {s}. Vale o som, não a letra.",
    # possessivos
    "poss_det": "Para “{who}” o adjetivo possessivo é “{form}”.",
    "gen_sg": "A posse com ’s: {s}.", "gen_pl": "Com um plural em -s, só se coloca o apóstrofo: {s}.", "gen_irr": "Um plural sem -s leva ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = singular, these/those = plural; this/these = perto, that/those = mais longe)",
    # present simple
    "ps_3sg": "He, she, it: não esqueça o -s! {s}",
    "ps_base": "Com {subj} o verbo fica sem -s: {s}",
    "ps_spell": "{w} → {form}. Depois de s, x, ch, sh, o: -es. Consoante + y: -ies.",
    "ps_neg": "Negativa no present simple: doesn’t (he, she, it) ou don’t + forma base. {s}",
    "ps_q": "Pergunta no present simple com Does (he, she, it) ou Do + forma base: {s}",
    "ps_short": "Resposta curta com do/does: {s}",
    "freq": "Os advérbios de frequência vêm antes do verbo: {s}",
    "freq_be": "Com be (am, is, are) o advérbio de frequência vem depois: {s}",
    # can
    "can_fact": "{s}", "can_form": "Depois de can: forma base, sem to e sem -s: {s}",
    "can_q": "Pergunta com can: can vem no começo, sem do: {s}", "can_short": "Resposta curta com can: {s}",
    # palavras interrogativas
    "wh_what": "What = o que, qual. {s}", "wh_where": "Where = onde. {s}", "wh_when": "When = quando. {s}", "wh_who": "Who = quem. {s}",
    "wh_why": "Why = por que. A resposta costuma começar com Because. {s}", "wh_how": "How = como. {s}", "wh_how_old": "How old = quantos anos. {s}",
    "wh_how_many": "How many = quantos (contável). {s}", "wh_how_much": "How much = quanto / quanto custa. {s}", "wh_whose": "Whose = de quem. {s}",
    "wh_which": "Which = qual (entre algumas opções). {s}", "wh_what_time": "What time = a que horas. {s}", "wh_how_often": "How often = com que frequência. {s}",
    "wh_how_long": "How long = quanto tempo. {s}",
    # preposições
    "pt_at": "at para a hora e momentos exatos (at night, at the weekend): {s}",
    "pt_on": "on para os dias e as datas: {s}", "pt_in": "in para os meses, os anos, as estações e as partes do dia: {s}",
    "pp_place": "A palavra correta para o lugar é “{w}”.",
    # present continuous
    "prog": "Present continuous: am/is/are + -ing para uma ação que está acontecendo. {s}",
    "ing_spell": "{w} → {form}. O -e mudo cai, -ie vira -y e depois de uma vogal curta e tônica a consoante dobra.",
    "prog_q": "Pergunta: am/is/are antes do sujeito: {s}", "prog_neg": "Negativa: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "“{sig}” indica que a ação está acontecendo → present continuous.",
    "sop_hab": "“{sig}” indica um hábito → present simple.",
    # passado
    "was_were": "Simple past de be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Verbo regular: acrescenta-se -ed ({w} → {form}). {s}", "past_irr": "Verbo irregular: {w} → {form}. {s}",
    "past_neg": "Negativa no simple past: didn’t + forma base. {s}", "past_q": "Pergunta no simple past: Did + forma base. {s}",
    "past_prog": "Past continuous (was/were + -ing) para a ação longa que estava acontecendo: {s}",
    "when_while_when": "when costuma introduzir a ação curta e repentina: {s}",
    "when_while_while": "while introduz a ação longa que estava acontecendo: {s}",
    # some / any, much / many
    "sa_pos": "some em frases afirmativas: {s}", "sa_neg": "any em frases negativas: {s}", "sa_q": "any em perguntas: {s}",
    "sa_offer": "some quando você oferece ou pede algo: {s}",
    "mm_count": "“{w}” é contável → many.", "mm_unc": "“{w}” não é contável → much.",
    "mm_lot": "Em frases afirmativas é mais comum dizer a lot of: a lot of {w}.",
    "fl_count": "“{w}” é contável → (a) few. a few = alguns, few = poucos.", "fl_unc": "“{w}” não é contável → (a) little. a little = um pouco de, little = pouco.",
    # comparativos
    "comp_short": "Adjetivo curto: -er. {w} → {form}.", "comp_y": "Consoante + y vira -ier: {w} → {form}.",
    "comp_double": "Vogal curta + consoante: a consoante dobra: {w} → {form}.", "comp_e": "Termina em -e: só se acrescenta -r: {w} → {form}.",
    "comp_long": "Adjetivo longo: more + adjetivo: {w} → {form}.", "comp_irr": "Irregular: {w} → {form}.",
    "sup_short": "Adjetivo curto: the …-est. {w} → {form}.", "sup_y": "Consoante + y vira -iest: {w} → {form}.",
    "sup_double": "Vogal curta + consoante: a consoante dobra: {w} → {form}.", "sup_e": "Termina em -e: só se acrescenta -st: {w} → {form}.",
    "sup_long": "Adjetivo longo: the most + adjetivo: {w} → {form}.", "sup_irr": "Irregular: {w} → {form}.",
    "than": "Na comparação, “do que” é than (não then): {s}", "as_as": "“tão … quanto” é as … as: {s}",
    # futuro
    "going_to": "going to para um plano: am/is/are going to + forma base. {s}",
    "going_sign": "Já dá para ver agora que vai acontecer → going to.",
    "will_pred": "will para uma previsão: {s}", "will_offer": "will para se oferecer para fazer algo: {s}",
    "will_spont": "will para uma decisão tomada na hora: {s}", "will_promise": "will para uma promessa: {s}", "will_fact": "will para um fato futuro: {s}",
    "fut_arr": "Present continuous para um compromisso já combinado: {s}",
    "fut_timetable": "Present simple para horários e programações fixas: {s}",
    # pronomes
    "obj_pron": "Para “{w}” o pronome objeto é “{form}”.", "poss_pron": "“{form}” é usado sozinho (sem substantivo): It’s {det} {w} → It’s {form}.",
    "reflex": "Pronome reflexivo: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + particípio passado ({w} → {form}). {s}",
    "pp_irr": "Verbo irregular: {w} – {p} – {form}.",
    "since": "since + ponto de partida (desde quando?): since {w}. {s}", "for": "for + duração (há quanto tempo?): for {w}. {s}",
    "adv_ever": "ever = alguma vez (em perguntas): {s}", "adv_never": "never = nunca (frase negativa): {s}", "adv_already": "already = já: {s}",
    "adv_yet_q": "yet = já (em perguntas, no final): {s}", "adv_yet_neg": "not … yet = ainda não: {s}", "adv_just": "just = acabar de: {s}",
    "pop_past": "“{sig}” indica um momento exato do passado → simple past.",
    "pop_perf": "“{sig}” é um sinal do present perfect.",
    "ppp": "Present perfect continuous para uma ação que continua até agora: have/has been + -ing ({form}).",
    "pastperf": "Past perfect (had + particípio passado) para o que tinha acontecido antes: {s}",
    # condicionais
    "if1_if": "Condicional tipo 1: depois de if usa-se o present simple (não will): {s}",
    "if1_main": "Condicional tipo 1: na oração principal will + forma base: {s}",
    "if2_if": "Condicional tipo 2: depois de if usa-se o simple past: {s}", "if2_main": "Condicional tipo 2: na oração principal would + forma base: {s}",
    "if3_if": "Condicional tipo 3: depois de if usa-se o past perfect (had + particípio passado): {s}",
    "if3_main": "Condicional tipo 3: na oração principal would have + particípio passado: {s}",
    # advérbios
    "adv_ly": "O advérbio diz como algo é feito: {w} → {form}.", "adv_irr": "Advérbio irregular: {w} → {form}.",
    "aoa_link": "Depois de verbos como be, look, feel, taste, smell usa-se o adjetivo: {s}",
    "aoa_verb": "O advérbio descreve um verbo: {s}", "aoa_noun": "Antes de um substantivo usa-se o adjetivo: {s}",
    # relativas
    "rel_person": "who para pessoas: {s}", "rel_thing": "which para coisas e animais: {s}", "rel_whose": "whose = cujo, cuja (+ substantivo): {s}",
    "rel_place": "where para lugares: {s}",
    "contact_ok": "Aqui o pronome relativo é objeto: pode ser omitido. {s}",
    "contact_no": "Aqui o pronome relativo é sujeito: não pode ser omitido. {s}",
    # modais
    "mod_mustnt": "mustn’t = proibição (não se deve): {s}", "mod_donthave": "don’t have to = não é obrigatório: {s}", "mod_must": "must = dever: {s}",
    "mod_can_perm": "Can/May I …? = Posso …? {s}", "mod_neednt": "needn’t = não precisa: {s}",
    "mod_have_to": "have to/has to = ter que (obrigação): {s}", "mod_could": "could = podia, sabia (passado de can): {s}", "mod_had_to": "had to = teve que, tinha que: {s}",
    "mod_should": "should = deveria (conselho): {s}", "mod_shouldnt": "shouldn’t = não deveria: {s}",
    "mod_be_able": "No futuro, can vira will be able to: {s}", "mod_be_able_past": "Para algo que você conseguiu fazer no passado: was/were able to. {s}",
    "mod_cant": "can’t = não poder: {s}", "mod_not_allowed": "not be allowed to = não ter permissão para: {s}", "mod_be_allowed": "No futuro, “ter permissão”: will be allowed to. {s}",
    # voz passiva
    "pass_pres": "Passiva no presente: am/is/are + particípio passado. {s}", "pass_past": "Passiva no simple past: was/were + particípio passado. {s}",
    "pass_fut": "Passiva no futuro: will be + particípio passado. {s}", "pass_prog": "Passiva no present continuous: am/is/are being + particípio passado. {s}",
    "pass_perf": "Passiva no present perfect: has/have been + particípio passado. {s}", "pass_mod": "Passiva com um modal: modal + be + particípio passado. {s}",
    "pass_pastprog": "Passiva no past continuous: was/were being + particípio passado. {s}", "pass_pastperf": "Passiva no past perfect: had been + particípio passado. {s}",
    "pass_rule": "O objeto vira sujeito, be fica no mesmo tempo e depois vem o particípio passado; quem faz a ação é introduzido por by: {s}",
    # discurso indireto
    "rs_is_was": "Mudança de tempo: am/is → was. Os pronomes se ajustam. {s}", "rs_pres_past": "Present simple → simple past. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Simple past → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Pergunta indireta: ordem de frase afirmativa (sujeito antes do verbo); nas perguntas de sim/não usa-se if. {s}",
    "rs_cmd": "Ordem no discurso indireto: told + pessoa + to + forma base; proibição com not to. {s}",
    # gerúndio / infinitivo
    "gerund_verb": "Depois de “{w}” usa-se a forma em -ing: {s}", "inf_verb": "Depois de “{w}” usa-se to + forma base: {s}",
    "gerund_prep": "Depois de uma preposição (aqui “{w}”) usa-se a forma em -ing: {s}",
    # question tags
    "tag_pos": "Frase afirmativa → question tag negativa com o mesmo auxiliar: {s}",
    "tag_neg": "Frase negativa → question tag afirmativa: {s}", "tag_special": "Caso especial: {s}",
    # conectivos
    "link_reason": "because = porque: {s}", "link_contrast": "but = mas: {s}", "link_although": "although/even though = embora (+ oração): {s}",
    "link_however": "However = no entanto (no início, com vírgula): {s}", "link_despite": "despite = apesar de (+ substantivo ou -ing): {s}",
    "link_result": "so = então, por isso: {s}", "link_or": "or = ou: {s}", "link_therefore": "Therefore = portanto: {s}",
    "link_whereas": "whereas = enquanto (contraste): {s}", "link_so_that": "so that = para que: {s}", "link_then": "Then = depois, em seguida: {s}",
    "link_moreover": "Moreover = além disso: {s}", "link_unless": "unless = a menos que: {s}",
    "word_order": "Ordem das palavras: sujeito – verbo – objeto – lugar – tempo: {s}",
    # artigos
    "art_general": "Para uma ideia geral não se usa artigo: {s}", "art_general_pl": "Ao falar em geral no plural, sem artigo: {s}",
    "art_unique": "the para algo único: {s}", "art_sport": "Sem artigo antes de um esporte: {s}",
    "art_instrument": "the antes de um instrumento musical: {s}", "art_institution": "go to school, be in hospital: sem artigo: {s}",
    "art_specific": "the para algo específico que já se conhece: {s}", "art_job": "a/an antes de uma profissão: {s}", "art_meal": "Sem artigo antes das refeições do dia: {s}",
    "art_river": "Os rios levam the: {s}", "art_country": "A maioria dos países vem sem artigo: {s}", "art_country_the": "the com os países que têm States, Kingdom ou Republic: {s}",
    # números, datas, horas, dinheiro
    "num": "{n} = {w}", "ord": "{n} = {w}. Exceções: first, second, third, fifth, ninth, twelfth.",
    "date": "A data é dita com um número ordinal: {s}", "days_list": "Os dias: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Os meses: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Em inglês os dias e os meses são escritos com letra maiúscula: {w}.",
    "time_oclock": "Hora exata: … o’clock.", "time_half": "Atenção: half past three = três e meia (3:30).",
    "time_qtr": "quarter past = e quinze, quarter to = quinze para.", "time_5": "Até a meia hora: … past; depois: … to.",
    "price": "Os preços: {s}",
    # vocabulário
    "v_to_en": "Como se diz “{w}” em inglês?", "v_to_l1": "O que significa “{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Qual palavra não pertence ao grupo?", "v_odd_e": "“{w}” é do tema {g}; as outras, do tema {g2}.",
    "v_group": "A que tema pertence “{w}”?", "v_group_e": "{w} = {tr} (tema {g})",
    "v_spell": "Como se escreve corretamente “{tr}” em inglês?", "v_spell_e": "Escreve-se “{w}” ({tr}).",
    # leitura, diálogos, situações
    "read": "Leia o texto e responda à pergunta:", "rd_e": "O texto diz: “{s}”", "rd_true": "Só esta frase está de acordo com o texto.",
    "rd_text": "A resposta está no texto.",
    "dia": "Qual resposta é adequada?", "dia_e": "Para “{a}” se responde: “{b}”",
    "sit_q": "{s} O que você diz?", "sit_e": "A resposta correta é: “{s}” {why}",
    "sit_cola": "Você está numa lanchonete e quer um refrigerante de cola.", "sit_late": "Você chega atrasado na aula.",
    "sit_way_station": "Você pergunta a uma senhora como chegar à estação.", "sit_price": "Você quer saber quanto custa algo.",
    "sit_name": "Você quer saber o nome de um colega novo.", "sit_repeat": "Você não entendeu e pede para repetirem.",
    "sit_spell": "Você quer saber como se escreve uma palavra.", "sit_help": "Você precisa de ajuda e pede.",
    "sit_birthday": "Hoje é o aniversário da sua amiga.", "sit_toilet": "Você está procurando o banheiro.",
    "sit_open_window": "Está calor. Você pergunta se pode abrir a janela.", "sit_understand": "Você não entende uma pergunta.",
    "sit_meet": "Você conhece uma pessoa e a cumprimenta.", "sit_thanks": "Você agradece muito.",
    "sit_weather": "Você pergunta como está o tempo hoje.", "sit_hungry": "Você diz que está com fome.", "sit_cold_room": "Você diz que está com frio.",
    "sit_age": "Você diz que tem treze anos.", "sit_like_better": "Você diz que prefere chá a café.",
    "sit_look_forward": "Você escreve que está ansioso para conhecer seu amigo por correspondência.", "sit_borrow": "Você quer que seu amigo empreste a bicicleta dele.",
    "sit_since_years": "Você diz que mora aqui há três anos.", "sit_become": "Você diz que quer ser veterinário.",
    "sit_get_present": "Você conta que ganhou uma bicicleta de aniversário.", "sit_mobile": "Você quer usar o celular de um amigo por um momento.",
    "sit_ticket": "Você compra uma passagem só de ida para Londres.", "sit_menu": "No restaurante vocês querem ver o cardápio.",
    "sit_cheaper": "Numa loja algo está muito caro. Você pergunta por algo mais barato.", "sit_ill": "Você diz que não está se sentindo bem.",
    "sit_agree": "Você diz que concorda.", "sit_opinion": "Você diz que, na sua opinião, a ideia é ótima.",
    "sit_wait": "Você pede educadamente a alguém que espere um momento.",
    "why_cola": "Com please o pedido fica educado.", "why_name": "“How do you call yourself?” é uma tradução palavra por palavra de “Como você se chama?”.",
    "why_price": "“custar”: How much is …? A ordem “How much costs …” está errada.",
    "why_weather": "Diz-se What’s the weather like? (não How … like).", "why_hungry": "Em inglês: I’m hungry (não “I have hunger”).",
    "why_cold_room": "Em inglês você “está” frio: I’m cold.", "why_age": "A idade é dita com be: I’m thirteen (years old), não “I have thirteen years”.",
    "why_like_better": "prefer … to … = preferir … a ….", "why_look_forward": "Depois de look forward to usa-se a forma em -ing.",
    "why_borrow": "borrow = pegar emprestado, lend = emprestar.", "why_since_years": "há + duração = for, com o present perfect.",
    "why_become": "Antes de uma profissão o inglês coloca a/an: become a vet.", "why_get_present": "“Ganhei” = I got a present, não “I had”.",
    "why_mobile": "No inglês britânico o celular é mobile (phone); nos Estados Unidos, cell phone. “cellular” não se usa assim.", "why_menu": "O cardápio do restaurante = the menu (a letter = uma carta).",
    "why_agree": "agree é um verbo: I agree (sem am).", "why_opinion": "“na minha opinião” = in my opinion.",
    "why_ill": "Diz-se I don’t feel well (sem me).", "why_thanks": "Thank you very much é a forma mais comum.",
    "why_meet": "meet = conhecer, encontrar; meat = a carne.", "why_understand": "Negativa com don’t: I don’t understand.",
    "v_colour_q": "De que cor é?", "v_what_is": "Como se diz em inglês?", "v_weather_q": "Como está o tempo?", "v_pic_label": "imagem",
}

T.update({
    "phrasal_q": "Complete com o phrasal verb ({de}):", "phrasal": "{w} = {de}. A partícula muda o sentido do verbo: {s}",
    "wf_noun": "Que substantivo corresponde a “{w}”?", "wf_adj": "Que adjetivo corresponde a “{w}”?", "wf_opp": "Qual é o contrário de “{w}”?",
    "wf_person": "Como se chama a pessoa que corresponde a “{w}”?",
    "wf_e_noun": "{w} → {form}. Os substantivos costumam ser formados com -tion, -ment, -ness, -ity, -dom, -ship ou -hood.",
    "wf_e_adj": "{w} → {form}. Os adjetivos costumam ser formados com -ful, -ous, -able, -al ou -y.",
    "wf_e_opp": "{w} → {form}. O contrário é formado com un-, in-, im-, il-, ir-, dis- ou mis-; o prefixo certo precisa ser aprendido.",
    "wf_e_person": "{w} → {form}. Os nomes de pessoa são formados com -er, -or, -ist ou -ian.",
    "part_q": "Qual frase com particípio significa o mesmo? “{s}”",
    "part_pres": "Sentido ativo (who is … / who …): particípio presente (-ing): {s}",
    "part_past": "Sentido passivo (which was … / which are …): particípio passado: {s}",
    "part_adv": "A oração subordinada vira uma forma em -ing quando as duas partes têm o mesmo sujeito (negativa: Not + -ing): {s}",
    "part_adv_perf": "Ação anterior (after he had …): Having + particípio passado: {s}",
    "coll": "Expressão fixa (colocação) que se aprende inteira: {s}",
    "wish_now": "Desejo sobre o presente: I wish + simple past (com be, muitas vezes were): {s}",
    "wish_past": "Arrependimento sobre o passado: I wish + past perfect (had + particípio passado): {s}",
    "wish_would": "Incômodo com o que outra pessoa faz: I wish + would + forma base: {s}",
    "report_time": "Discurso indireto: {d}",
    "rs_time": "No discurso indireto as palavras de tempo e lugar costumam mudar: {w} → {form}.",
    "formal_q": "Que fórmula é adequada numa carta ou num e-mail formal?",
    "formal_greet": "Saudação formal quando você não sabe o nome: {s}",
    "formal_close_ff": "Depois de “Dear Sir or Madam” se encerra com “Yours faithfully”: {s}",
    "formal_close_s": "Depois de “Dear Mr/Ms …” (com o sobrenome) se encerra com “Yours sincerely”: {s}",
    "formal_purpose": "O motivo da carta é dito com educação e de forma completa: {s}",
    "formal_end": "Frase de encerramento formal comum: {s}",
    "formal_request": "Pedido educado com would/could em vez de uma ordem: {s}",
    "formal_decline": "Recusa educada com “I am afraid …” e sem contrações: {s}",
    "formal_thanks": "Agradecimento formal que menciona a carta recebida: {s}",
    "formal_complain": "Reclamação objetiva, sem palavras grosseiras: {s}",
    "formal_attach": "Forma formal de mencionar um anexo: {s}",
    "formal_apology": "Pedido de desculpas formal com “apologise”: {s}",
    "formal_offer": "Oferta formal de responder a perguntas: {s}",
    "err_since_for": "“há” + duração = for, com o present perfect (não o presente); since + ponto de partida: {s}",
    "err_look_forward": "look forward to + -ing (aqui to é preposição): {s}",
    "err_good_at": "“bom em” = good at: {s}", "err_past": "Com yesterday usa-se o simple past; depois de did, a forma base: {s}",
    "err_ps_neg": "he/she/it: doesn’t + forma base (sem -s): {s}", "err_there_are": "“há / tem” = there is/there are; people é plural: {s}",
    "err_interested": "“interessado em” = interested in (interesting = interessante): {s}", "err_discuss": "discuss vem sem about (“discutir sobre”): {s}",
    "err_age": "A idade é dita com be: I’m 15 (years old), não “I have 15 years”: {s}", "err_if1": "Depois de if não se usa will: {s}",
    "err_word_order": "Ordem das palavras: sujeito – verbo – objeto/lugar – modo – tempo; não se separa o verbo do objeto: {s}",
    "err_explain": "explain something to somebody (não “explain me”): {s}",
    "err_than": "Na comparação “do que” = than (não as nem then): {s}", "err_news": "news em inglês é singular: {s}",
    "err_information": "information não tem plural e não leva a: {s}", "err_advice": "advice não tem plural; “um conselho” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = estar acostumado a: {s}", "err_everybody": "everybody leva o verbo no singular: {s}",
    "err_agree": "agree é um verbo, então sem am: I agree with you: {s}", "err_make_let": "make/let + pessoa + forma base, sem to: {s}",
    "err_want_you": "want + pessoa + to + forma base (não “want that”): {s}", "err_afraid": "“ter medo de” = be afraid of: {s}",
    "err_depend": "“depender de” = depend on (não of nem from): {s}", "err_enjoy": "enjoy precisa de um objeto; “divertir-se” = enjoy yourself: {s}",
    "err_any": "Em inglês não existe dupla negação: don’t … any: {s}", "err_lend": "lend = emprestar, borrow = pegar emprestado: {s}",
    "err_people": "people é plural: people are: {s}", "err_job": "Antes de uma profissão o inglês coloca a/an: {s}",
    "err_since_when": "“desde quando?” = How long have you … ? (present perfect): {s}",
    "err_listen": "listen to (ouvir alguém / algo): {s}", "err_wait": "wait for (esperar alguém): {s}",
    "err_say_tell": "tell + pessoa; say sem pessoa: {s}", "err_adj_plural": "Em inglês o adjetivo não tem plural: {s}",
    "err_adj_place": "O adjetivo vem antes do substantivo: {s}", "err_ago": "“há” + duração (passado) = … ago, com o simple past: {s}",
    "err_hair": "hair não é contável (o cabelo): {s}", "err_furniture": "furniture não é contável (os móveis): {s}",
    "err_homework": "homework não é contável (a lição de casa): {s}", "err_married": "“casado com” = married to: {s}",
    "err_arrive": "arrive at (um lugar exato) / arrive in (uma cidade, um país): {s}", "err_possessive": "Com as partes do corpo o inglês usa o possessivo: {s}",
    "mperf_must": "must have + particípio passado = deve ter … (dedução quase certa sobre o passado): {s}",
    "mperf_cant": "can’t have + particípio passado = não pode ter … (é impossível): {s}",
    "mperf_might": "might/may have + particípio passado = talvez tenha … : {s}",
    "mperf_should": "should have + particípio passado = deveria ter … (crítica, arrependimento): {s}",
    "mperf_shouldnt": "shouldn’t have + particípio passado = não deveria ter … : {s}",
    "mperf_could": "could have + particípio passado = poderia ter … (possibilidade que não aconteceu): {s}",
    "num_sum": "Calcule em inglês:", "num_sum_e": "{s}: em inglês, {w}",
    "err_when_as": "“quando” no passado = when: {s}",
    "err_make_do": "“fazer a lição / cometer um erro” = do homework / make a mistake: {s}",
})

T.update({
    "adv_choose": "Qual frase está correta?",
    "rv_q": "Relate com o verbo introdutório correto: {d}",
    "pr_q": "Passe para a voz passiva com um verbo de opinião: {d}",
    "inv": "Depois de uma palavra negativa ou restritiva no início (never, rarely, little, at no time, under no circumstances…) a ordem se inverte como numa pergunta (auxiliar antes do sujeito): {s}",
    "inv_only": "Depois de Only then / Only when / Only by / Not until no início, a oração principal fica na ordem de pergunta: {s}",
    "inv_notonly": "Not only no início: auxiliar antes do sujeito e depois but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect com inversão (mal … quando): {s}",
    "inv_so": "So + adjetivo no início: verbo antes do sujeito e depois that: {s}",
    "inv_cond": "Condição formal sem if: Had, Should ou Were no início: {s}",
    "cleft_it": "Frase clivada com It is/was … that/who: o que se destaca vem depois de It is/was (foi … quem / que): {s}",
    "cleft_what": "Frase clivada com What/All … mais is/was: o que eu preciso é… = What I need is…: {s}",
    "mixed_pn": "Condicional mista: condição no passado (if + past perfect), consequência no presente (would + forma base): {s}",
    "mixed_np": "Condicional mista: condição permanente no presente (if + simple past), consequência no passado (would have + particípio passado): {s}",
    "unreal_time": "It’s (high/about) time + sujeito + simple past = já está na hora de…: {s}",
    "unreal_rather": "I’d rather + outra pessoa + simple past = eu preferiria que você…: {s}",
    "unreal_rather_self": "I’d rather + forma base (sem to) quando você fala de si mesmo: {s}",
    "unreal_better": "had better (’d better) + forma base sem to = é melhor que…: {s}",
    "unreal_asif": "as if / as though + simple past (presente) ou past perfect (passado) para algo que não é verdade: {s}",
    "unreal_suppose": "Suppose / Imagine + simple past para uma situação imaginária, depois would: {s}",
    "fperf": "Future perfect (will have + particípio passado): a ação terá terminado antes de um momento futuro, muitas vezes com by: {s}",
    "fprog": "Future continuous (will be + -ing): a ação estará acontecendo num momento do futuro: {s}",
    "rv_ing": "deny, admit, suggest + forma em -ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + forma base: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + pessoa + (not) to + forma base: {s}",
    "rv_prep": "Verbo + preposição (apologise for, accuse of, congratulate on, insist on, dream of) + forma em -ing: {s}",
    "rv_that": "complain, claim + that + mudança de tempo (simple past → past perfect): {s}",
    "pr_inf": "Passiva com um verbo de opinião: sujeito + is said/believed/expected + to + forma base (ao mesmo tempo ou futuro): {s}",
    "pr_perf": "Se o fato é anterior usa-se to have + particípio passado (na passiva: to have been + particípio passado): {s}",
    "pr_prog": "Para uma ação em andamento: to be + -ing: {s}",
    "pr_it": "Construção impessoal: It is said/thought/known that… (diz-se que…): {s}",
    "dc_contrast": "Contraste: however, on the other hand, whereas: {s}",
    "dc_add": "Adição: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Consequência: as a result, therefore, so: {s}",
    "dc_cause": "Causa: because, since + oração; because of, due to + substantivo: {s}",
    "dc_concession": "Concessão: although, even though + oração; despite, in spite of + substantivo; nevertheless no início: {s}",
    "dc_example": "Exemplo: for example, for instance, such as: {s}",
    "dc_conclusion": "Conclusão: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Finalidade: so that + oração, in order to + forma base: {s}",
    "dc_condition": "Condição: unless (= if not), provided that: {s}",
})

THEME = {"colours": "as cores", "school": "o material escolar", "animals": "os animais", "family": "a família", "body": "o corpo", "food": "a comida e as bebidas",
         "clothes": "as roupas", "weather": "o tempo", "seasons": "as estações do ano", "house": "a casa", "free_time": "o tempo livre e os esportes",
         "town": "a cidade", "transport": "os meios de transporte", "jobs": "as profissões", "feelings": "as emoções", "subjects": "as matérias",
         "routine": "o dia a dia", "holidays": "as férias e as viagens", "media": "a mídia e a tecnologia", "environment": "o meio ambiente",
         "health": "a saúde", "shopping": "as compras", "verbs_basic": "as ações", "adjectives": "os adjetivos",
         "work": "o trabalho", "society": "a sociedade e a política", "technology": "a ciência e a tecnologia",
         "global": "a globalização e a migração", "economy": "a economia e as finanças"}

BR = {
    # work
    "job application": "a candidatura a uma vaga", "interview": "a entrevista de emprego", "CV": "o currículo", "salary": "o salário", "experience": "a experiência",
    "colleague": "o/a colega de trabalho", "boss": "o chefe / a chefe", "employee": "o funcionário / a funcionária", "part-time job": "o trabalho de meio período",
    "full-time job": "o trabalho em tempo integral", "skills": "as habilidades", "career": "a carreira", "work experience": "o estágio",
    "training": "o treinamento", "company": "a empresa", "office": "o escritório", "apply": "candidatar-se", "earn": "ganhar (dinheiro)", "unemployed": "desempregado",
    "qualifications": "a formação e os certificados",
    # society
    "government": "o governo", "election": "a eleição", "vote": "votar", "law": "a lei", "rights": "os direitos", "poverty": "a pobreza",
    "equality": "a igualdade", "democracy": "a democracia", "citizen": "o cidadão / a cidadã", "volunteer": "o voluntário / a voluntária",
    "charity": "a instituição de caridade", "community": "a comunidade", "protest": "a manifestação", "opinion": "a opinião",
    "discrimination": "a discriminação", "tolerance": "a tolerância", "freedom of speech": "a liberdade de expressão", "politician": "o político / a política",
    # technology
    "invention": "a invenção", "research": "a pesquisa", "scientist": "o cientista / a cientista", "artificial intelligence": "a inteligência artificial",
    "robot": "o robô", "data": "os dados", "privacy": "a privacidade", "device": "o dispositivo", "experiment": "o experimento", "discovery": "a descoberta",
    "software": "o software", "network": "a rede", "cyberbullying": "o cyberbullying", "fake news": "as notícias falsas", "online banking": "o banco on-line",
    "screen time": "o tempo de tela", "virtual reality": "a realidade virtual", "update": "a atualização",
    # colours
    "red": "vermelho", "blue": "azul", "green": "verde", "yellow": "amarelo", "orange": "laranja", "purple": "roxo", "pink": "rosa", "brown": "marrom",
    "black": "preto", "white": "branco", "grey": "cinza",
    # school
    "pen": "a caneta", "pencil": "o lápis", "rubber": "a borracha", "ruler": "a régua", "book": "o livro", "exercise book": "o caderno",
    "schoolbag": "a mochila", "pencil case": "o estojo", "desk": "a carteira (da escola)", "chair": "a cadeira", "board": "a lousa",
    "scissors": "a tesoura", "glue": "a cola", "sharpener": "o apontador", "classroom": "a sala de aula", "teacher": "o professor / a professora",
    "timetable": "o horário das aulas", "felt tip": "a canetinha", "calculator": "a calculadora", "dictionary": "o dicionário",
    # animals
    "dog": "o cachorro", "cat": "o gato", "horse": "o cavalo", "cow": "a vaca", "pig": "o porco", "sheep": "a ovelha", "mouse": "o rato",
    "rabbit": "o coelho", "bird": "o pássaro", "fish": "o peixe", "duck": "o pato", "frog": "o sapo", "lion": "o leão", "tiger": "o tigre",
    "elephant": "o elefante", "monkey": "o macaco", "giraffe": "a girafa", "snake": "a cobra", "bear": "o urso", "guinea pig": "o porquinho-da-índia",
    "hamster": "o hamster", "chicken": "a galinha", "bee": "a abelha", "butterfly": "a borboleta", "squirrel": "o esquilo", "owl": "a coruja",
    # family
    "mother": "a mãe", "father": "o pai", "sister": "a irmã", "brother": "o irmão", "grandmother": "a avó",
    "grandfather": "o avô", "aunt": "a tia", "uncle": "o tio", "cousin": "o primo / a prima", "parents": "os pais",
    "son": "o filho", "daughter": "a filha", "baby": "o bebê", "grandparents": "os avós", "twins": "os gêmeos",
    # body
    "head": "a cabeça", "hair": "o cabelo", "eye": "o olho", "ear": "a orelha", "nose": "o nariz", "mouth": "a boca", "tooth": "o dente",
    "arm": "o braço", "hand": "a mão", "finger": "o dedo", "leg": "a perna", "foot": "o pé", "knee": "o joelho", "back": "as costas",
    "stomach": "a barriga", "neck": "o pescoço", "shoulder": "o ombro", "face": "o rosto", "toe": "o dedo do pé",
    # food
    "bread": "o pão", "butter": "a manteiga", "cheese": "o queijo", "milk": "o leite", "water": "a água", "juice": "o suco",
    "apple": "a maçã", "banana": "a banana", "orange juice": "o suco de laranja", "egg": "o ovo", "potato": "a batata",
    "carrot": "a cenoura", "tomato": "o tomate", "rice": "o arroz", "cake": "o bolo", "chocolate": "o chocolate", "ice cream": "o sorvete",
    "sandwich": "o sanduíche", "soup": "a sopa", "tea": "o chá", "sausage": "a salsicha", "salad": "a salada", "strawberry": "o morango",
    "honey": "o mel", "jam": "a geleia", "pasta": "o macarrão", "biscuit": "o biscoito", "pear": "a pera", "grapes": "as uvas",
    "onion": "a cebola", "meat": "a carne", "sweets": "os doces",
    # clothes
    "T-shirt": "a camiseta", "jumper": "o suéter", "trousers": "a calça", "jeans": "a calça jeans", "skirt": "a saia", "dress": "o vestido",
    "shoes": "os sapatos", "socks": "as meias", "jacket": "a jaqueta", "coat": "o casaco", "hat": "o chapéu", "cap": "o boné",
    "scarf": "o cachecol", "gloves": "as luvas", "boots": "as botas", "shorts": "o short", "shirt": "a camisa",
    "pyjamas": "o pijama", "trainers": "o tênis", "swimsuit": "o maiô",
    # weather, seasons
    "sunny": "ensolarado", "rainy": "chuvoso", "snowy": "com neve", "windy": "com muito vento", "cloudy": "nublado", "foggy": "com neblina", "stormy": "com tempestade",
    "hot": "muito quente", "cold": "frio", "warm": "morno, agradável", "rain": "a chuva", "snow": "a neve", "wind": "o vento", "cloud": "a nuvem",
    "thunderstorm": "a tempestade com trovões", "rainbow": "o arco-íris",
    "spring": "a primavera", "summer": "o verão", "autumn": "o outono", "winter": "o inverno",
    # house
    "kitchen": "a cozinha", "bathroom": "o banheiro", "bedroom": "o quarto", "living room": "a sala de estar", "garden": "o jardim",
    "hall": "o hall de entrada", "stairs": "a escada", "window": "a janela", "door": "a porta", "wall": "a parede", "floor": "o chão", "roof": "o telhado",
    "garage": "a garagem", "bed": "a cama", "sofa": "o sofá", "table": "a mesa", "cupboard": "o armário de cozinha", "wardrobe": "o guarda-roupa",
    "shelf": "a prateleira", "lamp": "a luminária", "fridge": "a geladeira", "cooker": "o fogão", "shower": "o chuveiro", "bath": "a banheira",
    "armchair": "a poltrona", "carpet": "o tapete",
    # free time
    "football": "o futebol", "tennis": "o tênis (esporte)", "swimming": "a natação", "riding": "a equitação", "reading": "a leitura", "dancing": "a dança",
    "painting": "a pintura", "cycling": "o ciclismo", "skating": "a patinação", "chess": "o xadrez", "guitar": "o violão", "piano": "o piano",
    "drums": "a bateria (instrumento)", "basketball": "o basquete", "hockey": "o hóquei", "volleyball": "o vôlei", "judo": "o judô", "climbing": "a escalada",
    "gymnastics": "a ginástica", "skiing": "o esqui",
    # town
    "station": "a estação", "bus stop": "o ponto de ônibus", "supermarket": "o supermercado", "baker’s": "a padaria", "library": "a biblioteca",
    "museum": "o museu", "hospital": "o hospital", "police station": "a delegacia", "post office": "a agência dos correios", "cinema": "o cinema",
    "park": "o parque", "church": "a igreja", "swimming pool": "a piscina", "café": "o café (lugar)", "bank": "o banco", "sports centre": "o centro esportivo",
    "shopping centre": "o shopping", "bridge": "a ponte", "street": "a rua", "zoo": "o zoológico", "town hall": "a prefeitura",
    "chemist’s": "a farmácia",
    # transport
    "car": "o carro", "bus": "o ônibus", "train": "o trem", "bike": "a bicicleta", "plane": "o avião", "ship": "o navio",
    "underground": "o metrô", "taxi": "o táxi", "tram": "o bonde", "motorbike": "a moto", "lorry": "o caminhão", "boat": "o barco",
    "helicopter": "o helicóptero", "scooter": "a patinete",
    # jobs
    "doctor": "o médico / a médica", "nurse": "o enfermeiro / a enfermeira", "police officer": "o policial / a policial",
    "firefighter": "o bombeiro / a bombeira", "vet": "o veterinário / a veterinária", "farmer": "o agricultor / a agricultora",
    "cook": "o cozinheiro / a cozinheira", "baker": "o padeiro / a padeira", "shop assistant": "o vendedor / a vendedora", "pilot": "o/a piloto",
    "bus driver": "o motorista de ônibus", "mechanic": "o mecânico", "hairdresser": "o cabeleireiro / a cabeleireira",
    "waiter": "o garçom", "engineer": "o engenheiro / a engenheira", "artist": "o/a artista", "journalist": "o/a jornalista",
    "dentist": "o/a dentista", "lawyer": "o advogado / a advogada",
    # feelings
    "happy": "feliz", "sad": "triste", "angry": "bravo", "tired": "cansado", "hungry": "com fome", "thirsty": "com sede", "bored": "entediado",
    "excited": "animado", "scared": "assustado", "nervous": "nervoso", "proud": "orgulhoso", "surprised": "surpreso", "worried": "preocupado",
    "lonely": "sozinho (que se sente só)",
    # subjects
    "maths": "a matemática", "English": "o inglês", "German": "o alemão", "art": "a arte", "music": "a música", "PE": "a educação física", "history": "a história",
    "geography": "a geografia", "biology": "a biologia", "chemistry": "a química", "physics": "a física", "French": "o francês", "RE": "o ensino religioso",
    "drama": "o teatro", "computing": "a informática",
    # routine
    "get up": "levantar-se", "get dressed": "vestir-se", "have breakfast": "tomar café da manhã", "go to school": "ir para a escola", "have lunch": "almoçar",
    "do homework": "fazer a lição de casa", "watch TV": "ver TV", "go to bed": "ir para a cama", "brush your teeth": "escovar os dentes", "have a shower": "tomar banho",
    "tidy your room": "arrumar o quarto", "feed the cat": "dar comida ao gato", "walk the dog": "passear com o cachorro", "make your bed": "arrumar a cama",
    "have dinner": "jantar",
    # holidays
    "beach": "a praia", "sea": "o mar", "mountain": "a montanha", "river": "o rio", "lake": "o lago", "forest": "a floresta", "island": "a ilha",
    "tent": "a barraca", "suitcase": "a mala", "passport": "o passaporte", "ticket": "a passagem, o ingresso", "map": "o mapa", "hotel": "o hotel",
    "campsite": "o camping", "sightseeing": "o passeio turístico", "souvenir": "a lembrancinha", "sunglasses": "os óculos de sol", "postcard": "o cartão-postal",
    # media
    "smartphone": "o smartphone", "laptop": "o notebook", "screen": "a tela", "keyboard": "o teclado", "app": "o aplicativo", "website": "o site",
    "password": "a senha", "message": "a mensagem", "download": "baixar", "charger": "o carregador", "headphones": "os fones de ouvido",
    "social media": "as redes sociais", "selfie": "a selfie", "printer": "a impressora", "search engine": "o buscador", "battery": "a bateria (de aparelho)",
    # environment
    "pollution": "a poluição", "rubbish": "o lixo", "recycling": "a reciclagem", "climate change": "a mudança climática", "energy": "a energia",
    "waste": "o desperdício, os resíduos", "plastic": "o plástico", "solar power": "a energia solar", "flood": "a enchente", "drought": "a seca",
    "environment": "o meio ambiente", "protect": "proteger", "wind farm": "o parque eólico", "greenhouse gas": "o gás de efeito estufa", "deforestation": "o desmatamento",
    "endangered species": "a espécie ameaçada de extinção", "public transport": "o transporte público", "renewable energy": "a energia renovável",
    # health
    "headache": "a dor de cabeça", "a cold": "um resfriado", "fever": "a febre", "cough": "a tosse", "sore throat": "a dor de garganta",
    "medicine": "o remédio", "appointment": "a consulta", "injury": "a lesão", "stomach ache": "a dor de barriga", "plaster": "o curativo",
    "temperature": "a temperatura, a febre", "toothache": "a dor de dente", "healthy": "saudável", "ill": "doente",
    # shopping
    "price": "o preço", "cheap": "barato", "expensive": "caro", "receipt": "o recibo", "size": "o tamanho", "try on": "experimentar (roupa)",
    "change": "o troco", "sale": "a liquidação", "cash": "o dinheiro vivo", "credit card": "o cartão de crédito", "customer": "o/a cliente",
    "changing room": "o provador", "discount": "o desconto", "pay": "pagar", "queue": "a fila",
    # verbs
    "run": "correr", "jump": "pular", "swim": "nadar", "sing": "cantar", "dance": "dançar", "read": "ler", "write": "escrever", "draw": "desenhar",
    "eat": "comer", "drink": "beber", "sleep": "dormir", "play": "brincar, jogar", "listen": "escutar", "speak": "falar", "open": "abrir",
    "close": "fechar", "help": "ajudar", "buy": "comprar", "ride": "andar (a cavalo, de bicicleta)", "climb": "escalar, subir",
    # adjectives
    "big": "grande", "small": "pequeno", "old": "velho", "new": "novo", "young": "jovem", "long": "comprido", "short": "curto", "fast": "rápido", "slow": "lento",
    "easy": "fácil", "difficult": "difícil", "loud": "barulhento, alto", "quiet": "tranquilo, silencioso", "clean": "limpo", "dirty": "sujo",
    "full": "cheio", "empty": "vazio", "heavy": "pesado", "light": "leve", "strong": "forte", "weak": "fraco", "friendly": "simpático", "funny": "engraçado",
    # pictures
    "flower": "a flor", "ball": "a bola", "cup": "a xícara", "star": "a estrela", "moon": "a lua", "umbrella": "o guarda-chuva", "tree": "a árvore",
    "house": "a casa", "heart": "o coração", "button": "o botão",
    # global
    "globalisation": "a globalização", "migration": "a migração", "refugee": "o refugiado / a refugiada", "immigrant": "o/a imigrante",
    "asylum": "o asilo", "border": "a fronteira", "citizenship": "a cidadania", "human rights": "os direitos humanos",
    "developing country": "o país em desenvolvimento", "inequality": "a desigualdade", "free trade": "o livre comércio", "multinational company": "a empresa multinacional",
    "cultural diversity": "a diversidade cultural", "identity": "a identidade", "integration": "a integração", "prejudice": "o preconceito",
    "minority": "a minoria", "emigrate": "emigrar", "native speaker": "o falante nativo / a falante nativa", "heritage": "o patrimônio cultural",
    # economy
    "economy": "a economia", "inflation": "a inflação", "unemployment": "o desemprego", "tax": "o imposto", "income": "a renda",
    "profit": "o lucro", "debt": "a dívida", "loan": "o empréstimo", "interest rate": "a taxa de juros", "budget": "o orçamento",
    "consumer": "o consumidor / a consumidora", "supply and demand": "a oferta e a demanda", "market": "o mercado", "investment": "o investimento",
    "shareholder": "o/a acionista", "recession": "a recessão", "wage": "o salário (por hora ou semana)", "economic growth": "o crescimento econômico",
    "industry": "a indústria", "bankruptcy": "a falência",
}

# falsos cognatos: (palavra em português, inglês correto, falso cognato, significado do falso cognato)
FALSE_FRIENDS = [
    ("atualmente", "currently / at the moment", "actually", "na verdade"), ("uma livraria", "bookshop", "library", "uma biblioteca"),
    ("eventualmente", "occasionally / possibly", "eventually", "no fim, finalmente"), ("sensível", "sensitive", "sensible", "sensato"),
    ("puxar", "pull", "push", "empurrar"), 
    ("os parentes", "relatives", "parents", "os pais"), ("o colégio", "school", "college", "a faculdade"),
    ("realizar", "carry out / do", "realize", "perceber"), ("assistir (a um filme)", "watch", "assist", "ajudar"),
    ("pretender", "intend", "pretend", "fingir"), 
    ("o lanche", "snack", "lunch", "o almoço"), ("esquisito", "strange / weird", "exquisite", "requintado, refinado"),
    ("a novela", "soap opera", "novel", "um romance (livro)"), ("o costume", "custom / habit", "costume", "uma fantasia"),
    ("a data", "date", "data", "os dados"), ("o prejuízo", "loss / damage", "prejudice", "o preconceito"),
    ("a palestra", "lecture / talk", "lecture", "uma palestra"),
    ("o êxito", "success", "exit", "a saída"), ("educado", "polite", "educated", "instruído, com estudos"),
    ("a discussão", "argument", "discussion", "uma conversa sobre um tema"), ("o compromisso", "appointment", "compromise", "um acordo em que cada lado cede"),
    ("a propaganda", "advertisement", "propaganda", "propaganda política"), 
    ("o balcão", "counter", "balcony", "a varanda"), 
    ("a casualidade", "chance / coincidence", "casualty", "uma vítima, um ferido"), ("o resumo", "summary", "resume", "retomar, recomeçar"),
    ("a fábrica", "factory", "fabric", "um tecido"), ("o cigarro", "cigarette", "cigar", "um charuto"),
     ("o parente", "relative", "parent", "o pai ou a mãe"),
    ("a prova", "test / exam", "proof", "uma prova (evidência)"),
    ("a legenda", "subtitle / caption", "legend", "uma lenda"), ("a injúria", "insult", "injury", "uma lesão, um ferimento"),
    ("ultimamente", "lately / recently", "ultimately", "no fim das contas"), ("terrível", "terrible / awful", "terrific", "ótimo, incrível"),
    ("assumir", "take on / take over", "assume", "supor"), ("a apologia", "praise / defence", "apology", "um pedido de desculpas"),
     
]
FALSE_FRIENDS = [x for x in FALSE_FRIENDS if x[2] and x[3] and x[1] != x[2]
                 and x[0] not in ("a palestra", "a costume", "o parente", "a prova", "a propaganda")]

# phrasal verbs: significado em português
PHRASAL_L1 = {
    "look after": "cuidar de", "give up": "desistir, parar de", "find out": "descobrir", "put on": "vestir, colocar (roupa)", "take off": "tirar (roupa)",
    "turn on": "ligar", "turn off": "desligar", "look up": "procurar (no dicionário)", "get on with": "dar-se bem com",
    "run out of": "ficar sem", "come across": "encontrar por acaso", "set off": "partir (de viagem)", "pick up": "buscar, pegar",
    "look forward to": "estar ansioso por", "grow up": "crescer", "break down": "quebrar, enguiçar", "fill in": "preencher (um formulário)", "go on": "continuar",
    "wake up": "acordar", "get up": "levantar-se", "sit down": "sentar-se", "call back": "retornar a ligação", "throw away": "jogar fora",
    "put off": "adiar", "carry on": "seguir em frente", "show off": "se exibir", "make up": "inventar", "check in": "fazer o check-in",
    "turn down": "abaixar (o volume)", "look for": "procurar",
}

# erros típicos de falantes de português: mesmas chaves que en_mx (erros parecidos)
from en_mx import ERR as _ERR  # noqa: E402
ERR = list(_ERR)

# situações: mesmas chaves que en_read.Read.SIT
from en_mx import SIT as _SIT  # noqa: E402
SIT = [(k, ok, ["Happy aniversário!" if w == "Happy cumpleaños!" else w for w in bad]) for k, ok, bad in _SIT]

# diálogos: resposta adaptada ao Brasil
DIA_FIX = {"I’m from Germany.": "I’m from Brazil."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "pt"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return BR.get(w)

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
        return _clock(h % 12 or 12, m, 170, label="relógio de ponteiros")

    def label_svg(self, svg):
        return svg


P = Pack()
