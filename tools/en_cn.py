# -*- coding: utf-8 -*-
"""
Language pack: 简体中文（中国） for the English generators (en_core, en_vocab, en_read).
题目说明和解析用简体中文，句子短。引号用“ ”。
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # 题目说明
    "fill": "填空：", "fill_neg": "用否定形式填空：", "fill_q": "补全问句：", "fill_fact": "填空：",
    "fill_wh": "缺少哪个疑问词？", "fill_plural": "填入“{w}”的复数形式：", "fill_tag": "填入反意疑问句的简短问句：",
    "fill_article": "填入冠词：", "no_article": "不填冠词",
    "which_right": "哪个句子是正确的？", "which_q": "哪个问句是正确的？", "which_order": "哪个句子的词序是正确的？",
    "answer": "哪个回答合适？", "ff_to_en": "“{w}”用英语怎么说？", "ff_to_l1": "英语单词“{w}”是什么意思？",
    "ff_e": "“{w}”是 {good}。容易混淆：{false} 的意思是“{l1f}”。", "ff_e2": "{w} =“{l1f}”。容易混淆：“{l1}”用英语说是 {good}。",
    "which_word": "哪个单词符合这个解释？", "look": "看图：", "what_time": "现在几点？",
    "plural": "“{w}”的复数形式是什么？", "he_form": "“{w}”和 he、she、it 连用时是什么形式？",
    "ing_form": "“{w}”的 -ing 形式是什么？", "past_of": "“{w}”的一般过去式是什么？",
    "pp_of": "“{w}”的过去分词（第三种形式）是什么？", "comp_of": "“{w}”的比较级是什么？",
    "sup_of": "“{w}”的最高级是什么？", "a_an_q": "哪个形式是正确的？",
    "num_word": "{n} 用英语怎么写？", "word_num": "“{w}”是哪个数？", "ord_word": "{n} 用英语单词怎么写？",
    "ord_short": "“{w}”的缩写是什么？", "say_date": "日期 {d} 用英语怎么说？", "say_price": "{n} 怎么说？",
    "day_after": "{w} 的后一天是哪一天？", "month_after": "{w} 的下一个月是哪个月？", "month_n": "一年中的第 {n} 个月叫什么？",
    "spell_right": "哪个单词拼写正确？", "to_passive": "这个句子的被动语态怎么说？“{s}”",
    "report": "{n} 说：“{d}”", "report_q": "{n} 问：“{d}”", "report_cmd": "{n} 说：“{d}”",
    "near": "近处", "far": "远处", "plural_w": "复数", "singular_w": "单数",
    # be, have got
    "be": "主语是“{subj}”时用“{form}”：{s}（I → am，he/she/it → is，you/we/they → are）",
    "be_neg": "be 的否定：am not、isn’t、aren’t。{s}",
    "be_q": "疑问句中 be 放在主语前面：{s}",
    "be_short": "用 be 作简略回答：{s} 用 Yes 回答时，句末不用缩写（Yes, I am）。",
    "have_got": "he、she、it 用 has got，其他用 have got：{s}",
    "have_got_neg": "否定：hasn’t got（he、she、it），其他用 haven’t got。{s}",
    "have_got_q": "have got 的疑问句：Has/Have 放在句首，got 留在主语后面。{s}",
    # 复数
    "plural_s": "一般加 -s：{sg} → {pl}。",
    "plural_es": "以 s、x、ch、sh、o 结尾加 -es：{sg} → {pl}。",
    "plural_ies": "辅音字母 + y：变 y 为 i 再加 -es。{sg} → {pl}。",
    "plural_ves": "一些以 -f 或 -fe 结尾的词变为 -ves：{sg} → {pl}。",
    "plural_irr": "不规则复数，要记住：{sg} → {pl}。",
    "plural_same": "单复数同形：one {sg}，two {pl}。",
    # a / an
    "a_an_an": "以元音音素开头的词前用“an”：{s}。", "a_an_a": "以辅音音素开头的词前用“a”：{s}。看读音，不看字母。",
    # 物主代词
    "poss_det": "“{who}”的形容词性物主代词是“{form}”。",
    "gen_sg": "用 ’s 表示所属：{s}。", "gen_pl": "以 -s 结尾的复数名词只加撇号：{s}。", "gen_irr": "不以 -s 结尾的复数名词加 ’s：{s}。",
    "demonstr": "{near}，{pl} → {form}。（this/that 用于单数，these/those 用于复数；this/these 指近处，that/those 指远处）",
    # 一般现在时
    "ps_3sg": "he、she、it：别忘了加 -s！{s}",
    "ps_base": "主语是 {subj} 时，动词不加 -s：{s}",
    "ps_spell": "{w} → {form}。以 s、x、ch、sh、o 结尾加 -es；辅音字母 + y 变为 -ies。",
    "ps_neg": "一般现在时的否定：doesn’t（he、she、it），其他用 don’t + 动词原形。{s}",
    "ps_q": "一般现在时的疑问句用 Does（he、she、it）或 Do + 动词原形：{s}",
    "ps_short": "用 do/does 作简略回答：{s}",
    "freq": "频度副词放在实义动词前面：{s}",
    "freq_be": "和 be（am、is、are）连用时，频度副词放在 be 后面：{s}",
    # can
    "can_fact": "{s}", "can_form": "can 后面用动词原形，不加 to，也不加 -s：{s}",
    "can_q": "can 的疑问句：can 放在句首，不用 do：{s}", "can_short": "用 can 作简略回答：{s}",
    # 疑问词
    "wh_what": "What = 什么。{s}", "wh_where": "Where = 在哪里。{s}", "wh_when": "When = 什么时候。{s}", "wh_who": "Who = 谁。{s}",
    "wh_why": "Why = 为什么。回答常用 Because 开头。{s}", "wh_how": "How = 怎样。{s}", "wh_how_old": "How old = 几岁。{s}",
    "wh_how_many": "How many = 多少（可数）。{s}", "wh_how_much": "How much = 多少（不可数）、多少钱。{s}", "wh_whose": "Whose = 谁的。{s}",
    "wh_which": "Which = 哪一个（在几个中选）。{s}", "wh_what_time": "What time = 几点。{s}", "wh_how_often": "How often = 多久一次。{s}",
    "wh_how_long": "How long = 多长时间。{s}",
    # 介词
    "pt_at": "at 用于钟点和具体时刻（at night、at the weekend）：{s}",
    "pt_on": "on 用于星期和日期：{s}", "pt_in": "in 用于月份、年份、季节和一天中的时段：{s}",
    "pp_place": "表示位置的正确单词是“{w}”。",
    # 现在进行时
    "prog": "现在进行时：am/is/are + -ing，表示正在进行的动作。{s}",
    "ing_spell": "{w} → {form}。以不发音的 e 结尾去 e，-ie 变为 -y，重读闭音节双写末尾的辅音字母。",
    "prog_q": "疑问句：am/is/are 放在主语前面：{s}", "prog_neg": "否定：am not、isn’t、aren’t + -ing：{s}",
    "sop_now": "“{sig}”表示动作正在进行 → 用现在进行时。",
    "sop_hab": "“{sig}”表示习惯 → 用一般现在时。",
    # 过去时
    "was_were": "be 的一般过去式：was（I、he、she、it），were（you、we、they）。{s}",
    "past_reg": "规则动词：加 -ed（{w} → {form}）。{s}", "past_irr": "不规则动词：{w} → {form}。{s}",
    "past_neg": "一般过去时的否定：didn’t + 动词原形。{s}", "past_q": "一般过去时的疑问句：Did + 动词原形。{s}",
    "past_prog": "过去进行时（was/were + -ing）表示当时正在进行的较长的动作：{s}",
    "when_while_when": "when 一般引出短暂、突然发生的动作：{s}",
    "when_while_while": "while 引出当时正在进行的较长的动作：{s}",
    # some / any, much / many
    "sa_pos": "肯定句用 some：{s}", "sa_neg": "否定句用 any：{s}", "sa_q": "疑问句用 any：{s}",
    "sa_offer": "提供或请求东西时用 some：{s}",
    "mm_count": "“{w}”是可数名词 → many。", "mm_unc": "“{w}”是不可数名词 → much。",
    "mm_lot": "肯定句中常用 a lot of：a lot of {w}。",
    "fl_count": "“{w}”是可数名词 → (a) few。a few = 一些，few = 很少。", "fl_unc": "“{w}”是不可数名词 → (a) little。a little = 一点，little = 很少。",
    # 比较级
    "comp_short": "短形容词：加 -er。{w} → {form}。", "comp_y": "辅音字母 + y：变 y 为 i 加 -er：{w} → {form}。",
    "comp_double": "重读闭音节：双写末尾的辅音字母：{w} → {form}。", "comp_e": "以 -e 结尾：只加 -r：{w} → {form}。",
    "comp_long": "长形容词：more + 形容词：{w} → {form}。", "comp_irr": "不规则：{w} → {form}。",
    "sup_short": "短形容词：the …-est。{w} → {form}。", "sup_y": "辅音字母 + y：变 y 为 i 加 -est：{w} → {form}。",
    "sup_double": "重读闭音节：双写末尾的辅音字母：{w} → {form}。", "sup_e": "以 -e 结尾：只加 -st：{w} → {form}。",
    "sup_long": "长形容词：the most + 形容词：{w} → {form}。", "sup_irr": "不规则：{w} → {form}。",
    "than": "比较时“比”用 than（不是 then）：{s}", "as_as": "“和……一样”用 as … as：{s}",
    # 将来时
    "going_to": "going to 表示计划：am/is/are going to + 动词原形。{s}",
    "going_sign": "现在已经能看出要发生 → 用 going to。",
    "will_pred": "will 表示预测：{s}", "will_offer": "will 表示主动提出帮忙：{s}",
    "will_spont": "will 表示临时做出的决定：{s}", "will_promise": "will 表示承诺：{s}", "will_fact": "will 表示将来的事实：{s}",
    "fut_arr": "现在进行时表示已经安排好的事：{s}",
    "fut_timetable": "一般现在时表示时刻表和固定的安排：{s}",
    # 代词
    "obj_pron": "“{w}”的宾格是“{form}”。", "poss_pron": "“{form}”单独使用（后面不跟名词）：It’s {det} {w} → It’s {form}。",
    "reflex": "反身代词：{form}。{s}",
    # 现在完成时
    "presperf": "现在完成时：have/has + 过去分词（{w} → {form}）。{s}",
    "pp_irr": "不规则动词：{w} – {p} – {form}。",
    "since": "since + 开始的时间点（从什么时候起？）：since {w}。{s}", "for": "for + 一段时间（多长时间？）：for {w}。{s}",
    "adv_ever": "ever = 曾经（用于疑问句）：{s}", "adv_never": "never = 从未（否定）：{s}", "adv_already": "already = 已经：{s}",
    "adv_yet_q": "yet = 已经（用于疑问句，放在句末）：{s}", "adv_yet_neg": "not … yet = 还没有：{s}", "adv_just": "just = 刚刚：{s}",
    "pop_past": "“{sig}”表示过去具体的时间 → 用一般过去时。",
    "pop_perf": "“{sig}”是现在完成时的标志词。",
    "ppp": "现在完成进行时表示一直持续到现在的动作：have/has been + -ing（{form}）。",
    "pastperf": "过去完成时（had + 过去分词）表示在过去某时之前已经发生的事：{s}",
    # 条件句
    "if1_if": "第一类条件句：if 从句用一般现在时（不用 will）：{s}",
    "if1_main": "第一类条件句：主句用 will + 动词原形：{s}",
    "if2_if": "第二类条件句：if 从句用一般过去时：{s}", "if2_main": "第二类条件句：主句用 would + 动词原形：{s}",
    "if3_if": "第三类条件句：if 从句用过去完成时（had + 过去分词）：{s}",
    "if3_main": "第三类条件句：主句用 would have + 过去分词：{s}",
    # 副词
    "adv_ly": "副词说明动作怎样进行：{w} → {form}。", "adv_irr": "不规则副词：{w} → {form}。",
    "aoa_link": "be、look、feel、taste、smell 等系动词后面用形容词：{s}",
    "aoa_verb": "副词修饰动词：{s}", "aoa_noun": "名词前面用形容词：{s}",
    # 定语从句
    "rel_person": "指人用 who：{s}", "rel_thing": "指物和动物用 which：{s}", "rel_whose": "whose = ……的（+ 名词）：{s}",
    "rel_place": "指地点用 where：{s}",
    "contact_ok": "这里关系代词作宾语，可以省略。{s}",
    "contact_no": "这里关系代词作主语，不能省略。{s}",
    # 情态动词
    "mod_mustnt": "mustn’t = 禁止（不许）：{s}", "mod_donthave": "don’t have to = 不必：{s}", "mod_must": "must = 必须：{s}",
    "mod_can_perm": "Can/May I …? = 我可以……吗？{s}", "mod_neednt": "needn’t = 不需要：{s}",
    "mod_have_to": "have to/has to = 不得不（客观需要）：{s}", "mod_could": "could = 能够、会（can 的过去式）：{s}", "mod_had_to": "had to = 当时不得不：{s}",
    "mod_should": "should = 应该（建议）：{s}", "mod_shouldnt": "shouldn’t = 不应该：{s}",
    "mod_be_able": "将来时中 can 变为 will be able to：{s}", "mod_be_able_past": "表示过去成功做到某事：was/were able to。{s}",
    "mod_cant": "can’t = 不能：{s}", "mod_not_allowed": "not be allowed to = 不被允许：{s}", "mod_be_allowed": "将来“被允许”：will be allowed to。{s}",
    # 被动语态
    "pass_pres": "一般现在时的被动语态：am/is/are + 过去分词。{s}", "pass_past": "一般过去时的被动语态：was/were + 过去分词。{s}",
    "pass_fut": "一般将来时的被动语态：will be + 过去分词。{s}", "pass_prog": "现在进行时的被动语态：am/is/are being + 过去分词。{s}",
    "pass_perf": "现在完成时的被动语态：has/have been + 过去分词。{s}", "pass_mod": "含情态动词的被动语态：情态动词 + be + 过去分词。{s}",
    "pass_pastprog": "过去进行时的被动语态：was/were being + 过去分词。{s}", "pass_pastperf": "过去完成时的被动语态：had been + 过去分词。{s}",
    "pass_rule": "宾语变为主语，be 用原来的时态，再加过去分词；动作的执行者用 by 引出：{s}",
    # 间接引语
    "rs_is_was": "时态后移：am/is → was。人称代词也要变。{s}", "rs_pres_past": "一般现在时 → 一般过去时。{s}",
    "rs_can_could": "can → could。{s}", "rs_will_would": "will → would。{s}", "rs_perf_pastperf": "现在完成时 → 过去完成时。{s}",
    "rs_past_pastperf": "一般过去时 → 过去完成时。{s}", "rs_prog": "现在进行时 → 过去进行时。{s}", "rs_must": "must → had to。{s}",
    "rs_q": "间接疑问句用陈述句语序（主语在动词前）；一般疑问句用 if 引导。{s}",
    "rs_cmd": "间接引语中的命令：told + 人 + to + 动词原形；否定用 not to。{s}",
    # 动名词 / 不定式
    "gerund_verb": "“{w}”后面用 -ing 形式：{s}", "inf_verb": "“{w}”后面用 to + 动词原形：{s}",
    "gerund_prep": "介词（这里是“{w}”）后面用 -ing 形式：{s}",
    # 反意疑问句
    "tag_pos": "前肯定 → 后否定，用同一个助动词：{s}",
    "tag_neg": "前否定 → 后肯定：{s}", "tag_special": "特殊情况：{s}",
    # 连接词
    "link_reason": "because = 因为：{s}", "link_contrast": "but = 但是：{s}", "link_although": "although/even though = 虽然、即使（+ 句子）：{s}",
    "link_however": "However = 然而（放在句首，后面加逗号）：{s}", "link_despite": "despite = 尽管（+ 名词或 -ing）：{s}",
    "link_result": "so = 所以：{s}", "link_or": "or = 或者：{s}", "link_therefore": "Therefore = 因此：{s}",
    "link_whereas": "whereas = 而（表示对比）：{s}", "link_so_that": "so that = 以便、为了：{s}", "link_then": "Then = 然后：{s}",
    "link_moreover": "Moreover = 此外：{s}", "link_unless": "unless = 除非、如果不：{s}",
    "word_order": "词序：主语 – 动词 – 宾语 – 地点 – 时间：{s}",
    # 冠词
    "art_general": "泛指时不用冠词：{s}", "art_general_pl": "泛指复数名词，不用冠词：{s}",
    "art_unique": "独一无二的事物前用 the：{s}", "art_sport": "球类运动前不用冠词：{s}",
    "art_instrument": "乐器前用 the：{s}", "art_institution": "go to school、be in hospital 不用冠词：{s}",
    "art_specific": "特指已知的事物用 the：{s}", "art_job": "职业前用 a/an：{s}", "art_meal": "三餐前不用冠词：{s}",
    "art_river": "河流前用 the：{s}", "art_country": "大多数国家名前不用冠词：{s}", "art_country_the": "含 States、Kingdom、Republic 的国家名前用 the：{s}",
    # 数字、日期、时间、钱
    "num": "{n} = {w}", "ord": "{n} = {w}。特殊的：first、second、third、fifth、ninth、twelfth。",
    "date": "日期用序数词说：{s}", "days_list": "星期：Monday、Tuesday、Wednesday、Thursday、Friday、Saturday、Sunday。",
    "months_list": "月份：January、February、March、April、May、June、July、August、September、October、November、December。",
    "cap_days": "英语中星期和月份的首字母要大写：{w}。",
    "time_oclock": "整点：… o’clock。", "time_half": "注意：half past three = 三点半（3:30）。",
    "time_qtr": "quarter past = 过一刻，quarter to = 差一刻。", "time_5": "半点以前用 … past；半点以后用 … to。",
    "price": "价格：{s}",
    # 词汇
    "v_to_en": "“{w}”用英语怎么说？", "v_to_l1": "“{w}”是什么意思？", "v_means": "{w} = {tr}",
    "v_odd": "哪个单词不属于这一组？", "v_odd_e": "“{w}”属于“{g}”，其他属于“{g2}”。",
    "v_group": "“{w}”属于哪个话题？", "v_group_e": "{w} = {tr}（话题：{g}）",
    "v_spell": "“{tr}”的英语单词怎么拼写？", "v_spell_e": "正确的拼写是“{w}”（{tr}）。",
    # 阅读、对话、情景
    "read": "阅读短文，回答问题：", "rd_e": "短文中说：“{s}”", "rd_true": "只有这个句子符合短文内容。",
    "rd_text": "答案在短文中。",
    "dia": "哪个回答合适？", "dia_e": "对“{a}”的回答是：“{b}”",
    "sit_q": "{s}你怎么说？", "sit_e": "正确的说法是：“{s}”{why}",
    "sit_cola": "你在咖啡馆，想要一杯可乐。", "sit_late": "你上课迟到了。",
    "sit_way_station": "你向一位女士问去火车站的路。", "sit_price": "你想知道一件东西多少钱。",
    "sit_name": "你想知道新同学叫什么名字。", "sit_repeat": "你没听懂，请对方再说一遍。",
    "sit_spell": "你想知道一个单词怎么拼写。", "sit_help": "你需要帮助，请别人帮忙。",
    "sit_birthday": "今天是你朋友的生日。", "sit_toilet": "你在找洗手间。",
    "sit_open_window": "天很热。你问能不能开窗。", "sit_understand": "你听不懂一个问题。",
    "sit_meet": "你认识了一个新朋友，向他问好。", "sit_thanks": "你非常感谢对方。",
    "sit_weather": "你问今天天气怎么样。", "sit_hungry": "你说你饿了。", "sit_cold_room": "你说你觉得冷。",
    "sit_age": "你说你十三岁。", "sit_like_better": "你说比起咖啡你更喜欢茶。",
    "sit_look_forward": "你写信说盼望见到你的笔友。", "sit_borrow": "你想借朋友的自行车。",
    "sit_since_years": "你说你在这里住了三年。", "sit_become": "你说你想当一名兽医。",
    "sit_get_present": "你说你生日时收到了一辆自行车。", "sit_mobile": "你想借用一下朋友的手机。",
    "sit_ticket": "你买一张去伦敦的单程票。", "sit_menu": "在餐馆，你们想看菜单。",
    "sit_cheaper": "在商店里东西太贵了。你问有没有便宜一点的。", "sit_ill": "你说你身体不舒服。",
    "sit_agree": "你说你同意。", "sit_opinion": "你说你认为这个主意很棒。",
    "sit_wait": "你礼貌地请别人稍等一下。",
    "why_cola": "加上 please 更礼貌。", "why_name": "问名字用 What’s your name?，不能按中文逐字翻译。",
    "why_price": "问价格：How much is …?“How much costs …”的语序是错的。",
    "why_weather": "要说 What’s the weather like?（不用 How … like）。", "why_hungry": "英语说 I’m hungry（hungry 是形容词，前面用 be）。",
    "why_cold_room": "英语说 I’m cold（用 be，不用 have）。", "why_age": "年龄用 be 表达：I’m thirteen (years old)。",
    "why_like_better": "prefer … to … = 比起……更喜欢……。", "why_look_forward": "look forward to 后面用 -ing 形式。",
    "why_borrow": "borrow = 借入（向别人借），lend = 借出（借给别人）。", "why_since_years": "表示一段时间用 for，和现在完成时连用。",
    "why_become": "职业前要加 a/an：become a vet。", "why_get_present": "“收到礼物”是 I got a present。",
    "why_mobile": "手机是 mobile (phone)。", "why_menu": "餐馆的菜单是 the menu。",
    "why_agree": "agree 是动词：I agree（前面不加 am）。", "why_opinion": "“在我看来”是 in my opinion。",
    "why_ill": "要说 I don’t feel well（不加 me）。", "why_thanks": "Thank you very much 是常用的说法。",
    "why_meet": "meet = 遇见、认识，meat = 肉。", "why_understand": "否定用 don’t：I don’t understand。",
    "v_colour_q": "这是什么颜色？", "v_what_is": "用英语怎么说？", "v_weather_q": "天气怎么样？", "v_pic_label": "图片",
}

T.update({
    "phrasal_q": "用短语动词填空（{de}）：", "phrasal": "{w} = {de}。小品词会改变动词的意思：{s}",
    "wf_noun": "和“{w}”对应的名词是哪个？", "wf_adj": "和“{w}”对应的形容词是哪个？", "wf_opp": "“{w}”的反义词是什么？",
    "wf_person": "和“{w}”对应的表示人的名词是哪个？",
    "wf_e_noun": "{w} → {form}。名词常用 -tion、-ment、-ness、-ity、-dom、-ship、-hood 构成。",
    "wf_e_adj": "{w} → {form}。形容词常用 -ful、-ous、-able、-al、-y 构成。",
    "wf_e_opp": "{w} → {form}。反义词常用 un-、in-、im-、il-、ir-、dis-、mis- 构成；用哪个前缀要记住。",
    "wf_e_person": "{w} → {form}。表示人的名词常用 -er、-or、-ist、-ian 构成。",
    "part_q": "哪个用分词的句子意思相同？“{s}”",
    "part_pres": "主动意义（who is … / who …）：用现在分词（-ing）：{s}",
    "part_past": "被动意义（which was … / which are …）：用过去分词：{s}",
    "part_adv": "两部分主语相同时，从句可以变为 -ing 形式（否定：Not + -ing）：{s}",
    "part_adv_perf": "先发生的动作（after he had …）：Having + 过去分词：{s}",
    "coll": "固定搭配，要整体记忆：{s}",
    "wish_now": "对现在的愿望：I wish + 一般过去时（be 常用 were）：{s}",
    "wish_past": "对过去的遗憾：I wish + 过去完成时（had + 过去分词）：{s}",
    "wish_would": "对别人行为的不满：I wish + would + 动词原形：{s}",
    "report_time": "间接引语：{d}",
    "rs_time": "间接引语中，时间和地点的说法常常要变：{w} → {form}。",
    "formal_q": "正式的书信或电子邮件中用哪个说法合适？",
    "formal_greet": "不知道对方姓名时正式的称呼：{s}",
    "formal_close_ff": "用“Dear Sir or Madam”开头时，用“Yours faithfully”结尾：{s}",
    "formal_close_s": "用“Dear Mr/Ms …”（有姓名）开头时，用“Yours sincerely”结尾：{s}",
    "formal_purpose": "礼貌、完整地说明写信的目的：{s}",
    "formal_end": "常用的正式结束语：{s}",
    "formal_request": "用 would/could 礼貌地请求，而不是命令：{s}",
    "formal_decline": "用“I am afraid …”礼貌地拒绝，不用缩写：{s}",
    "formal_thanks": "正式地感谢对方的来信：{s}",
    "formal_complain": "客观地投诉，不用不礼貌的词：{s}",
    "formal_attach": "正式地说明附件：{s}",
    "formal_apology": "用“apologise”正式道歉：{s}",
    "formal_offer": "正式地表示愿意回答问题：{s}",
    "err_since_for": "表示“……多长时间了”用 for + 一段时间，和现在完成时连用（不用一般现在时）；since + 开始的时间点：{s}",
    "err_look_forward": "look forward to + -ing（这里 to 是介词）：{s}",
    "err_good_at": "“擅长”= good at：{s}", "err_past": "有 yesterday 时用一般过去时；did 后面用动词原形：{s}",
    "err_ps_neg": "he/she/it：doesn’t + 动词原形（不加 -s）：{s}", "err_there_are": "“有（存在）”= there is/there are，不用 have；people 是复数：{s}",
    "err_interested": "“对……感兴趣”= interested in（interesting = 有趣的）：{s}", "err_discuss": "discuss 后面直接跟宾语，不加 about：{s}",
    "err_age": "年龄用 be：I’m 15 (years old)，不说“I have 15 years”：{s}", "err_if1": "if 从句中不用 will：{s}",
    "err_word_order": "词序：主语 – 动词 – 宾语/地点 – 方式 – 时间；不要把动词和宾语分开：{s}",
    "err_explain": "explain something to somebody（不说“explain me”）：{s}",
    "err_than": "比较时“比”用 than（不用 as 或 then）：{s}", "err_news": "news 在英语中是单数：{s}",
    "err_information": "information 是不可数名词，没有复数，也不加 a：{s}", "err_advice": "advice 是不可数名词；“一条建议”= a piece of advice：{s}",
    "err_used_to": "be used to + -ing = 习惯于：{s}", "err_everybody": "everybody 后面的动词用单数：{s}",
    "err_agree": "agree 是动词，前面不加 am：I agree with you：{s}", "err_make_let": "make/let + 人 + 动词原形，不加 to：{s}",
    "err_want_you": "want + 人 + to + 动词原形（不说“want that”）：{s}", "err_afraid": "“害怕”= be afraid of：{s}",
    "err_depend": "“取决于”= depend on（不用 from）：{s}", "err_enjoy": "enjoy 后面要有宾语；“玩得开心”= enjoy yourself：{s}",
    "err_any": "英语中不用双重否定：don’t … any：{s}", "err_lend": "lend = 借出，borrow = 借入：{s}",
    "err_people": "people 是复数：people are：{s}", "err_job": "职业前要加 a/an：{s}",
    "err_since_when": "“多长时间了？”= How long have you …?（现在完成时）：{s}",
    "err_listen": "listen to（听某人/某物）：{s}", "err_wait": "wait for（等某人）：{s}",
    "err_say_tell": "tell + 人；say 后面不直接跟人：{s}", "err_adj_plural": "英语的形容词没有复数形式：{s}",
    "err_adj_place": "形容词放在名词前面：{s}", "err_ago": "“……以前”= … ago，和一般过去时连用：{s}",
    "err_hair": "hair（头发）通常是不可数名词：{s}", "err_furniture": "furniture（家具）是不可数名词：{s}",
    "err_homework": "homework（作业）是不可数名词：{s}", "err_married": "“和……结婚”= married to：{s}",
    "err_arrive": "arrive at（较小的地点）/ arrive in（城市、国家）：{s}", "err_possessive": "说身体部位时，英语要用物主代词：{s}",
    "mperf_must": "must have + 过去分词 = 一定……了（对过去有把握的推测）：{s}",
    "mperf_cant": "can’t have + 过去分词 = 不可能……了：{s}",
    "mperf_might": "might/may have + 过去分词 = 也许……了：{s}",
    "mperf_should": "should have + 过去分词 = 本应该……（责备、遗憾）：{s}",
    "mperf_shouldnt": "shouldn’t have + 过去分词 = 本不应该……：{s}",
    "mperf_could": "could have + 过去分词 = 本来可以……（没有实现）：{s}",
    "num_sum": "用英语计算：", "num_sum_e": "{s}：英语说 {w}",
    "err_when_as": "过去的“当……时”= when：{s}",
    "err_make_do": "“做作业 / 犯错误”= do homework / make a mistake：{s}",
    # 中国学生常见的错误
    "err_although_but": "although 和 but 不能在同一个句子里连用，二者选一：{s}",
    "err_because_so": "because 和 so 不能在同一个句子里连用，二者选一：{s}",
    "err_open_light": "“开灯/开电视”= turn on the light / the TV（不用 open）：{s}",
    "err_very_like": "“非常喜欢”= like … very much 或 really like（不说 very like）：{s}",
    "err_see_book": "“看书”= read a book，“看电视”= watch TV（不用 see）：{s}",
    "err_play_ball": "“踢足球/打篮球”都用 play，球类前不加 the：{s}",
    "err_he_she": "说女性用 she，说男性用 he，不要混用：{s}",
    "err_take_medicine": "“吃药”= take medicine（不说 eat medicine）：{s}",
})

T.update({
    "adv_choose": "哪个句子是正确的？",
    "rv_q": "用合适的引述动词转述：{d}",
    "pr_q": "用表示“据说、认为”的动词改为被动语态：{d}",
    "inv": "否定或限制意义的词放在句首（never、rarely、little、at no time、under no circumstances 等）时，句子要部分倒装，像疑问句一样（助动词在主语前）：{s}",
    "inv_only": "Only then / Only when / Only by / Not until 放在句首时，主句用疑问句语序：{s}",
    "inv_notonly": "Not only 放在句首：助动词在主语前，后接 but … also：{s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + 过去完成时，部分倒装（一……就……）：{s}",
    "inv_so": "So + 形容词放在句首：动词在主语前，后接 that：{s}",
    "inv_cond": "省略 if 的正式条件句：Had、Should 或 Were 放在句首：{s}",
    "cleft_it": "强调句 It is/was … that/who：被强调的部分放在 It is/was 后面：{s}",
    "cleft_what": "What/All 引导的强调结构 + is/was：我需要的是…… = What I need is …：{s}",
    "mixed_pn": "混合条件句：条件是过去（if + 过去完成时），结果是现在（would + 动词原形）：{s}",
    "mixed_np": "混合条件句：条件是现在一直的情况（if + 一般过去时），结果是过去（would have + 过去分词）：{s}",
    "unreal_time": "It’s (high/about) time + 主语 + 一般过去时 = 该……了：{s}",
    "unreal_rather": "I’d rather + 另一个人 + 一般过去时 = 我宁愿你……：{s}",
    "unreal_rather_self": "说自己时：I’d rather + 动词原形（不加 to）：{s}",
    "unreal_better": "had better（’d better）+ 动词原形，不加 to = 最好……：{s}",
    "unreal_asif": "as if / as though + 一般过去时（与现在相反）或过去完成时（与过去相反），表示不是事实：{s}",
    "unreal_suppose": "Suppose / Imagine + 一般过去时表示假设的情况，后面用 would：{s}",
    "fperf": "将来完成时（will have + 过去分词）：动作在将来某时之前完成，常和 by 连用：{s}",
    "fprog": "将来进行时（will be + -ing）：动作在将来某个时刻正在进行：{s}",
    "rv_ing": "deny、admit、suggest + -ing 形式：{s}",
    "rv_to": "offer、refuse、promise、agree、threaten + to + 动词原形：{s}",
    "rv_obj": "advise、ask、tell、warn、order、remind、beg、allow、encourage + 人 + (not) to + 动词原形：{s}",
    "rv_prep": "动词 + 介词（apologise for、accuse of、congratulate on、insist on、dream of）+ -ing 形式：{s}",
    "rv_that": "complain、claim + that + 时态后移（一般过去时 → 过去完成时）：{s}",
    "pr_inf": "引述动词的被动语态：主语 + is said/believed/expected + to + 动词原形（同时或将来）：{s}",
    "pr_perf": "事情发生在前时用 to have + 过去分词（被动：to have been + 过去分词）：{s}",
    "pr_prog": "正在进行的动作：to be + -ing：{s}",
    "pr_it": "非人称结构：It is said/thought/known that …（据说……）：{s}",
    "dc_contrast": "对比：however、on the other hand、whereas：{s}",
    "dc_add": "递进：furthermore、moreover、in addition、what is more：{s}",
    "dc_result": "结果：as a result、therefore、so：{s}",
    "dc_cause": "原因：because、since + 句子；because of、due to + 名词：{s}",
    "dc_concession": "让步：although、even though + 句子；despite、in spite of + 名词；nevertheless 放在句首：{s}",
    "dc_example": "举例：for example、for instance、such as：{s}",
    "dc_conclusion": "总结：in conclusion、all things considered、to sum up：{s}",
    "dc_purpose": "目的：so that + 句子，in order to + 动词原形：{s}",
    "dc_condition": "条件：unless（= if not）、provided that：{s}",
})

THEME = {"colours": "颜色", "school": "学习用品", "animals": "动物", "family": "家庭", "body": "身体", "food": "食物和饮料",
         "clothes": "衣服", "weather": "天气", "seasons": "季节", "house": "家居", "free_time": "业余活动和运动",
         "town": "城市", "transport": "交通工具", "jobs": "职业", "feelings": "情绪", "subjects": "学科",
         "routine": "日常活动", "holidays": "假期和旅行", "media": "媒体和科技", "environment": "环境",
         "health": "健康", "shopping": "购物", "verbs_basic": "动作", "adjectives": "形容词",
         "work": "工作", "society": "社会和政治", "technology": "科学和技术",
         "global": "全球化和移民", "economy": "经济和金融"}

CN = {
    # work
    "job application": "求职申请", "interview": "面试", "CV": "简历", "salary": "工资（月薪、年薪）", "experience": "经验",
    "colleague": "同事", "boss": "老板", "employee": "雇员", "part-time job": "兼职", "full-time job": "全职工作",
    "skills": "技能", "career": "职业生涯", "work experience": "实习", "training": "培训", "company": "公司",
    "office": "办公室", "apply": "申请", "earn": "挣（钱）", "unemployed": "失业的", "qualifications": "学历、资格",
    # society
    "government": "政府", "election": "选举", "vote": "投票", "law": "法律", "rights": "权利", "poverty": "贫困",
    "equality": "平等", "democracy": "民主", "citizen": "公民", "volunteer": "志愿者", "charity": "慈善机构",
    "community": "社区", "protest": "抗议", "opinion": "观点", "discrimination": "歧视", "tolerance": "宽容",
    "freedom of speech": "言论自由", "politician": "政治家",
    # technology
    "invention": "发明", "research": "研究", "scientist": "科学家", "artificial intelligence": "人工智能", "robot": "机器人",
    "data": "数据", "privacy": "隐私", "device": "设备", "experiment": "实验", "discovery": "发现", "software": "软件",
    "network": "网络", "cyberbullying": "网络欺凌", "fake news": "假新闻", "online banking": "网上银行", "screen time": "屏幕使用时间",
    "virtual reality": "虚拟现实", "update": "更新",
    # colours
    "red": "红色", "blue": "蓝色", "green": "绿色", "yellow": "黄色", "orange": "橙色", "purple": "紫色", "pink": "粉色",
    "brown": "棕色", "black": "黑色", "white": "白色", "grey": "灰色",
    # school
    "pen": "钢笔", "pencil": "铅笔", "rubber": "橡皮", "ruler": "尺子", "book": "书", "exercise book": "练习本", "schoolbag": "书包",
    "pencil case": "文具盒", "desk": "书桌", "chair": "椅子", "board": "黑板", "scissors": "剪刀", "glue": "胶水",
    "sharpener": "卷笔刀", "classroom": "教室", "teacher": "老师", "timetable": "课程表", "felt tip": "彩色笔", "calculator": "计算器",
    "dictionary": "词典",
    # animals
    "dog": "狗", "cat": "猫", "horse": "马", "cow": "奶牛", "pig": "猪", "sheep": "羊", "mouse": "老鼠", "rabbit": "兔子",
    "bird": "鸟", "fish": "鱼", "duck": "鸭子", "frog": "青蛙", "lion": "狮子", "tiger": "老虎", "elephant": "大象",
    "monkey": "猴子", "giraffe": "长颈鹿", "snake": "蛇", "bear": "熊", "guinea pig": "豚鼠", "hamster": "仓鼠",
    "chicken": "鸡", "bee": "蜜蜂", "butterfly": "蝴蝶", "squirrel": "松鼠", "owl": "猫头鹰",
    # family
    "mother": "妈妈", "father": "爸爸", "sister": "姐姐、妹妹", "brother": "哥哥、弟弟", "grandmother": "奶奶、外婆",
    "grandfather": "爷爷、外公", "aunt": "阿姨、姑姑", "uncle": "叔叔、舅舅", "cousin": "堂（表）兄弟姐妹", "parents": "父母",
    "son": "儿子", "daughter": "女儿", "baby": "婴儿", "grandparents": "祖父母", "twins": "双胞胎",
    # body
    "head": "头", "hair": "头发", "eye": "眼睛", "ear": "耳朵", "nose": "鼻子", "mouth": "嘴", "tooth": "牙齿", "arm": "胳膊",
    "hand": "手", "finger": "手指", "leg": "腿", "foot": "脚", "knee": "膝盖", "back": "后背", "stomach": "肚子",
    "neck": "脖子", "shoulder": "肩膀", "face": "脸", "toe": "脚趾",
    # food
    "bread": "面包", "butter": "黄油", "cheese": "奶酪", "milk": "牛奶", "water": "水", "juice": "果汁", "apple": "苹果",
    "banana": "香蕉", "orange juice": "橙汁", "egg": "鸡蛋", "potato": "土豆", "carrot": "胡萝卜", "tomato": "西红柿",
    "rice": "米饭", "cake": "蛋糕", "chocolate": "巧克力", "ice cream": "冰激凌", "sandwich": "三明治", "soup": "汤",
    "tea": "茶", "sausage": "香肠", "salad": "沙拉", "strawberry": "草莓", "honey": "蜂蜜", "jam": "果酱", "pasta": "意大利面",
    "biscuit": "饼干", "pear": "梨", "grapes": "葡萄", "onion": "洋葱", "meat": "肉", "sweets": "糖果",
    # clothes
    "T-shirt": "T恤衫", "jumper": "毛衣", "trousers": "裤子", "jeans": "牛仔裤", "skirt": "短裙", "dress": "连衣裙",
    "shoes": "鞋", "socks": "袜子", "jacket": "夹克", "coat": "外套、大衣", "hat": "帽子", "cap": "鸭舌帽", "scarf": "围巾",
    "gloves": "手套", "boots": "靴子", "shorts": "短裤", "shirt": "衬衫", "pyjamas": "睡衣", "trainers": "运动鞋", "swimsuit": "泳衣",
    # weather
    "sunny": "晴朗的", "rainy": "下雨的", "snowy": "下雪的", "windy": "刮风的", "cloudy": "多云的", "foggy": "有雾的",
    "stormy": "有暴风雨的", "hot": "热的", "cold": "冷的", "warm": "温暖的", "rain": "雨", "snow": "雪", "wind": "风",
    "cloud": "云", "thunderstorm": "雷雨", "rainbow": "彩虹",
    "spring": "春天", "summer": "夏天", "autumn": "秋天", "winter": "冬天",
    # house
    "kitchen": "厨房", "bathroom": "浴室", "bedroom": "卧室", "living room": "客厅", "garden": "花园", "hall": "门厅",
    "stairs": "楼梯", "window": "窗户", "door": "门", "wall": "墙", "floor": "地板", "roof": "屋顶", "garage": "车库",
    "bed": "床", "sofa": "沙发", "table": "桌子", "cupboard": "橱柜", "wardrobe": "衣柜", "shelf": "架子", "lamp": "台灯",
    "fridge": "冰箱", "cooker": "炉灶", "shower": "淋浴", "bath": "浴缸", "armchair": "扶手椅", "carpet": "地毯",
    # free time
    "football": "足球", "tennis": "网球", "swimming": "游泳", "riding": "骑马", "reading": "阅读", "dancing": "跳舞",
    "painting": "画画", "cycling": "骑自行车", "skating": "滑冰", "chess": "国际象棋", "guitar": "吉他", "piano": "钢琴",
    "drums": "鼓", "basketball": "篮球", "hockey": "曲棍球", "volleyball": "排球", "judo": "柔道", "climbing": "攀岩",
    "gymnastics": "体操", "skiing": "滑雪",
    # town
    "station": "火车站", "bus stop": "公交车站", "supermarket": "超市", "baker’s": "面包店", "library": "图书馆",
    "museum": "博物馆", "hospital": "医院", "police station": "派出所", "post office": "邮局", "cinema": "电影院",
    "park": "公园", "church": "教堂", "swimming pool": "游泳池", "café": "咖啡馆", "bank": "银行", "sports centre": "体育中心",
    "shopping centre": "购物中心", "bridge": "桥", "street": "街道", "zoo": "动物园", "town hall": "市政厅", "chemist’s": "药店",
    # transport
    "car": "小汽车", "bus": "公交车", "train": "火车", "bike": "自行车", "plane": "飞机", "ship": "轮船", "underground": "地铁",
    "taxi": "出租车", "tram": "有轨电车", "motorbike": "摩托车", "lorry": "卡车", "boat": "小船", "helicopter": "直升机",
    "scooter": "滑板车",
    # jobs
    "doctor": "医生", "nurse": "护士", "police officer": "警察", "firefighter": "消防员", "vet": "兽医", "farmer": "农民",
    "cook": "厨师", "baker": "面包师", "shop assistant": "售货员", "pilot": "飞行员", "bus driver": "公交车司机",
    "mechanic": "机修工", "hairdresser": "理发师", "waiter": "服务员", "engineer": "工程师", "artist": "艺术家",
    "journalist": "记者", "dentist": "牙医", "lawyer": "律师",
    # feelings
    "happy": "高兴的", "sad": "难过的", "angry": "生气的", "tired": "累的", "hungry": "饿的", "thirsty": "渴的",
    "bored": "无聊的", "excited": "兴奋的", "scared": "害怕的", "nervous": "紧张的", "proud": "自豪的", "surprised": "惊讶的",
    "worried": "担心的", "lonely": "孤独的",
    # subjects
    "maths": "数学", "English": "英语", "German": "德语", "art": "美术", "music": "音乐", "PE": "体育", "history": "历史",
    "geography": "地理", "biology": "生物", "chemistry": "化学", "physics": "物理", "French": "法语", "RE": "宗教课",
    "drama": "戏剧", "computing": "信息技术",
    # routine
    "get up": "起床", "get dressed": "穿衣服", "have breakfast": "吃早饭", "go to school": "去上学", "have lunch": "吃午饭",
    "do homework": "做作业", "watch TV": "看电视", "go to bed": "上床睡觉", "brush your teeth": "刷牙", "have a shower": "洗淋浴",
    "tidy your room": "整理房间", "feed the cat": "喂猫", "walk the dog": "遛狗", "make your bed": "铺床", "have dinner": "吃晚饭",
    # holidays
    "beach": "海滩", "sea": "大海", "mountain": "山", "river": "河", "lake": "湖", "forest": "森林", "island": "岛",
    "tent": "帐篷", "suitcase": "行李箱", "passport": "护照", "ticket": "票", "map": "地图", "hotel": "酒店", "campsite": "露营地",
    "sightseeing": "观光", "souvenir": "纪念品", "sunglasses": "太阳镜", "postcard": "明信片",
    # media
    "smartphone": "智能手机", "laptop": "笔记本电脑", "screen": "屏幕", "keyboard": "键盘", "app": "应用程序", "website": "网站",
    "password": "密码", "message": "消息", "download": "下载", "charger": "充电器", "headphones": "耳机",
    "social media": "社交媒体", "selfie": "自拍", "printer": "打印机", "search engine": "搜索引擎", "battery": "电池",
    # environment
    "pollution": "污染", "rubbish": "垃圾", "recycling": "回收利用", "climate change": "气候变化", "energy": "能源",
    "waste": "浪费", "plastic": "塑料", "solar power": "太阳能", "flood": "洪水", "drought": "干旱", "environment": "环境",
    "protect": "保护", "wind farm": "风力发电场", "greenhouse gas": "温室气体", "deforestation": "滥伐森林",
    "endangered species": "濒危物种", "public transport": "公共交通", "renewable energy": "可再生能源",
    # health
    "headache": "头痛", "a cold": "感冒", "fever": "发烧", "cough": "咳嗽", "sore throat": "嗓子疼", "medicine": "药",
    "appointment": "预约", "injury": "受伤", "stomach ache": "肚子疼", "plaster": "创可贴", "temperature": "体温",
    "toothache": "牙疼", "healthy": "健康的", "ill": "生病的",
    # shopping
    "price": "价格", "cheap": "便宜的", "expensive": "贵的", "receipt": "收据", "size": "尺码", "try on": "试穿",
    "change": "零钱", "sale": "打折促销", "cash": "现金", "credit card": "信用卡", "customer": "顾客", "changing room": "试衣间",
    "discount": "折扣", "pay": "付钱", "queue": "排队",
    # verbs
    "run": "跑", "jump": "跳", "swim": "游泳", "sing": "唱歌", "dance": "跳舞", "read": "读", "write": "写", "draw": "画",
    "eat": "吃", "drink": "喝", "sleep": "睡觉", "play": "玩", "listen": "听", "speak": "说", "open": "打开", "close": "关上",
    "help": "帮助", "buy": "买", "ride": "骑", "climb": "爬",
    # adjectives
    "big": "大的", "small": "小的", "old": "老的、旧的", "new": "新的", "young": "年轻的", "long": "长的", "short": "短的",
    "fast": "快的", "slow": "慢的", "easy": "容易的", "difficult": "难的", "loud": "大声的", "quiet": "安静的",
    "clean": "干净的", "dirty": "脏的", "full": "满的", "empty": "空的", "heavy": "重的", "light": "轻的", "strong": "强壮的",
    "weak": "弱的", "friendly": "友好的", "funny": "有趣的",
    # icons
    "flower": "花", "ball": "球", "cup": "杯子", "star": "星星", "moon": "月亮", "umbrella": "雨伞", "tree": "树",
    "house": "房子", "heart": "心", "button": "纽扣",
    # global
    "globalisation": "全球化", "migration": "迁移", "refugee": "难民", "immigrant": "移民（移入者）", "asylum": "避难",
    "border": "边境", "citizenship": "公民身份", "human rights": "人权", "developing country": "发展中国家",
    "inequality": "不平等", "free trade": "自由贸易", "multinational company": "跨国公司", "cultural diversity": "文化多样性",
    "identity": "身份认同", "integration": "融入", "prejudice": "偏见", "minority": "少数群体", "emigrate": "移居国外",
    "native speaker": "以该语言为母语的人", "heritage": "遗产",
    # economy
    "economy": "经济", "inflation": "通货膨胀", "unemployment": "失业", "tax": "税", "income": "收入", "profit": "利润",
    "debt": "债务", "loan": "贷款", "interest rate": "利率", "budget": "预算", "consumer": "消费者",
    "supply and demand": "供求", "market": "市场", "investment": "投资", "shareholder": "股东", "recession": "经济衰退",
    "wage": "工资（按小时或周计）", "economic growth": "经济增长", "industry": "工业", "bankruptcy": "破产",
}

# 易混词：(中文, 正确的英语, 容易混淆的英语, 那个英语的意思)
FALSE_FRIENDS = [
    ("借入（向别人借）", "borrow", "lend", "借出（借给别人）"), ("看（电视、比赛）", "watch", "see", "看见"),
    ("说（某种语言）", "speak", "tell", "告诉"), ("听见", "hear", "listen", "听（注意地听）"),
    ("带来", "bring", "take", "带走"), ("赢（比赛）", "win", "beat", "打败（某人）"),
    ("丢失", "lose", "loose", "宽松的"), ("安静的", "quiet", "quite", "相当"),
    ("甜点", "dessert", "desert", "沙漠"), ("建议（名词）", "advice", "advise", "建议（动词）"),
    ("影响（动词）", "affect", "effect", "效果、影响（名词）"), ("原则", "principle", "principal", "校长"),
    ("文具", "stationery", "stationary", "静止的"), ("穿过", "through", "though", "虽然"),
    ("经过（过去式）", "passed", "past", "过去"), ("相信（动词）", "believe", "belief", "信念（名词）"),
    ("花费（时间）", "spend", "cost", "花费（钱，主语是物）"), ("睡着", "fall asleep", "sleep", "睡觉"),
    ("到达（城市）", "arrive in", "reach", "到达（后面直接跟地点）"), ("服装", "clothes", "cloths", "布料"),
    ("合适（尺码）", "fit", "suit", "相配（颜色、款式）"), ("钥匙", "key", "keyboard", "键盘"),
    ("药店", "chemist’s", "chemistry", "化学"), ("餐馆", "restaurant", "canteen", "食堂"),
    ("毕业", "graduate", "grade", "年级、成绩"), ("旅行（名词）", "trip", "trap", "陷阱"),
    ("经验、经历", "experience", "experiment", "实验"), ("发明", "invent", "discover", "发现（本来就有的东西）"),
    ("地址", "address", "dress", "连衣裙"), ("交通（车辆往来）", "traffic", "transport", "运输"),
    ("厨房", "kitchen", "chicken", "鸡"), ("三十", "thirty", "thirteen", "十三"),
    ("衣服（总称）", "clothing", "cloth", "布"), ("合适的、恰当的", "proper", "property", "财产"),
    ("提高", "raise", "rise", "上升（不及物）"), ("躺", "lie", "lay", "放置"),
]

# 短语动词：中文意思
PHRASAL_L1 = {
    "look after": "照顾", "give up": "放弃、戒掉", "find out": "查明、发现", "put on": "穿上", "take off": "脱下",
    "turn on": "打开（电器）", "turn off": "关掉（电器）", "look up": "查（词典）", "get on with": "与……相处",
    "run out of": "用完", "come across": "偶然遇到", "set off": "出发", "pick up": "接（某人）",
    "look forward to": "盼望", "grow up": "长大", "break down": "出故障", "fill in": "填写", "go on": "继续",
    "wake up": "醒来", "get up": "起床", "sit down": "坐下", "call back": "回电话", "throw away": "扔掉",
    "put off": "推迟", "carry on": "继续", "show off": "炫耀", "make up": "编造", "check in": "办理入住、登机手续",
    "turn down": "调低（音量）", "look for": "寻找",
}

# 中国学生常见的错误：(正确的句子, [错误的句子], 解析的键)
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
       ("My sister is a teacher. She works in Beijing.", ["My sister is a teacher. He works in Beijing.", "My sister is teacher. She works in Beijing.", "My sister is a teacher. Her works in Beijing."], "he_she"),
       ("You should take this medicine.", ["You should eat this medicine.", "You should drink this medicine.", "You should take this medicines."], "take_medicine")]

# 情景：与 en_read.Read.SIT 的键相同；错误的说法取自中国学生常见的错误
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

# 对话：回答改成中国的
DIA_FIX = {"I’m from Germany.": "I’m from China."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "cn"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return CN.get(w)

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
        return clock(h % 12 or 12, m, 170, label="钟面")

    def label_svg(self, svg):
        return svg


P = Pack()
