# -*- coding: utf-8 -*-
"""
Language pack: 日本語 for the English generators (en_core, en_vocab, en_read).
指示と解説は日本語、短い文で（です・ます）。英語の語は “ ” で囲む。
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # 指示
    "fill": "空らんに入る語句は？", "fill_neg": "否定文になるように、空らんに入る語句は？", "fill_q": "疑問文を完成させましょう：", "fill_fact": "空らんに入る語句は？",
    "fill_wh": "空らんに入る疑問詞は？", "fill_plural": "“{w}” の複数形を入れましょう：", "fill_tag": "空らんに入る付加疑問は？",
    "fill_article": "空らんに入る冠詞は？", "no_article": "冠詞なし",
    "which_right": "正しい文は？", "which_q": "正しい疑問文は？", "which_order": "語順が正しい文は？",
    "answer": "合う答えは？", "ff_to_en": "「{w}」— 正しい英語では？", "ff_to_l1": "英語の “{w}” の意味は？",
    "ff_e": "「{w}」= {good}。注意：{false} は「{l1f}」という意味です。", "ff_e2": "{w} =「{l1f}」。注意：「{l1}」は英語で {good} です。",
    "which_word": "説明に合う語は？", "look": "絵を見ましょう：", "what_time": "何時ですか？",
    "plural": "“{w}” の複数形は？", "he_form": "he, she, it のときの “{w}” の形は？",
    "ing_form": "“{w}” の -ing 形は？", "past_of": "“{w}” の過去形は？",
    "pp_of": "“{w}” の過去分詞は？", "comp_of": "“{w}” の比較級は？",
    "sup_of": "“{w}” の最上級は？", "a_an_q": "正しい形は？",
    "num_word": "{n} — 英語で書くと？", "word_num": "“{w}” — どの数？", "ord_word": "{n} — 英語の語で書くと？",
    "ord_short": "“{w}” を数字で略して書くと？", "say_date": "日付 {d} — 英語で言うと？", "say_price": "{n} — どう言いますか？",
    "day_after": "{w} の次の日は？", "month_after": "{w} の次の月は？", "month_n": "1年の {n} 番目の月は？",
    "spell_right": "つづりが正しい語は？", "to_passive": "次の文を受け身（受動態）にすると？“{s}”",
    "report": "{n}：“{d}”", "report_q": "{n} の質問：“{d}”", "report_cmd": "{n}：“{d}”",
    "near": "近くのもの", "far": "遠くのもの", "plural_w": "複数", "singular_w": "単数",
    # be, have got
    "be": "主語が {subj} → {form}：{s}（I → am、he/she/it → is、you/we/they → are）",
    "be_neg": "be動詞の否定：am not, isn’t, aren’t。{s}",
    "be_q": "疑問文では be動詞を主語の前に出します：{s}",
    "be_short": "be動詞で短く答えます：{s} Yes で答えるときは短縮しません（Yes, I am）。",
    "have_got": "he, she, it → has got、それ以外 → have got：{s}",
    "have_got_neg": "否定：hasn’t got（he, she, it）、それ以外は haven’t got。{s}",
    "have_got_q": "have got の疑問文：Has/Have を文の先頭に、got は主語のあと。{s}",
    # 複数形
    "plural_s": "ふつうは -s：{sg} → {pl}。",
    "plural_es": "s, x, ch, sh, o で終わる語は -es：{sg} → {pl}。",
    "plural_ies": "子音字 + y → y を i に変えて -es：{sg} → {pl}。",
    "plural_ves": "-f, -fe で終わる一部の語 → -ves：{sg} → {pl}。",
    "plural_irr": "不規則な複数形。覚えましょう：{sg} → {pl}。",
    "plural_same": "単数と複数が同じ形：one {sg}, two {pl}。",
    # a / an
    "a_an_an": "母音の音で始まる語の前 → an：{s}。", "a_an_a": "子音の音で始まる語の前 → a：{s}。つづりではなく音で決めます。",
    # 所有
    "poss_det": "“{who}” の所有格：“{form}”。",
    "gen_sg": "’s で「～の」を表します：{s}。", "gen_pl": "-s で終わる複数名詞はアポストロフィだけ：{s}。", "gen_irr": "-s で終わらない複数名詞は ’s：{s}。",
    "demonstr": "{near}、{pl} → {form}。（this/that は単数、these/those は複数。this/these は近く、that/those は遠く）",
    # 現在形
    "ps_3sg": "he, she, it のときは -s を忘れずに！ {s}",
    "ps_base": "主語が {subj} のとき、動詞に -s はつけません：{s}",
    "ps_spell": "{w} → {form}。s, x, ch, sh, o で終わる語は -es、子音字 + y は -ies。",
    "ps_neg": "現在形の否定：doesn’t（he, she, it）、それ以外は don’t + 動詞の原形。{s}",
    "ps_q": "現在形の疑問文：Does（he, she, it）または Do + 動詞の原形：{s}",
    "ps_short": "do/does で短く答えます：{s}",
    "freq": "頻度を表す副詞は一般動詞の前：{s}",
    "freq_be": "be動詞（am, is, are）があるときは、頻度の副詞は be動詞のあと：{s}",
    # can
    "can_fact": "{s}", "can_form": "can のあとは動詞の原形（to も -s もつけない）：{s}",
    "can_q": "can の疑問文：can を文の先頭に。do は使いません：{s}", "can_short": "can で短く答えます：{s}",
    # 疑問詞
    "wh_what": "What = 何。{s}", "wh_where": "Where = どこ。{s}", "wh_when": "When = いつ。{s}", "wh_who": "Who = だれ。{s}",
    "wh_why": "Why = なぜ。答えはふつう Because で始めます。{s}", "wh_how": "How = どのように。{s}", "wh_how_old": "How old = 何歳。{s}",
    "wh_how_many": "How many = いくつ（数えられるもの）。{s}", "wh_how_much": "How much = どのくらい（数えられないもの）、いくら（値段）。{s}", "wh_whose": "Whose = だれの。{s}",
    "wh_which": "Which = どちら（いくつかの中から選ぶとき）。{s}", "wh_what_time": "What time = 何時。{s}", "wh_how_often": "How often = どのくらいの頻度で。{s}",
    "wh_how_long": "How long = どのくらいの間。{s}",
    # 前置詞
    "pt_at": "at：時刻や決まった時点（at night, at the weekend）：{s}",
    "pt_on": "on：曜日と日付：{s}", "pt_in": "in：月、年、季節、一日の時間帯（午前、午後、夕方）：{s}",
    "pp_place": "場所を表す正しい語：“{w}”。",
    # 現在進行形
    "prog": "現在進行形：am/is/are + -ing。今していること。{s}",
    "ing_spell": "{w} → {form}。発音しない e はとる、-ie は -y に、短い強い音節は最後の子音字を重ねます。",
    "prog_q": "疑問文：am/is/are を主語の前に：{s}", "prog_neg": "否定：am not, isn’t, aren’t + -ing：{s}",
    "sop_now": "“{sig}” → 今していること → 現在進行形。",
    "sop_hab": "“{sig}” → 習慣 → 現在形。",
    # 過去形
    "was_were": "be動詞の過去形：was（I, he, she, it）、were（you, we, they）。{s}",
    "past_reg": "規則動詞：-ed をつけます（{w} → {form}）。{s}", "past_irr": "不規則動詞：{w} → {form}。{s}",
    "past_neg": "過去形の否定：didn’t + 動詞の原形。{s}", "past_q": "過去形の疑問文：Did + 動詞の原形。{s}",
    "past_prog": "過去進行形（was/were + -ing）：そのとき続いていたこと：{s}",
    "when_while_when": "when のあとはふつう、短く突然起きたこと：{s}",
    "when_while_while": "while のあとは、そのとき続いていた長い動作：{s}",
    # some / any, much / many
    "sa_pos": "肯定文 → some：{s}", "sa_neg": "否定文 → any：{s}", "sa_q": "疑問文 → any：{s}",
    "sa_offer": "すすめるときや頼むとき → some：{s}",
    "mm_count": "“{w}” → 数えられる名詞 → many。", "mm_unc": "“{w}” → 数えられない名詞 → much。",
    "mm_lot": "肯定文では a lot of をよく使います：a lot of {w}。",
    "fl_count": "“{w}” → 数えられる名詞 → (a) few。a few = 少しある、few = ほとんどない。", "fl_unc": "“{w}” → 数えられない名詞 → (a) little。a little = 少しある、little = ほとんどない。",
    # 比較
    "comp_short": "短い形容詞：-er。{w} → {form}。", "comp_y": "子音字 + y：y を i に変えて -er：{w} → {form}。",
    "comp_double": "短い強い音節：最後の子音字を重ねます：{w} → {form}。", "comp_e": "-e で終わる語は -r だけ：{w} → {form}。",
    "comp_long": "長い形容詞：more + 形容詞：{w} → {form}。", "comp_irr": "不規則：{w} → {form}。",
    "sup_short": "短い形容詞：the …-est。{w} → {form}。", "sup_y": "子音字 + y：y を i に変えて -est：{w} → {form}。",
    "sup_double": "短い強い音節：最後の子音字を重ねます：{w} → {form}。", "sup_e": "-e で終わる語は -st だけ：{w} → {form}。",
    "sup_long": "長い形容詞：the most + 形容詞：{w} → {form}。", "sup_irr": "不規則：{w} → {form}。",
    "than": "くらべるときの「～より」= than（then ではない）：{s}", "as_as": "「～と同じくらい…」= as … as：{s}",
    # 未来
    "going_to": "be going to：予定。am/is/are going to + 動詞の原形。{s}",
    "going_sign": "今見ていて、起こりそうなのがはっきりしているとき → be going to。",
    "will_pred": "will：予想：{s}", "will_offer": "will：手伝いを申し出るとき：{s}",
    "will_spont": "will：その場で決めたこと：{s}", "will_promise": "will：約束：{s}", "will_fact": "will：未来の事実：{s}",
    "fut_arr": "現在進行形：もう決まっている予定や約束：{s}",
    "fut_timetable": "現在形：時刻表や決まった日程：{s}",
    # 代名詞
    "obj_pron": "“{w}” の目的格：“{form}”。", "poss_pron": "名詞をつけずに使う形 → “{form}”：It’s {det} {w} → It’s {form}。",
    "reflex": "再帰代名詞：{form}。{s}",
    # 現在完了
    "presperf": "現在完了：have/has + 過去分詞（{w} → {form}）。{s}",
    "pp_irr": "不規則動詞：{w} – {p} – {form}。",
    "since": "since + 始まった時（いつから？）：since {w}。{s}", "for": "for + 期間（どのくらいの間？）：for {w}。{s}",
    "adv_ever": "ever = 今までに一度でも（疑問文）：{s}", "adv_never": "never = 一度も～ない：{s}", "adv_already": "already = もう、すでに：{s}",
    "adv_yet_q": "yet = もう（疑問文、文の最後）：{s}", "adv_yet_neg": "not … yet = まだ～ない：{s}", "adv_just": "just = ちょうど今：{s}",
    "pop_past": "“{sig}” → 過去のはっきりした時 → 過去形。",
    "pop_perf": "“{sig}” → 現在完了といっしょに使う語。",
    "ppp": "現在完了進行形：今まで続いていること。have/has been + -ing（{form}）。",
    "pastperf": "過去完了（had + 過去分詞）：過去のある時より前に起きたこと：{s}",
    # 条件文
    "if1_if": "if を使う条件文（起こりうること）：if の節は現在形（will は使わない）：{s}",
    "if1_main": "if を使う条件文（起こりうること）：主節は will + 動詞の原形：{s}",
    "if2_if": "仮定法過去：if の節は過去形：{s}", "if2_main": "仮定法過去：主節は would + 動詞の原形：{s}",
    "if3_if": "仮定法過去完了：if の節は過去完了（had + 過去分詞）：{s}",
    "if3_main": "仮定法過去完了：主節は would have + 過去分詞：{s}",
    # 副詞
    "adv_ly": "副詞は動作のしかたを表します：{w} → {form}。", "adv_irr": "不規則な副詞：{w} → {form}。",
    "aoa_link": "be, look, feel, taste, smell などの動詞のあとは形容詞：{s}",
    "aoa_verb": "動詞を説明するのは副詞：{s}", "aoa_noun": "名詞の前は形容詞：{s}",
    # 関係詞
    "rel_person": "人 → who：{s}", "rel_thing": "もの、動物 → which：{s}", "rel_whose": "whose = ～の（+ 名詞）：{s}",
    "rel_place": "場所 → where：{s}",
    "contact_ok": "ここでは関係代名詞が目的語 → 省略できます。{s}",
    "contact_no": "ここでは関係代名詞が主語 → 省略できません。{s}",
    # 助動詞
    "mod_mustnt": "mustn’t = ～してはいけない（禁止）：{s}", "mod_donthave": "don’t have to = ～しなくてよい：{s}", "mod_must": "must = ～しなければならない：{s}",
    "mod_can_perm": "Can/May I …? = ～してもいいですか？ {s}", "mod_neednt": "needn’t = ～する必要はない：{s}",
    "mod_have_to": "have to/has to = ～しなければならない（状況から必要）：{s}", "mod_could": "could = ～できた（can の過去）：{s}", "mod_had_to": "had to = ～しなければならなかった：{s}",
    "mod_should": "should = ～したほうがよい（助言）：{s}", "mod_shouldnt": "shouldn’t = ～しないほうがよい：{s}",
    "mod_be_able": "未来のことは can のかわりに will be able to：{s}", "mod_be_able_past": "過去に一度できたこと：was/were able to。{s}",
    "mod_cant": "can’t = ～できない：{s}", "mod_not_allowed": "not be allowed to = ～することは許されていない：{s}", "mod_be_allowed": "未来の許可：will be allowed to。{s}",
    # 受け身
    "pass_pres": "現在形の受け身：am/is/are + 過去分詞。{s}", "pass_past": "過去形の受け身：was/were + 過去分詞。{s}",
    "pass_fut": "未来の受け身：will be + 過去分詞。{s}", "pass_prog": "現在進行形の受け身：am/is/are being + 過去分詞。{s}",
    "pass_perf": "現在完了の受け身：has/have been + 過去分詞。{s}", "pass_mod": "助動詞のある受け身：助動詞 + be + 過去分詞。{s}",
    "pass_pastprog": "過去進行形の受け身：was/were being + 過去分詞。{s}", "pass_pastperf": "過去完了の受け身：had been + 過去分詞。{s}",
    "pass_rule": "目的語が主語になり、be動詞はもとの時制で、そして過去分詞。する人は by で：{s}",
    # 間接話法
    "rs_is_was": "時制を一つ過去にずらします：am/is → was。代名詞も変わります。{s}", "rs_pres_past": "現在形 → 過去形。{s}",
    "rs_can_could": "can → could。{s}", "rs_will_would": "will → would。{s}", "rs_perf_pastperf": "現在完了 → 過去完了。{s}",
    "rs_past_pastperf": "過去形 → 過去完了。{s}", "rs_prog": "現在進行形 → 過去進行形。{s}", "rs_must": "must → had to。{s}",
    "rs_q": "間接疑問文はふつうの文の語順（主語 + 動詞）。yes/no で答える質問は if で。{s}",
    "rs_cmd": "命令を伝えるとき：told + 人 + to + 動詞の原形。否定は not to。{s}",
    # 動名詞 / 不定詞
    "gerund_verb": "“{w}” のあとは -ing 形：{s}", "inf_verb": "“{w}” のあとは to + 動詞の原形：{s}",
    "gerund_prep": "前置詞（ここでは “{w}”）のあとは -ing 形：{s}",
    # 付加疑問
    "tag_pos": "肯定文 → 否定の付加疑問。同じ助動詞を使います：{s}",
    "tag_neg": "否定文 → 肯定の付加疑問：{s}", "tag_special": "特別な場合：{s}",
    # 接続詞
    "link_reason": "because = ～なので：{s}", "link_contrast": "but = しかし：{s}", "link_although": "although/even though = ～だけれども（+ 文）：{s}",
    "link_however": "However = しかし（文の初め、あとにコンマ）：{s}", "link_despite": "despite = ～にもかかわらず（+ 名詞か -ing 形）：{s}",
    "link_result": "so = だから：{s}", "link_or": "or = または：{s}", "link_therefore": "Therefore = したがって：{s}",
    "link_whereas": "whereas = 一方で（対比）：{s}", "link_so_that": "so that = ～するように：{s}", "link_then": "Then = それから：{s}",
    "link_moreover": "Moreover = さらに：{s}", "link_unless": "unless = ～しない限り：{s}",
    "word_order": "語順：主語 – 動詞 – 目的語 – 場所 – 時：{s}",
    # 冠詞
    "art_general": "一般的な話 → 冠詞なし：{s}", "art_general_pl": "複数名詞で一般的な話 → 冠詞なし：{s}",
    "art_unique": "一つしかないもの → the：{s}", "art_sport": "スポーツ → 冠詞なし：{s}",
    "art_instrument": "楽器 → the：{s}", "art_institution": "go to school, be in hospital → 冠詞なし：{s}",
    "art_specific": "どれのことかわかっている特定のもの → the：{s}", "art_job": "職業 → a/an：{s}", "art_meal": "食事の名前 → 冠詞なし：{s}",
    "art_river": "川の名前 → the：{s}", "art_country": "ほとんどの国名 → 冠詞なし：{s}", "art_country_the": "States, Kingdom, Republic がつく国名 → the：{s}",
    # 数、日付、時刻、お金
    "num": "{n} = {w}", "ord": "{n} = {w}。特別な形：first, second, third, fifth, ninth, twelfth。",
    "date": "日付は序数で言います：{s}", "days_list": "曜日：Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday。",
    "months_list": "月：January, February, March, April, May, June, July, August, September, October, November, December。",
    "cap_days": "英語では曜日と月は大文字で始めます：{w}。",
    "time_oclock": "ちょうどの時刻：… o’clock。", "time_half": "注意：half past three = 3時30分。",
    "time_qtr": "quarter past = 15分すぎ、quarter to = 15分前。", "time_5": "30分までは … past、30分をすぎたら … to。",
    "price": "値段：{s}",
    # 語彙
    "v_to_en": "「{w}」— 英語では？", "v_to_l1": "“{w}” の意味は？", "v_means": "{w} = {tr}",
    "v_odd": "仲間はずれの語は？", "v_odd_e": "“{w}”：{g}。ほかは：{g2}。",
    "v_group": "“{w}” はどのテーマ？", "v_group_e": "{w} = {tr}（テーマ：{g}）",
    "v_spell": "「{tr}」— 英語のつづりは？", "v_spell_e": "正しいつづり：“{w}”（{tr}）。",
    # 読解、会話、場面
    "read": "文を読んで、問いに答えましょう：", "rd_e": "本文にこう書いてあります：“{s}”", "rd_true": "この文だけが本文の内容と合っています。",
    "rd_text": "答えは本文の中にあります。",
    "dia": "合う答えは？", "dia_e": "“{a}” → 答え：“{b}”",
    "sit_q": "{s}何と言いますか？", "sit_e": "正しい言い方：“{s}” {why}",
    "sit_cola": "カフェでコーラを注文します。", "sit_late": "授業に遅れました。",
    "sit_way_station": "道で駅への行き方をたずねます。", "sit_price": "品物の値段を知りたいです。",
    "sit_name": "新しい友だちの名前を知りたいです。", "sit_repeat": "よく聞こえなかったので、もう一度言ってもらいます。",
    "sit_spell": "語のつづりを知りたいです。", "sit_help": "助けてほしいので、お願いします。",
    "sit_birthday": "今日は友だちの誕生日です。", "sit_toilet": "トイレをさがしています。",
    "sit_open_window": "とても暑いです。窓を開けてもいいかたずねます。", "sit_understand": "質問がわかりませんでした。",
    "sit_meet": "新しい友だちにはじめて会って、あいさつします。", "sit_thanks": "とても感謝しています。",
    "sit_weather": "今日の天気をたずねます。", "sit_hungry": "おなかがすいたと言います。", "sit_cold_room": "寒いと言います。",
    "sit_age": "13歳だと言います。", "sit_like_better": "コーヒーより紅茶のほうが好きだと言います。",
    "sit_look_forward": "ペンフレンドに、会えるのを楽しみにしていると書きます。", "sit_borrow": "友だちの自転車を借りたいです。",
    "sit_since_years": "ここに3年住んでいると言います。", "sit_become": "獣医になりたいと言います。",
    "sit_get_present": "誕生日に自転車をもらったと言います。", "sit_mobile": "友だちの携帯電話を少し使いたいです。",
    "sit_ticket": "ロンドン行きの片道切符を買います。", "sit_menu": "レストランでメニューを見たいです。",
    "sit_cheaper": "店の品物が高すぎます。もっと安いものがあるかたずねます。", "sit_ill": "体の調子がよくないと言います。",
    "sit_agree": "賛成だと言います。", "sit_opinion": "そのアイデアはとてもいいと思うと言います。",
    "sit_wait": "少し待ってほしいと、ていねいにたのみます。",
    "why_cola": "please をつけるとていねいになります。", "why_name": "名前は What’s your name? でたずねます。",
    "why_price": "値段：How much is …? “How much costs …” は語順がまちがいです。",
    "why_weather": "What’s the weather like?（How … like とは言いません）。", "why_hungry": "I’m hungry（hungry は形容詞なので be動詞といっしょに）。",
    "why_cold_room": "I’m cold（have ではなく be動詞）。", "why_age": "年齢は be動詞で：I’m thirteen (years old)。",
    "why_like_better": "prefer … to … = …より…のほうが好き。", "why_look_forward": "look forward to のあとは -ing 形。",
    "why_borrow": "borrow = 借りる、lend = 貸す。", "why_since_years": "期間は for、そして現在完了。",
    "why_become": "職業の前には a/an：become a vet。", "why_get_present": "「プレゼントをもらった」= I got a present。",
    "why_mobile": "携帯電話は mobile (phone)。“handphone” は英語ではありません。", "why_menu": "レストランのメニューは the menu。",
    "why_agree": "agree は動詞：I agree（am はつけません）。", "why_opinion": "「私の考えでは」= in my opinion。",
    "why_ill": "I don’t feel well（me はつけません）。", "why_thanks": "Thank you very much が自然です。",
    "why_meet": "meet = 会う、meat = 肉。", "why_understand": "否定は don’t：I don’t understand。",
    "v_colour_q": "何色ですか？", "v_what_is": "英語では？", "v_weather_q": "どんな天気ですか？", "v_pic_label": "絵",
}

T.update({
    "phrasal_q": "句動詞を入れましょう（{de}）：", "phrasal": "{w} = {de}。うしろにつく語が動詞の意味を変えます：{s}",
    "wf_noun": "“{w}” の名詞の形は？", "wf_adj": "“{w}” の形容詞の形は？", "wf_opp": "“{w}” の反対の意味の語は？",
    "wf_person": "“{w}” → 人を表す名詞は？",
    "wf_e_noun": "{w} → {form}。名詞はよく -tion, -ment, -ness, -ity, -dom, -ship, -hood で作ります。",
    "wf_e_adj": "{w} → {form}。形容詞はよく -ful, -ous, -able, -al, -y で作ります。",
    "wf_e_opp": "{w} → {form}。反対の意味はよく un-, in-, im-, il-, ir-, dis-, mis- で作ります。どれを使うかは覚えましょう。",
    "wf_e_person": "{w} → {form}。人を表す名詞はよく -er, -or, -ist, -ian で作ります。",
    "part_q": "分詞を使って同じ意味を表した文は？“{s}”",
    "part_pres": "「～している」（who is … / who …）→ 現在分詞（-ing）：{s}",
    "part_past": "「～された」（which was … / which are …）→ 過去分詞：{s}",
    "part_adv": "二つの部分の主語が同じなら、片方を -ing 形にできます（否定：Not + -ing）：{s}",
    "part_adv_perf": "先に起きたこと（after he had …）→ Having + 過去分詞：{s}",
    "coll": "いっしょに使う語（コロケーション）。かたまりで覚えましょう：{s}",
    "wish_now": "今のことへの願い：I wish + 過去形（be はふつう were）：{s}",
    "wish_past": "過去のことへの後悔：I wish + 過去完了（had + 過去分詞）：{s}",
    "wish_would": "ほかの人の行動への不満：I wish + would + 動詞の原形：{s}",
    "report_time": "間接話法：{d}",
    "rs_time": "間接話法では、時や場所を表す語もよく変わります：{w} → {form}。",
    "formal_q": "改まった手紙やメールに合う言い方は？",
    "formal_greet": "相手の名前がわからないときの改まったあいさつ：{s}",
    "formal_close_ff": "“Dear Sir or Madam” で始めたら “Yours faithfully” で結びます：{s}",
    "formal_close_s": "“Dear Mr/Ms …”（名前）で始めたら “Yours sincerely” で結びます：{s}",
    "formal_purpose": "書く目的を、ていねいに完全な文で：{s}",
    "formal_end": "改まった結びの言葉：{s}",
    "formal_request": "命令ではなく would/could でていねいにたのみます：{s}",
    "formal_decline": "“I am afraid …” でていねいに断ります。短縮形は使いません：{s}",
    "formal_thanks": "もらった手紙に改まってお礼を言います：{s}",
    "formal_complain": "失礼な言葉を使わず、客観的に苦情を言います：{s}",
    "formal_attach": "添付ファイルを改まって知らせるとき：{s}",
    "formal_apology": "“apologise” で改まっておわびします：{s}",
    "formal_offer": "質問に答えると改まって申し出ます：{s}",
    "err_since_for": "「～して…になる」は for + 期間 + 現在完了（現在形ではない）。since のあとは始まった時：{s}",
    "err_look_forward": "look forward to + -ing（この to は前置詞）：{s}",
    "err_good_at": "「～が得意」= good at：{s}", "err_past": "yesterday があれば過去形。did のあとは動詞の原形：{s}",
    "err_ps_neg": "he/she/it：doesn’t + 動詞の原形（-s はつけない）：{s}", "err_there_are": "「～がある、いる」= there is/there are（have ではない）。people は複数：{s}",
    "err_interested": "「～に興味がある」= interested in（interesting = おもしろい）：{s}", "err_discuss": "discuss のあとは about をつけずにすぐ目的語：{s}",
    "err_age": "年齢は be動詞で：I’m 15 (years old)。“I have 15 years” とは言いません：{s}", "err_if1": "if の節には will を使いません：{s}",
    "err_word_order": "語順：主語 – 動詞 – 目的語/場所 – 方法 – 時。動詞と目的語をはなしません：{s}",
    "err_explain": "explain something to somebody（“explain me” ではない）：{s}",
    "err_than": "くらべるときの「～より」= than（as や then ではない）：{s}", "err_news": "news は英語では単数：{s}",
    "err_information": "information は数えられない名詞 → 複数形にせず、a もつけません：{s}", "err_advice": "advice は数えられない名詞。「一つの助言」= a piece of advice：{s}",
    "err_used_to": "be used to + -ing = ～に慣れている：{s}", "err_everybody": "everybody のあとの動詞は単数：{s}",
    "err_agree": "agree は動詞なので am はつけません：I agree with you：{s}", "err_make_let": "make/let + 人 + 動詞の原形（to はつけない）：{s}",
    "err_want_you": "want + 人 + to + 動詞の原形（“want that” ではない）：{s}", "err_afraid": "「～がこわい」= be afraid of：{s}",
    "err_depend": "「～しだいだ」= depend on（from ではない）：{s}", "err_enjoy": "enjoy のあとには目的語が必要です。「楽しく過ごす」= enjoy yourself：{s}",
    "err_any": "英語では否定を二重にしません：don’t … any：{s}", "err_lend": "lend = 貸す、borrow = 借りる：{s}",
    "err_people": "people は複数：people are：{s}", "err_job": "職業の前には a/an：{s}",
    "err_since_when": "「どのくらい（の間）～していますか」= How long have you …?（現在完了）：{s}",
    "err_listen": "listen to（～を聞く）：{s}", "err_wait": "wait for（～を待つ）：{s}",
    "err_say_tell": "tell + 人。say のすぐあとに人は来ません：{s}", "err_adj_plural": "英語の形容詞には複数形がありません：{s}",
    "err_adj_place": "形容詞は名詞の前：{s}", "err_ago": "「～前に」= … ago。過去形といっしょに：{s}",
    "err_hair": "hair（髪の毛全体）はふつう数えられない名詞：{s}", "err_furniture": "furniture（家具）は数えられない名詞：{s}",
    "err_homework": "homework（宿題）は数えられない名詞：{s}", "err_married": "「～と結婚している」= married to：{s}",
    "err_arrive": "arrive at（せまい場所）/ arrive in（都市、国）：{s}", "err_possessive": "体の部分を言うとき、英語では所有格を使います：{s}",
    "mperf_must": "must have + 過去分詞 = ～したにちがいない（過去についての確信）：{s}",
    "mperf_cant": "can’t have + 過去分詞 = ～したはずがない：{s}",
    "mperf_might": "might/may have + 過去分詞 = ～したかもしれない：{s}",
    "mperf_should": "should have + 過去分詞 = ～すべきだったのに（後悔、非難）：{s}",
    "mperf_shouldnt": "shouldn’t have + 過去分詞 = ～すべきではなかったのに：{s}",
    "mperf_could": "could have + 過去分詞 = ～できたのに（しなかった）：{s}",
    "num_sum": "英語で計算しましょう：", "num_sum_e": "{s}：英語で {w}",
    "err_when_as": "過去の「～したとき」= when：{s}",
    "err_make_do": "「宿題をする / まちがえる」= do homework / make a mistake：{s}",
    # 日本の生徒によくあるまちがい
    "err_bored": "人が退屈に感じるときは bored、退屈にさせるものは boring：{s}",
    "err_contact": "contact のあとは to をつけずにすぐ人：{s}",
    "err_enter": "enter のあとは into をつけずにすぐ場所：{s}",
    "err_go_home": "home の前に to はつけません：go home：{s}",
    "err_go_shopping": "「買い物に行く」= go shopping（to はつけない）：{s}",
    "err_resemble": "resemble のあとは with をつけずにすぐ人：{s}",
    "err_article": "数えられる名詞が一つのときは a/an が必要です（日本語には冠詞がないので、よく忘れます）：{s}",
    "err_take_medicine": "「薬を飲む」= take medicine（drink や eat ではない）：{s}",
    "err_play_ball": "スポーツの前に the はつけません：play football：{s}",
})

T.update({
    "adv_choose": "正しい文は？",
    "rv_q": "合う伝達動詞を使って言いかえましょう：{d}",
    "pr_q": "「～と言われている、～と考えられている」を表す受け身で：{d}",
    "inv": "否定や制限の意味の語（never, rarely, little, at no time, under no circumstances など）が文の初めに来ると、疑問文と同じ語順になります（助動詞 + 主語）：{s}",
    "inv_only": "Only then / Only when / Only by / Not until が文の初めに来ると、主節は疑問文の語順：{s}",
    "inv_notonly": "Not only が文の初めに：助動詞 + 主語、あとに but … also：{s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + 過去完了、語順は倒置（～するとすぐに…した）：{s}",
    "inv_so": "So + 形容詞が文の初めに：動詞 + 主語、あとに that：{s}",
    "inv_cond": "if を省いた改まった条件文：Had, Should, Were を文の初めに：{s}",
    "cleft_it": "強調構文 It is/was … that/who：強調したい部分を It is/was のあとに：{s}",
    "cleft_what": "What/All で始める強調 + is/was：私に必要なのは… = What I need is …：{s}",
    "mixed_pn": "混合した仮定法：条件は過去（if + 過去完了）、結果は今（would + 動詞の原形）：{s}",
    "mixed_np": "混合した仮定法：条件は今も続く状況（if + 過去形）、結果は過去（would have + 過去分詞）：{s}",
    "unreal_time": "It’s (high/about) time + 主語 + 過去形 = もう～してもいいころだ：{s}",
    "unreal_rather": "I’d rather + ほかの人 + 過去形 = あなたに～してほしい：{s}",
    "unreal_rather_self": "自分のこと：I’d rather + 動詞の原形（to はつけない）：{s}",
    "unreal_better": "had better（’d better）+ 動詞の原形（to はつけない）= ～したほうがいい：{s}",
    "unreal_asif": "as if / as though + 過去形（今の事実と反対）または過去完了（過去の事実と反対）：{s}",
    "unreal_suppose": "Suppose / Imagine + 過去形 = 仮定、あとに would：{s}",
    "fperf": "未来完了（will have + 過去分詞）：未来のある時までに終わっていること。よく by といっしょに：{s}",
    "fprog": "未来進行形（will be + -ing）：未来のある時にしている最中のこと：{s}",
    "rv_ing": "deny, admit, suggest + -ing 形：{s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + 動詞の原形：{s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + 人 + (not) to + 動詞の原形：{s}",
    "rv_prep": "動詞 + 前置詞（apologise for, accuse of, congratulate on, insist on, dream of）+ -ing 形：{s}",
    "rv_that": "complain, claim + that + 時制を一つ過去に（過去 → 過去完了）：{s}",
    "pr_inf": "伝達動詞の受け身：主語 + is said/believed/expected + to + 動詞の原形（同じ時か未来）：{s}",
    "pr_perf": "先に起きたことは to have + 過去分詞（受け身は to have been + 過去分詞）：{s}",
    "pr_prog": "進行中のこと：to be + -ing：{s}",
    "pr_it": "It を主語にした形：It is said/thought/known that …（～と言われている）：{s}",
    "dc_contrast": "対比：however, on the other hand, whereas：{s}",
    "dc_add": "追加：furthermore, moreover, in addition, what is more：{s}",
    "dc_result": "結果：as a result, therefore, so：{s}",
    "dc_cause": "原因：because, since + 文、because of, due to + 名詞：{s}",
    "dc_concession": "譲歩：although, even though + 文、despite, in spite of + 名詞、nevertheless は文の初めに：{s}",
    "dc_example": "例：for example, for instance, such as：{s}",
    "dc_conclusion": "結論：in conclusion, all things considered, to sum up：{s}",
    "dc_purpose": "目的：so that + 文、in order to + 動詞の原形：{s}",
    "dc_condition": "条件：unless（= if not）、provided that：{s}",
})

THEME = {"colours": "色", "school": "学用品", "animals": "動物", "family": "家族", "body": "体", "food": "食べ物と飲み物",
         "clothes": "衣服", "weather": "天気", "seasons": "季節", "house": "家", "free_time": "余暇とスポーツ",
         "town": "町", "transport": "乗り物", "jobs": "職業", "feelings": "気持ち", "subjects": "教科",
         "routine": "一日の生活", "holidays": "休暇と旅行", "media": "メディアと技術", "environment": "環境",
         "health": "健康", "shopping": "買い物", "verbs_basic": "動作", "adjectives": "形容詞",
         "work": "仕事と職場", "society": "社会と政治", "technology": "科学と技術",
         "global": "グローバル化と移住", "economy": "経済と金融"}

JA = {
    # work
    "job application": "就職の応募", "interview": "面接", "CV": "履歴書", "salary": "給料", "experience": "経験",
    "colleague": "同僚", "boss": "上司", "employee": "従業員", "part-time job": "アルバイト", "full-time job": "正社員の仕事",
    "skills": "技能、スキル", "career": "職業人生、キャリア", "work experience": "職場体験", "training": "研修、訓練", "company": "会社",
    "office": "事務所、オフィス", "apply": "応募する", "earn": "（お金を）かせぐ", "unemployed": "失業している", "qualifications": "資格",
    # society
    "government": "政府", "election": "選挙", "vote": "投票する", "law": "法律", "rights": "権利", "poverty": "貧困",
    "equality": "平等", "democracy": "民主主義", "citizen": "市民", "volunteer": "ボランティア", "charity": "慈善団体",
    "community": "地域社会", "protest": "抗議", "opinion": "意見", "discrimination": "差別", "tolerance": "寛容",
    "freedom of speech": "言論の自由", "politician": "政治家",
    # technology
    "invention": "発明", "research": "研究", "scientist": "科学者", "artificial intelligence": "人工知能", "robot": "ロボット",
    "data": "データ", "privacy": "プライバシー", "device": "機器", "experiment": "実験", "discovery": "発見", "software": "ソフトウェア",
    "network": "ネットワーク", "cyberbullying": "ネットいじめ", "fake news": "フェイクニュース", "online banking": "ネットバンキング", "screen time": "画面を見る時間",
    "virtual reality": "仮想現実", "update": "更新",
    # colours
    "red": "赤", "blue": "青", "green": "緑", "yellow": "黄色", "orange": "オレンジ色", "purple": "むらさき", "pink": "ピンク",
    "brown": "茶色", "black": "黒", "white": "白", "grey": "灰色",
    # school
    "pen": "ペン", "pencil": "えんぴつ", "rubber": "消しゴム", "ruler": "定規", "book": "本", "exercise book": "ノート", "schoolbag": "通学かばん",
    "pencil case": "筆箱", "desk": "机", "chair": "いす", "board": "黒板", "scissors": "はさみ", "glue": "のり",
    "sharpener": "えんぴつけずり", "classroom": "教室", "teacher": "先生", "timetable": "時間割", "felt tip": "サインペン", "calculator": "電卓",
    "dictionary": "辞書",
    # animals
    "dog": "犬", "cat": "ねこ", "horse": "馬", "cow": "牛", "pig": "ぶた", "sheep": "羊", "mouse": "ねずみ", "rabbit": "うさぎ",
    "bird": "鳥", "fish": "魚", "duck": "あひる", "frog": "かえる", "lion": "ライオン", "tiger": "とら", "elephant": "ぞう",
    "monkey": "さる", "giraffe": "きりん", "snake": "へび", "bear": "くま", "guinea pig": "モルモット", "hamster": "ハムスター",
    "chicken": "にわとり", "bee": "はち", "butterfly": "ちょう", "squirrel": "りす", "owl": "ふくろう",
    # family
    "mother": "母", "father": "父", "sister": "姉、妹", "brother": "兄、弟", "grandmother": "祖母",
    "grandfather": "祖父", "aunt": "おば", "uncle": "おじ", "cousin": "いとこ", "parents": "両親",
    "son": "息子", "daughter": "娘", "baby": "赤ちゃん", "grandparents": "祖父母", "twins": "ふたご",
    # body
    "head": "頭", "hair": "髪の毛", "eye": "目", "ear": "耳", "nose": "鼻", "mouth": "口", "tooth": "歯", "arm": "うで",
    "hand": "手", "finger": "指", "leg": "脚", "foot": "足", "knee": "ひざ", "back": "背中", "stomach": "おなか",
    "neck": "首", "shoulder": "かた", "face": "顔", "toe": "足の指",
    # food
    "bread": "パン", "butter": "バター", "cheese": "チーズ", "milk": "牛乳", "water": "水", "juice": "ジュース", "apple": "りんご",
    "banana": "バナナ", "orange juice": "オレンジジュース", "egg": "たまご", "potato": "じゃがいも", "carrot": "にんじん", "tomato": "トマト",
    "rice": "ご飯、米", "cake": "ケーキ", "chocolate": "チョコレート", "ice cream": "アイスクリーム", "sandwich": "サンドイッチ", "soup": "スープ",
    "tea": "紅茶", "sausage": "ソーセージ", "salad": "サラダ", "strawberry": "いちご", "honey": "はちみつ", "jam": "ジャム", "pasta": "パスタ",
    "biscuit": "ビスケット", "pear": "洋なし", "grapes": "ぶどう", "onion": "たまねぎ", "meat": "肉", "sweets": "あめ、おかし",
    # clothes
    "T-shirt": "Tシャツ", "jumper": "セーター", "trousers": "ズボン", "jeans": "ジーンズ", "skirt": "スカート", "dress": "ワンピース",
    "shoes": "くつ", "socks": "くつ下", "jacket": "上着、ジャケット", "coat": "コート", "hat": "ぼうし", "cap": "野球ぼう", "scarf": "マフラー",
    "gloves": "手ぶくろ", "boots": "ブーツ", "shorts": "半ズボン", "shirt": "シャツ", "pyjamas": "パジャマ", "trainers": "運動ぐつ", "swimsuit": "水着",
    # weather
    "sunny": "晴れた", "rainy": "雨の", "snowy": "雪の", "windy": "風の強い", "cloudy": "くもった", "foggy": "霧のかかった",
    "stormy": "あらしの", "hot": "暑い", "cold": "寒い", "warm": "あたたかい", "rain": "雨", "snow": "雪", "wind": "風",
    "cloud": "雲", "thunderstorm": "雷雨", "rainbow": "にじ",
    "spring": "春", "summer": "夏", "autumn": "秋", "winter": "冬",
    # house
    "kitchen": "台所", "bathroom": "浴室", "bedroom": "寝室", "living room": "居間", "garden": "庭", "hall": "玄関ホール",
    "stairs": "階段", "window": "窓", "door": "ドア", "wall": "かべ", "floor": "床", "roof": "屋根", "garage": "車庫",
    "bed": "ベッド", "sofa": "ソファー", "table": "テーブル", "cupboard": "食器棚", "wardrobe": "洋服だんす", "shelf": "たな", "lamp": "電気スタンド",
    "fridge": "冷蔵庫", "cooker": "コンロ", "shower": "シャワー", "bath": "浴そう", "armchair": "ひじかけいす", "carpet": "じゅうたん",
    # free time
    "football": "サッカー", "tennis": "テニス", "swimming": "水泳", "riding": "乗馬", "reading": "読書", "dancing": "ダンス",
    "painting": "絵をかくこと", "cycling": "サイクリング", "skating": "スケート", "chess": "チェス", "guitar": "ギター", "piano": "ピアノ",
    "drums": "ドラム", "basketball": "バスケットボール", "hockey": "ホッケー", "volleyball": "バレーボール", "judo": "柔道", "climbing": "クライミング",
    "gymnastics": "体操", "skiing": "スキー",
    # town
    "station": "駅", "bus stop": "バス停", "supermarket": "スーパーマーケット", "baker’s": "パン屋", "library": "図書館",
    "museum": "博物館", "hospital": "病院", "police station": "警察署", "post office": "郵便局", "cinema": "映画館",
    "park": "公園", "church": "教会", "swimming pool": "プール", "café": "カフェ", "bank": "銀行", "sports centre": "スポーツセンター",
    "shopping centre": "ショッピングセンター", "bridge": "橋", "street": "通り", "zoo": "動物園", "town hall": "市役所", "chemist’s": "薬局",
    # transport
    "car": "車", "bus": "バス", "train": "電車", "bike": "自転車", "plane": "飛行機", "ship": "船", "underground": "地下鉄",
    "taxi": "タクシー", "tram": "路面電車", "motorbike": "オートバイ", "lorry": "トラック", "boat": "ボート", "helicopter": "ヘリコプター",
    "scooter": "キックボード",
    # jobs
    "doctor": "医者", "nurse": "看護師", "police officer": "警察官", "firefighter": "消防士", "vet": "獣医", "farmer": "農家の人",
    "cook": "料理人", "baker": "パン職人", "shop assistant": "店員", "pilot": "パイロット", "bus driver": "バスの運転手",
    "mechanic": "整備士", "hairdresser": "美容師", "waiter": "ウェイター", "engineer": "技術者", "artist": "芸術家",
    "journalist": "記者", "dentist": "歯医者", "lawyer": "弁護士",
    # feelings
    "happy": "うれしい", "sad": "悲しい", "angry": "おこった", "tired": "つかれた", "hungry": "おなかがすいた", "thirsty": "のどがかわいた",
    "bored": "退屈した", "excited": "わくわくした", "scared": "こわがった", "nervous": "緊張した", "proud": "ほこらしい", "surprised": "おどろいた",
    "worried": "心配した", "lonely": "さびしい",
    # subjects
    "maths": "数学", "English": "英語", "German": "ドイツ語", "art": "美術", "music": "音楽", "PE": "体育", "history": "歴史",
    "geography": "地理", "biology": "生物", "chemistry": "化学", "physics": "物理", "French": "フランス語", "RE": "宗教",
    "drama": "演劇", "computing": "情報",
    # routine
    "get up": "起きる", "get dressed": "服を着る", "have breakfast": "朝ごはんを食べる", "go to school": "学校に行く", "have lunch": "昼ごはんを食べる",
    "do homework": "宿題をする", "watch TV": "テレビを見る", "go to bed": "寝る", "brush your teeth": "歯をみがく", "have a shower": "シャワーをあびる",
    "tidy your room": "部屋をかたづける", "feed the cat": "ねこにえさをやる", "walk the dog": "犬を散歩させる", "make your bed": "ベッドを整える", "have dinner": "夕ごはんを食べる",
    # holidays
    "beach": "浜辺", "sea": "海", "mountain": "山", "river": "川", "lake": "湖", "forest": "森", "island": "島",
    "tent": "テント", "suitcase": "スーツケース", "passport": "パスポート", "ticket": "切符", "map": "地図", "hotel": "ホテル", "campsite": "キャンプ場",
    "sightseeing": "観光", "souvenir": "おみやげ", "sunglasses": "サングラス", "postcard": "はがき",
    # media
    "smartphone": "スマートフォン", "laptop": "ノートパソコン", "screen": "画面", "keyboard": "キーボード", "app": "アプリ", "website": "ウェブサイト",
    "password": "パスワード", "message": "メッセージ", "download": "ダウンロードする", "charger": "充電器", "headphones": "ヘッドホン",
    "social media": "SNS", "selfie": "自撮り", "printer": "プリンター", "search engine": "検索エンジン", "battery": "電池",
    # environment
    "pollution": "汚染", "rubbish": "ごみ", "recycling": "リサイクル", "climate change": "気候変動", "energy": "エネルギー",
    "waste": "むだ、廃棄物", "plastic": "プラスチック", "solar power": "太陽光発電", "flood": "洪水", "drought": "干ばつ", "environment": "環境",
    "protect": "守る", "wind farm": "風力発電所", "greenhouse gas": "温室効果ガス", "deforestation": "森林伐採",
    "endangered species": "絶滅危惧種", "public transport": "公共交通機関", "renewable energy": "再生可能エネルギー",
    # health
    "headache": "頭痛", "a cold": "かぜ", "fever": "熱", "cough": "せき", "sore throat": "のどの痛み", "medicine": "薬",
    "appointment": "予約", "injury": "けが", "stomach ache": "腹痛", "plaster": "ばんそうこう", "temperature": "体温",
    "toothache": "歯痛", "healthy": "健康な", "ill": "病気の",
    # shopping
    "price": "値段", "cheap": "安い", "expensive": "高い（値段）", "receipt": "レシート", "size": "サイズ", "try on": "試着する",
    "change": "おつり", "sale": "セール", "cash": "現金", "credit card": "クレジットカード", "customer": "客", "changing room": "試着室",
    "discount": "割引", "pay": "お金をはらう", "queue": "列に並ぶ",
    # verbs
    "run": "走る", "jump": "とぶ", "swim": "泳ぐ", "sing": "歌う", "dance": "おどる", "read": "読む", "write": "書く", "draw": "（線で絵を）かく",
    "eat": "食べる", "drink": "飲む", "sleep": "眠る", "play": "遊ぶ", "listen": "聞く", "speak": "話す", "open": "開ける", "close": "閉める",
    "help": "手伝う", "buy": "買う", "ride": "乗る", "climb": "登る",
    # adjectives
    "big": "大きい", "small": "小さい", "old": "年をとった、古い", "new": "新しい", "young": "若い", "long": "長い", "short": "短い",
    "fast": "速い", "slow": "おそい", "easy": "かんたんな", "difficult": "むずかしい", "loud": "（音が）大きい", "quiet": "静かな",
    "clean": "きれいな（よごれていない）", "dirty": "よごれた", "full": "いっぱいの", "empty": "からの", "heavy": "重い", "light": "軽い", "strong": "強い",
    "weak": "弱い", "friendly": "親しみやすい", "funny": "おもしろい",
    # icons
    "flower": "花", "ball": "ボール", "cup": "カップ", "star": "星", "moon": "月", "umbrella": "かさ", "tree": "木",
    "house": "家", "heart": "ハート", "button": "ボタン",
    # global
    "globalisation": "グローバル化", "migration": "移住", "refugee": "難民", "immigrant": "移民", "asylum": "亡命",
    "border": "国境", "citizenship": "市民権", "human rights": "人権", "developing country": "発展途上国",
    "inequality": "不平等", "free trade": "自由貿易", "multinational company": "多国籍企業", "cultural diversity": "文化の多様性",
    "identity": "アイデンティティー", "integration": "社会への統合", "prejudice": "偏見", "minority": "少数派", "emigrate": "（外国へ）移住する",
    "native speaker": "母語話者", "heritage": "遺産",
    # economy
    "economy": "経済", "inflation": "物価の上昇", "unemployment": "失業", "tax": "税金", "income": "収入", "profit": "利益",
    "debt": "借金", "loan": "ローン", "interest rate": "金利", "budget": "予算", "consumer": "消費者",
    "supply and demand": "需要と供給", "market": "市場", "investment": "投資", "shareholder": "株主", "recession": "不景気",
    "wage": "賃金（時給、週給）", "economic growth": "経済成長", "industry": "産業", "bankruptcy": "倒産",
}

# 和製英語とまちがえやすい語：(日本語, 正しい英語, まちがえやすい英語, その英語の意味)
FALSE_FRIENDS = [
    ("ノートパソコン", "laptop", "notebook", "ノート、帳面"), ("カンニング", "cheating", "cunning", "ずるい"),
    ("コンセント", "socket", "consent", "同意"), ("ストーブ", "heater", "stove", "（料理用の）コンロ"),
    ("シャープペンシル", "mechanical pencil", "sharp", "するどい"), ("マンション", "apartment", "mansion", "大邸宅"),
    ("トレーナー（服）", "sweatshirt", "trainer", "トレーニングの指導者"), ("クレーム（苦情）", "complaint", "claim", "主張する"),
    ("（車の）ハンドル", "steering wheel", "handle", "取っ手"), ("サラリーマン", "office worker", "salary", "給料"),
    ("テンションが高い", "excited", "tension", "緊張"), ("スマート（体つき）", "slim", "smart", "頭がいい"),
    ("ナイーブ（傷つきやすい）", "sensitive", "naive", "世間知らずの"), ("ファイト！（がんばれ）", "Go for it!", "fight", "けんか"),
    ("トランプ", "cards", "trump", "切り札"), ("クーラー", "air conditioner", "cooler", "保冷箱"),
    ("（雑誌の）グラビア", "photo spread", "gravure", "グラビア印刷（印刷の方法）"), ("バイク", "motorbike", "bike", "自転車"),
    ("コンビニ", "convenience store", "convenient", "便利な"), ("ビニールぶくろ", "plastic bag", "vinyl", "ビニール樹脂、レコード"),
    ("ペーパーテスト", "written test", "paper", "紙"), ("ミシン", "sewing machine", "machine", "機械"),
    ("（パソコンの）デスクトップ型", "desktop computer", "desk", "机"), ("リフォーム（家の改装）", "renovation", "reform", "改革"),
    ("プリント（配られる紙）", "handout", "print", "印刷する"), ("（有名人の）サイン", "autograph", "sign", "標識"),
    ("シール", "sticker", "seal", "あざらし、封"), ("ジェットコースター", "roller coaster", "jet", "ジェット機"),
    ("フロント（ホテルの受付）", "reception", "front", "前"), ("（自転車の）パンク", "flat tyre", "punk", "パンク音楽"),
    ("借りる", "borrow", "lend", "貸す"), ("（テレビや試合を）見る", "watch", "see", "目に入る"),
]

# 句動詞：日本語の意味
PHRASAL_L1 = {
    "look after": "世話をする", "give up": "あきらめる、やめる", "find out": "（調べて）わかる", "put on": "着る", "take off": "ぬぐ",
    "turn on": "（電気などを）つける", "turn off": "（電気などを）消す", "look up": "（辞書で）調べる", "get on with": "～と仲よくやる",
    "run out of": "～を使い切る", "come across": "偶然出会う", "set off": "出発する", "pick up": "（人を）車でむかえに行く",
    "look forward to": "楽しみに待つ", "grow up": "大人になる、育つ", "break down": "故障する", "fill in": "（用紙に）記入する", "go on": "続ける",
    "wake up": "目が覚める", "get up": "起きる", "sit down": "すわる", "call back": "電話をかけなおす", "throw away": "捨てる",
    "put off": "延期する", "carry on": "続ける", "show off": "見せびらかす", "make up": "（話を）作り上げる", "check in": "チェックインする、搭乗手続きをする",
    "turn down": "（音量を）下げる", "look for": "さがす",
}

# 日本の生徒によくあるまちがい：(正しい文, [まちがった文], 解説のキー)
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
       ("You should take this medicine.", ["You should drink this medicine.", "You should eat this medicine.", "You should take this medicines."], "take_medicine"),
       ("He plays football after school.", ["He plays the football after school.", "He kicks the football after school.", "He plays a football after school."], "play_ball")]

# 場面：en_read.Read.SIT と同じキー。まちがった言い方は日本の生徒によくあるまちがいから
SIT = [
    ("cola", "Can I have a cola, please?", ["Give me a cola.", "I want cola.", "Where is a cola?"]),
    ("late", "Sorry I’m late.", ["Sorry, I’m lately.", "You are late.", "Sorry, I am later."]),
    ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
    ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much money is this cost?"]),
    ("name", "What’s your name?", ["What’s you name?", "Your name is what?", "What is your call?"]),
    ("repeat", "Could you say that again, please?", ["Can you repeat again, please?", "One more, please!", "Again!"]),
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

# 会話：答えを日本のものに
DIA_FIX = {"I’m from Germany.": "I’m from Japan."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "jp"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return JA.get(w)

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
        return clock(h % 12 or 12, m, 170, label="時計")

    def label_svg(self, svg):
        return svg


P = Pack()
