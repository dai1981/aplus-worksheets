# -*- coding: utf-8 -*-
"""
Language pack: 繁體中文（臺灣） for the English generators (en_core, en_vocab, en_read).
題目說明和解析用繁體中文，句子短。引號用「 」。
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # 題目說明
    "fill": "填空：", "fill_neg": "用否定形式填空：", "fill_q": "補全問句：", "fill_fact": "填空：",
    "fill_wh": "缺少哪個疑問詞？", "fill_plural": "填入「{w}」的複數形式：", "fill_tag": "填入附加問句的簡短問句：",
    "fill_article": "填入冠詞：", "no_article": "不填冠詞",
    "which_right": "哪個句子是正確的？", "which_q": "哪個問句是正確的？", "which_order": "哪個句子的詞序是正確的？",
    "answer": "哪個回答合適？", "ff_to_en": "「{w}」用英語怎麼說？", "ff_to_l1": "英語單字「{w}」是什麼意思？",
    "ff_e": "「{w}」是 {good}。容易混淆：{false} 的意思是「{l1f}」。", "ff_e2": "{w} =「{l1f}」。容易混淆：「{l1}」用英語說是 {good}。",
    "which_word": "哪個單字符合這個解釋？", "look": "看圖：", "what_time": "現在幾點？",
    "plural": "「{w}」的複數形式是什麼？", "he_form": "「{w}」和 he、she、it 連用時是什麼形式？",
    "ing_form": "「{w}」的 -ing 形式是什麼？", "past_of": "「{w}」的過去式是什麼？",
    "pp_of": "「{w}」的過去分詞（第三種形式）是什麼？", "comp_of": "「{w}」的比較級是什麼？",
    "sup_of": "「{w}」的最高級是什麼？", "a_an_q": "哪個形式是正確的？",
    "num_word": "{n} 用英語怎麼寫？", "word_num": "「{w}」是哪個數？", "ord_word": "{n} 用英語單字怎麼寫？",
    "ord_short": "「{w}」的縮寫是什麼？", "say_date": "日期 {d} 用英語怎麼說？", "say_price": "{n} 怎麼說？",
    "day_after": "{w} 的後一天是哪一天？", "month_after": "{w} 的下一個月是哪個月？", "month_n": "一年中的第 {n} 個月叫什麼？",
    "spell_right": "哪個單字拼字正確？", "to_passive": "這個句子的被動語態怎麼說？「{s}」",
    "report": "{n} 說：「{d}」", "report_q": "{n} 問：「{d}」", "report_cmd": "{n} 說：「{d}」",
    "near": "近處", "far": "遠處", "plural_w": "複數", "singular_w": "單數",
    # be, have got
    "be": "主詞是「{subj}」時用「{form}」：{s}（I → am，he/she/it → is，you/we/they → are）",
    "be_neg": "be 的否定：am not、isn’t、aren’t。{s}",
    "be_q": "疑問句中 be 放在主詞前面：{s}",
    "be_short": "用 be 作簡略回答：{s} 用 Yes 回答時，句末不用縮寫（Yes, I am）。",
    "have_got": "he、she、it 用 has got，其他用 have got：{s}",
    "have_got_neg": "否定：hasn’t got（he、she、it），其他用 haven’t got。{s}",
    "have_got_q": "have got 的疑問句：Has/Have 放在句首，got 留在主詞後面。{s}",
    # 複數
    "plural_s": "一般加 -s：{sg} → {pl}。",
    "plural_es": "以 s、x、ch、sh、o 結尾加 -es：{sg} → {pl}。",
    "plural_ies": "子音字母 + y：變 y 為 i 再加 -es。{sg} → {pl}。",
    "plural_ves": "一些以 -f 或 -fe 結尾的詞變為 -ves：{sg} → {pl}。",
    "plural_irr": "不規則複數，要記住：{sg} → {pl}。",
    "plural_same": "單複數同形：one {sg}，two {pl}。",
    # a / an
    "a_an_an": "以母音音素開頭的詞前用「an」：{s}。", "a_an_a": "以子音音素開頭的詞前用「a」：{s}。看讀音，不看字母。",
    # 所有格
    "poss_det": "「{who}」的所有格形容詞是「{form}」。",
    "gen_sg": "用 ’s 表示所屬：{s}。", "gen_pl": "以 -s 結尾的複數名詞只加撇號：{s}。", "gen_irr": "不以 -s 結尾的複數名詞加 ’s：{s}。",
    "demonstr": "{near}，{pl} → {form}。（this/that 用於單數，these/those 用於複數；this/these 指近處，that/those 指遠處）",
    # 現在簡單式
    "ps_3sg": "he、she、it：別忘了加 -s！{s}",
    "ps_base": "主詞是 {subj} 時，動詞不加 -s：{s}",
    "ps_spell": "{w} → {form}。以 s、x、ch、sh、o 結尾加 -es；子音字母 + y 變為 -ies。",
    "ps_neg": "現在簡單式的否定：doesn’t（he、she、it），其他用 don’t + 原形動詞。{s}",
    "ps_q": "現在簡單式的疑問句用 Does（he、she、it）或 Do + 原形動詞：{s}",
    "ps_short": "用 do/does 作簡略回答：{s}",
    "freq": "頻率副詞放在實義動詞前面：{s}",
    "freq_be": "和 be（am、is、are）連用時，頻率副詞放在 be 後面：{s}",
    # can
    "can_fact": "{s}", "can_form": "can 後面用原形動詞，不加 to，也不加 -s：{s}",
    "can_q": "can 的疑問句：can 放在句首，不用 do：{s}", "can_short": "用 can 作簡略回答：{s}",
    # 疑問詞
    "wh_what": "What = 什麼。{s}", "wh_where": "Where = 在哪裡。{s}", "wh_when": "When = 什麼時候。{s}", "wh_who": "Who = 誰。{s}",
    "wh_why": "Why = 為什麼。回答常用 Because 開頭。{s}", "wh_how": "How = 怎樣。{s}", "wh_how_old": "How old = 幾歲。{s}",
    "wh_how_many": "How many = 多少（可數）。{s}", "wh_how_much": "How much = 多少（不可數）、多少錢。{s}", "wh_whose": "Whose = 誰的。{s}",
    "wh_which": "Which = 哪一個（在幾個中選）。{s}", "wh_what_time": "What time = 幾點。{s}", "wh_how_often": "How often = 多久一次。{s}",
    "wh_how_long": "How long = 多長時間。{s}",
    # 介系詞
    "pt_at": "at 用於鐘點和具體時刻（at night、at the weekend）：{s}",
    "pt_on": "on 用於星期和日期：{s}", "pt_in": "in 用於月份、年份、季節和一天中的時段：{s}",
    "pp_place": "表示位置的正確單字是「{w}」。",
    # 現在進行式
    "prog": "現在進行式：am/is/are + -ing，表示正在進行的動作。{s}",
    "ing_spell": "{w} → {form}。以不發音的 e 結尾去 e，-ie 變為 -y，重讀閉音節雙寫末尾的子音字母。",
    "prog_q": "疑問句：am/is/are 放在主詞前面：{s}", "prog_neg": "否定：am not、isn’t、aren’t + -ing：{s}",
    "sop_now": "「{sig}」表示動作正在進行 → 用現在進行式。",
    "sop_hab": "「{sig}」表示習慣 → 用現在簡單式。",
    # 過去式
    "was_were": "be 的過去式：was（I、he、she、it），were（you、we、they）。{s}",
    "past_reg": "規則動詞：加 -ed（{w} → {form}）。{s}", "past_irr": "不規則動詞：{w} → {form}。{s}",
    "past_neg": "過去簡單式的否定：didn’t + 原形動詞。{s}", "past_q": "過去簡單式的疑問句：Did + 原形動詞。{s}",
    "past_prog": "過去進行式（was/were + -ing）表示當時正在進行的較長的動作：{s}",
    "when_while_when": "when 一般引出短暫、突然發生的動作：{s}",
    "when_while_while": "while 引出當時正在進行的較長的動作：{s}",
    # some / any, much / many
    "sa_pos": "肯定句用 some：{s}", "sa_neg": "否定句用 any：{s}", "sa_q": "疑問句用 any：{s}",
    "sa_offer": "提供或請求東西時用 some：{s}",
    "mm_count": "「{w}」是可數名詞 → many。", "mm_unc": "「{w}」是不可數名詞 → much。",
    "mm_lot": "肯定句中常用 a lot of：a lot of {w}。",
    "fl_count": "「{w}」是可數名詞 → (a) few。a few = 一些，few = 很少。", "fl_unc": "「{w}」是不可數名詞 → (a) little。a little = 一點，little = 很少。",
    # 比較級
    "comp_short": "短形容詞：加 -er。{w} → {form}。", "comp_y": "子音字母 + y：變 y 為 i 加 -er：{w} → {form}。",
    "comp_double": "重讀閉音節：雙寫末尾的子音字母：{w} → {form}。", "comp_e": "以 -e 結尾：只加 -r：{w} → {form}。",
    "comp_long": "長形容詞：more + 形容詞：{w} → {form}。", "comp_irr": "不規則：{w} → {form}。",
    "sup_short": "短形容詞：the …-est。{w} → {form}。", "sup_y": "子音字母 + y：變 y 為 i 加 -est：{w} → {form}。",
    "sup_double": "重讀閉音節：雙寫末尾的子音字母：{w} → {form}。", "sup_e": "以 -e 結尾：只加 -st：{w} → {form}。",
    "sup_long": "長形容詞：the most + 形容詞：{w} → {form}。", "sup_irr": "不規則：{w} → {form}。",
    "than": "比較時「比」用 than（不是 then）：{s}", "as_as": "「和……一樣」用 as … as：{s}",
    # 未來式
    "going_to": "going to 表示計劃：am/is/are going to + 原形動詞。{s}",
    "going_sign": "現在已經能看出要發生 → 用 going to。",
    "will_pred": "will 表示預測：{s}", "will_offer": "will 表示主動提出幫忙：{s}",
    "will_spont": "will 表示臨時做出的決定：{s}", "will_promise": "will 表示承諾：{s}", "will_fact": "will 表示未來的事實：{s}",
    "fut_arr": "現在進行式表示已經安排好的事：{s}",
    "fut_timetable": "現在簡單式表示時刻表和固定的安排：{s}",
    # 代名詞
    "obj_pron": "「{w}」的受格是「{form}」。", "poss_pron": "「{form}」單獨使用（後面不跟名詞）：It’s {det} {w} → It’s {form}。",
    "reflex": "反身代名詞：{form}。{s}",
    # 現在完成式
    "presperf": "現在完成式：have/has + 過去分詞（{w} → {form}）。{s}",
    "pp_irr": "不規則動詞：{w} – {p} – {form}。",
    "since": "since + 開始的時間點（從什麼時候起？）：since {w}。{s}", "for": "for + 一段時間（多長時間？）：for {w}。{s}",
    "adv_ever": "ever = 曾經（用於疑問句）：{s}", "adv_never": "never = 從未（否定）：{s}", "adv_already": "already = 已經：{s}",
    "adv_yet_q": "yet = 已經（用於疑問句，放在句末）：{s}", "adv_yet_neg": "not … yet = 還沒有：{s}", "adv_just": "just = 剛剛：{s}",
    "pop_past": "「{sig}」表示過去具體的時間 → 用過去簡單式。",
    "pop_perf": "「{sig}」是現在完成式的標誌詞。",
    "ppp": "現在完成進行式表示一直持續到現在的動作：have/has been + -ing（{form}）。",
    "pastperf": "過去完成式（had + 過去分詞）表示在過去某時之前已經發生的事：{s}",
    # 條件句
    "if1_if": "第一類條件句：if 子句用現在簡單式（不用 will）：{s}",
    "if1_main": "第一類條件句：主要子句用 will + 原形動詞：{s}",
    "if2_if": "第二類條件句：if 子句用過去簡單式：{s}", "if2_main": "第二類條件句：主要子句用 would + 原形動詞：{s}",
    "if3_if": "第三類條件句：if 子句用過去完成式（had + 過去分詞）：{s}",
    "if3_main": "第三類條件句：主要子句用 would have + 過去分詞：{s}",
    # 副詞
    "adv_ly": "副詞說明動作怎樣進行：{w} → {form}。", "adv_irr": "不規則副詞：{w} → {form}。",
    "aoa_link": "be、look、feel、taste、smell 等系動詞後面用形容詞：{s}",
    "aoa_verb": "副詞修飾動詞：{s}", "aoa_noun": "名詞前面用形容詞：{s}",
    # 關係子句
    "rel_person": "指人用 who：{s}", "rel_thing": "指物和動物用 which：{s}", "rel_whose": "whose = ……的（+ 名詞）：{s}",
    "rel_place": "指地點用 where：{s}",
    "contact_ok": "這裡關係代名詞作受詞，可以省略。{s}",
    "contact_no": "這裡關係代名詞作主詞，不能省略。{s}",
    # 助動詞
    "mod_mustnt": "mustn’t = 禁止（不許）：{s}", "mod_donthave": "don’t have to = 不必：{s}", "mod_must": "must = 必須：{s}",
    "mod_can_perm": "Can/May I …? = 我可以……嗎？{s}", "mod_neednt": "needn’t = 不需要：{s}",
    "mod_have_to": "have to/has to = 不得不（客觀需要）：{s}", "mod_could": "could = 能夠、會（can 的過去式）：{s}", "mod_had_to": "had to = 當時不得不：{s}",
    "mod_should": "should = 應該（建議）：{s}", "mod_shouldnt": "shouldn’t = 不應該：{s}",
    "mod_be_able": "未來式中 can 變為 will be able to：{s}", "mod_be_able_past": "表示過去成功做到某事：was/were able to。{s}",
    "mod_cant": "can’t = 不能：{s}", "mod_not_allowed": "not be allowed to = 不被允許：{s}", "mod_be_allowed": "將來「被允許」：will be allowed to。{s}",
    # 被動語態
    "pass_pres": "現在簡單式的被動語態：am/is/are + 過去分詞。{s}", "pass_past": "過去簡單式的被動語態：was/were + 過去分詞。{s}",
    "pass_fut": "未來簡單式的被動語態：will be + 過去分詞。{s}", "pass_prog": "現在進行式的被動語態：am/is/are being + 過去分詞。{s}",
    "pass_perf": "現在完成式的被動語態：has/have been + 過去分詞。{s}", "pass_mod": "含助動詞的被動語態：助動詞 + be + 過去分詞。{s}",
    "pass_pastprog": "過去進行式的被動語態：was/were being + 過去分詞。{s}", "pass_pastperf": "過去完成式的被動語態：had been + 過去分詞。{s}",
    "pass_rule": "受詞變為主詞，be 用原來的時態，再加過去分詞；動作的執行者用 by 引出：{s}",
    # 間接引述
    "rs_is_was": "時態後移：am/is → was。人稱代名詞也要變。{s}", "rs_pres_past": "現在簡單式 → 過去簡單式。{s}",
    "rs_can_could": "can → could。{s}", "rs_will_would": "will → would。{s}", "rs_perf_pastperf": "現在完成式 → 過去完成式。{s}",
    "rs_past_pastperf": "過去簡單式 → 過去完成式。{s}", "rs_prog": "現在進行式 → 過去進行式。{s}", "rs_must": "must → had to。{s}",
    "rs_q": "間接疑問句用陳述句語序（主詞在動詞前）；一般疑問句用 if 引導。{s}",
    "rs_cmd": "間接引述中的命令：told + 人 + to + 原形動詞；否定用 not to。{s}",
    # 動名詞 / 不定詞
    "gerund_verb": "「{w}」後面用 -ing 形式：{s}", "inf_verb": "「{w}」後面用 to + 原形動詞：{s}",
    "gerund_prep": "介系詞（這裡是「{w}」）後面用 -ing 形式：{s}",
    # 附加問句
    "tag_pos": "前肯定 → 後否定，用同一個助動詞：{s}",
    "tag_neg": "前否定 → 後肯定：{s}", "tag_special": "特殊情況：{s}",
    # 連接詞
    "link_reason": "because = 因為：{s}", "link_contrast": "but = 但是：{s}", "link_although": "although/even though = 雖然、即使（+ 句子）：{s}",
    "link_however": "However = 然而（放在句首，後面加逗號）：{s}", "link_despite": "despite = 儘管（+ 名詞或 -ing）：{s}",
    "link_result": "so = 所以：{s}", "link_or": "or = 或者：{s}", "link_therefore": "Therefore = 因此：{s}",
    "link_whereas": "whereas = 而（表示對比）：{s}", "link_so_that": "so that = 以便、為了：{s}", "link_then": "Then = 然後：{s}",
    "link_moreover": "Moreover = 此外：{s}", "link_unless": "unless = 除非、如果不：{s}",
    "word_order": "詞序：主詞 – 動詞 – 受詞 – 地點 – 時間：{s}",
    # 冠詞
    "art_general": "泛指時不用冠詞：{s}", "art_general_pl": "泛指複數名詞，不用冠詞：{s}",
    "art_unique": "獨一無二的事物前用 the：{s}", "art_sport": "球類運動前不用冠詞：{s}",
    "art_instrument": "樂器前用 the：{s}", "art_institution": "go to school、be in hospital 不用冠詞：{s}",
    "art_specific": "特指已知的事物用 the：{s}", "art_job": "職業前用 a/an：{s}", "art_meal": "三餐前不用冠詞：{s}",
    "art_river": "河流前用 the：{s}", "art_country": "大多數國家名前不用冠詞：{s}", "art_country_the": "含 States、Kingdom、Republic 的國家名前用 the：{s}",
    # 數字、日期、時間、錢
    "num": "{n} = {w}", "ord": "{n} = {w}。特殊的：first、second、third、fifth、ninth、twelfth。",
    "date": "日期用序數詞說：{s}", "days_list": "星期：Monday、Tuesday、Wednesday、Thursday、Friday、Saturday、Sunday。",
    "months_list": "月份：January、February、March、April、May、June、July、August、September、October、November、December。",
    "cap_days": "英語中星期和月份的首字母要大寫：{w}。",
    "time_oclock": "整點：… o’clock。", "time_half": "注意：half past three = 三點半（3:30）。",
    "time_qtr": "quarter past = 過一刻，quarter to = 差一刻。", "time_5": "半點以前用 … past；半點以後用 … to。",
    "price": "價格：{s}",
    # 字彙
    "v_to_en": "「{w}」用英語怎麼說？", "v_to_l1": "「{w}」是什麼意思？", "v_means": "{w} = {tr}",
    "v_odd": "哪個單字不屬於這一組？", "v_odd_e": "「{w}」屬於「{g}」，其他屬於「{g2}」。",
    "v_group": "「{w}」屬於哪個話題？", "v_group_e": "{w} = {tr}（話題：{g}）",
    "v_spell": "「{tr}」的英語單字怎麼拼字？", "v_spell_e": "正確的拼字是「{w}」（{tr}）。",
    # 閱讀、對話、情景
    "read": "閱讀短文，回答問題：", "rd_e": "短文中說：「{s}」", "rd_true": "只有這個句子符合短文內容。",
    "rd_text": "答案在短文中。",
    "dia": "哪個回答合適？", "dia_e": "對「{a}」的回答是：「{b}」",
    "sit_q": "{s}你怎麼說？", "sit_e": "正確的說法是：「{s}」{why}",
    "sit_cola": "你在咖啡館，想要一杯可樂。", "sit_late": "你上課遲到了。",
    "sit_way_station": "你向一位女士問去火車站的路。", "sit_price": "你想知道一件東西多少錢。",
    "sit_name": "你想知道新同學叫什麼名字。", "sit_repeat": "你沒聽懂，請對方再說一遍。",
    "sit_spell": "你想知道一個單字怎麼拼字。", "sit_help": "你需要幫助，請別人幫忙。",
    "sit_birthday": "今天是你朋友的生日。", "sit_toilet": "你在找洗手間。",
    "sit_open_window": "天很熱。你問能不能開窗。", "sit_understand": "你聽不懂一個問題。",
    "sit_meet": "你認識了一個新朋友，向他問好。", "sit_thanks": "你非常感謝對方。",
    "sit_weather": "你問今天天氣怎麼樣。", "sit_hungry": "你說你餓了。", "sit_cold_room": "你說你覺得冷。",
    "sit_age": "你說你十三歲。", "sit_like_better": "你說比起咖啡你更喜歡茶。",
    "sit_look_forward": "你寫信說盼望見到你的筆友。", "sit_borrow": "你想借朋友的腳踏車。",
    "sit_since_years": "你說你在這裡住了三年。", "sit_become": "你說你想當一名獸醫。",
    "sit_get_present": "你說你生日時收到了一輛腳踏車。", "sit_mobile": "你想借用一下朋友的手機。",
    "sit_ticket": "你買一張去倫敦的單程票。", "sit_menu": "在餐廳，你們想看菜單。",
    "sit_cheaper": "在商店裡東西太貴了。你問有沒有便宜一點的。", "sit_ill": "你說你身體不舒服。",
    "sit_agree": "你說你同意。", "sit_opinion": "你說你認為這個主意很棒。",
    "sit_wait": "你禮貌地請別人稍等一下。",
    "why_cola": "加上 please 更禮貌。", "why_name": "問名字用 What’s your name?，不能按中文逐字翻譯。",
    "why_price": "問價格：How much is …?「How much costs …」的語序是錯的。",
    "why_weather": "要說 What’s the weather like?（不用 How … like）。", "why_hungry": "英語說 I’m hungry（hungry 是形容詞，前面用 be）。",
    "why_cold_room": "英語說 I’m cold（用 be，不用 have）。", "why_age": "年齡用 be 表達：I’m thirteen (years old)。",
    "why_like_better": "prefer … to … = 比起……更喜歡……。", "why_look_forward": "look forward to 後面用 -ing 形式。",
    "why_borrow": "borrow = 借入（向別人借），lend = 借出（借給別人）。", "why_since_years": "表示一段時間用 for，和現在完成式連用。",
    "why_become": "職業前要加 a/an：become a vet。", "why_get_present": "「收到禮物」是 I got a present。",
    "why_mobile": "手機是 mobile (phone)。", "why_menu": "餐廳的菜單是 the menu。",
    "why_agree": "agree 是動詞：I agree（前面不加 am）。", "why_opinion": "「在我看來」是 in my opinion。",
    "why_ill": "要說 I don’t feel well（不加 me）。", "why_thanks": "Thank you very much 是常用的說法。",
    "why_meet": "meet = 遇見、認識，meat = 肉。", "why_understand": "否定用 don’t：I don’t understand。",
    "v_colour_q": "這是什麼顏色？", "v_what_is": "用英語怎麼說？", "v_weather_q": "天氣怎麼樣？", "v_pic_label": "圖片",
}

T.update({
    "phrasal_q": "用片語動詞填空（{de}）：", "phrasal": "{w} = {de}。介副詞會改變動詞的意思：{s}",
    "wf_noun": "和「{w}」對應的名詞是哪個？", "wf_adj": "和「{w}」對應的形容詞是哪個？", "wf_opp": "「{w}」的反義詞是什麼？",
    "wf_person": "和「{w}」對應的表示人的名詞是哪個？",
    "wf_e_noun": "{w} → {form}。名詞常用 -tion、-ment、-ness、-ity、-dom、-ship、-hood 構成。",
    "wf_e_adj": "{w} → {form}。形容詞常用 -ful、-ous、-able、-al、-y 構成。",
    "wf_e_opp": "{w} → {form}。反義詞常用 un-、in-、im-、il-、ir-、dis-、mis- 構成；用哪個字首要記住。",
    "wf_e_person": "{w} → {form}。表示人的名詞常用 -er、-or、-ist、-ian 構成。",
    "part_q": "哪個用分詞的句子意思相同？「{s}」",
    "part_pres": "主動意義（who is … / who …）：用現在分詞（-ing）：{s}",
    "part_past": "被動意義（which was … / which are …）：用過去分詞：{s}",
    "part_adv": "兩部分主詞相同時，子句可以變為 -ing 形式（否定：Not + -ing）：{s}",
    "part_adv_perf": "先發生的動作（after he had …）：Having + 過去分詞：{s}",
    "coll": "慣用搭配，要整體記憶：{s}",
    "wish_now": "對現在的願望：I wish + 過去簡單式（be 常用 were）：{s}",
    "wish_past": "對過去的遺憾：I wish + 過去完成式（had + 過去分詞）：{s}",
    "wish_would": "對別人行為的不滿：I wish + would + 原形動詞：{s}",
    "report_time": "間接引述：{d}",
    "rs_time": "間接引述中，時間和地點的說法常常要變：{w} → {form}。",
    "formal_q": "正式的書信或電子郵件中用哪個說法合適？",
    "formal_greet": "不知道對方姓名時正式的稱呼：{s}",
    "formal_close_ff": "用「Dear Sir or Madam」開頭時，用「Yours faithfully」結尾：{s}",
    "formal_close_s": "用「Dear Mr/Ms …」（有姓名）開頭時，用「Yours sincerely」結尾：{s}",
    "formal_purpose": "禮貌、完整地說明寫信的目的：{s}",
    "formal_end": "常用的正式結束語：{s}",
    "formal_request": "用 would/could 禮貌地請求，而不是命令：{s}",
    "formal_decline": "用「I am afraid …」禮貌地拒絕，不用縮寫：{s}",
    "formal_thanks": "正式地感謝對方的來信：{s}",
    "formal_complain": "客觀地投訴，不用不禮貌的詞：{s}",
    "formal_attach": "正式地說明附件：{s}",
    "formal_apology": "用「apologise」正式道歉：{s}",
    "formal_offer": "正式地表示願意回答問題：{s}",
    "err_since_for": "表示「……多長時間了」用 for + 一段時間，和現在完成式連用（不用現在簡單式）；since + 開始的時間點：{s}",
    "err_look_forward": "look forward to + -ing（這裡 to 是介系詞）：{s}",
    "err_good_at": "「擅長」= good at：{s}", "err_past": "有 yesterday 時用過去簡單式；did 後面用原形動詞：{s}",
    "err_ps_neg": "he/she/it：doesn’t + 原形動詞（不加 -s）：{s}", "err_there_are": "「有（存在）」= there is/there are，不用 have；people 是複數：{s}",
    "err_interested": "「對……感興趣」= interested in（interesting = 有趣的）：{s}", "err_discuss": "discuss 後面直接跟受詞，不加 about：{s}",
    "err_age": "年齡用 be：I’m 15 (years old)，不說「I have 15 years」：{s}", "err_if1": "if 子句中不用 will：{s}",
    "err_word_order": "詞序：主詞 – 動詞 – 受詞/地點 – 方式 – 時間；不要把動詞和受詞分開：{s}",
    "err_explain": "explain something to somebody（不說「explain me」）：{s}",
    "err_than": "比較時「比」用 than（不用 as 或 then）：{s}", "err_news": "news 在英語中是單數：{s}",
    "err_information": "information 是不可數名詞，沒有複數，也不加 a：{s}", "err_advice": "advice 是不可數名詞；「一條建議」= a piece of advice：{s}",
    "err_used_to": "be used to + -ing = 習慣於：{s}", "err_everybody": "everybody 後面的動詞用單數：{s}",
    "err_agree": "agree 是動詞，前面不加 am：I agree with you：{s}", "err_make_let": "make/let + 人 + 原形動詞，不加 to：{s}",
    "err_want_you": "want + 人 + to + 原形動詞（不說「want that」）：{s}", "err_afraid": "「害怕」= be afraid of：{s}",
    "err_depend": "「取決於」= depend on（不用 from）：{s}", "err_enjoy": "enjoy 後面要有受詞；「玩得開心」= enjoy yourself：{s}",
    "err_any": "英語中不用雙重否定：don’t … any：{s}", "err_lend": "lend = 借出，borrow = 借入：{s}",
    "err_people": "people 是複數：people are：{s}", "err_job": "職業前要加 a/an：{s}",
    "err_since_when": "「多長時間了？」= How long have you …?（現在完成式）：{s}",
    "err_listen": "listen to（聽某人/某物）：{s}", "err_wait": "wait for（等某人）：{s}",
    "err_say_tell": "tell + 人；say 後面不直接跟人：{s}", "err_adj_plural": "英語的形容詞沒有複數形式：{s}",
    "err_adj_place": "形容詞放在名詞前面：{s}", "err_ago": "「……以前」= … ago，和過去簡單式連用：{s}",
    "err_hair": "hair（頭髮）通常是不可數名詞：{s}", "err_furniture": "furniture（家具）是不可數名詞：{s}",
    "err_homework": "homework（作業）是不可數名詞：{s}", "err_married": "「和……結婚」= married to：{s}",
    "err_arrive": "arrive at（較小的地點）/ arrive in（城市、國家）：{s}", "err_possessive": "說身體部位時，英語要用所有格：{s}",
    "mperf_must": "must have + 過去分詞 = 一定……了（對過去有把握的推測）：{s}",
    "mperf_cant": "can’t have + 過去分詞 = 不可能……了：{s}",
    "mperf_might": "might/may have + 過去分詞 = 也許……了：{s}",
    "mperf_should": "should have + 過去分詞 = 本應該……（責備、遺憾）：{s}",
    "mperf_shouldnt": "shouldn’t have + 過去分詞 = 本不應該……：{s}",
    "mperf_could": "could have + 過去分詞 = 本來可以……（沒有實現）：{s}",
    "num_sum": "用英語計算：", "num_sum_e": "{s}：英語說 {w}",
    "err_when_as": "過去的「當……時」= when：{s}",
    "err_make_do": "「做作業 / 犯錯誤」= do homework / make a mistake：{s}",
    # 臺灣學生常見的錯誤
    "err_although_but": "although 和 but 不能在同一個句子裡連用，二者選一：{s}",
    "err_because_so": "because 和 so 不能在同一個句子裡連用，二者選一：{s}",
    "err_open_light": "「開燈/開電視」= turn on the light / the TV（不用 open）：{s}",
    "err_very_like": "「非常喜歡」= like … very much 或 really like（不說 very like）：{s}",
    "err_see_book": "「看書」= read a book，「看電視」= watch TV（不用 see）：{s}",
    "err_play_ball": "「踢足球/打籃球」都用 play，球類前不加 the：{s}",
    "err_he_she": "說女性用 she，說男性用 he，不要混用：{s}",
    "err_take_medicine": "「吃藥」= take medicine（不說 eat medicine）：{s}",
})

T.update({
    "adv_choose": "哪個句子是正確的？",
    "rv_q": "用合適的引述動詞轉述：{d}",
    "pr_q": "用表示「據說、認為」的動詞改為被動語態：{d}",
    "inv": "否定或限制意義的詞放在句首（never、rarely、little、at no time、under no circumstances 等）時，句子要部分倒裝，像疑問句一樣（助動詞在主詞前）：{s}",
    "inv_only": "Only then / Only when / Only by / Not until 放在句首時，主要子句用疑問句語序：{s}",
    "inv_notonly": "Not only 放在句首：助動詞在主詞前，後接 but … also：{s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + 過去完成式，部分倒裝（一……就……）：{s}",
    "inv_so": "So + 形容詞放在句首：動詞在主詞前，後接 that：{s}",
    "inv_cond": "省略 if 的正式條件句：Had、Should 或 Were 放在句首：{s}",
    "cleft_it": "強調句 It is/was … that/who：被強調的部分放在 It is/was 後面：{s}",
    "cleft_what": "What/All 引導的強調結構 + is/was：我需要的是…… = What I need is …：{s}",
    "mixed_pn": "混合條件句：條件是過去（if + 過去完成式），結果是現在（would + 原形動詞）：{s}",
    "mixed_np": "混合條件句：條件是現在一直的情況（if + 過去簡單式），結果是過去（would have + 過去分詞）：{s}",
    "unreal_time": "It’s (high/about) time + 主詞 + 過去簡單式 = 該……了：{s}",
    "unreal_rather": "I’d rather + 另一個人 + 過去簡單式 = 我寧願你……：{s}",
    "unreal_rather_self": "說自己時：I’d rather + 原形動詞（不加 to）：{s}",
    "unreal_better": "had better（’d better）+ 原形動詞，不加 to = 最好……：{s}",
    "unreal_asif": "as if / as though + 過去簡單式（與現在相反）或過去完成式（與過去相反），表示不是事實：{s}",
    "unreal_suppose": "Suppose / Imagine + 過去簡單式表示假設的情況，後面用 would：{s}",
    "fperf": "未來完成式（will have + 過去分詞）：動作在將來某時之前完成，常和 by 連用：{s}",
    "fprog": "未來進行式（will be + -ing）：動作在將來某個時刻正在進行：{s}",
    "rv_ing": "deny、admit、suggest + -ing 形式：{s}",
    "rv_to": "offer、refuse、promise、agree、threaten + to + 原形動詞：{s}",
    "rv_obj": "advise、ask、tell、warn、order、remind、beg、allow、encourage + 人 + (not) to + 原形動詞：{s}",
    "rv_prep": "動詞 + 介系詞（apologise for、accuse of、congratulate on、insist on、dream of）+ -ing 形式：{s}",
    "rv_that": "complain、claim + that + 時態後移（過去簡單式 → 過去完成式）：{s}",
    "pr_inf": "引述動詞的被動語態：主詞 + is said/believed/expected + to + 原形動詞（同時或將來）：{s}",
    "pr_perf": "事情發生在前時用 to have + 過去分詞（被動：to have been + 過去分詞）：{s}",
    "pr_prog": "正在進行的動作：to be + -ing：{s}",
    "pr_it": "非人稱結構：It is said/thought/known that …（據說……）：{s}",
    "dc_contrast": "對比：however、on the other hand、whereas：{s}",
    "dc_add": "遞進：furthermore、moreover、in addition、what is more：{s}",
    "dc_result": "結果：as a result、therefore、so：{s}",
    "dc_cause": "原因：because、since + 句子；because of、due to + 名詞：{s}",
    "dc_concession": "讓步：although、even though + 句子；despite、in spite of + 名詞；nevertheless 放在句首：{s}",
    "dc_example": "舉例：for example、for instance、such as：{s}",
    "dc_conclusion": "總結：in conclusion、all things considered、to sum up：{s}",
    "dc_purpose": "目的：so that + 句子，in order to + 原形動詞：{s}",
    "dc_condition": "條件：unless（= if not）、provided that：{s}",
})

THEME = {"colours": "顏色", "school": "文具", "animals": "動物", "family": "家庭", "body": "身體", "food": "食物和飲料",
         "clothes": "衣服", "weather": "天氣", "seasons": "季節", "house": "家居", "free_time": "業餘活動和運動",
         "town": "城市", "transport": "交通工具", "jobs": "職業", "feelings": "情緒", "subjects": "科目",
         "routine": "日常活動", "holidays": "假期和旅行", "media": "媒體和科技", "environment": "環境",
         "health": "健康", "shopping": "購物", "verbs_basic": "動作", "adjectives": "形容詞",
         "work": "工作", "society": "社會和政治", "technology": "科學和技術",
         "global": "全球化和移民", "economy": "經濟和金融"}

TW = {
    # work
    "job application": "求職申請", "interview": "面試", "CV": "簡歷", "salary": "工資（月薪、年薪）", "experience": "經驗",
    "colleague": "同事", "boss": "老闆", "employee": "僱員", "part-time job": "兼職", "full-time job": "全職工作",
    "skills": "技能", "career": "職業生涯", "work experience": "實習", "training": "培訓", "company": "公司",
    "office": "辦公室", "apply": "申請", "earn": "掙（錢）", "unemployed": "失業的", "qualifications": "學歷、資格",
    # society
    "government": "政府", "election": "選舉", "vote": "投票", "law": "法律", "rights": "權利", "poverty": "貧困",
    "equality": "平等", "democracy": "民主", "citizen": "公民", "volunteer": "志願者", "charity": "慈善機構",
    "community": "社群", "protest": "抗議", "opinion": "觀點", "discrimination": "歧視", "tolerance": "寬容",
    "freedom of speech": "言論自由", "politician": "政治家",
    # technology
    "invention": "發明", "research": "研究", "scientist": "科學家", "artificial intelligence": "人工智慧", "robot": "機器人",
    "data": "資料", "privacy": "隱私", "device": "裝置", "experiment": "實驗", "discovery": "發現", "software": "軟體",
    "network": "網路", "cyberbullying": "網路欺凌", "fake news": "假新聞", "online banking": "網上銀行", "screen time": "螢幕使用時間",
    "virtual reality": "虛擬現實", "update": "更新",
    # colours
    "red": "紅色", "blue": "藍色", "green": "綠色", "yellow": "黃色", "orange": "橙色", "purple": "紫色", "pink": "粉色",
    "brown": "棕色", "black": "黑色", "white": "白色", "grey": "灰色",
    # school
    "pen": "鋼筆", "pencil": "鉛筆", "rubber": "橡皮擦", "ruler": "尺子", "book": "書", "exercise book": "練習本", "schoolbag": "書包",
    "pencil case": "鉛筆盒", "desk": "書桌", "chair": "椅子", "board": "黑板", "scissors": "剪刀", "glue": "膠水",
    "sharpener": "卷筆刀", "classroom": "教室", "teacher": "老師", "timetable": "課程表", "felt tip": "彩色筆", "calculator": "計算器",
    "dictionary": "詞典",
    # animals
    "dog": "狗", "cat": "貓", "horse": "馬", "cow": "奶牛", "pig": "豬", "sheep": "羊", "mouse": "老鼠", "rabbit": "兔子",
    "bird": "鳥", "fish": "魚", "duck": "鴨子", "frog": "青蛙", "lion": "獅子", "tiger": "老虎", "elephant": "大象",
    "monkey": "猴子", "giraffe": "長頸鹿", "snake": "蛇", "bear": "熊", "guinea pig": "豚鼠", "hamster": "倉鼠",
    "chicken": "雞", "bee": "蜜蜂", "butterfly": "蝴蝶", "squirrel": "松鼠", "owl": "貓頭鷹",
    # family
    "mother": "媽媽", "father": "爸爸", "sister": "姐姐、妹妹", "brother": "哥哥、弟弟", "grandmother": "奶奶、外婆",
    "grandfather": "爺爺、外公", "aunt": "阿姨、姑姑", "uncle": "叔叔、舅舅", "cousin": "堂（表）兄弟姐妹", "parents": "父母",
    "son": "兒子", "daughter": "女兒", "baby": "嬰兒", "grandparents": "祖父母", "twins": "雙胞胎",
    # body
    "head": "頭", "hair": "頭髮", "eye": "眼睛", "ear": "耳朵", "nose": "鼻子", "mouth": "嘴", "tooth": "牙齒", "arm": "胳膊",
    "hand": "手", "finger": "手指", "leg": "腿", "foot": "腳", "knee": "膝蓋", "back": "後背", "stomach": "肚子",
    "neck": "脖子", "shoulder": "肩膀", "face": "臉", "toe": "腳趾",
    # food
    "bread": "麵包", "butter": "黃油", "cheese": "乳酪", "milk": "牛奶", "water": "水", "juice": "果汁", "apple": "蘋果",
    "banana": "香蕉", "orange juice": "橙汁", "egg": "雞蛋", "potato": "馬鈴薯", "carrot": "胡蘿蔔", "tomato": "番茄",
    "rice": "米飯", "cake": "蛋糕", "chocolate": "巧克力", "ice cream": "冰淇淋", "sandwich": "三明治", "soup": "湯",
    "tea": "茶", "sausage": "香腸", "salad": "沙拉", "strawberry": "草莓", "honey": "蜂蜜", "jam": "果醬", "pasta": "義大利麵",
    "biscuit": "餅乾", "pear": "梨", "grapes": "葡萄", "onion": "洋蔥", "meat": "肉", "sweets": "糖果",
    # clothes
    "T-shirt": "T恤", "jumper": "毛衣", "trousers": "褲子", "jeans": "牛仔褲", "skirt": "短裙", "dress": "連衣裙",
    "shoes": "鞋", "socks": "襪子", "jacket": "夾克", "coat": "外套、大衣", "hat": "帽子", "cap": "鴨舌帽", "scarf": "圍巾",
    "gloves": "手套", "boots": "靴子", "shorts": "短褲", "shirt": "襯衫", "pyjamas": "睡衣", "trainers": "運動鞋", "swimsuit": "泳衣",
    # weather
    "sunny": "晴朗的", "rainy": "下雨的", "snowy": "下雪的", "windy": "颳風的", "cloudy": "多雲的", "foggy": "有霧的",
    "stormy": "有暴風雨的", "hot": "熱的", "cold": "冷的", "warm": "溫暖的", "rain": "雨", "snow": "雪", "wind": "風",
    "cloud": "雲", "thunderstorm": "雷雨", "rainbow": "彩虹",
    "spring": "春天", "summer": "夏天", "autumn": "秋天", "winter": "冬天",
    # house
    "kitchen": "廚房", "bathroom": "浴室", "bedroom": "臥室", "living room": "客廳", "garden": "花園", "hall": "門廳",
    "stairs": "樓梯", "window": "窗戶", "door": "門", "wall": "牆", "floor": "地板", "roof": "屋頂", "garage": "車庫",
    "bed": "床", "sofa": "沙發", "table": "桌子", "cupboard": "櫥櫃", "wardrobe": "衣櫃", "shelf": "架子", "lamp": "檯燈",
    "fridge": "冰箱", "cooker": "爐灶", "shower": "淋浴", "bath": "浴缸", "armchair": "扶手椅", "carpet": "地毯",
    # free time
    "football": "足球", "tennis": "網球", "swimming": "游泳", "riding": "騎馬", "reading": "閱讀", "dancing": "跳舞",
    "painting": "畫畫", "cycling": "騎腳踏車", "skating": "滑冰", "chess": "國際象棋", "guitar": "吉他", "piano": "鋼琴",
    "drums": "鼓", "basketball": "籃球", "hockey": "曲棍球", "volleyball": "排球", "judo": "柔道", "climbing": "攀巖",
    "gymnastics": "體操", "skiing": "滑雪",
    # town
    "station": "火車站", "bus stop": "公車站", "supermarket": "超市", "baker’s": "麵包店", "library": "圖書館",
    "museum": "博物館", "hospital": "醫院", "police station": "派出所", "post office": "郵局", "cinema": "電影院",
    "park": "公園", "church": "教堂", "swimming pool": "游泳池", "café": "咖啡館", "bank": "銀行", "sports centre": "體育中心",
    "shopping centre": "購物中心", "bridge": "橋", "street": "街道", "zoo": "動物園", "town hall": "市政廳", "chemist’s": "藥店",
    # transport
    "car": "小汽車", "bus": "公車", "train": "火車", "bike": "腳踏車", "plane": "飛機", "ship": "輪船", "underground": "捷運",
    "taxi": "計程車", "tram": "有軌電車", "motorbike": "摩托車", "lorry": "卡車", "boat": "小船", "helicopter": "直升機",
    "scooter": "滑板車",
    # jobs
    "doctor": "醫生", "nurse": "護士", "police officer": "警察", "firefighter": "消防員", "vet": "獸醫", "farmer": "農民",
    "cook": "廚師", "baker": "麵包師", "shop assistant": "售貨員", "pilot": "飛行員", "bus driver": "公車司機",
    "mechanic": "機修工", "hairdresser": "理髮師", "waiter": "服務員", "engineer": "工程師", "artist": "藝術家",
    "journalist": "記者", "dentist": "牙醫", "lawyer": "律師",
    # feelings
    "happy": "高興的", "sad": "難過的", "angry": "生氣的", "tired": "累的", "hungry": "餓的", "thirsty": "渴的",
    "bored": "無聊的", "excited": "興奮的", "scared": "害怕的", "nervous": "緊張的", "proud": "驕傲的", "surprised": "驚訝的",
    "worried": "擔心的", "lonely": "孤獨的",
    # subjects
    "maths": "數學", "English": "英語", "German": "德語", "art": "美術", "music": "音樂", "PE": "體育", "history": "歷史",
    "geography": "地理", "biology": "生物", "chemistry": "化學", "physics": "物理", "French": "法語", "RE": "宗教課",
    "drama": "戲劇", "computing": "資訊科技",
    # routine
    "get up": "起床", "get dressed": "穿衣服", "have breakfast": "吃早飯", "go to school": "去上學", "have lunch": "吃午飯",
    "do homework": "做作業", "watch TV": "看電視", "go to bed": "上床睡覺", "brush your teeth": "刷牙", "have a shower": "洗淋浴",
    "tidy your room": "整理房間", "feed the cat": "喂貓", "walk the dog": "遛狗", "make your bed": "鋪床", "have dinner": "吃晚飯",
    # holidays
    "beach": "海灘", "sea": "大海", "mountain": "山", "river": "河", "lake": "湖", "forest": "森林", "island": "島",
    "tent": "帳篷", "suitcase": "行李箱", "passport": "護照", "ticket": "票", "map": "地圖", "hotel": "飯店", "campsite": "露營地",
    "sightseeing": "觀光", "souvenir": "紀念品", "sunglasses": "太陽鏡", "postcard": "明信片",
    # media
    "smartphone": "智慧手機", "laptop": "膝上型電腦", "screen": "螢幕", "keyboard": "鍵盤", "app": "應用程式", "website": "網站",
    "password": "密碼", "message": "訊息", "download": "下載", "charger": "充電器", "headphones": "耳機",
    "social media": "社交媒體", "selfie": "自拍", "printer": "印表機", "search engine": "搜尋引擎", "battery": "電池",
    # environment
    "pollution": "汙染", "rubbish": "垃圾", "recycling": "回收利用", "climate change": "氣候變化", "energy": "能源",
    "waste": "浪費", "plastic": "塑膠", "solar power": "太陽能", "flood": "洪水", "drought": "乾旱", "environment": "環境",
    "protect": "保護", "wind farm": "風力發電場", "greenhouse gas": "溫室氣體", "deforestation": "濫伐森林",
    "endangered species": "瀕危物種", "public transport": "公共交通", "renewable energy": "可再生能源",
    # health
    "headache": "頭痛", "a cold": "感冒", "fever": "發燒", "cough": "咳嗽", "sore throat": "嗓子疼", "medicine": "藥",
    "appointment": "預約", "injury": "受傷", "stomach ache": "肚子疼", "plaster": "創可貼", "temperature": "體溫",
    "toothache": "牙疼", "healthy": "健康的", "ill": "生病的",
    # shopping
    "price": "價格", "cheap": "便宜的", "expensive": "貴的", "receipt": "收據", "size": "尺碼", "try on": "試穿",
    "change": "零錢", "sale": "打折促銷", "cash": "現金", "credit card": "信用卡", "customer": "顧客", "changing room": "試衣間",
    "discount": "折扣", "pay": "付錢", "queue": "排隊",
    # verbs
    "run": "跑", "jump": "跳", "swim": "游泳", "sing": "唱歌", "dance": "跳舞", "read": "讀", "write": "寫", "draw": "畫",
    "eat": "吃", "drink": "喝", "sleep": "睡覺", "play": "玩", "listen": "聽", "speak": "說", "open": "開啟", "close": "關上",
    "help": "幫助", "buy": "買", "ride": "騎", "climb": "爬",
    # adjectives
    "big": "大的", "small": "小的", "old": "老的、舊的", "new": "新的", "young": "年輕的", "long": "長的", "short": "短的",
    "fast": "快的", "slow": "慢的", "easy": "容易的", "difficult": "難的", "loud": "大聲的", "quiet": "安靜的",
    "clean": "乾淨的", "dirty": "髒的", "full": "滿的", "empty": "空的", "heavy": "重的", "light": "輕的", "strong": "強壯的",
    "weak": "弱的", "friendly": "友好的", "funny": "有趣的",
    # icons
    "flower": "花", "ball": "球", "cup": "杯子", "star": "星星", "moon": "月亮", "umbrella": "雨傘", "tree": "樹",
    "house": "房子", "heart": "心", "button": "紐扣",
    # global
    "globalisation": "全球化", "migration": "遷移", "refugee": "難民", "immigrant": "移民（移入者）", "asylum": "避難",
    "border": "邊境", "citizenship": "公民身份", "human rights": "人權", "developing country": "發展臺灣家",
    "inequality": "不平等", "free trade": "自由貿易", "multinational company": "跨國公司", "cultural diversity": "文化多樣性",
    "identity": "身份認同", "integration": "融入", "prejudice": "偏見", "minority": "少數群體", "emigrate": "移居國外",
    "native speaker": "以該語言為母語的人", "heritage": "遺產",
    # economy
    "economy": "經濟", "inflation": "通貨膨脹", "unemployment": "失業", "tax": "稅", "income": "收入", "profit": "利潤",
    "debt": "債務", "loan": "貸款", "interest rate": "利率", "budget": "預算", "consumer": "消費者",
    "supply and demand": "供求", "market": "市場", "investment": "投資", "shareholder": "股東", "recession": "經濟衰退",
    "wage": "工資（按小時或周計）", "economic growth": "經濟增長", "industry": "工業", "bankruptcy": "破產",
}

# 易混淆字：(中文, 正確的英語, 容易混淆的英語, 那個英語的意思)
FALSE_FRIENDS = [
    ("借入（向別人借）", "borrow", "lend", "借出（借給別人）"), ("看（電視、比賽）", "watch", "see", "看見"),
    ("說（某種語言）", "speak", "tell", "告訴"), ("聽見", "hear", "listen", "聽（注意地聽）"),
    ("帶來", "bring", "take", "帶走"), ("贏（比賽）", "win", "beat", "打敗（某人）"),
    ("丟失", "lose", "loose", "寬鬆的"), ("安靜的", "quiet", "quite", "相當"),
    ("甜點", "dessert", "desert", "沙漠"), ("建議（名詞）", "advice", "advise", "建議（動詞）"),
    ("影響（動詞）", "affect", "effect", "效果、影響（名詞）"), ("原則", "principle", "principal", "校長"),
    ("文具", "stationery", "stationary", "靜止的"), ("穿過", "through", "though", "雖然"),
    ("經過（過去式）", "passed", "past", "過去"), ("相信（動詞）", "believe", "belief", "信念（名詞）"),
    ("花費（時間）", "spend", "cost", "花費（錢，主詞是物）"), ("睡著", "fall asleep", "sleep", "睡覺"),
    ("到達（城市）", "arrive in", "reach", "到達（後面直接跟地點）"), ("服裝", "clothes", "cloths", "布料"),
    ("合適（尺碼）", "fit", "suit", "相配（顏色、款式）"), ("鑰匙", "key", "keyboard", "鍵盤"),
    ("藥店", "chemist’s", "chemistry", "化學"), ("餐廳", "restaurant", "canteen", "食堂"),
    ("畢業", "graduate", "grade", "年級、成績"), ("旅行（名詞）", "trip", "trap", "陷阱"),
    ("經驗、經歷", "experience", "experiment", "實驗"), ("發明", "invent", "discover", "發現（本來就有的東西）"),
    ("地址", "address", "dress", "連衣裙"), ("交通（車輛往來）", "traffic", "transport", "運輸"),
    ("廚房", "kitchen", "chicken", "雞"), ("三十", "thirty", "thirteen", "十三"),
    ("衣服（總稱）", "clothing", "cloth", "布"), ("合適的、恰當的", "proper", "property", "財產"),
    ("提高", "raise", "rise", "上升（不及物）"), ("躺", "lie", "lay", "放置"),
]

# 片語動詞：中文意思
PHRASAL_L1 = {
    "look after": "照顧", "give up": "放棄、戒掉", "find out": "查明、發現", "put on": "穿上", "take off": "脫下",
    "turn on": "開啟（電器）", "turn off": "關掉（電器）", "look up": "查（詞典）", "get on with": "與……相處",
    "run out of": "用完", "come across": "偶然遇到", "set off": "出發", "pick up": "接（某人）",
    "look forward to": "盼望", "grow up": "長大", "break down": "出故障", "fill in": "填寫", "go on": "繼續",
    "wake up": "醒來", "get up": "起床", "sit down": "坐下", "call back": "回電話", "throw away": "扔掉",
    "put off": "推遲", "carry on": "繼續", "show off": "炫耀", "make up": "編造", "check in": "辦理入住、登機手續",
    "turn down": "調低（音量）", "look for": "尋找",
}

# 臺灣學生常見的錯誤：(正確的句子, [錯誤的句子], 解析的鍵)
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
       ("Although it was raining, we went out.", ["Although it was raining, but we went out.", "Although it was raining, so we went out.", "Although it raining, we went out."], "although_but"),
       ("Because I was tired, I went to bed.", ["Because I was tired, so I went to bed.", "Because I was tired, but I went to bed.", "Because tired, I went to bed."], "because_so"),
       ("Please turn on the light.", ["Please open the light.", "Please open on the light.", "Please turn open the light."], "open_light"),
       ("I like English very much.", ["I very like English.", "I very much like English very.", "I like very English."], "very_like"),
       ("I often read books in the evening.", ["I often see books in the evening.", "I often look books in the evening.", "I often watch books in the evening."], "see_book"),
       ("He plays football after school.", ["He plays the football after school.", "He kicks the football after school.", "He plays a football after school."], "play_ball"),
       ("My sister is a teacher. She works in Taipei.", ["My sister is a teacher. He works in Taipei.", "My sister is teacher. She works in Taipei.", "My sister is a teacher. Her works in Taipei."], "he_she"),
       ("You should take this medicine.", ["You should eat this medicine.", "You should drink this medicine.", "You should take this medicines."], "take_medicine")]

# 情景：與 en_read.Read.SIT 的鍵相同；錯誤的說法取自臺灣學生常見的錯誤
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
    ("mobile", "Can I use your mobile phone?", ["Can I use your hand phone?", "Can I use your phone machine?", "Can I take your laptop phone?"]),
    ("ticket", "A single ticket to London, please.", ["One ticket London.", "A one way go London ticket, please.", "A ticket go to London, please."]),
    ("menu", "Could we see the menu, please?", ["Could we see the food book, please?", "Give us the food list.", "Can we look the menu?"]),
    ("cheaper", "Have you got anything cheaper?", ["Have you got something more cheap?", "Is there more cheap?", "Make it cheaper, please."]),
    ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel not good me.", "I am not well feeling."]),
    ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I am agree you."]),
    ("opinion", "In my opinion, it’s a great idea.", ["According to me, it’s a great idea.", "In my advice, it’s a great idea.", "My opinion is a great idea."]),
    ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you wait me a moment?", "You can wait a moment!"]),
]

# 對話：回答改成臺灣的
DIA_FIX = {"I’m from Germany.": "I’m from Taiwan."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "tw"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return TW.get(w)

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
        return clock(h % 12 or 12, m, 170, label="時鐘")

    def label_svg(self, svg):
        return svg


P = Pack()
