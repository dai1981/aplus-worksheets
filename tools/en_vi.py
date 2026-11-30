# -*- coding: utf-8 -*-
"""
Language pack: tiếng Việt (Việt Nam) for the English generators (en_core, en_vocab, en_read).
Hướng dẫn và giải thích bằng tiếng Việt, câu ngắn. Dấu ngoặc kép “ ”.
ERR・SIT の英語の文は en_cn と同じ（中国語話者と同じ間違いが多い：Mặc dù… nhưng, Vì… nên, mở đèn, rất thích, uống thuốc）。
"""
from ws_common import svg_wrap  # noqa: F401
import en_cn

T = {
    # Hướng dẫn
    "fill": "Điền vào chỗ trống:", "fill_neg": "Điền dạng phủ định:", "fill_q": "Hoàn thành câu hỏi:", "fill_fact": "Điền vào chỗ trống:",
    "fill_wh": "Thiếu từ để hỏi nào?", "fill_plural": "Điền dạng số nhiều của “{w}”:", "fill_tag": "Điền câu hỏi đuôi:",
    "fill_article": "Điền mạo từ:", "no_article": "không điền mạo từ",
    "which_right": "Câu nào đúng?", "which_q": "Câu hỏi nào đúng?", "which_order": "Câu nào có trật tự từ đúng?",
    "answer": "Câu trả lời nào phù hợp?", "ff_to_en": "“{w}” trong tiếng Anh là gì?", "ff_to_l1": "Từ tiếng Anh “{w}” nghĩa là gì?",
    "ff_e": "“{w}” là {good}. Dễ nhầm: {false} nghĩa là “{l1f}”.", "ff_e2": "{w} = “{l1f}”. Dễ nhầm: “{l1}” trong tiếng Anh là {good}.",
    "which_word": "Từ nào phù hợp với lời giải thích này?", "look": "Nhìn tranh:", "what_time": "Bây giờ là mấy giờ?",
    "plural": "Số nhiều của “{w}” là gì?", "he_form": "Với he, she, it, “{w}” có dạng gì?",
    "ing_form": "Dạng -ing của “{w}” là gì?", "past_of": "Dạng quá khứ của “{w}” là gì?",
    "pp_of": "Quá khứ phân từ (V3) của “{w}” là gì?", "comp_of": "Dạng so sánh hơn của “{w}” là gì?",
    "sup_of": "Dạng so sánh nhất của “{w}” là gì?", "a_an_q": "Dạng nào đúng?",
    "num_word": "Viết {n} bằng tiếng Anh như thế nào?", "word_num": "“{w}” là số mấy?", "ord_word": "Viết {n} bằng chữ tiếng Anh như thế nào?",
    "ord_short": "Dạng viết tắt của “{w}” là gì?", "say_date": "Ngày {d} nói bằng tiếng Anh như thế nào?", "say_price": "{n} đọc như thế nào?",
    "day_after": "Ngày sau {w} là ngày nào?", "month_after": "Tháng sau {w} là tháng nào?", "month_n": "Tháng thứ {n} trong năm tên là gì?",
    "spell_right": "Từ nào viết đúng chính tả?", "to_passive": "Câu này ở dạng bị động là gì? “{s}”",
    "report": "{n} nói: “{d}”", "report_q": "{n} hỏi: “{d}”", "report_cmd": "{n} nói: “{d}”",
    "near": "ở gần", "far": "ở xa", "plural_w": "số nhiều", "singular_w": "số ít",
    # be, have got
    "be": "Chủ ngữ là “{subj}” thì dùng “{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Phủ định của be: am not, isn’t, aren’t. {s}",
    "be_q": "Trong câu hỏi, be đứng trước chủ ngữ: {s}",
    "be_short": "Trả lời ngắn với be: {s} Khi trả lời Yes, cuối câu không viết tắt (Yes, I am).",
    "have_got": "he, she, it dùng has got, các ngôi khác dùng have got: {s}",
    "have_got_neg": "Phủ định: hasn’t got (he, she, it), các ngôi khác dùng haven’t got. {s}",
    "have_got_q": "Câu hỏi với have got: Has/Have đứng đầu câu, got ở sau chủ ngữ. {s}",
    # Số nhiều
    "plural_s": "Thường thêm -s: {sg} → {pl}.",
    "plural_es": "Tận cùng là s, x, ch, sh, o thì thêm -es: {sg} → {pl}.",
    "plural_ies": "Phụ âm + y: đổi y thành i rồi thêm -es. {sg} → {pl}.",
    "plural_ves": "Một số từ tận cùng là -f hoặc -fe đổi thành -ves: {sg} → {pl}.",
    "plural_irr": "Số nhiều bất quy tắc, cần học thuộc: {sg} → {pl}.",
    "plural_same": "Số ít và số nhiều giống nhau: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "Trước từ bắt đầu bằng âm nguyên âm dùng “an”: {s}.", "a_an_a": "Trước từ bắt đầu bằng âm phụ âm dùng “a”: {s}. Xét cách đọc, không xét chữ cái.",
    # Sở hữu
    "poss_det": "Tính từ sở hữu của “{who}” là “{form}”.",
    "gen_sg": "Dùng ’s để chỉ sở hữu: {s}.", "gen_pl": "Danh từ số nhiều tận cùng bằng -s chỉ thêm dấu phẩy trên: {s}.", "gen_irr": "Danh từ số nhiều không tận cùng bằng -s thì thêm ’s: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that dùng cho số ít, these/those cho số nhiều; this/these chỉ vật ở gần, that/those chỉ vật ở xa)",
    # Hiện tại đơn
    "ps_3sg": "he, she, it: đừng quên thêm -s! {s}",
    "ps_base": "Chủ ngữ là {subj} thì động từ không thêm -s: {s}",
    "ps_spell": "{w} → {form}. Tận cùng là s, x, ch, sh, o thì thêm -es; phụ âm + y đổi thành -ies.",
    "ps_neg": "Phủ định thì hiện tại đơn: doesn’t (he, she, it), các ngôi khác dùng don’t + động từ nguyên mẫu. {s}",
    "ps_q": "Câu hỏi thì hiện tại đơn dùng Does (he, she, it) hoặc Do + động từ nguyên mẫu: {s}",
    "ps_short": "Trả lời ngắn với do/does: {s}",
    "freq": "Trạng từ chỉ tần suất đứng trước động từ thường: {s}",
    "freq_be": "Với be (am, is, are), trạng từ chỉ tần suất đứng sau be: {s}",
    # can
    "can_fact": "{s}", "can_form": "Sau can dùng động từ nguyên mẫu, không có to và không thêm -s: {s}",
    "can_q": "Câu hỏi với can: can đứng đầu câu, không dùng do: {s}", "can_short": "Trả lời ngắn với can: {s}",
    # Từ để hỏi
    "wh_what": "What = cái gì. {s}", "wh_where": "Where = ở đâu. {s}", "wh_when": "When = khi nào. {s}", "wh_who": "Who = ai. {s}",
    "wh_why": "Why = tại sao. Câu trả lời thường bắt đầu bằng Because. {s}", "wh_how": "How = như thế nào. {s}", "wh_how_old": "How old = bao nhiêu tuổi. {s}",
    "wh_how_many": "How many = bao nhiêu (đếm được). {s}", "wh_how_much": "How much = bao nhiêu (không đếm được), bao nhiêu tiền. {s}", "wh_whose": "Whose = của ai. {s}",
    "wh_which": "Which = cái nào (chọn trong một số cái). {s}", "wh_what_time": "What time = mấy giờ. {s}", "wh_how_often": "How often = bao lâu một lần. {s}",
    "wh_how_long": "How long = bao lâu. {s}",
    # Giới từ
    "pt_at": "at dùng với giờ và thời điểm cụ thể (at night, at the weekend): {s}",
    "pt_on": "on dùng với thứ và ngày: {s}", "pt_in": "in dùng với tháng, năm, mùa và các buổi trong ngày: {s}",
    "pp_place": "Từ chỉ vị trí đúng là “{w}”.",
    # Hiện tại tiếp diễn
    "prog": "Thì hiện tại tiếp diễn: am/is/are + V-ing, diễn tả hành động đang xảy ra. {s}",
    "ing_spell": "{w} → {form}. Tận cùng là e câm thì bỏ e, -ie đổi thành -y, âm tiết nhấn có một nguyên âm + một phụ âm thì gấp đôi phụ âm cuối.",
    "prog_q": "Câu hỏi: am/is/are đứng trước chủ ngữ: {s}", "prog_neg": "Phủ định: am not, isn’t, aren’t + V-ing: {s}",
    "sop_now": "“{sig}” cho biết hành động đang diễn ra → dùng thì hiện tại tiếp diễn.",
    "sop_hab": "“{sig}” chỉ thói quen → dùng thì hiện tại đơn.",
    # Quá khứ
    "was_were": "Quá khứ của be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Động từ có quy tắc: thêm -ed ({w} → {form}). {s}", "past_irr": "Động từ bất quy tắc: {w} → {form}. {s}",
    "past_neg": "Phủ định thì quá khứ đơn: didn’t + động từ nguyên mẫu. {s}", "past_q": "Câu hỏi thì quá khứ đơn: Did + động từ nguyên mẫu. {s}",
    "past_prog": "Thì quá khứ tiếp diễn (was/were + V-ing) diễn tả hành động dài đang xảy ra lúc đó: {s}",
    "when_while_when": "when thường đi với hành động ngắn, xảy ra bất ngờ: {s}",
    "when_while_while": "while đi với hành động dài đang diễn ra lúc đó: {s}",
    # some / any, much / many
    "sa_pos": "Câu khẳng định dùng some: {s}", "sa_neg": "Câu phủ định dùng any: {s}", "sa_q": "Câu hỏi dùng any: {s}",
    "sa_offer": "Khi mời hoặc xin thứ gì dùng some: {s}",
    "mm_count": "“{w}” là danh từ đếm được → many.", "mm_unc": "“{w}” là danh từ không đếm được → much.",
    "mm_lot": "Câu khẳng định thường dùng a lot of: a lot of {w}.",
    "fl_count": "“{w}” là danh từ đếm được → (a) few. a few = một vài, few = rất ít.", "fl_unc": "“{w}” là danh từ không đếm được → (a) little. a little = một chút, little = rất ít.",
    # So sánh
    "comp_short": "Tính từ ngắn: thêm -er. {w} → {form}.", "comp_y": "Phụ âm + y: đổi y thành i rồi thêm -er: {w} → {form}.",
    "comp_double": "Một nguyên âm + một phụ âm: gấp đôi phụ âm cuối: {w} → {form}.", "comp_e": "Tận cùng là -e: chỉ thêm -r: {w} → {form}.",
    "comp_long": "Tính từ dài: more + tính từ: {w} → {form}.", "comp_irr": "Bất quy tắc: {w} → {form}.",
    "sup_short": "Tính từ ngắn: the …-est. {w} → {form}.", "sup_y": "Phụ âm + y: đổi y thành i rồi thêm -est: {w} → {form}.",
    "sup_double": "Một nguyên âm + một phụ âm: gấp đôi phụ âm cuối: {w} → {form}.", "sup_e": "Tận cùng là -e: chỉ thêm -st: {w} → {form}.",
    "sup_long": "Tính từ dài: the most + tính từ: {w} → {form}.", "sup_irr": "Bất quy tắc: {w} → {form}.",
    "than": "Khi so sánh, “hơn” là than (không phải then): {s}", "as_as": "“bằng, như” dùng as … as: {s}",
    # Tương lai
    "going_to": "going to diễn tả kế hoạch: am/is/are going to + động từ nguyên mẫu. {s}",
    "going_sign": "Bây giờ đã thấy dấu hiệu sắp xảy ra → dùng going to.",
    "will_pred": "will diễn tả dự đoán: {s}", "will_offer": "will diễn tả lời đề nghị giúp đỡ: {s}",
    "will_spont": "will diễn tả quyết định ngay lúc nói: {s}", "will_promise": "will diễn tả lời hứa: {s}", "will_fact": "will diễn tả sự việc trong tương lai: {s}",
    "fut_arr": "Thì hiện tại tiếp diễn diễn tả việc đã sắp xếp sẵn: {s}",
    "fut_timetable": "Thì hiện tại đơn diễn tả lịch trình, thời gian biểu cố định: {s}",
    # Đại từ
    "obj_pron": "Đại từ tân ngữ của “{w}” là “{form}”.", "poss_pron": "“{form}” đứng một mình (không có danh từ theo sau): It’s {det} {w} → It’s {form}.",
    "reflex": "Đại từ phản thân: {form}. {s}",
    # Hiện tại hoàn thành
    "presperf": "Thì hiện tại hoàn thành: have/has + V3 ({w} → {form}). {s}",
    "pp_irr": "Động từ bất quy tắc: {w} – {p} – {form}.",
    "since": "since + mốc thời gian bắt đầu (từ khi nào?): since {w}. {s}", "for": "for + khoảng thời gian (bao lâu?): for {w}. {s}",
    "adv_ever": "ever = đã từng (dùng trong câu hỏi): {s}", "adv_never": "never = chưa bao giờ (phủ định): {s}", "adv_already": "already = đã… rồi: {s}",
    "adv_yet_q": "yet = chưa (dùng trong câu hỏi, đứng cuối câu): {s}", "adv_yet_neg": "not … yet = vẫn chưa: {s}", "adv_just": "just = vừa mới: {s}",
    "pop_past": "“{sig}” chỉ thời điểm cụ thể trong quá khứ → dùng thì quá khứ đơn.",
    "pop_perf": "“{sig}” là dấu hiệu của thì hiện tại hoàn thành.",
    "ppp": "Thì hiện tại hoàn thành tiếp diễn diễn tả hành động kéo dài đến hiện tại: have/has been + V-ing ({form}).",
    "pastperf": "Thì quá khứ hoàn thành (had + V3) diễn tả việc đã xảy ra trước một thời điểm trong quá khứ: {s}",
    # Câu điều kiện
    "if1_if": "Câu điều kiện loại 1: mệnh đề if dùng thì hiện tại đơn (không dùng will): {s}",
    "if1_main": "Câu điều kiện loại 1: mệnh đề chính dùng will + động từ nguyên mẫu: {s}",
    "if2_if": "Câu điều kiện loại 2: mệnh đề if dùng thì quá khứ đơn: {s}", "if2_main": "Câu điều kiện loại 2: mệnh đề chính dùng would + động từ nguyên mẫu: {s}",
    "if3_if": "Câu điều kiện loại 3: mệnh đề if dùng thì quá khứ hoàn thành (had + V3): {s}",
    "if3_main": "Câu điều kiện loại 3: mệnh đề chính dùng would have + V3: {s}",
    # Trạng từ
    "adv_ly": "Trạng từ cho biết hành động diễn ra như thế nào: {w} → {form}.", "adv_irr": "Trạng từ bất quy tắc: {w} → {form}.",
    "aoa_link": "Sau các động từ nối như be, look, feel, taste, smell dùng tính từ: {s}",
    "aoa_verb": "Trạng từ bổ nghĩa cho động từ: {s}", "aoa_noun": "Trước danh từ dùng tính từ: {s}",
    # Mệnh đề quan hệ
    "rel_person": "Chỉ người dùng who: {s}", "rel_thing": "Chỉ vật và con vật dùng which: {s}", "rel_whose": "whose = của… (+ danh từ): {s}",
    "rel_place": "Chỉ nơi chốn dùng where: {s}",
    "contact_ok": "Ở đây đại từ quan hệ làm tân ngữ nên có thể lược bỏ. {s}",
    "contact_no": "Ở đây đại từ quan hệ làm chủ ngữ nên không thể lược bỏ. {s}",
    # Động từ khuyết thiếu
    "mod_mustnt": "mustn’t = cấm, không được phép: {s}", "mod_donthave": "don’t have to = không cần: {s}", "mod_must": "must = phải: {s}",
    "mod_can_perm": "Can/May I …? = Tôi có thể… không? {s}", "mod_neednt": "needn’t = không cần: {s}",
    "mod_have_to": "have to/has to = phải (do hoàn cảnh bắt buộc): {s}", "mod_could": "could = có thể, đã có thể (quá khứ của can): {s}", "mod_had_to": "had to = lúc đó đã phải: {s}",
    "mod_should": "should = nên (lời khuyên): {s}", "mod_shouldnt": "shouldn’t = không nên: {s}",
    "mod_be_able": "Ở tương lai, can đổi thành will be able to: {s}", "mod_be_able_past": "Đã làm được việc gì trong quá khứ: was/were able to. {s}",
    "mod_cant": "can’t = không thể: {s}", "mod_not_allowed": "not be allowed to = không được phép: {s}", "mod_be_allowed": "“Sẽ được phép”: will be allowed to. {s}",
    # Bị động
    "pass_pres": "Bị động thì hiện tại đơn: am/is/are + V3. {s}", "pass_past": "Bị động thì quá khứ đơn: was/were + V3. {s}",
    "pass_fut": "Bị động thì tương lai đơn: will be + V3. {s}", "pass_prog": "Bị động thì hiện tại tiếp diễn: am/is/are being + V3. {s}",
    "pass_perf": "Bị động thì hiện tại hoàn thành: has/have been + V3. {s}", "pass_mod": "Bị động với động từ khuyết thiếu: động từ khuyết thiếu + be + V3. {s}",
    "pass_pastprog": "Bị động thì quá khứ tiếp diễn: was/were being + V3. {s}", "pass_pastperf": "Bị động thì quá khứ hoàn thành: had been + V3. {s}",
    "pass_rule": "Tân ngữ thành chủ ngữ, be giữ thì của câu gốc, thêm V3; người thực hiện hành động đứng sau by: {s}",
    # Câu tường thuật
    "rs_is_was": "Lùi thì: am/is → was. Đại từ cũng phải đổi. {s}", "rs_pres_past": "Hiện tại đơn → quá khứ đơn. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Hiện tại hoàn thành → quá khứ hoàn thành. {s}",
    "rs_past_pastperf": "Quá khứ đơn → quá khứ hoàn thành. {s}", "rs_prog": "Hiện tại tiếp diễn → quá khứ tiếp diễn. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Câu hỏi tường thuật dùng trật tự câu kể (chủ ngữ trước động từ); câu hỏi Yes/No dùng if. {s}",
    "rs_cmd": "Câu mệnh lệnh tường thuật: told + người + to + động từ nguyên mẫu; phủ định dùng not to. {s}",
    # Danh động từ / to V
    "gerund_verb": "Sau “{w}” dùng V-ing: {s}", "inf_verb": "Sau “{w}” dùng to + động từ nguyên mẫu: {s}",
    "gerund_prep": "Sau giới từ (ở đây là “{w}”) dùng V-ing: {s}",
    # Câu hỏi đuôi
    "tag_pos": "Câu khẳng định → đuôi phủ định, dùng cùng trợ động từ: {s}",
    "tag_neg": "Câu phủ định → đuôi khẳng định: {s}", "tag_special": "Trường hợp đặc biệt: {s}",
    # Từ nối
    "link_reason": "because = vì: {s}", "link_contrast": "but = nhưng: {s}", "link_although": "although/even though = mặc dù (+ mệnh đề): {s}",
    "link_however": "However = tuy nhiên (đứng đầu câu, sau có dấu phẩy): {s}", "link_despite": "despite = mặc dù (+ danh từ hoặc V-ing): {s}",
    "link_result": "so = vì vậy: {s}", "link_or": "or = hoặc: {s}", "link_therefore": "Therefore = do đó: {s}",
    "link_whereas": "whereas = trong khi (đối lập): {s}", "link_so_that": "so that = để mà: {s}", "link_then": "Then = sau đó: {s}",
    "link_moreover": "Moreover = hơn nữa: {s}", "link_unless": "unless = trừ khi, nếu không: {s}",
    "word_order": "Trật tự từ: chủ ngữ – động từ – tân ngữ – nơi chốn – thời gian: {s}",
    # Mạo từ
    "art_general": "Nói chung chung thì không dùng mạo từ: {s}", "art_general_pl": "Danh từ số nhiều nói chung không dùng mạo từ: {s}",
    "art_unique": "Trước vật duy nhất dùng the: {s}", "art_sport": "Trước tên môn thể thao không dùng mạo từ: {s}",
    "art_instrument": "Trước nhạc cụ dùng the: {s}", "art_institution": "go to school, be in hospital không dùng mạo từ: {s}",
    "art_specific": "Chỉ vật đã xác định dùng the: {s}", "art_job": "Trước nghề nghiệp dùng a/an: {s}", "art_meal": "Trước tên bữa ăn không dùng mạo từ: {s}",
    "art_river": "Trước tên sông dùng the: {s}", "art_country": "Trước hầu hết tên nước không dùng mạo từ: {s}", "art_country_the": "Tên nước có States, Kingdom, Republic dùng the: {s}",
    # Số, ngày, giờ, tiền
    "num": "{n} = {w}", "ord": "{n} = {w}. Đặc biệt: first, second, third, fifth, ninth, twelfth.",
    "date": "Ngày tháng đọc bằng số thứ tự: {s}", "days_list": "Các thứ: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Các tháng: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "Trong tiếng Anh, thứ và tháng viết hoa chữ cái đầu: {w}.",
    "time_oclock": "Giờ đúng: … o’clock.", "time_half": "Chú ý: half past three = ba giờ rưỡi (3:30).",
    "time_qtr": "quarter past = hơn mười lăm phút, quarter to = kém mười lăm phút.", "time_5": "Trước 30 phút dùng … past; sau 30 phút dùng … to.",
    "price": "Giá tiền: {s}",
    # Từ vựng
    "v_to_en": "“{w}” trong tiếng Anh là gì?", "v_to_l1": "“{w}” nghĩa là gì?", "v_means": "{w} = {tr}",
    "v_odd": "Từ nào không cùng nhóm?", "v_odd_e": "“{w}” thuộc nhóm “{g}”, các từ còn lại thuộc nhóm “{g2}”.",
    "v_group": "“{w}” thuộc chủ đề nào?", "v_group_e": "{w} = {tr} (chủ đề: {g})",
    "v_spell": "Từ tiếng Anh có nghĩa “{tr}” viết như thế nào?", "v_spell_e": "Cách viết đúng là “{w}” ({tr}).",
    # Đọc hiểu, hội thoại, tình huống
    "read": "Đọc đoạn văn và trả lời câu hỏi:", "rd_e": "Trong đoạn văn có câu: “{s}”", "rd_true": "Chỉ câu này đúng với nội dung đoạn văn.",
    "rd_text": "Câu trả lời có trong đoạn văn.",
    "dia": "Câu trả lời nào phù hợp?", "dia_e": "Đáp lại “{a}” là: “{b}”",
    "sit_q": "{s} Em nói thế nào?", "sit_e": "Cách nói đúng là: “{s}” {why}",
    "sit_cola": "Em ở quán cà phê và muốn một ly cola.", "sit_late": "Em đến lớp muộn.",
    "sit_way_station": "Em hỏi một cô đường đến ga tàu.", "sit_price": "Em muốn biết một món đồ giá bao nhiêu.",
    "sit_name": "Em muốn biết tên bạn mới.", "sit_repeat": "Em nghe không rõ và nhờ người kia nói lại.",
    "sit_spell": "Em muốn biết một từ đánh vần thế nào.", "sit_help": "Em cần giúp đỡ và nhờ người khác.",
    "sit_birthday": "Hôm nay là sinh nhật bạn em.", "sit_toilet": "Em đang tìm nhà vệ sinh.",
    "sit_open_window": "Trời rất nóng. Em hỏi có thể mở cửa sổ không.", "sit_understand": "Em không hiểu một câu hỏi.",
    "sit_meet": "Em làm quen với một người bạn mới và chào bạn ấy.", "sit_thanks": "Em rất cảm ơn người kia.",
    "sit_weather": "Em hỏi thời tiết hôm nay thế nào.", "sit_hungry": "Em nói em đói.", "sit_cold_room": "Em nói em thấy lạnh.",
    "sit_age": "Em nói em mười ba tuổi.", "sit_like_better": "Em nói em thích trà hơn cà phê.",
    "sit_look_forward": "Em viết thư nói rằng em mong được gặp bạn qua thư.", "sit_borrow": "Em muốn mượn xe đạp của bạn.",
    "sit_since_years": "Em nói em đã sống ở đây ba năm.", "sit_become": "Em nói em muốn trở thành bác sĩ thú y.",
    "sit_get_present": "Em nói em được tặng một chiếc xe đạp vào ngày sinh nhật.", "sit_mobile": "Em muốn mượn điện thoại của bạn một lát.",
    "sit_ticket": "Em mua một vé một chiều đi London.", "sit_menu": "Ở nhà hàng, các em muốn xem thực đơn.",
    "sit_cheaper": "Đồ trong cửa hàng đắt quá. Em hỏi có cái nào rẻ hơn không.", "sit_ill": "Em nói em thấy không khỏe.",
    "sit_agree": "Em nói em đồng ý.", "sit_opinion": "Em nói em nghĩ ý tưởng này rất hay.",
    "sit_wait": "Em lịch sự nhờ người khác đợi một chút.",
    "why_cola": "Thêm please để lịch sự hơn.", "why_name": "Hỏi tên dùng What’s your name?, không dịch từng chữ từ tiếng Việt.",
    "why_price": "Hỏi giá: How much is …? Trật tự “How much costs …” là sai.",
    "why_weather": "Nói What’s the weather like? (không dùng How … like).", "why_hungry": "Tiếng Anh nói I’m hungry (hungry là tính từ, trước nó dùng be).",
    "why_cold_room": "Tiếng Anh nói I’m cold (dùng be, không dùng have).", "why_age": "Tuổi dùng be: I’m thirteen (years old).",
    "why_like_better": "prefer … to … = thích… hơn….", "why_look_forward": "Sau look forward to dùng V-ing.",
    "why_borrow": "borrow = mượn (của người khác), lend = cho mượn.", "why_since_years": "Khoảng thời gian dùng for, đi với thì hiện tại hoàn thành.",
    "why_become": "Trước nghề nghiệp phải có a/an: become a vet.", "why_get_present": "“Được tặng quà” là I got a present.",
    "why_mobile": "Điện thoại di động là mobile (phone).", "why_menu": "Thực đơn ở nhà hàng là the menu.",
    "why_agree": "agree là động từ: I agree (không thêm am).", "why_opinion": "“Theo ý tôi” là in my opinion.",
    "why_ill": "Nói I don’t feel well (không thêm me).", "why_thanks": "Thank you very much là cách nói thông dụng.",
    "why_meet": "meet = gặp, làm quen; meat = thịt.", "why_understand": "Phủ định dùng don’t: I don’t understand.",
    "v_colour_q": "Đây là màu gì?", "v_what_is": "Trong tiếng Anh gọi là gì?", "v_weather_q": "Thời tiết thế nào?", "v_pic_label": "tranh",
}

T.update({
    "phrasal_q": "Điền cụm động từ ({de}):", "phrasal": "{w} = {de}. Tiểu từ làm thay đổi nghĩa của động từ: {s}",
    "wf_noun": "Danh từ tương ứng với “{w}” là từ nào?", "wf_adj": "Tính từ tương ứng với “{w}” là từ nào?", "wf_opp": "Từ trái nghĩa với “{w}” là gì?",
    "wf_person": "Danh từ chỉ người tương ứng với “{w}” là từ nào?",
    "wf_e_noun": "{w} → {form}. Danh từ thường có đuôi -tion, -ment, -ness, -ity, -dom, -ship, -hood.",
    "wf_e_adj": "{w} → {form}. Tính từ thường có đuôi -ful, -ous, -able, -al, -y.",
    "wf_e_opp": "{w} → {form}. Từ trái nghĩa thường có tiền tố un-, in-, im-, il-, ir-, dis-, mis-; dùng tiền tố nào thì cần học thuộc.",
    "wf_e_person": "{w} → {form}. Danh từ chỉ người thường có đuôi -er, -or, -ist, -ian.",
    "part_q": "Câu dùng phân từ nào có cùng nghĩa? “{s}”",
    "part_pres": "Nghĩa chủ động (who is … / who …): dùng hiện tại phân từ (V-ing): {s}",
    "part_past": "Nghĩa bị động (which was … / which are …): dùng quá khứ phân từ (V3): {s}",
    "part_adv": "Khi hai vế cùng chủ ngữ, mệnh đề có thể rút gọn thành V-ing (phủ định: Not + V-ing): {s}",
    "part_adv_perf": "Hành động xảy ra trước (after he had …): Having + V3: {s}",
    "coll": "Cụm từ cố định, cần học cả cụm: {s}",
    "wish_now": "Ước điều không có thật ở hiện tại: I wish + quá khứ đơn (be thường dùng were): {s}",
    "wish_past": "Tiếc nuối về quá khứ: I wish + quá khứ hoàn thành (had + V3): {s}",
    "wish_would": "Không hài lòng về hành động của người khác: I wish + would + động từ nguyên mẫu: {s}",
    "report_time": "Câu tường thuật: {d}",
    "rs_time": "Trong câu tường thuật, từ chỉ thời gian và nơi chốn thường phải đổi: {w} → {form}.",
    "formal_q": "Trong thư hoặc email trang trọng, cách nói nào phù hợp?",
    "formal_greet": "Lời chào trang trọng khi không biết tên người nhận: {s}",
    "formal_close_ff": "Mở đầu bằng “Dear Sir or Madam” thì kết thúc bằng “Yours faithfully”: {s}",
    "formal_close_s": "Mở đầu bằng “Dear Mr/Ms …” (có tên) thì kết thúc bằng “Yours sincerely”: {s}",
    "formal_purpose": "Nêu mục đích viết thư một cách lịch sự và đầy đủ: {s}",
    "formal_end": "Câu kết trang trọng thường dùng: {s}",
    "formal_request": "Dùng would/could để yêu cầu lịch sự, không ra lệnh: {s}",
    "formal_decline": "Dùng “I am afraid …” để từ chối lịch sự, không viết tắt: {s}",
    "formal_thanks": "Cảm ơn thư của người kia một cách trang trọng: {s}",
    "formal_complain": "Phàn nàn một cách khách quan, không dùng từ bất lịch sự: {s}",
    "formal_attach": "Nói về tệp đính kèm một cách trang trọng: {s}",
    "formal_apology": "Xin lỗi trang trọng với “apologise”: {s}",
    "formal_offer": "Trang trọng bày tỏ sẵn lòng trả lời câu hỏi: {s}",
    "err_since_for": "“đã… được bao lâu” dùng for + khoảng thời gian với thì hiện tại hoàn thành (không dùng hiện tại đơn); since + mốc thời gian: {s}",
    "err_look_forward": "look forward to + V-ing (to ở đây là giới từ): {s}",
    "err_good_at": "“giỏi về” = good at: {s}", "err_past": "Có yesterday thì dùng quá khứ đơn; sau did dùng động từ nguyên mẫu: {s}",
    "err_ps_neg": "he/she/it: doesn’t + động từ nguyên mẫu (không thêm -s): {s}", "err_there_are": "“có (tồn tại)” = there is/there are, không dùng have; people là số nhiều: {s}",
    "err_interested": "“quan tâm, thích” = interested in (interesting = thú vị): {s}", "err_discuss": "Sau discuss là tân ngữ, không thêm about: {s}",
    "err_age": "Tuổi dùng be: I’m 15 (years old), không nói “I have 15 years”: {s}", "err_if1": "Mệnh đề if không dùng will: {s}",
    "err_word_order": "Trật tự từ: chủ ngữ – động từ – tân ngữ/nơi chốn – cách thức – thời gian; không tách động từ và tân ngữ: {s}",
    "err_explain": "explain something to somebody (không nói “explain me”): {s}",
    "err_than": "Khi so sánh, “hơn” dùng than (không dùng as hay then): {s}", "err_news": "news trong tiếng Anh là số ít: {s}",
    "err_information": "information là danh từ không đếm được, không có số nhiều, không dùng a: {s}", "err_advice": "advice là danh từ không đếm được; “một lời khuyên” = a piece of advice: {s}",
    "err_used_to": "be used to + V-ing = quen với: {s}", "err_everybody": "Sau everybody động từ chia số ít: {s}",
    "err_agree": "agree là động từ, không thêm am: I agree with you: {s}", "err_make_let": "make/let + người + động từ nguyên mẫu, không có to: {s}",
    "err_want_you": "want + người + to + động từ nguyên mẫu (không nói “want that”): {s}", "err_afraid": "“sợ” = be afraid of: {s}",
    "err_depend": "“phụ thuộc vào” = depend on (không dùng from): {s}", "err_enjoy": "Sau enjoy phải có tân ngữ; “chơi vui vẻ” = enjoy yourself: {s}",
    "err_any": "Tiếng Anh không dùng phủ định kép: don’t … any: {s}", "err_lend": "lend = cho mượn, borrow = mượn: {s}",
    "err_people": "people là số nhiều: people are: {s}", "err_job": "Trước nghề nghiệp phải có a/an: {s}",
    "err_since_when": "“Đã… bao lâu rồi?” = How long have you …? (hiện tại hoàn thành): {s}",
    "err_listen": "listen to (nghe ai/cái gì): {s}", "err_wait": "wait for (đợi ai): {s}",
    "err_say_tell": "tell + người; say không đi trực tiếp với người: {s}", "err_adj_plural": "Tính từ tiếng Anh không có số nhiều: {s}",
    "err_adj_place": "Tính từ đứng trước danh từ (ngược với tiếng Việt): {s}", "err_ago": "“… trước” = … ago, đi với quá khứ đơn: {s}",
    "err_hair": "hair (tóc) thường là danh từ không đếm được: {s}", "err_furniture": "furniture (đồ đạc) là danh từ không đếm được: {s}",
    "err_homework": "homework (bài tập về nhà) là danh từ không đếm được: {s}", "err_married": "“kết hôn với” = married to: {s}",
    "err_arrive": "arrive at (nơi nhỏ) / arrive in (thành phố, đất nước): {s}", "err_possessive": "Khi nói về bộ phận cơ thể, tiếng Anh dùng tính từ sở hữu: {s}",
    "mperf_must": "must have + V3 = chắc hẳn đã… (suy đoán chắc chắn về quá khứ): {s}",
    "mperf_cant": "can’t have + V3 = không thể nào đã…: {s}",
    "mperf_might": "might/may have + V3 = có lẽ đã…: {s}",
    "mperf_should": "should have + V3 = lẽ ra nên… (trách, tiếc): {s}",
    "mperf_shouldnt": "shouldn’t have + V3 = lẽ ra không nên…: {s}",
    "mperf_could": "could have + V3 = lẽ ra đã có thể… (nhưng không xảy ra): {s}",
    "num_sum": "Tính bằng tiếng Anh:", "num_sum_e": "{s}: tiếng Anh nói {w}",
    "err_when_as": "“khi” trong quá khứ = when: {s}",
    "err_make_do": "“làm bài tập / mắc lỗi” = do homework / make a mistake: {s}",
    # Lỗi thường gặp của học sinh Việt Nam
    "err_although_but": "Tiếng Việt nói “Mặc dù… nhưng…”, nhưng tiếng Anh không dùng although và but trong cùng một câu, chỉ chọn một: {s}",
    "err_because_so": "Tiếng Việt nói “Vì… nên…”, nhưng tiếng Anh không dùng because và so trong cùng một câu, chỉ chọn một: {s}",
    "err_open_light": "“mở đèn, mở ti vi” = turn on the light / the TV (không dùng open): {s}",
    "err_very_like": "“rất thích” = like … very much hoặc really like (không nói very like): {s}",
    "err_see_book": "“đọc sách” = read a book, “xem ti vi” = watch TV (không dùng see): {s}",
    "err_play_ball": "“chơi bóng đá, bóng rổ” đều dùng play, không có the trước môn thể thao: {s}",
    "err_he_she": "Nói về nữ dùng she, nói về nam dùng he, không dùng lẫn: {s}",
    "err_take_medicine": "“uống thuốc” = take medicine (không nói drink medicine): {s}",
})

T.update({
    "adv_choose": "Câu nào đúng?",
    "rv_q": "Tường thuật lại bằng động từ tường thuật phù hợp: {d}",
    "pr_q": "Chuyển sang bị động với động từ “người ta nói, người ta cho rằng”: {d}",
    "inv": "Khi từ mang nghĩa phủ định hoặc hạn chế đứng đầu câu (never, rarely, little, at no time, under no circumstances…), câu phải đảo ngữ như câu hỏi (trợ động từ đứng trước chủ ngữ): {s}",
    "inv_only": "Only then / Only when / Only by / Not until đứng đầu câu thì mệnh đề chính dùng trật tự câu hỏi: {s}",
    "inv_notonly": "Not only đứng đầu câu: trợ động từ trước chủ ngữ, sau đó là but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + quá khứ hoàn thành, đảo ngữ (vừa… thì…): {s}",
    "inv_so": "So + tính từ đứng đầu câu: động từ trước chủ ngữ, sau đó là that: {s}",
    "inv_cond": "Câu điều kiện trang trọng bỏ if: Had, Should hoặc Were đứng đầu câu: {s}",
    "cleft_it": "Câu chẻ It is/was … that/who: phần được nhấn mạnh đứng sau It is/was: {s}",
    "cleft_what": "Cấu trúc nhấn mạnh với What/All + is/was: điều tôi cần là… = What I need is …: {s}",
    "mixed_pn": "Câu điều kiện hỗn hợp: điều kiện ở quá khứ (if + quá khứ hoàn thành), kết quả ở hiện tại (would + động từ nguyên mẫu): {s}",
    "mixed_np": "Câu điều kiện hỗn hợp: điều kiện là sự thật ở hiện tại (if + quá khứ đơn), kết quả ở quá khứ (would have + V3): {s}",
    "unreal_time": "It’s (high/about) time + chủ ngữ + quá khứ đơn = đã đến lúc…: {s}",
    "unreal_rather": "I’d rather + người khác + quá khứ đơn = tôi muốn bạn… hơn: {s}",
    "unreal_rather_self": "Nói về bản thân: I’d rather + động từ nguyên mẫu (không có to): {s}",
    "unreal_better": "had better (’d better) + động từ nguyên mẫu, không có to = tốt hơn là…: {s}",
    "unreal_asif": "as if / as though + quá khứ đơn (trái với hiện tại) hoặc quá khứ hoàn thành (trái với quá khứ), diễn tả điều không có thật: {s}",
    "unreal_suppose": "Suppose / Imagine + quá khứ đơn diễn tả tình huống giả định, sau đó dùng would: {s}",
    "fperf": "Thì tương lai hoàn thành (will have + V3): hành động hoàn thành trước một thời điểm trong tương lai, thường đi với by: {s}",
    "fprog": "Thì tương lai tiếp diễn (will be + V-ing): hành động đang diễn ra tại một thời điểm trong tương lai: {s}",
    "rv_ing": "deny, admit, suggest + V-ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + động từ nguyên mẫu: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + người + (not) to + động từ nguyên mẫu: {s}",
    "rv_prep": "Động từ + giới từ (apologise for, accuse of, congratulate on, insist on, dream of) + V-ing: {s}",
    "rv_that": "complain, claim + that + lùi thì (quá khứ đơn → quá khứ hoàn thành): {s}",
    "pr_inf": "Bị động với động từ tường thuật: chủ ngữ + is said/believed/expected + to + động từ nguyên mẫu (cùng lúc hoặc tương lai): {s}",
    "pr_perf": "Việc xảy ra trước thì dùng to have + V3 (bị động: to have been + V3): {s}",
    "pr_prog": "Hành động đang diễn ra: to be + V-ing: {s}",
    "pr_it": "Cấu trúc với It: It is said/thought/known that … (người ta nói rằng…): {s}",
    "dc_contrast": "Đối lập: however, on the other hand, whereas: {s}",
    "dc_add": "Bổ sung: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Kết quả: as a result, therefore, so: {s}",
    "dc_cause": "Nguyên nhân: because, since + mệnh đề; because of, due to + danh từ: {s}",
    "dc_concession": "Nhượng bộ: although, even though + mệnh đề; despite, in spite of + danh từ; nevertheless đứng đầu câu: {s}",
    "dc_example": "Ví dụ: for example, for instance, such as: {s}",
    "dc_conclusion": "Kết luận: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Mục đích: so that + mệnh đề, in order to + động từ nguyên mẫu: {s}",
    "dc_condition": "Điều kiện: unless (= if not), provided that: {s}",
})

THEME = {"colours": "màu sắc", "school": "đồ dùng học tập", "animals": "con vật", "family": "gia đình", "body": "cơ thể", "food": "đồ ăn và thức uống",
         "clothes": "quần áo", "weather": "thời tiết", "seasons": "các mùa", "house": "nhà cửa", "free_time": "giải trí và thể thao",
         "town": "thành phố", "transport": "phương tiện giao thông", "jobs": "nghề nghiệp", "feelings": "cảm xúc", "subjects": "môn học",
         "routine": "hoạt động hằng ngày", "holidays": "kỳ nghỉ và du lịch", "media": "truyền thông và công nghệ", "environment": "môi trường",
         "health": "sức khỏe", "shopping": "mua sắm", "verbs_basic": "hành động", "adjectives": "tính từ",
         "work": "công việc", "society": "xã hội và chính trị", "technology": "khoa học và kỹ thuật",
         "global": "toàn cầu hóa và di cư", "economy": "kinh tế và tài chính"}

VI = {
    # work
    "job application": "đơn xin việc", "interview": "phỏng vấn", "CV": "sơ yếu lý lịch", "salary": "lương (tháng, năm)", "experience": "kinh nghiệm",
    "colleague": "đồng nghiệp", "boss": "sếp", "employee": "nhân viên", "part-time job": "việc làm bán thời gian", "full-time job": "việc làm toàn thời gian",
    "skills": "kỹ năng", "career": "sự nghiệp", "work experience": "thực tập", "training": "đào tạo", "company": "công ty",
    "office": "văn phòng", "apply": "nộp đơn", "earn": "kiếm (tiền)", "unemployed": "thất nghiệp", "qualifications": "bằng cấp, trình độ",
    # society
    "government": "chính phủ", "election": "cuộc bầu cử", "vote": "bỏ phiếu", "law": "luật", "rights": "quyền", "poverty": "sự nghèo đói",
    "equality": "sự bình đẳng", "democracy": "dân chủ", "citizen": "công dân", "volunteer": "tình nguyện viên", "charity": "tổ chức từ thiện",
    "community": "cộng đồng", "protest": "cuộc biểu tình", "opinion": "ý kiến", "discrimination": "sự phân biệt đối xử", "tolerance": "sự khoan dung",
    "freedom of speech": "tự do ngôn luận", "politician": "chính trị gia",
    # technology
    "invention": "phát minh", "research": "nghiên cứu", "scientist": "nhà khoa học", "artificial intelligence": "trí tuệ nhân tạo", "robot": "người máy",
    "data": "dữ liệu", "privacy": "quyền riêng tư", "device": "thiết bị", "experiment": "thí nghiệm", "discovery": "sự khám phá", "software": "phần mềm",
    "network": "mạng", "cyberbullying": "bắt nạt trên mạng", "fake news": "tin giả", "online banking": "ngân hàng trực tuyến", "screen time": "thời gian dùng màn hình",
    "virtual reality": "thực tế ảo", "update": "cập nhật",
    # colours
    "red": "màu đỏ", "blue": "màu xanh dương", "green": "màu xanh lá", "yellow": "màu vàng", "orange": "màu cam", "purple": "màu tím", "pink": "màu hồng",
    "brown": "màu nâu", "black": "màu đen", "white": "màu trắng", "grey": "màu xám",
    # school
    "pen": "bút mực", "pencil": "bút chì", "rubber": "cục tẩy", "ruler": "thước kẻ", "book": "quyển sách", "exercise book": "quyển vở", "schoolbag": "cặp sách",
    "pencil case": "hộp bút", "desk": "bàn học", "chair": "cái ghế", "board": "bảng", "scissors": "cái kéo", "glue": "hồ dán",
    "sharpener": "gọt bút chì", "classroom": "lớp học", "teacher": "giáo viên", "timetable": "thời khóa biểu", "felt tip": "bút dạ màu", "calculator": "máy tính cầm tay",
    "dictionary": "từ điển",
    # animals
    "dog": "con chó", "cat": "con mèo", "horse": "con ngựa", "cow": "con bò", "pig": "con lợn", "sheep": "con cừu", "mouse": "con chuột", "rabbit": "con thỏ",
    "bird": "con chim", "fish": "con cá", "duck": "con vịt", "frog": "con ếch", "lion": "con sư tử", "tiger": "con hổ", "elephant": "con voi",
    "monkey": "con khỉ", "giraffe": "con hươu cao cổ", "snake": "con rắn", "bear": "con gấu", "guinea pig": "con chuột lang", "hamster": "chuột hamster",
    "chicken": "con gà", "bee": "con ong", "butterfly": "con bướm", "squirrel": "con sóc", "owl": "con cú",
    # family
    "mother": "mẹ", "father": "bố", "sister": "chị gái, em gái", "brother": "anh trai, em trai", "grandmother": "bà",
    "grandfather": "ông", "aunt": "cô, dì", "uncle": "chú, bác, cậu", "cousin": "anh chị em họ", "parents": "bố mẹ",
    "son": "con trai", "daughter": "con gái", "baby": "em bé", "grandparents": "ông bà", "twins": "anh chị em sinh đôi",
    # body
    "head": "đầu", "hair": "tóc", "eye": "mắt", "ear": "tai", "nose": "mũi", "mouth": "miệng", "tooth": "răng", "arm": "cánh tay",
    "hand": "bàn tay", "finger": "ngón tay", "leg": "chân", "foot": "bàn chân", "knee": "đầu gối", "back": "lưng", "stomach": "bụng",
    "neck": "cổ", "shoulder": "vai", "face": "khuôn mặt", "toe": "ngón chân",
    # food
    "bread": "bánh mì", "butter": "bơ", "cheese": "phô mai", "milk": "sữa", "water": "nước", "juice": "nước ép", "apple": "quả táo",
    "banana": "quả chuối", "orange juice": "nước cam", "egg": "quả trứng", "potato": "khoai tây", "carrot": "cà rốt", "tomato": "cà chua",
    "rice": "cơm", "cake": "bánh ngọt", "chocolate": "sô-cô-la", "ice cream": "kem", "sandwich": "bánh sandwich", "soup": "súp",
    "tea": "trà", "sausage": "xúc xích", "salad": "rau trộn", "strawberry": "quả dâu tây", "honey": "mật ong", "jam": "mứt", "pasta": "mì Ý",
    "biscuit": "bánh quy", "pear": "quả lê", "grapes": "quả nho", "onion": "hành tây", "meat": "thịt", "sweets": "kẹo",
    # clothes
    "T-shirt": "áo phông", "jumper": "áo len", "trousers": "quần dài", "jeans": "quần bò", "skirt": "chân váy", "dress": "váy liền",
    "shoes": "giày", "socks": "tất", "jacket": "áo khoác ngắn", "coat": "áo khoác dài", "hat": "cái mũ", "cap": "mũ lưỡi trai", "scarf": "khăn quàng cổ",
    "gloves": "găng tay", "boots": "ủng", "shorts": "quần soóc", "shirt": "áo sơ mi", "pyjamas": "đồ ngủ", "trainers": "giày thể thao", "swimsuit": "đồ bơi",
    # weather
    "sunny": "có nắng", "rainy": "có mưa", "snowy": "có tuyết", "windy": "có gió", "cloudy": "nhiều mây", "foggy": "có sương mù",
    "stormy": "có bão", "hot": "nóng", "cold": "lạnh", "warm": "ấm áp", "rain": "mưa", "snow": "tuyết", "wind": "gió",
    "cloud": "đám mây", "thunderstorm": "giông bão", "rainbow": "cầu vồng",
    "spring": "mùa xuân", "summer": "mùa hè", "autumn": "mùa thu", "winter": "mùa đông",
    # house
    "kitchen": "nhà bếp", "bathroom": "phòng tắm", "bedroom": "phòng ngủ", "living room": "phòng khách", "garden": "khu vườn", "hall": "sảnh, hành lang",
    "stairs": "cầu thang", "window": "cửa sổ", "door": "cửa ra vào", "wall": "bức tường", "floor": "sàn nhà", "roof": "mái nhà", "garage": "nhà để xe",
    "bed": "cái giường", "sofa": "ghế sô-pha", "table": "cái bàn", "cupboard": "tủ chạn", "wardrobe": "tủ quần áo", "shelf": "cái giá, kệ", "lamp": "đèn bàn",
    "fridge": "tủ lạnh", "cooker": "bếp nấu", "shower": "vòi sen", "bath": "bồn tắm", "armchair": "ghế bành", "carpet": "tấm thảm",
    # free time
    "football": "bóng đá", "tennis": "quần vợt", "swimming": "bơi lội", "riding": "cưỡi ngựa", "reading": "đọc sách", "dancing": "khiêu vũ",
    "painting": "vẽ tranh", "cycling": "đạp xe", "skating": "trượt băng", "chess": "cờ vua", "guitar": "đàn ghi-ta", "piano": "đàn pi-a-nô",
    "drums": "trống", "basketball": "bóng rổ", "hockey": "khúc côn cầu", "volleyball": "bóng chuyền", "judo": "võ judo", "climbing": "leo núi",
    "gymnastics": "thể dục dụng cụ", "skiing": "trượt tuyết",
    # town
    "station": "nhà ga", "bus stop": "trạm xe buýt", "supermarket": "siêu thị", "baker’s": "tiệm bánh mì", "library": "thư viện",
    "museum": "bảo tàng", "hospital": "bệnh viện", "police station": "đồn công an", "post office": "bưu điện", "cinema": "rạp chiếu phim",
    "park": "công viên", "church": "nhà thờ", "swimming pool": "bể bơi", "café": "quán cà phê", "bank": "ngân hàng", "sports centre": "trung tâm thể thao",
    "shopping centre": "trung tâm mua sắm", "bridge": "cây cầu", "street": "đường phố", "zoo": "vườn thú", "town hall": "tòa thị chính", "chemist’s": "hiệu thuốc",
    # transport
    "car": "ô tô", "bus": "xe buýt", "train": "tàu hỏa", "bike": "xe đạp", "plane": "máy bay", "ship": "tàu thủy", "underground": "tàu điện ngầm",
    "taxi": "xe taxi", "tram": "xe điện", "motorbike": "xe máy", "lorry": "xe tải", "boat": "con thuyền", "helicopter": "trực thăng",
    "scooter": "xe trượt scooter",
    # jobs
    "doctor": "bác sĩ", "nurse": "y tá", "police officer": "công an, cảnh sát", "firefighter": "lính cứu hỏa", "vet": "bác sĩ thú y", "farmer": "nông dân",
    "cook": "đầu bếp", "baker": "thợ làm bánh", "shop assistant": "nhân viên bán hàng", "pilot": "phi công", "bus driver": "tài xế xe buýt",
    "mechanic": "thợ máy", "hairdresser": "thợ cắt tóc", "waiter": "người phục vụ", "engineer": "kỹ sư", "artist": "nghệ sĩ",
    "journalist": "nhà báo", "dentist": "nha sĩ", "lawyer": "luật sư",
    # feelings
    "happy": "vui vẻ", "sad": "buồn", "angry": "tức giận", "tired": "mệt", "hungry": "đói", "thirsty": "khát",
    "bored": "chán", "excited": "háo hức", "scared": "sợ hãi", "nervous": "lo lắng, hồi hộp", "proud": "tự hào", "surprised": "ngạc nhiên",
    "worried": "lo âu", "lonely": "cô đơn",
    # subjects
    "maths": "môn toán", "English": "môn tiếng Anh", "German": "môn tiếng Đức", "art": "môn mỹ thuật", "music": "môn âm nhạc", "PE": "môn thể dục", "history": "môn lịch sử",
    "geography": "môn địa lý", "biology": "môn sinh học", "chemistry": "môn hóa học", "physics": "môn vật lý", "French": "môn tiếng Pháp", "RE": "môn tôn giáo",
    "drama": "môn kịch", "computing": "môn tin học",
    # routine
    "get up": "thức dậy", "get dressed": "mặc quần áo", "have breakfast": "ăn sáng", "go to school": "đi học", "have lunch": "ăn trưa",
    "do homework": "làm bài tập về nhà", "watch TV": "xem ti vi", "go to bed": "đi ngủ", "brush your teeth": "đánh răng", "have a shower": "tắm vòi sen",
    "tidy your room": "dọn phòng", "feed the cat": "cho mèo ăn", "walk the dog": "dắt chó đi dạo", "make your bed": "dọn giường", "have dinner": "ăn tối",
    # holidays
    "beach": "bãi biển", "sea": "biển", "mountain": "ngọn núi", "river": "dòng sông", "lake": "hồ", "forest": "khu rừng", "island": "hòn đảo",
    "tent": "cái lều", "suitcase": "va li", "passport": "hộ chiếu", "ticket": "vé", "map": "bản đồ", "hotel": "khách sạn", "campsite": "khu cắm trại",
    "sightseeing": "tham quan", "souvenir": "quà lưu niệm", "sunglasses": "kính râm", "postcard": "bưu thiếp",
    # media
    "smartphone": "điện thoại thông minh", "laptop": "máy tính xách tay", "screen": "màn hình", "keyboard": "bàn phím", "app": "ứng dụng", "website": "trang web",
    "password": "mật khẩu", "message": "tin nhắn", "download": "tải xuống", "charger": "bộ sạc", "headphones": "tai nghe",
    "social media": "mạng xã hội", "selfie": "ảnh tự chụp", "printer": "máy in", "search engine": "công cụ tìm kiếm", "battery": "pin",
    # environment
    "pollution": "ô nhiễm", "rubbish": "rác", "recycling": "tái chế", "climate change": "biến đổi khí hậu", "energy": "năng lượng",
    "waste": "sự lãng phí", "plastic": "nhựa", "solar power": "năng lượng mặt trời", "flood": "lũ lụt", "drought": "hạn hán", "environment": "môi trường",
    "protect": "bảo vệ", "wind farm": "trang trại điện gió", "greenhouse gas": "khí nhà kính", "deforestation": "nạn phá rừng",
    "endangered species": "loài có nguy cơ tuyệt chủng", "public transport": "giao thông công cộng", "renewable energy": "năng lượng tái tạo",
    # health
    "headache": "đau đầu", "a cold": "cảm lạnh", "fever": "sốt", "cough": "ho", "sore throat": "đau họng", "medicine": "thuốc",
    "appointment": "cuộc hẹn", "injury": "chấn thương", "stomach ache": "đau bụng", "plaster": "băng dán cá nhân", "temperature": "nhiệt độ cơ thể",
    "toothache": "đau răng", "healthy": "khỏe mạnh", "ill": "bị ốm",
    # shopping
    "price": "giá", "cheap": "rẻ", "expensive": "đắt", "receipt": "hóa đơn", "size": "cỡ", "try on": "mặc thử",
    "change": "tiền thừa", "sale": "đợt giảm giá", "cash": "tiền mặt", "credit card": "thẻ tín dụng", "customer": "khách hàng", "changing room": "phòng thử đồ",
    "discount": "chiết khấu", "pay": "trả tiền", "queue": "xếp hàng",
    # verbs
    "run": "chạy", "jump": "nhảy", "swim": "bơi", "sing": "hát", "dance": "nhảy múa", "read": "đọc", "write": "viết", "draw": "vẽ",
    "eat": "ăn", "drink": "uống", "sleep": "ngủ", "play": "chơi", "listen": "nghe", "speak": "nói", "open": "mở", "close": "đóng",
    "help": "giúp đỡ", "buy": "mua", "ride": "cưỡi, đi (xe)", "climb": "trèo",
    # adjectives
    "big": "to", "small": "nhỏ", "old": "già, cũ", "new": "mới", "young": "trẻ", "long": "dài", "short": "ngắn",
    "fast": "nhanh", "slow": "chậm", "easy": "dễ", "difficult": "khó", "loud": "to (âm thanh)", "quiet": "yên tĩnh",
    "clean": "sạch", "dirty": "bẩn", "full": "đầy", "empty": "trống rỗng", "heavy": "nặng", "light": "nhẹ", "strong": "khỏe",
    "weak": "yếu", "friendly": "thân thiện", "funny": "buồn cười",
    # icons
    "flower": "bông hoa", "ball": "quả bóng", "cup": "cái cốc", "star": "ngôi sao", "moon": "mặt trăng", "umbrella": "cái ô", "tree": "cái cây",
    "house": "ngôi nhà", "heart": "trái tim", "button": "cái cúc áo",
    # global
    "globalisation": "toàn cầu hóa", "migration": "di cư", "refugee": "người tị nạn", "immigrant": "người nhập cư", "asylum": "quyền tị nạn",
    "border": "biên giới", "citizenship": "quốc tịch", "human rights": "quyền con người", "developing country": "nước đang phát triển",
    "inequality": "sự bất bình đẳng", "free trade": "thương mại tự do", "multinational company": "công ty đa quốc gia", "cultural diversity": "sự đa dạng văn hóa",
    "identity": "bản sắc", "integration": "sự hòa nhập", "prejudice": "định kiến", "minority": "nhóm thiểu số", "emigrate": "di cư ra nước ngoài",
    "native speaker": "người bản ngữ", "heritage": "di sản",
    # economy
    "economy": "nền kinh tế", "inflation": "lạm phát", "unemployment": "tình trạng thất nghiệp", "tax": "thuế", "income": "thu nhập", "profit": "lợi nhuận",
    "debt": "nợ", "loan": "khoản vay", "interest rate": "lãi suất", "budget": "ngân sách", "consumer": "người tiêu dùng",
    "supply and demand": "cung và cầu", "market": "thị trường", "investment": "sự đầu tư", "shareholder": "cổ đông", "recession": "suy thoái kinh tế",
    "wage": "tiền công (theo giờ, tuần)", "economic growth": "tăng trưởng kinh tế", "industry": "công nghiệp", "bankruptcy": "sự phá sản",
}

# Từ dễ nhầm: (tiếng Việt, từ tiếng Anh đúng, từ dễ nhầm, nghĩa của từ dễ nhầm)
FALSE_FRIENDS = [
    ("mượn (của người khác)", "borrow", "lend", "cho mượn"), ("xem (ti vi, trận đấu)", "watch", "see", "nhìn thấy"),
    ("nói (một ngôn ngữ)", "speak", "tell", "kể, bảo"), ("nghe thấy", "hear", "listen", "lắng nghe"),
    ("mang đến", "bring", "take", "mang đi"), ("thắng (trận đấu)", "win", "beat", "đánh bại (ai đó)"),
    ("làm mất", "lose", "loose", "lỏng, rộng"), ("yên tĩnh", "quiet", "quite", "khá là"),
    ("món tráng miệng", "dessert", "desert", "sa mạc"), ("lời khuyên (danh từ)", "advice", "advise", "khuyên (động từ)"),
    ("ảnh hưởng đến (động từ)", "affect", "effect", "tác động (danh từ)"), ("nguyên tắc", "principle", "principal", "hiệu trưởng"),
    ("văn phòng phẩm", "stationery", "stationary", "đứng yên"), ("xuyên qua", "through", "though", "mặc dù"),
    ("đã vượt qua (quá khứ)", "passed", "past", "quá khứ"), ("tin tưởng (động từ)", "believe", "belief", "niềm tin (danh từ)"),
    ("dành (thời gian)", "spend", "cost", "có giá (chủ ngữ là đồ vật)"), ("ngủ thiếp đi", "fall asleep", "sleep", "ngủ"),
    ("đến (thành phố)", "arrive in", "reach", "đến (theo sau trực tiếp là nơi chốn)"), ("quần áo", "clothes", "cloths", "các tấm vải"),
    ("vừa (cỡ)", "fit", "suit", "hợp (màu, kiểu)"), ("chìa khóa", "key", "keyboard", "bàn phím"),
    ("hiệu thuốc", "chemist’s", "chemistry", "hóa học"), ("nhà hàng", "restaurant", "canteen", "căng tin"),
    ("tốt nghiệp", "graduate", "grade", "khối lớp, điểm"), ("chuyến đi (danh từ)", "trip", "trap", "cái bẫy"),
    ("kinh nghiệm, trải nghiệm", "experience", "experiment", "thí nghiệm"), ("phát minh", "invent", "discover", "khám phá (cái vốn đã có)"),
    ("địa chỉ", "address", "dress", "váy liền"), ("giao thông (xe cộ qua lại)", "traffic", "transport", "vận tải"),
    ("nhà bếp", "kitchen", "chicken", "con gà"), ("ba mươi", "thirty", "thirteen", "mười ba"),
    ("y phục (nói chung)", "clothing", "cloth", "vải"), ("phù hợp, đúng đắn", "proper", "property", "tài sản"),
    ("nâng lên", "raise", "rise", "tăng lên (nội động từ)"), ("nằm", "lie", "lay", "đặt, để"),
]

# Cụm động từ: nghĩa tiếng Việt
PHRASAL_L1 = {
    "look after": "chăm sóc", "give up": "từ bỏ", "find out": "tìm ra, phát hiện", "put on": "mặc vào", "take off": "cởi ra",
    "turn on": "bật (thiết bị)", "turn off": "tắt (thiết bị)", "look up": "tra (từ điển)", "get on with": "hòa hợp với",
    "run out of": "hết, cạn", "come across": "tình cờ gặp", "set off": "khởi hành", "pick up": "đón (ai đó)",
    "look forward to": "mong đợi", "grow up": "lớn lên", "break down": "bị hỏng", "fill in": "điền vào", "go on": "tiếp tục",
    "wake up": "thức giấc", "get up": "thức dậy", "sit down": "ngồi xuống", "call back": "gọi lại", "throw away": "vứt đi",
    "put off": "hoãn lại", "carry on": "tiếp tục", "show off": "khoe khoang", "make up": "bịa ra", "check in": "làm thủ tục (nhận phòng, lên máy bay)",
    "turn down": "vặn nhỏ (âm lượng)", "look for": "tìm kiếm",
}

# Lỗi thường gặp: câu tiếng Anh giống en_cn (người Việt và người Trung Quốc mắc nhiều lỗi giống nhau)
ERR = [(a.replace("Beijing", "Hanoi"), [x.replace("Beijing", "Hanoi") for x in b], k) for a, b, k in en_cn.ERR]
SIT = en_cn.SIT

# Hội thoại: câu trả lời đổi thành Việt Nam
DIA_FIX = {"I’m from Germany.": "I’m from Vietnam."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "vn"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return VI.get(w)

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
        return clock(h % 12 or 12, m, 170, label="Đồng hồ")

    def label_svg(self, svg):
        return svg


P = Pack()
