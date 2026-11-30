# -*- coding: utf-8 -*-
"""
Language pack: 한국어 for the English generators (en_core, en_vocab, en_read).
지시문과 해설은 한국어, 짧은 문장으로. 따옴표는 “ ”. 영어 단어 바로 뒤에 조사를 붙이지 않는다（“{w}”의, 화살표, 콜론을 쓴다）.
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # 지시문
    "fill": "빈칸에 알맞은 말은?", "fill_neg": "부정문이 되도록 빈칸에 알맞은 말은?", "fill_q": "의문문을 완성하세요:", "fill_fact": "빈칸에 알맞은 말은?",
    "fill_wh": "빈칸에 알맞은 의문사는?", "fill_plural": "“{w}”의 복수형을 넣으세요:", "fill_tag": "빈칸에 알맞은 부가의문문은?",
    "fill_article": "빈칸에 알맞은 관사는?", "no_article": "관사 없음",
    "which_right": "바른 문장은?", "which_q": "바른 의문문은?", "which_order": "어순이 바른 문장은?",
    "answer": "알맞은 대답은?", "ff_to_en": "“{w}” — 영어로 바르게 말하면?", "ff_to_l1": "영어 단어 “{w}”의 뜻은?",
    "ff_e": "“{w}” = {good}. 주의: {false} = “{l1f}”.", "ff_e2": "{w} = “{l1f}”. 주의: “{l1}” = {good}.",
    "which_word": "설명에 알맞은 단어는?", "look": "그림을 보세요:", "what_time": "몇 시인가요?",
    "plural": "“{w}”의 복수형은?", "he_form": "he, she, it과 함께 쓸 때 “{w}”의 형태는?",
    "ing_form": "“{w}”의 -ing 형태는?", "past_of": "“{w}”의 과거형은?",
    "pp_of": "“{w}”의 과거분사(3단 변화의 셋째)는?", "comp_of": "“{w}”의 비교급은?",
    "sup_of": "“{w}”의 최상급은?", "a_an_q": "바른 형태는?",
    "num_word": "{n} — 영어로 쓰면?", "word_num": "“{w}” — 어떤 수인가요?", "ord_word": "{n} — 영어 단어로 쓰면?",
    "ord_short": "“{w}”의 줄임 표기는?", "say_date": "날짜 {d} — 영어로 말하면?", "say_price": "{n} — 어떻게 말할까요?",
    "day_after": "{w} 다음 날은?", "month_after": "{w} 다음 달은?", "month_n": "1년의 {n}번째 달은?",
    "spell_right": "철자가 바른 단어는?", "to_passive": "다음 문장의 수동태는? “{s}”",
    "report": "{n}: “{d}”", "report_q": "{n}의 질문: “{d}”", "report_cmd": "{n}: “{d}”",
    "near": "가까운 것", "far": "먼 것", "plural_w": "복수", "singular_w": "단수",
    # be, have got
    "be": "주어 {subj} → {form}: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "be동사의 부정: am not, isn’t, aren’t. {s}",
    "be_q": "의문문에서는 be동사가 주어 앞으로: {s}",
    "be_short": "be동사로 짧게 대답: {s} Yes로 대답할 때는 끝을 줄이지 않아요(Yes, I am).",
    "have_got": "he, she, it → has got, 나머지 → have got: {s}",
    "have_got_neg": "부정: hasn’t got(he, she, it), 나머지는 haven’t got. {s}",
    "have_got_q": "have got 의문문: Has/Have를 문장 앞에, got은 주어 뒤에. {s}",
    # 복수형
    "plural_s": "보통은 -s: {sg} → {pl}.",
    "plural_es": "s, x, ch, sh, o로 끝나면 -es: {sg} → {pl}.",
    "plural_ies": "자음 + y → y를 i로 바꾸고 -es: {sg} → {pl}.",
    "plural_ves": "-f, -fe로 끝나는 일부 단어 → -ves: {sg} → {pl}.",
    "plural_irr": "불규칙 복수형, 외워 두세요: {sg} → {pl}.",
    "plural_same": "단수와 복수가 같아요: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "모음 소리로 시작하는 단어 앞 → an: {s}.", "a_an_a": "자음 소리로 시작하는 단어 앞 → a: {s}. 철자가 아니라 소리를 보세요.",
    # 소유
    "poss_det": "“{who}”의 소유격: “{form}”.",
    "gen_sg": "’s로 소유를 나타내요: {s}.", "gen_pl": "-s로 끝나는 복수 명사는 아포스트로피만: {s}.", "gen_irr": "-s로 끝나지 않는 복수 명사는 ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that은 단수, these/those는 복수. this/these는 가까운 것, that/those는 먼 것)",
    # 현재시제
    "ps_3sg": "he, she, it: -s를 잊지 마세요! {s}",
    "ps_base": "주어가 {subj}일 때 동사에 -s를 붙이지 않아요: {s}",
    "ps_spell": "{w} → {form}. s, x, ch, sh, o로 끝나면 -es, 자음 + y는 -ies.",
    "ps_neg": "현재시제의 부정: doesn’t(he, she, it), 나머지는 don’t + 동사원형. {s}",
    "ps_q": "현재시제의 의문문: Does(he, she, it) 또는 Do + 동사원형: {s}",
    "ps_short": "do/does로 짧게 대답: {s}",
    "freq": "빈도부사는 일반동사 앞에: {s}",
    "freq_be": "be동사(am, is, are)가 있으면 빈도부사는 be동사 뒤에: {s}",
    # can
    "can_fact": "{s}", "can_form": "can 뒤에는 동사원형(to 없음, -s 없음): {s}",
    "can_q": "can 의문문: can을 문장 앞에, do는 쓰지 않아요: {s}", "can_short": "can으로 짧게 대답: {s}",
    # 의문사
    "wh_what": "What = 무엇. {s}", "wh_where": "Where = 어디. {s}", "wh_when": "When = 언제. {s}", "wh_who": "Who = 누구. {s}",
    "wh_why": "Why = 왜. 대답은 보통 Because로 시작해요. {s}", "wh_how": "How = 어떻게. {s}", "wh_how_old": "How old = 몇 살. {s}",
    "wh_how_many": "How many = 몇 개(셀 수 있는 것). {s}", "wh_how_much": "How much = 얼마나(셀 수 없는 것), 얼마(가격). {s}", "wh_whose": "Whose = 누구의. {s}",
    "wh_which": "Which = 어느 것(몇 개 중에서 고를 때). {s}", "wh_what_time": "What time = 몇 시. {s}", "wh_how_often": "How often = 얼마나 자주. {s}",
    "wh_how_long": "How long = 얼마나 오래. {s}",
    # 전치사
    "pt_at": "at: 시각과 정확한 때(at night, at the weekend): {s}",
    "pt_on": "on: 요일과 날짜: {s}", "pt_in": "in: 월, 연도, 계절, 하루의 때(아침, 오후, 저녁): {s}",
    "pp_place": "위치를 나타내는 바른 단어: “{w}”.",
    # 현재진행형
    "prog": "현재진행형: am/is/are + -ing, 지금 하고 있는 일. {s}",
    "ing_spell": "{w} → {form}. 소리 나지 않는 e는 빼고, -ie는 -y로, 짧은 강세 음절은 끝 자음을 겹쳐요.",
    "prog_q": "의문문: am/is/are가 주어 앞으로: {s}", "prog_neg": "부정: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "“{sig}” → 지금 진행 중인 일 → 현재진행형.",
    "sop_hab": "“{sig}” → 습관 → 현재시제.",
    # 과거시제
    "was_were": "be동사의 과거형: was(I, he, she, it), were(you, we, they). {s}",
    "past_reg": "규칙동사: -ed를 붙여요({w} → {form}). {s}", "past_irr": "불규칙동사: {w} → {form}. {s}",
    "past_neg": "과거시제의 부정: didn’t + 동사원형. {s}", "past_q": "과거시제의 의문문: Did + 동사원형. {s}",
    "past_prog": "과거진행형(was/were + -ing): 그때 계속되고 있던 일: {s}",
    "when_while_when": "when 뒤에는 보통 짧게, 갑자기 일어난 일: {s}",
    "when_while_while": "while 뒤에는 그때 계속되고 있던 긴 동작: {s}",
    # some / any, much / many
    "sa_pos": "긍정문 → some: {s}", "sa_neg": "부정문 → any: {s}", "sa_q": "의문문 → any: {s}",
    "sa_offer": "권하거나 부탁할 때 → some: {s}",
    "mm_count": "“{w}” → 셀 수 있는 명사 → many.", "mm_unc": "“{w}” → 셀 수 없는 명사 → much.",
    "mm_lot": "긍정문에서는 a lot of를 자주 써요: a lot of {w}.",
    "fl_count": "“{w}” → 셀 수 있는 명사 → (a) few. a few = 조금 있는, few = 거의 없는.", "fl_unc": "“{w}” → 셀 수 없는 명사 → (a) little. a little = 조금 있는, little = 거의 없는.",
    # 비교급
    "comp_short": "짧은 형용사: -er. {w} → {form}.", "comp_y": "자음 + y: y를 i로 바꾸고 -er: {w} → {form}.",
    "comp_double": "짧은 강세 음절: 끝 자음을 겹쳐요: {w} → {form}.", "comp_e": "-e로 끝나면 -r만: {w} → {form}.",
    "comp_long": "긴 형용사: more + 형용사: {w} → {form}.", "comp_irr": "불규칙: {w} → {form}.",
    "sup_short": "짧은 형용사: the …-est. {w} → {form}.", "sup_y": "자음 + y: y를 i로 바꾸고 -est: {w} → {form}.",
    "sup_double": "짧은 강세 음절: 끝 자음을 겹쳐요: {w} → {form}.", "sup_e": "-e로 끝나면 -st만: {w} → {form}.",
    "sup_long": "긴 형용사: the most + 형용사: {w} → {form}.", "sup_irr": "불규칙: {w} → {form}.",
    "than": "비교할 때 “~보다” = than(then이 아님): {s}", "as_as": "“~만큼 …한” = as … as: {s}",
    # 미래
    "going_to": "going to: 계획. am/is/are going to + 동사원형. {s}",
    "going_sign": "지금 보아서 일어날 것이 분명할 때 → going to.",
    "will_pred": "will: 예측: {s}", "will_offer": "will: 도와주겠다고 할 때: {s}",
    "will_spont": "will: 그 자리에서 정한 일: {s}", "will_promise": "will: 약속: {s}", "will_fact": "will: 미래의 사실: {s}",
    "fut_arr": "현재진행형: 이미 정해 둔 약속이나 일정: {s}",
    "fut_timetable": "현재시제: 시간표와 정해진 일정: {s}",
    # 대명사
    "obj_pron": "“{w}”의 목적격: “{form}”.", "poss_pron": "혼자 쓰는 형태(뒤에 명사 없음) → “{form}”: It’s {det} {w} → It’s {form}.",
    "reflex": "재귀대명사: {form}. {s}",
    # 현재완료
    "presperf": "현재완료: have/has + 과거분사({w} → {form}). {s}",
    "pp_irr": "불규칙동사: {w} – {p} – {form}.",
    "since": "since + 시작한 때(언제부터?): since {w}. {s}", "for": "for + 기간(얼마 동안?): for {w}. {s}",
    "adv_ever": "ever = 지금까지 한 번이라도(의문문): {s}", "adv_never": "never = 한 번도 ~ 않다: {s}", "adv_already": "already = 이미, 벌써: {s}",
    "adv_yet_q": "yet = 벌써(의문문, 문장 끝): {s}", "adv_yet_neg": "not … yet = 아직 ~ 않다: {s}", "adv_just": "just = 방금: {s}",
    "pop_past": "“{sig}” → 과거의 분명한 때 → 과거시제.",
    "pop_perf": "“{sig}” → 현재완료와 함께 쓰는 말.",
    "ppp": "현재완료진행형: 지금까지 계속되고 있는 일. have/has been + -ing({form}).",
    "pastperf": "과거완료(had + 과거분사): 과거의 어느 때보다 먼저 일어난 일: {s}",
    # 조건문
    "if1_if": "1형 조건문: if 절은 현재시제(will 없음): {s}",
    "if1_main": "1형 조건문: 주절은 will + 동사원형: {s}",
    "if2_if": "2형 조건문: if 절은 과거시제: {s}", "if2_main": "2형 조건문: 주절은 would + 동사원형: {s}",
    "if3_if": "3형 조건문: if 절은 과거완료(had + 과거분사): {s}",
    "if3_main": "3형 조건문: 주절은 would have + 과거분사: {s}",
    # 부사
    "adv_ly": "부사는 동작을 어떻게 하는지 나타내요: {w} → {form}.", "adv_irr": "불규칙 부사: {w} → {form}.",
    "aoa_link": "be, look, feel, taste, smell 같은 동사 뒤에는 형용사: {s}",
    "aoa_verb": "동사를 꾸미는 것은 부사: {s}", "aoa_noun": "명사 앞에는 형용사: {s}",
    # 관계사
    "rel_person": "사람 → who: {s}", "rel_thing": "사물, 동물 → which: {s}", "rel_whose": "whose = ~의(+ 명사): {s}",
    "rel_place": "장소 → where: {s}",
    "contact_ok": "여기서 관계대명사는 목적어 → 생략할 수 있어요. {s}",
    "contact_no": "여기서 관계대명사는 주어 → 생략할 수 없어요. {s}",
    # 조동사
    "mod_mustnt": "mustn’t = ~하면 안 된다(금지): {s}", "mod_donthave": "don’t have to = ~할 필요가 없다: {s}", "mod_must": "must = ~해야 한다: {s}",
    "mod_can_perm": "Can/May I …? = ~해도 될까요? {s}", "mod_neednt": "needn’t = ~할 필요가 없다: {s}",
    "mod_have_to": "have to/has to = ~해야 한다(상황상 필요): {s}", "mod_could": "could = ~할 수 있었다(can의 과거): {s}", "mod_had_to": "had to = ~해야 했다: {s}",
    "mod_should": "should = ~하는 게 좋다(충고): {s}", "mod_shouldnt": "shouldn’t = ~하지 않는 게 좋다: {s}",
    "mod_be_able": "미래에서는 can 대신 will be able to: {s}", "mod_be_able_past": "과거에 한 번 해낸 일: was/were able to. {s}",
    "mod_cant": "can’t = ~할 수 없다: {s}", "mod_not_allowed": "not be allowed to = ~하는 것이 허락되지 않다: {s}", "mod_be_allowed": "미래의 허락: will be allowed to. {s}",
    # 수동태
    "pass_pres": "현재시제 수동태: am/is/are + 과거분사. {s}", "pass_past": "과거시제 수동태: was/were + 과거분사. {s}",
    "pass_fut": "미래 수동태: will be + 과거분사. {s}", "pass_prog": "현재진행형 수동태: am/is/are being + 과거분사. {s}",
    "pass_perf": "현재완료 수동태: has/have been + 과거분사. {s}", "pass_mod": "조동사가 있는 수동태: 조동사 + be + 과거분사. {s}",
    "pass_pastprog": "과거진행형 수동태: was/were being + 과거분사. {s}", "pass_pastperf": "과거완료 수동태: had been + 과거분사. {s}",
    "pass_rule": "목적어가 주어로, be동사는 원래 시제로, 그리고 과거분사. 행위자는 by로: {s}",
    # 간접화법
    "rs_is_was": "시제를 하나 앞으로: am/is → was. 대명사도 바뀌어요. {s}", "rs_pres_past": "현재시제 → 과거시제. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "현재완료 → 과거완료. {s}",
    "rs_past_pastperf": "과거시제 → 과거완료. {s}", "rs_prog": "현재진행형 → 과거진행형. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "간접의문문은 평서문의 어순(주어 + 동사). yes/no 의문문은 if로. {s}",
    "rs_cmd": "간접화법의 명령: told + 사람 + to + 동사원형, 부정은 not to. {s}",
    # 동명사 / 부정사
    "gerund_verb": "“{w}” 뒤에는 -ing 형태: {s}", "inf_verb": "“{w}” 뒤에는 to + 동사원형: {s}",
    "gerund_prep": "전치사(여기서는 “{w}”) 뒤에는 -ing 형태: {s}",
    # 부가의문문
    "tag_pos": "긍정문 → 부정의 부가의문문, 같은 조동사로: {s}",
    "tag_neg": "부정문 → 긍정의 부가의문문: {s}", "tag_special": "특별한 경우: {s}",
    # 접속사
    "link_reason": "because = ~ 때문에: {s}", "link_contrast": "but = 그러나: {s}", "link_although": "although/even though = 비록 ~이지만(+ 문장): {s}",
    "link_however": "However = 그러나(문장 앞, 뒤에 쉼표): {s}", "link_despite": "despite = ~에도 불구하고(+ 명사 또는 -ing): {s}",
    "link_result": "so = 그래서: {s}", "link_or": "or = 또는: {s}", "link_therefore": "Therefore = 그러므로: {s}",
    "link_whereas": "whereas = 반면에(대조): {s}", "link_so_that": "so that = ~하도록: {s}", "link_then": "Then = 그다음에: {s}",
    "link_moreover": "Moreover = 게다가: {s}", "link_unless": "unless = ~하지 않으면: {s}",
    "word_order": "어순: 주어 – 동사 – 목적어 – 장소 – 시간: {s}",
    # 관사
    "art_general": "일반적인 이야기 → 관사 없음: {s}", "art_general_pl": "복수 명사로 일반적인 이야기 → 관사 없음: {s}",
    "art_unique": "하나뿐인 것 → the: {s}", "art_sport": "운동 경기 → 관사 없음: {s}",
    "art_instrument": "악기 → the: {s}", "art_institution": "go to school, be in hospital → 관사 없음: {s}",
    "art_specific": "이미 알고 있는 특정한 것 → the: {s}", "art_job": "직업 → a/an: {s}", "art_meal": "식사 이름 → 관사 없음: {s}",
    "art_river": "강 이름 → the: {s}", "art_country": "대부분의 나라 이름 → 관사 없음: {s}", "art_country_the": "States, Kingdom, Republic이 들어간 나라 이름 → the: {s}",
    # 수, 날짜, 시각, 돈
    "num": "{n} = {w}", "ord": "{n} = {w}. 특별한 형태: first, second, third, fifth, ninth, twelfth.",
    "date": "날짜는 서수로 말해요: {s}", "days_list": "요일: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "달: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "영어에서 요일과 달은 대문자로 시작해요: {w}.",
    "time_oclock": "정각: … o’clock.", "time_half": "주의: half past three = 3시 30분.",
    "time_qtr": "quarter past = 15분 지남, quarter to = 15분 전.", "time_5": "30분까지는 … past, 30분이 지나면 … to.",
    "price": "가격: {s}",
    # 어휘
    "v_to_en": "“{w}” — 영어로?", "v_to_l1": "“{w}”의 뜻은?", "v_means": "{w} = {tr}",
    "v_odd": "같은 무리가 아닌 단어는?", "v_odd_e": "“{w}”: {g}. 나머지: {g2}.",
    "v_group": "“{w}”의 주제는?", "v_group_e": "{w} = {tr} (주제: {g})",
    "v_spell": "“{tr}” — 영어 철자는?", "v_spell_e": "바른 철자: “{w}”({tr}).",
    # 읽기, 대화, 상황
    "read": "글을 읽고 물음에 답하세요:", "rd_e": "글에 이렇게 나와요: “{s}”", "rd_true": "이 문장만 글의 내용과 맞아요.",
    "rd_text": "답은 글 속에 있어요.",
    "dia": "알맞은 대답은?", "dia_e": "“{a}” → 대답: “{b}”",
    "sit_q": "{s} 뭐라고 말할까요?", "sit_e": "바른 표현: “{s}” {why}",
    "sit_cola": "카페에서 콜라를 주문해요.", "sit_late": "수업에 늦었어요.",
    "sit_way_station": "길에서 기차역 가는 길을 물어요.", "sit_price": "물건값을 알고 싶어요.",
    "sit_name": "새 친구의 이름을 알고 싶어요.", "sit_repeat": "잘 못 들어서 다시 말해 달라고 해요.",
    "sit_spell": "단어의 철자를 알고 싶어요.", "sit_help": "도움이 필요해서 부탁해요.",
    "sit_birthday": "오늘은 친구의 생일이에요.", "sit_toilet": "화장실을 찾고 있어요.",
    "sit_open_window": "너무 더워요. 창문을 열어도 되는지 물어요.", "sit_understand": "질문을 이해하지 못했어요.",
    "sit_meet": "새 친구를 처음 만나서 인사해요.", "sit_thanks": "아주 고마워요.",
    "sit_weather": "오늘 날씨가 어떤지 물어요.", "sit_hungry": "배가 고프다고 말해요.", "sit_cold_room": "춥다고 말해요.",
    "sit_age": "열세 살이라고 말해요.", "sit_like_better": "커피보다 차를 더 좋아한다고 말해요.",
    "sit_look_forward": "펜팔에게 만나기를 기대한다고 써요.", "sit_borrow": "친구의 자전거를 빌리고 싶어요.",
    "sit_since_years": "여기에서 3년째 살고 있다고 말해요.", "sit_become": "수의사가 되고 싶다고 말해요.",
    "sit_get_present": "생일 선물로 자전거를 받았다고 말해요.", "sit_mobile": "친구의 휴대 전화를 잠깐 쓰고 싶어요.",
    "sit_ticket": "런던행 편도표를 사요.", "sit_menu": "식당에서 메뉴판을 보고 싶어요.",
    "sit_cheaper": "가게의 물건이 너무 비싸요. 더 싼 것이 있는지 물어요.", "sit_ill": "몸이 좋지 않다고 말해요.",
    "sit_agree": "동의한다고 말해요.", "sit_opinion": "그 아이디어가 아주 좋다고 생각한다고 말해요.",
    "sit_wait": "잠깐만 기다려 달라고 정중하게 부탁해요.",
    "why_cola": "please를 붙이면 더 공손해요.", "why_name": "이름은 What’s your name?으로 물어요.",
    "why_price": "가격: How much is …? “How much costs …”는 어순이 틀려요.",
    "why_weather": "What’s the weather like?(How … like는 쓰지 않아요).", "why_hungry": "I’m hungry(hungry는 형용사라 be동사와 함께).",
    "why_cold_room": "I’m cold(have가 아니라 be동사).", "why_age": "나이는 be동사로: I’m thirteen (years old).",
    "why_like_better": "prefer … to … = …보다 …를 더 좋아하다.", "why_look_forward": "look forward to 뒤에는 -ing 형태.",
    "why_borrow": "borrow = 빌리다, lend = 빌려주다.", "why_since_years": "기간은 for, 그리고 현재완료.",
    "why_become": "직업 앞에는 a/an: become a vet.", "why_get_present": "“선물을 받았다” = I got a present.",
    "why_mobile": "휴대 전화는 mobile (phone). “handphone(핸드폰)”은 콩글리시예요.", "why_menu": "식당의 메뉴판은 the menu.",
    "why_agree": "agree는 동사: I agree(am을 붙이지 않아요).", "why_opinion": "“내 생각에는” = in my opinion.",
    "why_ill": "I don’t feel well(me를 붙이지 않아요).", "why_thanks": "Thank you very much가 자연스러워요.",
    "why_meet": "meet = 만나다, meat = 고기.", "why_understand": "부정은 don’t: I don’t understand.",
    "v_colour_q": "무슨 색인가요?", "v_what_is": "영어로?", "v_weather_q": "날씨가 어떤가요?", "v_pic_label": "그림",
}

T.update({
    "phrasal_q": "구동사를 넣으세요({de}):", "phrasal": "{w} = {de}. 뒤에 붙는 말이 동사의 뜻을 바꿔요: {s}",
    "wf_noun": "“{w}”의 명사형은?", "wf_adj": "“{w}”의 형용사형은?", "wf_opp": "“{w}”의 반대말은?",
    "wf_person": "“{w}” → 사람을 나타내는 명사는?",
    "wf_e_noun": "{w} → {form}. 명사는 흔히 -tion, -ment, -ness, -ity, -dom, -ship, -hood로 만들어요.",
    "wf_e_adj": "{w} → {form}. 형용사는 흔히 -ful, -ous, -able, -al, -y로 만들어요.",
    "wf_e_opp": "{w} → {form}. 반대말은 흔히 un-, in-, im-, il-, ir-, dis-, mis-로 만들어요. 어느 것을 쓰는지는 외워야 해요.",
    "wf_e_person": "{w} → {form}. 사람을 나타내는 명사는 흔히 -er, -or, -ist, -ian으로 만들어요.",
    "part_q": "분사를 써서 같은 뜻을 나타낸 문장은? “{s}”",
    "part_pres": "능동의 뜻(who is … / who …) → 현재분사(-ing): {s}",
    "part_past": "수동의 뜻(which was … / which are …) → 과거분사: {s}",
    "part_adv": "두 부분의 주어가 같으면 한쪽을 -ing 형태로(부정: Not + -ing): {s}",
    "part_adv_perf": "먼저 일어난 일(after he had …) → Having + 과거분사: {s}",
    "coll": "함께 쓰는 말(연어), 덩어리로 외워요: {s}",
    "wish_now": "지금에 대한 바람: I wish + 과거시제(be는 주로 were): {s}",
    "wish_past": "과거에 대한 후회: I wish + 과거완료(had + 과거분사): {s}",
    "wish_would": "남의 행동에 대한 불만: I wish + would + 동사원형: {s}",
    "report_time": "간접화법: {d}",
    "rs_time": "간접화법에서는 때와 장소를 나타내는 말도 자주 바뀌어요: {w} → {form}.",
    "formal_q": "격식 있는 편지나 이메일에 알맞은 표현은?",
    "formal_greet": "받는 사람의 이름을 모를 때의 격식 있는 인사: {s}",
    "formal_close_ff": "“Dear Sir or Madam”으로 시작했으면 “Yours faithfully”로 끝내요: {s}",
    "formal_close_s": "“Dear Mr/Ms …”(이름)로 시작했으면 “Yours sincerely”로 끝내요: {s}",
    "formal_purpose": "글을 쓰는 목적을 공손하게 완전한 문장으로: {s}",
    "formal_end": "격식 있는 맺음말: {s}",
    "formal_request": "명령 대신 would/could로 공손하게 부탁: {s}",
    "formal_decline": "“I am afraid …”로 공손하게 거절, 줄임말 없이: {s}",
    "formal_thanks": "보내 준 편지에 격식 있게 감사: {s}",
    "formal_complain": "무례한 말 없이 객관적으로 항의: {s}",
    "formal_attach": "첨부 파일을 격식 있게 알릴 때: {s}",
    "formal_apology": "“apologise”로 격식 있게 사과: {s}",
    "formal_offer": "질문에 답하겠다고 격식 있게 제안: {s}",
    "err_since_for": "“~한 지 얼마나 되었다”는 for + 기간 + 현재완료(현재시제가 아님). since 뒤에는 시작한 때: {s}",
    "err_look_forward": "look forward to + -ing(여기서 to는 전치사): {s}",
    "err_good_at": "“~를 잘하다” = good at: {s}", "err_past": "yesterday가 있으면 과거시제, did 뒤에는 동사원형: {s}",
    "err_ps_neg": "he/she/it: doesn’t + 동사원형(-s 없음): {s}", "err_there_are": "“~이 있다” = there is/there are(have가 아님). people은 복수: {s}",
    "err_interested": "“~에 관심이 있다” = interested in(interesting = 재미있는): {s}", "err_discuss": "discuss 뒤에는 about 없이 바로 목적어: {s}",
    "err_age": "나이는 be동사로: I’m 15 (years old). “I have 15 years”라고 하지 않아요: {s}", "err_if1": "if 절에는 will을 쓰지 않아요: {s}",
    "err_word_order": "어순: 주어 – 동사 – 목적어/장소 – 방법 – 시간. 동사와 목적어를 떼어 놓지 않아요: {s}",
    "err_explain": "explain something to somebody(“explain me”가 아님): {s}",
    "err_than": "비교할 때 “~보다” = than(as나 then이 아님): {s}", "err_news": "news는 영어에서 단수: {s}",
    "err_information": "information은 셀 수 없는 명사 → 복수형도, a도 없어요: {s}", "err_advice": "advice는 셀 수 없는 명사, “충고 하나” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = ~에 익숙하다: {s}", "err_everybody": "everybody 뒤의 동사는 단수: {s}",
    "err_agree": "agree는 동사라서 am을 붙이지 않아요: I agree with you: {s}", "err_make_let": "make/let + 사람 + 동사원형(to 없음): {s}",
    "err_want_you": "want + 사람 + to + 동사원형(“want that”이 아님): {s}", "err_afraid": "“~를 무서워하다” = be afraid of: {s}",
    "err_depend": "“~에 달려 있다” = depend on(from이 아님): {s}", "err_enjoy": "enjoy 뒤에는 목적어가 필요해요. “즐겁게 지내다” = enjoy yourself: {s}",
    "err_any": "영어에서는 부정을 두 번 쓰지 않아요: don’t … any: {s}", "err_lend": "lend = 빌려주다, borrow = 빌리다: {s}",
    "err_people": "people은 복수: people are: {s}", "err_job": "직업 앞에는 a/an: {s}",
    "err_since_when": "“~한 지 얼마나 됐어?” = How long have you …?(현재완료): {s}",
    "err_listen": "listen to(~을 듣다): {s}", "err_wait": "wait for(~을 기다리다): {s}",
    "err_say_tell": "tell + 사람, say 뒤에는 사람이 바로 오지 않아요: {s}", "err_adj_plural": "영어의 형용사에는 복수형이 없어요: {s}",
    "err_adj_place": "형용사는 명사 앞에: {s}", "err_ago": "“~ 전에” = … ago, 과거시제와 함께: {s}",
    "err_hair": "hair(머리카락 전체)는 보통 셀 수 없는 명사: {s}", "err_furniture": "furniture(가구)는 셀 수 없는 명사: {s}",
    "err_homework": "homework(숙제)는 셀 수 없는 명사: {s}", "err_married": "“~와 결혼했다” = married to: {s}",
    "err_arrive": "arrive at(작은 장소) / arrive in(도시, 나라): {s}", "err_possessive": "몸의 부분을 말할 때 영어는 소유격을 써요: {s}",
    "mperf_must": "must have + 과거분사 = ~했음이 틀림없다(과거에 대한 확신): {s}",
    "mperf_cant": "can’t have + 과거분사 = ~했을 리가 없다: {s}",
    "mperf_might": "might/may have + 과거분사 = ~했을지도 모른다: {s}",
    "mperf_should": "should have + 과거분사 = ~했어야 했는데(후회, 비난): {s}",
    "mperf_shouldnt": "shouldn’t have + 과거분사 = ~하지 말았어야 했는데: {s}",
    "mperf_could": "could have + 과거분사 = ~할 수도 있었는데(하지 않았다): {s}",
    "num_sum": "영어로 계산하세요:", "num_sum_e": "{s}: 영어로 {w}",
    "err_when_as": "과거의 “~했을 때” = when: {s}",
    "err_make_do": "“숙제를 하다 / 실수를 하다” = do homework / make a mistake: {s}",
    # 한국 학생이 자주 하는 실수
    "err_bored": "사람이 지루함을 느낄 때는 bored, 지루하게 만드는 것은 boring: {s}",
    "err_contact": "contact 뒤에는 to 없이 바로 사람: {s}",
    "err_enter": "enter 뒤에는 into 없이 바로 장소: {s}",
    "err_go_home": "home 앞에는 to를 쓰지 않아요: go home: {s}",
    "err_go_shopping": "“쇼핑하러 가다” = go shopping(to 없음): {s}",
    "err_resemble": "resemble 뒤에는 with 없이 바로 사람: {s}",
    "err_article": "셀 수 있는 명사 하나 앞에는 a/an이 필요해요(한국어에는 관사가 없어서 자주 빠뜨려요): {s}",
    "err_take_medicine": "“약을 먹다” = take medicine(eat이 아님): {s}",
    "err_play_ball": "운동 경기 앞에는 the를 쓰지 않아요: play football: {s}",
})

T.update({
    "adv_choose": "바른 문장은?",
    "rv_q": "알맞은 전달 동사로 바꿔 말하세요: {d}",
    "pr_q": "“~라고 한다, ~로 여겨진다”를 나타내는 수동태로: {d}",
    "inv": "부정이나 제한의 뜻을 가진 말(never, rarely, little, at no time, under no circumstances 등)이 문장 앞에 오면 의문문처럼 어순이 바뀌어요(조동사 + 주어): {s}",
    "inv_only": "Only then / Only when / Only by / Not until이 문장 앞에 오면 주절은 의문문의 어순: {s}",
    "inv_notonly": "Not only가 문장 앞에: 조동사 + 주어, 뒤에 but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + 과거완료, 어순 도치(~하자마자 …했다): {s}",
    "inv_so": "So + 형용사가 문장 앞에: 동사 + 주어, 뒤에 that: {s}",
    "inv_cond": "if를 생략한 격식 있는 조건문: Had, Should, Were를 문장 앞에: {s}",
    "cleft_it": "강조 구문 It is/was … that/who: 강조할 부분을 It is/was 뒤에: {s}",
    "cleft_what": "What/All로 시작하는 강조 + is/was: 내가 필요한 것은 … = What I need is …: {s}",
    "mixed_pn": "혼합 조건문: 조건은 과거(if + 과거완료), 결과는 현재(would + 동사원형): {s}",
    "mixed_np": "혼합 조건문: 조건은 지금도 계속되는 상황(if + 과거시제), 결과는 과거(would have + 과거분사): {s}",
    "unreal_time": "It’s (high/about) time + 주어 + 과거시제 = 이제 ~할 때다: {s}",
    "unreal_rather": "I’d rather + 다른 사람 + 과거시제 = 네가 ~하면 좋겠다: {s}",
    "unreal_rather_self": "자기 자신: I’d rather + 동사원형(to 없음): {s}",
    "unreal_better": "had better(’d better) + 동사원형(to 없음) = ~하는 게 좋겠다: {s}",
    "unreal_asif": "as if / as though + 과거시제(현재 사실과 반대) 또는 과거완료(과거 사실과 반대): {s}",
    "unreal_suppose": "Suppose / Imagine + 과거시제 = 가정, 뒤에 would: {s}",
    "fperf": "미래완료(will have + 과거분사): 미래의 어느 때까지 끝나 있을 일, 자주 by와 함께: {s}",
    "fprog": "미래진행형(will be + -ing): 미래의 어느 때에 하고 있을 일: {s}",
    "rv_ing": "deny, admit, suggest + -ing 형태: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + 동사원형: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + 사람 + (not) to + 동사원형: {s}",
    "rv_prep": "동사 + 전치사(apologise for, accuse of, congratulate on, insist on, dream of) + -ing 형태: {s}",
    "rv_that": "complain, claim + that + 시제를 하나 앞으로(과거 → 과거완료): {s}",
    "pr_inf": "전달 동사의 수동태: 주어 + is said/believed/expected + to + 동사원형(같은 때나 미래): {s}",
    "pr_perf": "먼저 일어난 일은 to have + 과거분사(수동은 to have been + 과거분사): {s}",
    "pr_prog": "진행 중인 일: to be + -ing: {s}",
    "pr_it": "비인칭 구문: It is said/thought/known that …(~라고 한다): {s}",
    "dc_contrast": "대조: however, on the other hand, whereas: {s}",
    "dc_add": "추가: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "결과: as a result, therefore, so: {s}",
    "dc_cause": "원인: because, since + 문장, because of, due to + 명사: {s}",
    "dc_concession": "양보: although, even though + 문장, despite, in spite of + 명사, nevertheless는 문장 앞에: {s}",
    "dc_example": "예시: for example, for instance, such as: {s}",
    "dc_conclusion": "결론: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "목적: so that + 문장, in order to + 동사원형: {s}",
    "dc_condition": "조건: unless(= if not), provided that: {s}",
})

THEME = {"colours": "색깔", "school": "학용품", "animals": "동물", "family": "가족", "body": "몸", "food": "음식과 음료",
         "clothes": "옷", "weather": "날씨", "seasons": "계절", "house": "집", "free_time": "여가와 운동",
         "town": "도시", "transport": "교통수단", "jobs": "직업", "feelings": "감정", "subjects": "과목",
         "routine": "하루 일과", "holidays": "휴가와 여행", "media": "미디어와 기술", "environment": "환경",
         "health": "건강", "shopping": "쇼핑", "verbs_basic": "동작", "adjectives": "형용사",
         "work": "일과 직장", "society": "사회와 정치", "technology": "과학과 기술",
         "global": "세계화와 이주", "economy": "경제와 금융"}

KO = {
    # work
    "job application": "입사 지원", "interview": "면접", "CV": "이력서", "salary": "급여(월급, 연봉)", "experience": "경험",
    "colleague": "동료", "boss": "상사", "employee": "직원", "part-time job": "아르바이트", "full-time job": "정규직 일자리",
    "skills": "기술, 능력", "career": "경력, 진로", "work experience": "직장 체험, 인턴", "training": "교육, 연수", "company": "회사",
    "office": "사무실", "apply": "지원하다", "earn": "(돈을) 벌다", "unemployed": "실업 상태인", "qualifications": "자격, 학력",
    # society
    "government": "정부", "election": "선거", "vote": "투표하다", "law": "법", "rights": "권리", "poverty": "가난",
    "equality": "평등", "democracy": "민주주의", "citizen": "시민", "volunteer": "자원봉사자", "charity": "자선 단체",
    "community": "지역 사회", "protest": "시위, 항의", "opinion": "의견", "discrimination": "차별", "tolerance": "관용",
    "freedom of speech": "언론의 자유", "politician": "정치인",
    # technology
    "invention": "발명", "research": "연구", "scientist": "과학자", "artificial intelligence": "인공 지능", "robot": "로봇",
    "data": "데이터", "privacy": "사생활", "device": "기기", "experiment": "실험", "discovery": "발견", "software": "소프트웨어",
    "network": "네트워크", "cyberbullying": "사이버 괴롭힘", "fake news": "가짜 뉴스", "online banking": "인터넷 뱅킹", "screen time": "화면을 보는 시간",
    "virtual reality": "가상 현실", "update": "업데이트",
    # colours
    "red": "빨간색", "blue": "파란색", "green": "초록색", "yellow": "노란색", "orange": "주황색", "purple": "보라색", "pink": "분홍색",
    "brown": "갈색", "black": "검은색", "white": "흰색", "grey": "회색",
    # school
    "pen": "펜", "pencil": "연필", "rubber": "지우개", "ruler": "자", "book": "책", "exercise book": "공책", "schoolbag": "책가방",
    "pencil case": "필통", "desk": "책상", "chair": "의자", "board": "칠판", "scissors": "가위", "glue": "풀",
    "sharpener": "연필깎이", "classroom": "교실", "teacher": "선생님", "timetable": "시간표", "felt tip": "사인펜", "calculator": "계산기",
    "dictionary": "사전",
    # animals
    "dog": "개", "cat": "고양이", "horse": "말", "cow": "소", "pig": "돼지", "sheep": "양", "mouse": "쥐", "rabbit": "토끼",
    "bird": "새", "fish": "물고기", "duck": "오리", "frog": "개구리", "lion": "사자", "tiger": "호랑이", "elephant": "코끼리",
    "monkey": "원숭이", "giraffe": "기린", "snake": "뱀", "bear": "곰", "guinea pig": "기니피그", "hamster": "햄스터",
    "chicken": "닭", "bee": "벌", "butterfly": "나비", "squirrel": "다람쥐", "owl": "부엉이",
    # family
    "mother": "어머니", "father": "아버지", "sister": "언니, 누나, 여동생", "brother": "오빠, 형, 남동생", "grandmother": "할머니",
    "grandfather": "할아버지", "aunt": "이모, 고모", "uncle": "삼촌, 이모부", "cousin": "사촌", "parents": "부모님",
    "son": "아들", "daughter": "딸", "baby": "아기", "grandparents": "조부모님", "twins": "쌍둥이",
    # body
    "head": "머리", "hair": "머리카락", "eye": "눈", "ear": "귀", "nose": "코", "mouth": "입", "tooth": "이", "arm": "팔",
    "hand": "손", "finger": "손가락", "leg": "다리", "foot": "발", "knee": "무릎", "back": "등", "stomach": "배",
    "neck": "목", "shoulder": "어깨", "face": "얼굴", "toe": "발가락",
    # food
    "bread": "빵", "butter": "버터", "cheese": "치즈", "milk": "우유", "water": "물", "juice": "주스", "apple": "사과",
    "banana": "바나나", "orange juice": "오렌지 주스", "egg": "달걀", "potato": "감자", "carrot": "당근", "tomato": "토마토",
    "rice": "밥, 쌀", "cake": "케이크", "chocolate": "초콜릿", "ice cream": "아이스크림", "sandwich": "샌드위치", "soup": "수프",
    "tea": "차", "sausage": "소시지", "salad": "샐러드", "strawberry": "딸기", "honey": "꿀", "jam": "잼", "pasta": "파스타",
    "biscuit": "비스킷", "pear": "배(과일)", "grapes": "포도", "onion": "양파", "meat": "고기", "sweets": "사탕",
    # clothes
    "T-shirt": "티셔츠", "jumper": "스웨터", "trousers": "바지", "jeans": "청바지", "skirt": "치마", "dress": "원피스",
    "shoes": "신발", "socks": "양말", "jacket": "재킷", "coat": "코트", "hat": "모자", "cap": "야구 모자", "scarf": "목도리",
    "gloves": "장갑", "boots": "부츠", "shorts": "반바지", "shirt": "셔츠", "pyjamas": "잠옷", "trainers": "운동화", "swimsuit": "수영복",
    # weather
    "sunny": "맑은", "rainy": "비가 오는", "snowy": "눈이 오는", "windy": "바람이 부는", "cloudy": "흐린", "foggy": "안개 낀",
    "stormy": "폭풍이 부는", "hot": "더운", "cold": "추운", "warm": "따뜻한", "rain": "비", "snow": "눈(날씨)", "wind": "바람",
    "cloud": "구름", "thunderstorm": "뇌우", "rainbow": "무지개",
    "spring": "봄", "summer": "여름", "autumn": "가을", "winter": "겨울",
    # house
    "kitchen": "부엌", "bathroom": "욕실", "bedroom": "침실", "living room": "거실", "garden": "정원", "hall": "현관 복도",
    "stairs": "계단", "window": "창문", "door": "문", "wall": "벽", "floor": "바닥", "roof": "지붕", "garage": "차고",
    "bed": "침대", "sofa": "소파", "table": "탁자", "cupboard": "찬장", "wardrobe": "옷장", "shelf": "선반", "lamp": "전등",
    "fridge": "냉장고", "cooker": "가스레인지", "shower": "샤워기", "bath": "욕조", "armchair": "안락의자", "carpet": "카펫",
    # free time
    "football": "축구", "tennis": "테니스", "swimming": "수영", "riding": "승마", "reading": "독서", "dancing": "춤",
    "painting": "그림 그리기", "cycling": "자전거 타기", "skating": "스케이트", "chess": "체스", "guitar": "기타", "piano": "피아노",
    "drums": "드럼", "basketball": "농구", "hockey": "하키", "volleyball": "배구", "judo": "유도", "climbing": "암벽 등반",
    "gymnastics": "체조", "skiing": "스키",
    # town
    "station": "기차역", "bus stop": "버스 정류장", "supermarket": "슈퍼마켓", "baker’s": "빵집", "library": "도서관",
    "museum": "박물관", "hospital": "병원", "police station": "경찰서", "post office": "우체국", "cinema": "영화관",
    "park": "공원", "church": "교회", "swimming pool": "수영장", "café": "카페", "bank": "은행", "sports centre": "체육관",
    "shopping centre": "쇼핑센터", "bridge": "다리(건축물)", "street": "거리", "zoo": "동물원", "town hall": "시청", "chemist’s": "약국",
    # transport
    "car": "자동차", "bus": "버스", "train": "기차", "bike": "자전거", "plane": "비행기", "ship": "배(선박)", "underground": "지하철",
    "taxi": "택시", "tram": "전차", "motorbike": "오토바이", "lorry": "트럭", "boat": "보트", "helicopter": "헬리콥터",
    "scooter": "킥보드",
    # jobs
    "doctor": "의사", "nurse": "간호사", "police officer": "경찰관", "firefighter": "소방관", "vet": "수의사", "farmer": "농부",
    "cook": "요리사", "baker": "제빵사", "shop assistant": "점원", "pilot": "조종사", "bus driver": "버스 기사",
    "mechanic": "정비사", "hairdresser": "미용사", "waiter": "종업원", "engineer": "기술자", "artist": "예술가",
    "journalist": "기자", "dentist": "치과 의사", "lawyer": "변호사",
    # feelings
    "happy": "행복한", "sad": "슬픈", "angry": "화난", "tired": "피곤한", "hungry": "배고픈", "thirsty": "목마른",
    "bored": "지루한", "excited": "신이 난", "scared": "무서운", "nervous": "긴장한", "proud": "자랑스러운", "surprised": "놀란",
    "worried": "걱정하는", "lonely": "외로운",
    # subjects
    "maths": "수학", "English": "영어", "German": "독일어", "art": "미술", "music": "음악", "PE": "체육", "history": "역사",
    "geography": "지리", "biology": "생물", "chemistry": "화학", "physics": "물리", "French": "프랑스어", "RE": "종교",
    "drama": "연극", "computing": "정보",
    # routine
    "get up": "일어나다", "get dressed": "옷을 입다", "have breakfast": "아침을 먹다", "go to school": "학교에 가다", "have lunch": "점심을 먹다",
    "do homework": "숙제를 하다", "watch TV": "TV를 보다", "go to bed": "잠자리에 들다", "brush your teeth": "이를 닦다", "have a shower": "샤워하다",
    "tidy your room": "방을 정리하다", "feed the cat": "고양이 밥을 주다", "walk the dog": "개를 산책시키다", "make your bed": "잠자리를 정돈하다", "have dinner": "저녁을 먹다",
    # holidays
    "beach": "해변", "sea": "바다", "mountain": "산", "river": "강", "lake": "호수", "forest": "숲", "island": "섬",
    "tent": "텐트", "suitcase": "여행 가방", "passport": "여권", "ticket": "표", "map": "지도", "hotel": "호텔", "campsite": "캠핑장",
    "sightseeing": "관광", "souvenir": "기념품", "sunglasses": "선글라스", "postcard": "엽서",
    # media
    "smartphone": "스마트폰", "laptop": "노트북 컴퓨터", "screen": "화면", "keyboard": "키보드", "app": "앱", "website": "웹사이트",
    "password": "비밀번호", "message": "메시지", "download": "내려받다", "charger": "충전기", "headphones": "헤드폰",
    "social media": "소셜 미디어", "selfie": "셀카", "printer": "프린터", "search engine": "검색 엔진", "battery": "배터리",
    # environment
    "pollution": "오염", "rubbish": "쓰레기", "recycling": "재활용", "climate change": "기후 변화", "energy": "에너지",
    "waste": "낭비, 폐기물", "plastic": "플라스틱", "solar power": "태양 에너지", "flood": "홍수", "drought": "가뭄", "environment": "환경",
    "protect": "보호하다", "wind farm": "풍력 발전 단지", "greenhouse gas": "온실가스", "deforestation": "삼림 벌채",
    "endangered species": "멸종 위기종", "public transport": "대중교통", "renewable energy": "재생 에너지",
    # health
    "headache": "두통", "a cold": "감기", "fever": "열", "cough": "기침", "sore throat": "목이 아픔", "medicine": "약",
    "appointment": "예약", "injury": "부상", "stomach ache": "복통", "plaster": "반창고", "temperature": "체온",
    "toothache": "치통", "healthy": "건강한", "ill": "아픈",
    # shopping
    "price": "가격", "cheap": "싼", "expensive": "비싼", "receipt": "영수증", "size": "치수", "try on": "입어 보다",
    "change": "거스름돈", "sale": "할인 판매", "cash": "현금", "credit card": "신용 카드", "customer": "손님", "changing room": "탈의실",
    "discount": "할인", "pay": "돈을 내다", "queue": "줄을 서다",
    # verbs
    "run": "달리다", "jump": "뛰어오르다", "swim": "수영하다", "sing": "노래하다", "dance": "춤추다", "read": "읽다", "write": "쓰다", "draw": "그리다",
    "eat": "먹다", "drink": "마시다", "sleep": "자다", "play": "놀다", "listen": "듣다", "speak": "말하다", "open": "열다", "close": "닫다",
    "help": "돕다", "buy": "사다", "ride": "타다", "climb": "오르다",
    # adjectives
    "big": "큰", "small": "작은", "old": "나이 든, 오래된", "new": "새로운", "young": "젊은", "long": "긴", "short": "짧은",
    "fast": "빠른", "slow": "느린", "easy": "쉬운", "difficult": "어려운", "loud": "시끄러운", "quiet": "조용한",
    "clean": "깨끗한", "dirty": "더러운", "full": "가득 찬", "empty": "빈", "heavy": "무거운", "light": "가벼운", "strong": "강한",
    "weak": "약한", "friendly": "친절한", "funny": "웃기는",
    # icons
    "flower": "꽃", "ball": "공", "cup": "컵", "star": "별", "moon": "달", "umbrella": "우산", "tree": "나무",
    "house": "집", "heart": "하트", "button": "단추",
    # global
    "globalisation": "세계화", "migration": "이주", "refugee": "난민", "immigrant": "이민자", "asylum": "망명",
    "border": "국경", "citizenship": "시민권", "human rights": "인권", "developing country": "개발도상국",
    "inequality": "불평등", "free trade": "자유 무역", "multinational company": "다국적 기업", "cultural diversity": "문화 다양성",
    "identity": "정체성", "integration": "사회 통합", "prejudice": "편견", "minority": "소수 집단", "emigrate": "이민을 가다",
    "native speaker": "원어민", "heritage": "유산",
    # economy
    "economy": "경제", "inflation": "물가 상승", "unemployment": "실업", "tax": "세금", "income": "소득", "profit": "이익",
    "debt": "빚", "loan": "대출", "interest rate": "이자율", "budget": "예산", "consumer": "소비자",
    "supply and demand": "수요와 공급", "market": "시장", "investment": "투자", "shareholder": "주주", "recession": "경기 침체",
    "wage": "임금(시간급, 주급)", "economic growth": "경제 성장", "industry": "산업", "bankruptcy": "파산",
}

# 콩글리시와 헷갈리는 말: (한국어, 바른 영어, 헷갈리는 영어, 그 영어의 뜻)
FALSE_FRIENDS = [
    ("노트북", "laptop", "notebook", "공책"), ("커닝(시험 부정행위)", "cheating", "cunning", "교활한"),
    ("콘센트", "socket", "consent", "동의"), ("호프집", "pub", "hope", "희망"),
    ("사이다", "lemonade", "cider", "사과술"), ("다이어리(일정 수첩)", "planner", "diary", "일기"),
    ("(자동차) 트렁크", "boot", "trunk", "나무의 줄기"), ("헬스장", "gym", "health", "건강"),
    ("펜션", "holiday cottage", "pension", "연금"), ("탤런트(TV 배우)", "TV actor", "talent", "재능"),
    ("파이팅!(힘내!)", "Go for it!", "fighting", "싸움"), ("샤프(연필)", "mechanical pencil", "sharp", "날카로운"),
    ("매직(펜)", "marker", "magic", "마술"), ("본드(접착제)", "glue", "bond", "유대, 채권"),
    ("(타이어) 펑크", "flat tyre", "punk", "펑크 음악"), ("미팅(단체 소개팅)", "group blind date", "meeting", "회의"),
    ("(연예인의) 사인", "autograph", "sign", "표지판"), ("서비스(공짜로 주는 것)", "on the house", "service", "봉사, 접대"),
    ("추리닝", "tracksuit", "training", "훈련"), ("점퍼", "jacket", "jumper", "스웨터"),
    ("(자동차) 핸들", "steering wheel", "handle", "손잡이"), ("레포트(과제물)", "essay", "report", "보고서"),
    ("스탠드(책상 조명)", "desk lamp", "stand", "서다"), ("메이커(상표)", "brand", "maker", "만드는 사람"),
    ("프린트(유인물)", "handout", "print", "인쇄하다"), ("(호텔) 데스크", "reception", "desk", "책상"),
    ("원샷!", "Bottoms up!", "one shot", "한 번의 기회"), ("셀프(서비스)", "self-service", "self", "자기 자신"),
    ("개런티(출연료)", "fee", "guarantee", "보증"), ("밴드(반창고)", "plaster", "band", "악단"),
    ("오바이트", "vomit", "overeat", "과식하다"), ("코팅", "laminating", "coating", "칠, 도포"),
    ("빌리다", "borrow", "lend", "빌려주다"), ("(TV, 경기를) 보다", "watch", "see", "보이다"),
]

# 구동사: 한국어 뜻
PHRASAL_L1 = {
    "look after": "돌보다", "give up": "포기하다, 끊다", "find out": "알아내다", "put on": "입다", "take off": "벗다",
    "turn on": "켜다", "turn off": "끄다", "look up": "(사전에서) 찾아보다", "get on with": "~와 잘 지내다",
    "run out of": "~이 다 떨어지다", "come across": "우연히 만나다", "set off": "출발하다", "pick up": "(사람을) 데리러 가다",
    "look forward to": "기대하다", "grow up": "자라다", "break down": "고장 나다", "fill in": "(서류를) 작성하다", "go on": "계속하다",
    "wake up": "잠에서 깨다", "get up": "일어나다", "sit down": "앉다", "call back": "다시 전화하다", "throw away": "버리다",
    "put off": "미루다", "carry on": "계속하다", "show off": "자랑하다", "make up": "지어내다", "check in": "체크인하다, 탑승 수속을 하다",
    "turn down": "(소리를) 줄이다", "look for": "찾다",
}

# 한국 학생이 자주 하는 실수: (바른 문장, [틀린 문장], 해설의 키)
ERR = [("I have lived here for three years.", ["I live here for three years.", "I am living here three years.", "I have lived here since three years."], "since_for"),
       ("I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward see you.", "I’m looking forward seeing you."], "look_forward"),
       ("She is good at maths.", ["She is good in maths.", "She good at maths.", "She is well at maths."], "good_at"),
       ("Yesterday I went to the cinema.", ["Yesterday I go to the cinema.", "Yesterday I have gone to the cinema.", "Yesterday I did went to the cinema."], "past"),
       ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not like fish."], "ps_neg"),
       ("There are many people in the park.", ["There have many people in the park.", "The park has many people in it is.", "There is many people in the park."], "there_are"),
       ("I’m interested in history.", ["I’m interesting in history.", "I’m interested for history.", "I interest in history."], "interested"),
       ("We discussed the problem.", ["We discussed about the problem.", "We discussed on the problem.", "We discussed over the problem."], "discuss"),
       ("I’m 15 years old.", ["I have 15 years old.", "I am 15 year old.", "I 15 years old."], "age"),
       ("If it rains, we will stay at home.", ["If it will rain, we will stay at home.", "If it rains, we stay at home tomorrow.", "If it would rain, we will stay at home."], "if1"),
       ("I play tennis every Saturday.", ["I every Saturday play tennis.", "I play every Saturday tennis.", "Every Saturday I play the tennis."], "word_order"),
       ("She explained the problem to me.", ["She explained me the problem.", "She explained to me the problem.", "She has explained me the problem."], "explain"),
       ("My brother is older than me.", ["My brother is older as me.", "My brother is more older than me.", "My brother is older then me."], "than"),
       ("The news is good.", ["The news are good.", "The newses are good.", "The new is good."], "news"),
       ("I need some information.", ["I need some informations.", "I need an information.", "I need many informations."], "information"),
       ("He gave me some good advice.", ["He gave me some good advices.", "He gave me a good advice.", "He gave me many advices."], "advice"),
       ("Everybody knows the answer.", ["Everybody know the answer.", "Everybody are knowing the answer.", "Everybodys know the answer."], "everybody"),
       ("I agree with you.", ["I am agree with you.", "I am agree.", "I’m agreeing you."], "agree"),
       ("He made me laugh.", ["He made me to laugh.", "He made me laughing.", "He made that I laughed."], "make_let"),
       ("I want you to come.", ["I want that you come.", "I want you come.", "I want that you will come."], "want_you"),
       ("How long have you known her?", ["How long do you know her?", "How long you have known her?", "How long time have you known her?"], "since_when"),
       ("I’m afraid of spiders.", ["I’m afraid spiders.", "I’m afraid from spiders.", "I afraid of spiders."], "afraid"),
       ("It depends on the weather.", ["It depends from the weather.", "It depends of the weather.", "It is depend on the weather."], "depend"),
       ("I don’t have any money.", ["I don’t have no money.", "I have any money.", "I don’t have some money."], "any"),
       ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can I lend your pen?", "Can you borrow your pen to me?"], "lend"),
       ("The people are very friendly.", ["The people is very friendly.", "The peoples are very friendly.", "The people is very friendlys."], "people"),
       ("My mother is a nurse.", ["My mother is nurse.", "My mother is the nurse.", "My mother is an nurse."], "job"),
       ("I’m listening to music.", ["I’m listening music.", "I’m listening at music.", "I’m hearing to music."], "listen"),
       ("We are waiting for the bus.", ["We are waiting the bus.", "We are waiting at the bus.", "We are waiting after the bus."], "wait"),
       ("She told me the truth.", ["She said me the truth.", "She told to me the truth.", "She said to me the truth."], "say_tell"),
       ("They are very nice girls.", ["They are very nices girls.", "They are girls very nice.", "They are very nice girl."], "adj_plural"),
       ("I met her two years ago.", ["I met her before two years.", "I have met her two years ago.", "I met her since two years."], "ago"),
       ("She has long hair.", ["She has long hairs.", "She has a long hair.", "She have long hairs."], "hair"),
       ("We bought some new furniture.", ["We bought some new furnitures.", "We bought a new furniture.", "We bought many new furnitures."], "furniture"),
       ("I have a lot of homework tonight.", ["I have a lot of homeworks tonight.", "I have many homeworks tonight.", "I have a homework tonight."], "homework"),
       ("She is married to a doctor.", ["She is married with a doctor.", "She is married a doctor.", "She married with a doctor."], "married"),
       ("We arrived in London at six.", ["We arrived to London at six.", "We arrived at London at six.", "We arrived London at six."], "arrive"),
       ("He broke his arm.", ["He broke the arm.", "He broke him arm.", "He broke arm."], "possessive"),
       ("I’m used to getting up early.", ["I’m used to get up early.", "I use to getting up early.", "I’m using to get up early."], "used_to"),
       ("I made a mistake in my homework.", ["I did a mistake in my homework.", "I made a mistake in my homeworks.", "I did an error in my homework."], "make_do"),
       ("The film was boring, so I was bored.", ["The film was bored, so I was boring.", "The film was boring, so I was boring.", "The film was bored, so I was bored."], "bored"),
       ("I will contact you tomorrow.", ["I will contact to you tomorrow.", "I will contact with you tomorrow.", "I will contact at you tomorrow."], "contact"),
       ("The teacher entered the classroom.", ["The teacher entered into the classroom.", "The teacher entered to the classroom.", "The teacher entered in the classroom."], "enter"),
       ("I go home at five.", ["I go to home at five.", "I go to the home at five.", "I go at home at five."], "go_home"),
       ("Let’s go shopping on Saturday.", ["Let’s go to shopping on Saturday.", "Let’s go for shopping on Saturday.", "Let’s go shop on Saturday."], "go_shopping"),
       ("She resembles her mother.", ["She resembles with her mother.", "She resembles to her mother.", "She is resembling her mother."], "resemble"),
       ("I have a dog and a cat.", ["I have dog and cat.", "I have a dog and cat.", "I have dogs and a cat."], "article"),
       ("You should take this medicine.", ["You should eat this medicine.", "You should drink this medicine.", "You should take this medicines."], "take_medicine"),
       ("He plays football after school.", ["He plays the football after school.", "He kicks the football after school.", "He plays a football after school."], "play_ball")]

# 상황: en_read.Read.SIT과 같은 키. 틀린 표현은 한국 학생이 자주 하는 실수에서
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I want cola.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m lately.", "You are late.", "Sorry, I am later."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much money is this cost?"]),
    ("name", "What’s your name?", ["What’s you name?", "Your name is what?", "What is your call?"]),
    ("repeat", "Could you say that again, please?", ["Can you repeat again, please?", "Say it new!", "Again!"]),
    ("spell", "How do you spell that?", ["How do you write that in letters?", "How is the spelling from that?", "What is the spell?"]),
    ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
    ("birthday", "Happy birthday!", ["Good birthday!", "Happy anniversary!", "Birthday happy!"]),
    ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where is the WC room?", "Where can I make toilet?", "Toilet is where?"]),
    ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "I make the window open."]),
    ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I not understand.", "Sorry, I understand not."]),
    ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
    ("thanks", "Thank you very much.", ["Thank you very well.", "Many thanks very.", "Please very much."]),
    ("weather", "What’s the weather like today?", ["How is the weather like today?", "What time is it today?", "What weather is it today?"]),
    ("hungry", "I’m hungry.", ["I hungry.", "I have hungry.", "I am hunger."]),
    ("cold_room", "I’m cold.", ["I have cold.", "I cold.", "I feel coldly."]),
    ("age", "I’m thirteen years old.", ["I have thirteen years old.", "I thirteen years old.", "I’m thirteen year old."]),
    ("like_better", "I prefer tea to coffee.", ["I prefer tea than coffee.", "I like tea more that coffee.", "I more like tea than coffee."]),
    ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I’m looking forward see you."]),
    ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Can you lend your bike me?"]),
    ("since_years", "I have lived here for three years.", ["I live here for three years.", "I am living here three years.", "I have lived here since three years."]),
    ("become", "I’d like to become a vet.", ["I’d like to become vet.", "I want become a vet.", "I’d like to be become a vet."]),
    ("get_present", "I got a bike for my birthday.", ["I get a bike for my birthday yesterday.", "I have got a bike at my birthday.", "I got a bike at my birthday."]),
    ("mobile", "Can I use your mobile phone?", ["Can I use your handphone?", "Can I use your phone machine?", "Can I take your laptop phone?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A one way go London ticket, please.", "A ticket go to London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the food book, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something more cheap?", "Is there more cheap?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "My condition is not good.", "I am not well feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I am agree you."]),
    ("opinion", "In my opinion, it’s a great idea.", ["According to me, it’s a great idea.", "In my advice, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you wait me a moment?", "You can wait a moment!"]),
]

# 대화: 대답을 한국 것으로
DIA_FIX = {"I’m from Germany.": "I’m from Korea."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "kr"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return KO.get(w)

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
        from tw_common import clock
        return clock(h % 12 or 12, m, 170, label="시계")

    def label_svg(self, svg):
        return svg


P = Pack()
