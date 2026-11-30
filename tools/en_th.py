# -*- coding: utf-8 -*-
"""
Language pack: ภาษาไทย for the English generators (en_core, en_vocab, en_read).
คำสั่งและคำอธิบายเป็นภาษาไทย ประโยคสั้น เครื่องหมายคำพูด “ ”
ERR・SIT の英語の文は en_cn と同じ（タイ語話者も同じ間違いが多い：แม้ว่า…แต่, เพราะ…จึง, เปิดไฟ, ชอบมาก, กินยา, มี → there have）。
"""
from ws_common import svg_wrap  # noqa: F401
import en_cn

T = {
    # คำสั่ง
    "fill": "เติมคำในช่องว่าง:", "fill_neg": "เติมรูปปฏิเสธ:", "fill_q": "เติมคำถามให้สมบูรณ์:", "fill_fact": "เติมคำในช่องว่าง:",
    "fill_wh": "ขาดคำแสดงคำถามคำใด", "fill_plural": "เติมรูปพหูพจน์ของ “{w}”:", "fill_tag": "เติม question tag:",
    "fill_article": "เติม article:", "no_article": "ไม่ต้องใส่ article",
    "which_right": "ประโยคใดถูกต้อง", "which_q": "คำถามใดถูกต้อง", "which_order": "ประโยคใดเรียงคำถูกต้อง",
    "answer": "คำตอบใดเหมาะสม", "ff_to_en": "“{w}” ภาษาอังกฤษคือคำใด", "ff_to_l1": "คำภาษาอังกฤษ “{w}” แปลว่าอะไร",
    "ff_e": "“{w}” คือ {good} ระวังสับสน: {false} แปลว่า “{l1f}”", "ff_e2": "{w} = “{l1f}” ระวังสับสน: “{l1}” ภาษาอังกฤษคือ {good}",
    "which_word": "คำใดตรงกับคำอธิบายนี้", "look": "ดูภาพ:", "what_time": "ตอนนี้กี่โมง",
    "plural": "รูปพหูพจน์ของ “{w}” คืออะไร", "he_form": "เมื่อประธานเป็น he, she, it คำว่า “{w}” เปลี่ยนเป็นรูปใด",
    "ing_form": "รูป -ing ของ “{w}” คืออะไร", "past_of": "รูปอดีตของ “{w}” คืออะไร",
    "pp_of": "กริยาช่องที่ 3 (past participle) ของ “{w}” คืออะไร", "comp_of": "ขั้นกว่าของ “{w}” คืออะไร",
    "sup_of": "ขั้นสุดของ “{w}” คืออะไร", "a_an_q": "รูปใดถูกต้อง",
    "num_word": "เขียน {n} เป็นภาษาอังกฤษอย่างไร", "word_num": "“{w}” คือเลขอะไร", "ord_word": "เขียน {n} เป็นคำภาษาอังกฤษอย่างไร",
    "ord_short": "รูปย่อของ “{w}” คืออะไร", "say_date": "วันที่ {d} พูดเป็นภาษาอังกฤษอย่างไร", "say_price": "{n} อ่านอย่างไร",
    "day_after": "วันถัดจาก {w} คือวันอะไร", "month_after": "เดือนถัดจาก {w} คือเดือนอะไร", "month_n": "เดือนที่ {n} ของปีชื่ออะไร",
    "spell_right": "คำใดสะกดถูกต้อง", "to_passive": "ประโยคนี้เปลี่ยนเป็น passive อย่างไร “{s}”",
    "report": "{n} พูดว่า “{d}”", "report_q": "{n} ถามว่า “{d}”", "report_cmd": "{n} พูดว่า “{d}”",
    "near": "อยู่ใกล้", "far": "อยู่ไกล", "plural_w": "พหูพจน์", "singular_w": "เอกพจน์",
    # be, have got
    "be": "ประธานคือ “{subj}” จึงใช้ “{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "รูปปฏิเสธของ be: am not, isn’t, aren’t {s}",
    "be_q": "ในประโยคคำถาม ให้นำ be ไว้หน้าประธาน: {s}",
    "be_short": "คำตอบสั้นด้วย be: {s} ถ้าตอบ Yes ไม่ย่อคำท้ายประโยค (Yes, I am)",
    "have_got": "he, she, it ใช้ has got ประธานอื่นใช้ have got: {s}",
    "have_got_neg": "รูปปฏิเสธ: hasn’t got (he, she, it) ประธานอื่นใช้ haven’t got {s}",
    "have_got_q": "คำถามด้วย have got: ขึ้นต้นด้วย Has/Have แล้ว got อยู่หลังประธาน {s}",
    # พหูพจน์
    "plural_s": "โดยทั่วไปเติม -s: {sg} → {pl}",
    "plural_es": "คำที่ลงท้ายด้วย s, x, ch, sh, o ให้เติม -es: {sg} → {pl}",
    "plural_ies": "พยัญชนะ + y: เปลี่ยน y เป็น i แล้วเติม -es {sg} → {pl}",
    "plural_ves": "คำบางคำที่ลงท้ายด้วย -f หรือ -fe เปลี่ยนเป็น -ves: {sg} → {pl}",
    "plural_irr": "พหูพจน์ไม่ปกติ ต้องจำ: {sg} → {pl}",
    "plural_same": "เอกพจน์และพหูพจน์เหมือนกัน: one {sg}, two {pl}",
    # a / an
    "a_an_an": "หน้าคำที่ขึ้นต้นด้วยเสียงสระใช้ “an”: {s}", "a_an_a": "หน้าคำที่ขึ้นต้นด้วยเสียงพยัญชนะใช้ “a”: {s} ดูที่เสียงอ่าน ไม่ใช่ตัวอักษร",
    # ความเป็นเจ้าของ
    "poss_det": "คำแสดงความเป็นเจ้าของของ “{who}” คือ “{form}”",
    "gen_sg": "ใช้ ’s แสดงความเป็นเจ้าของ: {s}", "gen_pl": "คำนามพหูพจน์ที่ลงท้ายด้วย -s เติมเฉพาะเครื่องหมาย ’: {s}", "gen_irr": "คำนามพหูพจน์ที่ไม่ลงท้ายด้วย -s ให้เติม ’s: {s}",
    "demonstr": "{near}, {pl} → {form} (this/that ใช้กับเอกพจน์ these/those ใช้กับพหูพจน์ this/these ใช้กับสิ่งที่อยู่ใกล้ that/those ใช้กับสิ่งที่อยู่ไกล)",
    # Present simple
    "ps_3sg": "he, she, it: อย่าลืมเติม -s! {s}",
    "ps_base": "ประธานคือ {subj} กริยาจึงไม่เติม -s: {s}",
    "ps_spell": "{w} → {form} คำที่ลงท้ายด้วย s, x, ch, sh, o ให้เติม -es พยัญชนะ + y เปลี่ยนเป็น -ies",
    "ps_neg": "รูปปฏิเสธของ present simple: doesn’t (he, she, it) ประธานอื่นใช้ don’t + กริยาช่องที่ 1 {s}",
    "ps_q": "คำถามของ present simple ใช้ Does (he, she, it) หรือ Do + กริยาช่องที่ 1: {s}",
    "ps_short": "คำตอบสั้นด้วย do/does: {s}",
    "freq": "คำบอกความถี่อยู่หน้ากริยาแท้: {s}",
    "freq_be": "กับ be (am, is, are) คำบอกความถี่อยู่หลัง be: {s}",
    # can
    "can_fact": "{s}", "can_form": "หลัง can ใช้กริยาช่องที่ 1 ไม่มี to และไม่เติม -s: {s}",
    "can_q": "คำถามด้วย can: ขึ้นต้นด้วย can ไม่ใช้ do: {s}", "can_short": "คำตอบสั้นด้วย can: {s}",
    # คำแสดงคำถาม
    "wh_what": "What = อะไร {s}", "wh_where": "Where = ที่ไหน {s}", "wh_when": "When = เมื่อไร {s}", "wh_who": "Who = ใคร {s}",
    "wh_why": "Why = ทำไม คำตอบมักขึ้นต้นด้วย Because {s}", "wh_how": "How = อย่างไร {s}", "wh_how_old": "How old = อายุเท่าไร {s}",
    "wh_how_many": "How many = กี่ (นับได้) {s}", "wh_how_much": "How much = เท่าไร (นับไม่ได้) ราคาเท่าไร {s}", "wh_whose": "Whose = ของใคร {s}",
    "wh_which": "Which = อันไหน (เลือกจากหลายอย่าง) {s}", "wh_what_time": "What time = กี่โมง {s}", "wh_how_often": "How often = บ่อยแค่ไหน {s}",
    "wh_how_long": "How long = นานเท่าไร {s}",
    # คำบุพบท
    "pt_at": "at ใช้กับเวลาและช่วงเวลาที่เจาะจง (at night, at the weekend): {s}",
    "pt_on": "on ใช้กับวันและวันที่: {s}", "pt_in": "in ใช้กับเดือน ปี ฤดู และช่วงเวลาของวัน: {s}",
    "pp_place": "คำบอกตำแหน่งที่ถูกต้องคือ “{w}”",
    # Present progressive
    "prog": "Present continuous: am/is/are + V-ing ใช้กับการกระทำที่กำลังเกิดขึ้น {s}",
    "ing_spell": "{w} → {form} คำที่ลงท้ายด้วย e ที่ไม่ออกเสียงให้ตัด e, -ie เปลี่ยนเป็น -y พยางค์ที่ลงเสียงหนักซึ่งมีสระหนึ่งตัว + พยัญชนะหนึ่งตัวให้เพิ่มพยัญชนะตัวท้าย",
    "prog_q": "คำถาม: นำ am/is/are ไว้หน้าประธาน: {s}", "prog_neg": "รูปปฏิเสธ: am not, isn’t, aren’t + V-ing: {s}",
    "sop_now": "“{sig}” บอกว่าการกระทำกำลังเกิดขึ้น → ใช้ present continuous",
    "sop_hab": "“{sig}” บอกนิสัยหรือกิจวัตร → ใช้ present simple",
    # อดีต
    "was_were": "อดีตของ be: was (I, he, she, it), were (you, we, they) {s}",
    "past_reg": "กริยาปกติ: เติม -ed ({w} → {form}) {s}", "past_irr": "กริยาไม่ปกติ: {w} → {form} {s}",
    "past_neg": "รูปปฏิเสธของ past simple: didn’t + กริยาช่องที่ 1 {s}", "past_q": "คำถามของ past simple: Did + กริยาช่องที่ 1 {s}",
    "past_prog": "Past continuous (was/were + V-ing) ใช้กับการกระทำที่กำลังดำเนินอยู่ในตอนนั้น: {s}",
    "when_while_when": "when มักใช้กับการกระทำสั้น ๆ ที่เกิดขึ้นแทรก: {s}",
    "when_while_while": "while ใช้กับการกระทำที่ยาวและกำลังดำเนินอยู่: {s}",
    # some / any, much / many
    "sa_pos": "ประโยคบอกเล่าใช้ some: {s}", "sa_neg": "ประโยคปฏิเสธใช้ any: {s}", "sa_q": "ประโยคคำถามใช้ any: {s}",
    "sa_offer": "เมื่อเสนอหรือขอสิ่งใดใช้ some: {s}",
    "mm_count": "“{w}” เป็นคำนามนับได้ → many", "mm_unc": "“{w}” เป็นคำนามนับไม่ได้ → much",
    "mm_lot": "ประโยคบอกเล่ามักใช้ a lot of: a lot of {w}",
    "fl_count": "“{w}” เป็นคำนามนับได้ → (a) few: a few = สองสาม, few = น้อยมาก", "fl_unc": "“{w}” เป็นคำนามนับไม่ได้ → (a) little: a little = นิดหน่อย, little = น้อยมาก",
    # การเปรียบเทียบ
    "comp_short": "คุณศัพท์สั้น: เติม -er {w} → {form}", "comp_y": "พยัญชนะ + y: เปลี่ยน y เป็น i แล้วเติม -er: {w} → {form}",
    "comp_double": "สระหนึ่งตัว + พยัญชนะหนึ่งตัว: เพิ่มพยัญชนะตัวท้าย: {w} → {form}", "comp_e": "ลงท้ายด้วย -e: เติมแค่ -r: {w} → {form}",
    "comp_long": "คุณศัพท์ยาว: more + คุณศัพท์: {w} → {form}", "comp_irr": "ไม่ปกติ: {w} → {form}",
    "sup_short": "คุณศัพท์สั้น: the …-est {w} → {form}", "sup_y": "พยัญชนะ + y: เปลี่ยน y เป็น i แล้วเติม -est: {w} → {form}",
    "sup_double": "สระหนึ่งตัว + พยัญชนะหนึ่งตัว: เพิ่มพยัญชนะตัวท้าย: {w} → {form}", "sup_e": "ลงท้ายด้วย -e: เติมแค่ -st: {w} → {form}",
    "sup_long": "คุณศัพท์ยาว: the most + คุณศัพท์: {w} → {form}", "sup_irr": "ไม่ปกติ: {w} → {form}",
    "than": "เมื่อเปรียบเทียบ คำว่า “กว่า” คือ than (ไม่ใช่ then): {s}", "as_as": "“เท่ากับ, เหมือนกับ” ใช้ as … as: {s}",
    # อนาคต
    "going_to": "going to ใช้กับแผนที่วางไว้: am/is/are going to + กริยาช่องที่ 1 {s}",
    "going_sign": "ตอนนี้เห็นสัญญาณแล้วว่ากำลังจะเกิดขึ้น → ใช้ going to",
    "will_pred": "will ใช้คาดการณ์: {s}", "will_offer": "will ใช้เสนอความช่วยเหลือ: {s}",
    "will_spont": "will ใช้กับการตัดสินใจทันทีขณะพูด: {s}", "will_promise": "will ใช้กับคำสัญญา: {s}", "will_fact": "will ใช้กับเรื่องที่จะเกิดในอนาคต: {s}",
    "fut_arr": "Present continuous ใช้กับเรื่องที่นัดหมายไว้แล้ว: {s}",
    "fut_timetable": "Present simple ใช้กับตารางเวลาที่กำหนดไว้แน่นอน: {s}",
    # สรรพนาม
    "obj_pron": "สรรพนามกรรมของ “{w}” คือ “{form}”", "poss_pron": "“{form}” ใช้ลำพังได้ (ไม่มีคำนามตามหลัง): It’s {det} {w} → It’s {form}",
    "reflex": "สรรพนามสะท้อน: {form} {s}",
    # Present perfect
    "presperf": "Present perfect: have/has + V3 ({w} → {form}) {s}",
    "pp_irr": "กริยาไม่ปกติ: {w} – {p} – {form}",
    "since": "since + จุดเริ่มต้นของเวลา (ตั้งแต่เมื่อไร): since {w} {s}", "for": "for + ช่วงเวลา (นานเท่าไร): for {w} {s}",
    "adv_ever": "ever = เคย (ใช้ในประโยคคำถาม): {s}", "adv_never": "never = ไม่เคย (ปฏิเสธ): {s}", "adv_already": "already = …แล้ว: {s}",
    "adv_yet_q": "yet = หรือยัง (ใช้ในคำถาม วางท้ายประโยค): {s}", "adv_yet_neg": "not … yet = ยังไม่…: {s}", "adv_just": "just = เพิ่งจะ: {s}",
    "pop_past": "“{sig}” บอกเวลาที่เจาะจงในอดีต → ใช้ past simple",
    "pop_perf": "“{sig}” เป็นคำบอกสัญญาณของ present perfect",
    "ppp": "Present perfect continuous ใช้กับการกระทำที่ทำต่อเนื่องจนถึงปัจจุบัน: have/has been + V-ing ({form})",
    "pastperf": "Past perfect (had + V3) ใช้กับเรื่องที่เกิดก่อนเวลาหนึ่งในอดีต: {s}",
    # ประโยคเงื่อนไข
    "if1_if": "If-clause แบบที่ 1: ส่วน if ใช้ present simple (ไม่ใช้ will): {s}",
    "if1_main": "If-clause แบบที่ 1: ประโยคหลักใช้ will + กริยาช่องที่ 1: {s}",
    "if2_if": "If-clause แบบที่ 2: ส่วน if ใช้ past simple: {s}", "if2_main": "If-clause แบบที่ 2: ประโยคหลักใช้ would + กริยาช่องที่ 1: {s}",
    "if3_if": "If-clause แบบที่ 3: ส่วน if ใช้ past perfect (had + V3): {s}",
    "if3_main": "If-clause แบบที่ 3: ประโยคหลักใช้ would have + V3: {s}",
    # กริยาวิเศษณ์
    "adv_ly": "กริยาวิเศษณ์บอกว่าทำอย่างไร: {w} → {form}", "adv_irr": "กริยาวิเศษณ์ไม่ปกติ: {w} → {form}",
    "aoa_link": "หลังกริยาเชื่อม เช่น be, look, feel, taste, smell ใช้คุณศัพท์: {s}",
    "aoa_verb": "กริยาวิเศษณ์ขยายกริยา: {s}", "aoa_noun": "หน้าคำนามใช้คุณศัพท์: {s}",
    # Relative clause
    "rel_person": "ใช้ who กับคน: {s}", "rel_thing": "ใช้ which กับสิ่งของและสัตว์: {s}", "rel_whose": "whose = ของ… (+ คำนาม): {s}",
    "rel_place": "ใช้ where กับสถานที่: {s}",
    "contact_ok": "ที่นี่ relative pronoun ทำหน้าที่เป็นกรรม จึงละได้ {s}",
    "contact_no": "ที่นี่ relative pronoun ทำหน้าที่เป็นประธาน จึงละไม่ได้ {s}",
    # Modal verb
    "mod_mustnt": "mustn’t = ห้าม: {s}", "mod_donthave": "don’t have to = ไม่จำเป็นต้อง: {s}", "mod_must": "must = ต้อง: {s}",
    "mod_can_perm": "Can/May I …? = ฉัน…ได้ไหม {s}", "mod_neednt": "needn’t = ไม่จำเป็นต้อง: {s}",
    "mod_have_to": "have to/has to = ต้อง (เพราะสถานการณ์บังคับ): {s}", "mod_could": "could = สามารถ, เคยทำได้ (อดีตของ can): {s}", "mod_had_to": "had to = ตอนนั้นต้อง: {s}",
    "mod_should": "should = ควร (คำแนะนำ): {s}", "mod_shouldnt": "shouldn’t = ไม่ควร: {s}",
    "mod_be_able": "ในอนาคต can เปลี่ยนเป็น will be able to: {s}", "mod_be_able_past": "ทำสิ่งหนึ่งได้สำเร็จในอดีต: was/were able to {s}",
    "mod_cant": "can’t = ไม่สามารถ: {s}", "mod_not_allowed": "not be allowed to = ไม่ได้รับอนุญาต: {s}", "mod_be_allowed": "“จะได้รับอนุญาต”: will be allowed to {s}",
    # Passive
    "pass_pres": "Passive ของ present simple: am/is/are + V3 {s}", "pass_past": "Passive ของ past simple: was/were + V3 {s}",
    "pass_fut": "Passive ของ future simple: will be + V3 {s}", "pass_prog": "Passive ของ present continuous: am/is/are being + V3 {s}",
    "pass_perf": "Passive ของ present perfect: has/have been + V3 {s}", "pass_mod": "Passive กับ modal verb: modal + be + V3 {s}",
    "pass_pastprog": "Passive ของ past continuous: was/were being + V3 {s}", "pass_pastperf": "Passive ของ past perfect: had been + V3 {s}",
    "pass_rule": "กรรมกลายเป็นประธาน be ใช้ tense เดียวกับประโยคเดิม แล้วเติม V3 ผู้กระทำอยู่หลัง by: {s}",
    # Reported speech
    "rs_is_was": "เลื่อน tense: am/is → was สรรพนามต้องเปลี่ยนด้วย {s}", "rs_pres_past": "Present simple → past simple {s}",
    "rs_can_could": "can → could {s}", "rs_will_would": "will → would {s}", "rs_perf_pastperf": "Present perfect → past perfect {s}",
    "rs_past_pastperf": "Past simple → past perfect {s}", "rs_prog": "Present continuous → past continuous {s}", "rs_must": "must → had to {s}",
    "rs_q": "คำถามในคำพูดรายงานใช้ลำดับคำแบบประโยคบอกเล่า (ประธานอยู่หน้ากริยา) คำถาม Yes/No ใช้ if {s}",
    "rs_cmd": "คำสั่งในคำพูดรายงาน: told + คน + to + กริยาช่องที่ 1 ปฏิเสธใช้ not to {s}",
    # Gerund / to V
    "gerund_verb": "หลัง “{w}” ใช้ V-ing: {s}", "inf_verb": "หลัง “{w}” ใช้ to + กริยาช่องที่ 1: {s}",
    "gerund_prep": "หลังคำบุพบท (ที่นี่คือ “{w}”) ใช้ V-ing: {s}",
    # Question tag
    "tag_pos": "ประโยคบอกเล่า → tag เป็นปฏิเสธ ใช้กริยาช่วยตัวเดียวกัน: {s}",
    "tag_neg": "ประโยคปฏิเสธ → tag เป็นบอกเล่า: {s}", "tag_special": "กรณีพิเศษ: {s}",
    # คำเชื่อม
    "link_reason": "because = เพราะ: {s}", "link_contrast": "but = แต่: {s}", "link_although": "although/even though = แม้ว่า (+ ประโยค): {s}",
    "link_however": "However = อย่างไรก็ตาม (อยู่ต้นประโยค ตามด้วยจุลภาค): {s}", "link_despite": "despite = แม้ว่า (+ คำนามหรือ V-ing): {s}",
    "link_result": "so = ดังนั้น: {s}", "link_or": "or = หรือ: {s}", "link_therefore": "Therefore = เพราะฉะนั้น: {s}",
    "link_whereas": "whereas = ในขณะที่ (ตรงกันข้าม): {s}", "link_so_that": "so that = เพื่อที่จะ: {s}", "link_then": "Then = จากนั้น: {s}",
    "link_moreover": "Moreover = นอกจากนี้: {s}", "link_unless": "unless = เว้นแต่, ถ้าไม่: {s}",
    "word_order": "ลำดับคำ: ประธาน – กริยา – กรรม – สถานที่ – เวลา: {s}",
    # Article
    "art_general": "พูดถึงสิ่งทั่วไปไม่ใช้ article: {s}", "art_general_pl": "คำนามพหูพจน์ที่พูดถึงทั่วไปไม่ใช้ article: {s}",
    "art_unique": "สิ่งที่มีเพียงหนึ่งเดียวใช้ the: {s}", "art_sport": "หน้าชื่อกีฬาไม่ใช้ article: {s}",
    "art_instrument": "หน้าเครื่องดนตรีใช้ the: {s}", "art_institution": "go to school, be in hospital ไม่ใช้ article: {s}",
    "art_specific": "สิ่งที่รู้กันแล้วว่าหมายถึงอันไหนใช้ the: {s}", "art_job": "หน้าอาชีพใช้ a/an: {s}", "art_meal": "หน้าชื่อมื้ออาหารไม่ใช้ article: {s}",
    "art_river": "หน้าชื่อแม่น้ำใช้ the: {s}", "art_country": "หน้าชื่อประเทศส่วนใหญ่ไม่ใช้ article: {s}", "art_country_the": "ชื่อประเทศที่มี States, Kingdom, Republic ใช้ the: {s}",
    # ตัวเลข วันที่ เวลา เงิน
    "num": "{n} = {w}", "ord": "{n} = {w} ที่ต้องจำ: first, second, third, fifth, ninth, twelfth",
    "date": "วันที่อ่านด้วยเลขลำดับที่: {s}", "days_list": "วันในสัปดาห์: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
    "months_list": "เดือน: January, February, March, April, May, June, July, August, September, October, November, December",
    "cap_days": "ในภาษาอังกฤษ ชื่อวันและเดือนขึ้นต้นด้วยตัวพิมพ์ใหญ่: {w}",
    "time_oclock": "เวลาเต็มชั่วโมง: … o’clock", "time_half": "ระวัง: half past three = สามโมงครึ่ง (3:30)",
    "time_qtr": "quarter past = เลย 15 นาที, quarter to = อีก 15 นาที", "time_5": "ก่อน 30 นาทีใช้ … past หลัง 30 นาทีใช้ … to",
    "price": "ราคา: {s}",
    # คำศัพท์
    "v_to_en": "“{w}” ภาษาอังกฤษคือคำใด", "v_to_l1": "“{w}” แปลว่าอะไร", "v_means": "{w} = {tr}",
    "v_odd": "คำใดไม่เข้าพวก", "v_odd_e": "“{w}” อยู่ในกลุ่ม “{g}” คำอื่นอยู่ในกลุ่ม “{g2}”",
    "v_group": "“{w}” อยู่ในหมวดใด", "v_group_e": "{w} = {tr} (หมวด: {g})",
    "v_spell": "คำภาษาอังกฤษที่แปลว่า “{tr}” สะกดอย่างไร", "v_spell_e": "ตัวสะกดที่ถูกต้องคือ “{w}” ({tr})",
    # การอ่าน บทสนทนา สถานการณ์
    "read": "อ่านข้อความแล้วตอบคำถาม:", "rd_e": "ในข้อความมีประโยคว่า “{s}”", "rd_true": "มีเพียงประโยคนี้ที่ตรงกับเนื้อหา",
    "rd_text": "คำตอบอยู่ในข้อความ",
    "dia": "คำตอบใดเหมาะสม", "dia_e": "คำตอบของ “{a}” คือ “{b}”",
    "sit_q": "{s} จะพูดว่าอย่างไร", "sit_e": "พูดว่า “{s}” {why}",
    "sit_cola": "อยู่ที่ร้านกาแฟและอยากได้โคล่าหนึ่งแก้ว", "sit_late": "มาโรงเรียนสาย",
    "sit_way_station": "ถามทางไปสถานีรถไฟจากผู้หญิงคนหนึ่ง", "sit_price": "อยากรู้ว่าของชิ้นหนึ่งราคาเท่าไร",
    "sit_name": "อยากรู้ชื่อของเพื่อนใหม่", "sit_repeat": "ได้ยินไม่ชัดจึงขอให้อีกฝ่ายพูดอีกครั้ง",
    "sit_spell": "อยากรู้ว่าคำหนึ่งสะกดอย่างไร", "sit_help": "ต้องการความช่วยเหลือจึงขอให้คนอื่นช่วย",
    "sit_birthday": "วันนี้เป็นวันเกิดของเพื่อน", "sit_toilet": "กำลังหาห้องน้ำ",
    "sit_open_window": "อากาศร้อนมาก จึงถามว่าเปิดหน้าต่างได้ไหม", "sit_understand": "ไม่เข้าใจคำถาม",
    "sit_meet": "ได้รู้จักเพื่อนใหม่และทักทาย", "sit_thanks": "ขอบคุณอีกฝ่ายมาก",
    "sit_weather": "ถามว่าวันนี้อากาศเป็นอย่างไร", "sit_hungry": "บอกว่าหิว", "sit_cold_room": "บอกว่ารู้สึกหนาว",
    "sit_age": "บอกว่าอายุสิบสามปี", "sit_like_better": "บอกว่าชอบชามากกว่ากาแฟ",
    "sit_look_forward": "เขียนจดหมายบอกเพื่อนทางจดหมายว่าตั้งตารอที่จะได้พบ", "sit_borrow": "อยากยืมจักรยานของเพื่อน",
    "sit_since_years": "บอกว่าอาศัยอยู่ที่นี่มาสามปีแล้ว", "sit_become": "บอกว่าอยากเป็นสัตวแพทย์",
    "sit_get_present": "บอกว่าได้จักรยานเป็นของขวัญวันเกิด", "sit_mobile": "อยากยืมโทรศัพท์ของเพื่อนสักครู่",
    "sit_ticket": "ซื้อตั๋วเที่ยวเดียวไป London", "sit_menu": "ที่ร้านอาหาร อยากดูเมนู",
    "sit_cheaper": "ของในร้านแพงเกินไป จึงถามว่ามีที่ถูกกว่านี้ไหม", "sit_ill": "บอกว่ารู้สึกไม่สบาย",
    "sit_agree": "บอกว่าเห็นด้วย", "sit_opinion": "บอกว่าคิดว่าความคิดนี้ดีมาก",
    "sit_wait": "ขอให้อีกฝ่ายรอสักครู่อย่างสุภาพ",
    "why_cola": "เติม please เพื่อให้สุภาพ", "why_name": "ถามชื่อใช้ What’s your name? อย่าแปลจากภาษาไทยทีละคำ",
    "why_price": "ถามราคา: How much is …? ลำดับคำ “How much costs …” ผิด",
    "why_weather": "พูดว่า What’s the weather like? (ไม่ใช้ How … like)", "why_hungry": "ภาษาอังกฤษพูดว่า I’m hungry (hungry เป็นคุณศัพท์ ข้างหน้าใช้ be)",
    "why_cold_room": "ภาษาอังกฤษพูดว่า I’m cold (ใช้ be ไม่ใช้ have)", "why_age": "อายุใช้ be: I’m thirteen (years old)",
    "why_like_better": "prefer … to … = ชอบ…มากกว่า…", "why_look_forward": "หลัง look forward to ใช้ V-ing",
    "why_borrow": "borrow = ยืม (จากคนอื่น), lend = ให้ยืม", "why_since_years": "ช่วงเวลาใช้ for คู่กับ present perfect",
    "why_become": "หน้าอาชีพต้องมี a/an: become a vet", "why_get_present": "“ได้ของขวัญ” คือ I got a present",
    "why_mobile": "โทรศัพท์มือถือคือ mobile (phone)", "why_menu": "เมนูในร้านอาหารคือ the menu",
    "why_agree": "agree เป็นกริยา: I agree (ไม่ต้องมี am)", "why_opinion": "“ในความคิดของฉัน” คือ in my opinion",
    "why_ill": "พูดว่า I don’t feel well (ไม่ต้องมี me)", "why_thanks": "Thank you very much เป็นวิธีพูดที่ใช้กันทั่วไป",
    "why_meet": "meet = พบ, รู้จัก; meat = เนื้อสัตว์", "why_understand": "ปฏิเสธใช้ don’t: I don’t understand",
    "v_colour_q": "นี่คือสีอะไร", "v_what_is": "ภาษาอังกฤษเรียกว่าอะไร", "v_weather_q": "อากาศเป็นอย่างไร", "v_pic_label": "ภาพ",
}

T.update({
    "phrasal_q": "เติม phrasal verb ({de}):", "phrasal": "{w} = {de} คำที่ตามหลังทำให้ความหมายของกริยาเปลี่ยนไป: {s}",
    "wf_noun": "คำนามของ “{w}” คือคำใด", "wf_adj": "คำคุณศัพท์ของ “{w}” คือคำใด", "wf_opp": "คำตรงข้ามของ “{w}” คืออะไร",
    "wf_person": "คำนามที่หมายถึงคนของ “{w}” คือคำใด",
    "wf_e_noun": "{w} → {form} คำนามมักลงท้ายด้วย -tion, -ment, -ness, -ity, -dom, -ship, -hood",
    "wf_e_adj": "{w} → {form} คำคุณศัพท์มักลงท้ายด้วย -ful, -ous, -able, -al, -y",
    "wf_e_opp": "{w} → {form} คำตรงข้ามมักมี prefix un-, in-, im-, il-, ir-, dis-, mis- ใช้ prefix ใดต้องจำ",
    "wf_e_person": "{w} → {form} คำนามที่หมายถึงคนมักลงท้ายด้วย -er, -or, -ist, -ian",
    "part_q": "ประโยคที่ใช้ participle ประโยคใดมีความหมายเหมือนกัน “{s}”",
    "part_pres": "ความหมายเชิงผู้กระทำ (who is … / who …): ใช้ present participle (V-ing): {s}",
    "part_past": "ความหมายเชิงถูกกระทำ (which was … / which are …): ใช้ past participle (V3): {s}",
    "part_adv": "ถ้าสองส่วนมีประธานเดียวกัน ย่อประโยคเป็น V-ing ได้ (ปฏิเสธ: Not + V-ing): {s}",
    "part_adv_perf": "การกระทำที่เกิดก่อน (after he had …): Having + V3: {s}",
    "coll": "กลุ่มคำที่ใช้คู่กันเสมอ ต้องจำทั้งกลุ่ม: {s}",
    "wish_now": "ปรารถนาสิ่งที่ไม่จริงในปัจจุบัน: I wish + past simple (be มักใช้ were): {s}",
    "wish_past": "เสียดายเรื่องในอดีต: I wish + past perfect (had + V3): {s}",
    "wish_would": "ไม่พอใจการกระทำของคนอื่น: I wish + would + กริยาช่องที่ 1: {s}",
    "report_time": "คำพูดรายงาน: {d}",
    "rs_time": "ในคำพูดรายงาน คำบอกเวลาและสถานที่มักต้องเปลี่ยน: {w} → {form}",
    "formal_q": "ในจดหมายหรืออีเมลทางการ ควรใช้สำนวนใด",
    "formal_greet": "คำขึ้นต้นทางการเมื่อไม่รู้ชื่อผู้รับ: {s}",
    "formal_close_ff": "ขึ้นต้นด้วย “Dear Sir or Madam” ให้ลงท้ายด้วย “Yours faithfully”: {s}",
    "formal_close_s": "ขึ้นต้นด้วย “Dear Mr/Ms …” (รู้ชื่อ) ให้ลงท้ายด้วย “Yours sincerely”: {s}",
    "formal_purpose": "บอกจุดประสงค์ของจดหมายอย่างสุภาพและครบถ้วน: {s}",
    "formal_end": "ประโยคปิดท้ายทางการที่ใช้บ่อย: {s}",
    "formal_request": "ใช้ would/could ขออย่างสุภาพ ไม่ใช่ออกคำสั่ง: {s}",
    "formal_decline": "ใช้ “I am afraid …” ปฏิเสธอย่างสุภาพ ไม่ใช้รูปย่อ: {s}",
    "formal_thanks": "ขอบคุณสำหรับจดหมายอย่างเป็นทางการ: {s}",
    "formal_complain": "ร้องเรียนอย่างเป็นกลาง ไม่ใช้คำไม่สุภาพ: {s}",
    "formal_attach": "พูดถึงไฟล์แนบอย่างเป็นทางการ: {s}",
    "formal_apology": "ขอโทษอย่างเป็นทางการด้วย “apologise”: {s}",
    "formal_offer": "แสดงความยินดีที่จะตอบคำถามอย่างเป็นทางการ: {s}",
    "err_since_for": "“…มานานเท่าไร” ใช้ for + ช่วงเวลา คู่กับ present perfect (ไม่ใช้ present simple) since + จุดเริ่มต้นของเวลา: {s}",
    "err_look_forward": "look forward to + V-ing (to ตรงนี้เป็นคำบุพบท): {s}",
    "err_good_at": "“เก่ง…” = good at: {s}", "err_past": "มี yesterday ใช้ past simple หลัง did ใช้กริยาช่องที่ 1: {s}",
    "err_ps_neg": "he/she/it: doesn’t + กริยาช่องที่ 1 (ไม่เติม -s): {s}", "err_there_are": "“มี (อยู่)” = there is/there are ไม่ใช้ have และ people เป็นพหูพจน์: {s}",
    "err_interested": "“สนใจ” = interested in (interesting = น่าสนใจ): {s}", "err_discuss": "หลัง discuss ตามด้วยกรรมเลย ไม่ต้องมี about: {s}",
    "err_age": "อายุใช้ be: I’m 15 (years old) ไม่พูดว่า “I have 15 years”: {s}", "err_if1": "ส่วน if ไม่ใช้ will: {s}",
    "err_word_order": "ลำดับคำ: ประธาน – กริยา – กรรม/สถานที่ – ลักษณะ – เวลา อย่าแยกกริยากับกรรม: {s}",
    "err_explain": "explain something to somebody (ไม่พูดว่า “explain me”): {s}",
    "err_than": "เมื่อเปรียบเทียบ “กว่า” ใช้ than (ไม่ใช้ as หรือ then): {s}", "err_news": "news ในภาษาอังกฤษเป็นเอกพจน์: {s}",
    "err_information": "information เป็นคำนามนับไม่ได้ ไม่มีพหูพจน์ และไม่ใช้ a: {s}", "err_advice": "advice เป็นคำนามนับไม่ได้ “คำแนะนำหนึ่งข้อ” = a piece of advice: {s}",
    "err_used_to": "be used to + V-ing = คุ้นเคยกับ: {s}", "err_everybody": "หลัง everybody กริยาเป็นเอกพจน์: {s}",
    "err_agree": "agree เป็นกริยา ไม่ต้องมี am: I agree with you: {s}", "err_make_let": "make/let + คน + กริยาช่องที่ 1 ไม่มี to: {s}",
    "err_want_you": "want + คน + to + กริยาช่องที่ 1 (ไม่พูดว่า “want that”): {s}", "err_afraid": "“กลัว” = be afraid of: {s}",
    "err_depend": "“ขึ้นอยู่กับ” = depend on (ไม่ใช้ from): {s}", "err_enjoy": "หลัง enjoy ต้องมีกรรม “สนุกกับการ…” = enjoy yourself: {s}",
    "err_any": "ภาษาอังกฤษไม่ใช้ปฏิเสธซ้อน: don’t … any: {s}", "err_lend": "lend = ให้ยืม, borrow = ยืม: {s}",
    "err_people": "people เป็นพหูพจน์: people are: {s}", "err_job": "หน้าอาชีพต้องมี a/an: {s}",
    "err_since_when": "“…มานานเท่าไรแล้ว” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (ฟังใครหรือสิ่งใด): {s}", "err_wait": "wait for (รอใคร): {s}",
    "err_say_tell": "tell + คน ส่วน say ไม่ตามด้วยคนโดยตรง: {s}", "err_adj_plural": "คุณศัพท์ภาษาอังกฤษไม่มีรูปพหูพจน์: {s}",
    "err_adj_place": "คุณศัพท์อยู่หน้าคำนาม (กลับกันกับภาษาไทย): {s}", "err_ago": "“…ที่แล้ว” = … ago ใช้คู่กับ past simple: {s}",
    "err_hair": "hair (ผม) มักเป็นคำนามนับไม่ได้: {s}", "err_furniture": "furniture (เฟอร์นิเจอร์) เป็นคำนามนับไม่ได้: {s}",
    "err_homework": "homework (การบ้าน) เป็นคำนามนับไม่ได้: {s}", "err_married": "“แต่งงานกับ” = married to: {s}",
    "err_arrive": "arrive at (สถานที่เล็ก) / arrive in (เมือง ประเทศ): {s}", "err_possessive": "เมื่อพูดถึงอวัยวะ ภาษาอังกฤษใช้คำแสดงความเป็นเจ้าของ: {s}",
    "mperf_must": "must have + V3 = คงจะ…แล้วแน่ ๆ (คาดเดาเรื่องในอดีตอย่างมั่นใจ): {s}",
    "mperf_cant": "can’t have + V3 = ไม่น่าจะ…ได้เลย: {s}",
    "mperf_might": "might/may have + V3 = อาจจะ…แล้ว: {s}",
    "mperf_should": "should have + V3 = น่าจะ…แต่ไม่ได้ทำ (ตำหนิ เสียดาย): {s}",
    "mperf_shouldnt": "shouldn’t have + V3 = ไม่น่าจะ…เลย: {s}",
    "mperf_could": "could have + V3 = อาจจะ…ได้ (แต่ไม่ได้เกิดขึ้น): {s}",
    "num_sum": "คำนวณเป็นภาษาอังกฤษ:", "num_sum_e": "{s}: ภาษาอังกฤษพูดว่า {w}",
    "err_when_as": "“ตอนที่…” ในอดีต = when: {s}",
    "err_make_do": "“ทำการบ้าน / ทำผิด” = do homework / make a mistake: {s}",
    # ข้อผิดพลาดที่พบบ่อยของนักเรียนไทย
    "err_although_but": "ภาษาไทยพูดว่า “แม้ว่า… แต่…” แต่ภาษาอังกฤษไม่ใช้ although กับ but ในประโยคเดียวกัน เลือกใช้อย่างใดอย่างหนึ่ง: {s}",
    "err_because_so": "ภาษาไทยพูดว่า “เพราะ… จึง…” แต่ภาษาอังกฤษไม่ใช้ because กับ so ในประโยคเดียวกัน เลือกใช้อย่างใดอย่างหนึ่ง: {s}",
    "err_open_light": "“เปิดไฟ เปิดทีวี” = turn on the light / the TV (ไม่ใช้ open): {s}",
    "err_very_like": "“ชอบมาก” = like … very much หรือ really like (ไม่พูดว่า very like): {s}",
    "err_see_book": "“อ่านหนังสือ” = read a book, “ดูทีวี” = watch TV (ไม่ใช้ see): {s}",
    "err_play_ball": "“เล่นฟุตบอล บาสเกตบอล” ใช้ play และไม่มี the หน้าชื่อกีฬา: {s}",
    "err_he_she": "พูดถึงผู้หญิงใช้ she พูดถึงผู้ชายใช้ he อย่าใช้สลับกัน: {s}",
    "err_take_medicine": "“กินยา” = take medicine (ไม่พูดว่า eat medicine หรือ drink medicine): {s}",
})

T.update({
    "adv_choose": "ประโยคใดถูกต้อง",
    "rv_q": "รายงานคำพูดด้วยกริยารายงานที่เหมาะสม: {d}",
    "pr_q": "เปลี่ยนเป็น passive ด้วยกริยา “มีคนกล่าวว่า มีคนเชื่อว่า”: {d}",
    "inv": "เมื่อคำที่มีความหมายปฏิเสธหรือจำกัด (never, rarely, little, at no time, under no circumstances…) อยู่ต้นประโยค ต้องสลับที่แบบประโยคคำถาม (กริยาช่วยอยู่หน้าประธาน): {s}",
    "inv_only": "Only then / Only when / Only by / Not until อยู่ต้นประโยค ประโยคหลักใช้ลำดับคำแบบคำถาม: {s}",
    "inv_notonly": "Not only อยู่ต้นประโยค: กริยาช่วยอยู่หน้าประธาน แล้วตามด้วย but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect และสลับที่ (พอ…ก็…): {s}",
    "inv_so": "So + คุณศัพท์อยู่ต้นประโยค: กริยาอยู่หน้าประธาน แล้วตามด้วย that: {s}",
    "inv_cond": "ประโยคเงื่อนไขแบบทางการที่ละ if: ขึ้นต้นด้วย Had, Should หรือ Were: {s}",
    "cleft_it": "Cleft sentence It is/was … that/who: ส่วนที่ต้องการเน้นอยู่หลัง It is/was: {s}",
    "cleft_what": "การเน้นด้วย What/All + is/was: สิ่งที่ฉันต้องการคือ… = What I need is …: {s}",
    "mixed_pn": "Mixed conditional: เงื่อนไขในอดีต (if + past perfect) ผลในปัจจุบัน (would + กริยาช่องที่ 1): {s}",
    "mixed_np": "Mixed conditional: เงื่อนไขเป็นความจริงในปัจจุบัน (if + past simple) ผลในอดีต (would have + V3): {s}",
    "unreal_time": "It’s (high/about) time + ประธาน + past simple = ถึงเวลาที่ต้อง…แล้ว: {s}",
    "unreal_rather": "I’d rather + คนอื่น + past simple = ฉันอยากให้คุณ…มากกว่า: {s}",
    "unreal_rather_self": "พูดถึงตัวเอง: I’d rather + กริยาช่องที่ 1 (ไม่มี to): {s}",
    "unreal_better": "had better (’d better) + กริยาช่องที่ 1 ไม่มี to = ควรจะ…ดีกว่า: {s}",
    "unreal_asif": "as if / as though + past simple (ตรงข้ามกับปัจจุบัน) หรือ past perfect (ตรงข้ามกับอดีต) บอกสิ่งที่ไม่เป็นจริง: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple บอกสถานการณ์สมมุติ แล้วตามด้วย would: {s}",
    "fperf": "Future perfect (will have + V3): การกระทำที่จะเสร็จก่อนเวลาหนึ่งในอนาคต มักใช้กับ by: {s}",
    "fprog": "Future continuous (will be + V-ing): การกระทำที่จะกำลังเกิดขึ้น ณ เวลาหนึ่งในอนาคต: {s}",
    "rv_ing": "deny, admit, suggest + V-ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + กริยาช่องที่ 1: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + คน + (not) to + กริยาช่องที่ 1: {s}",
    "rv_prep": "กริยา + คำบุพบท (apologise for, accuse of, congratulate on, insist on, dream of) + V-ing: {s}",
    "rv_that": "complain, claim + that + เลื่อน tense (past simple → past perfect): {s}",
    "pr_inf": "Passive กับกริยารายงาน: ประธาน + is said/believed/expected + to + กริยาช่องที่ 1 (เวลาเดียวกันหรืออนาคต): {s}",
    "pr_perf": "เรื่องที่เกิดก่อนใช้ to have + V3 (passive: to have been + V3): {s}",
    "pr_prog": "การกระทำที่กำลังดำเนินอยู่: to be + V-ing: {s}",
    "pr_it": "โครงสร้างกับ It: It is said/thought/known that … (มีคนกล่าวว่า…): {s}",
    "dc_contrast": "ความขัดแย้ง: however, on the other hand, whereas: {s}",
    "dc_add": "การเพิ่มเติม: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "ผลลัพธ์: as a result, therefore, so: {s}",
    "dc_cause": "สาเหตุ: because, since + ประโยค; because of, due to + คำนาม: {s}",
    "dc_concession": "การยอมรับ: although, even though + ประโยค; despite, in spite of + คำนาม; nevertheless อยู่ต้นประโยค: {s}",
    "dc_example": "ตัวอย่าง: for example, for instance, such as: {s}",
    "dc_conclusion": "สรุป: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "จุดประสงค์: so that + ประโยค, in order to + กริยาช่องที่ 1: {s}",
    "dc_condition": "เงื่อนไข: unless (= if not), provided that: {s}",
})

THEME = {"colours": "สี", "school": "อุปกรณ์การเรียน", "animals": "สัตว์", "family": "ครอบครัว", "body": "ร่างกาย", "food": "อาหารและเครื่องดื่ม",
         "clothes": "เสื้อผ้า", "weather": "สภาพอากาศ", "seasons": "ฤดูกาล", "house": "บ้าน", "free_time": "งานอดิเรกและกีฬา",
         "town": "ในเมือง", "transport": "ยานพาหนะ", "jobs": "อาชีพ", "feelings": "ความรู้สึก", "subjects": "วิชาเรียน",
         "routine": "กิจวัตรประจำวัน", "holidays": "วันหยุดและการเดินทาง", "media": "สื่อและเทคโนโลยี", "environment": "สิ่งแวดล้อม",
         "health": "สุขภาพ", "shopping": "การซื้อของ", "verbs_basic": "การกระทำ", "adjectives": "คำคุณศัพท์",
         "work": "การทำงาน", "society": "สังคมและการเมือง", "technology": "วิทยาศาสตร์และเทคโนโลยี",
         "global": "โลกาภิวัตน์และการย้ายถิ่น", "economy": "เศรษฐกิจและการเงิน"}

TH = {
    # work
    "job application": "ใบสมัครงาน", "interview": "การสัมภาษณ์", "CV": "ประวัติย่อ", "salary": "เงินเดือน", "experience": "ประสบการณ์",
    "colleague": "เพื่อนร่วมงาน", "boss": "หัวหน้า", "employee": "พนักงาน", "part-time job": "งานพาร์ตไทม์", "full-time job": "งานเต็มเวลา",
    "skills": "ทักษะ", "career": "อาชีพการงาน", "work experience": "การฝึกงาน", "training": "การฝึกอบรม", "company": "บริษัท",
    "office": "สำนักงาน", "apply": "สมัคร", "earn": "หาเงิน, ได้รับ (เงิน)", "unemployed": "ว่างงาน", "qualifications": "คุณวุฒิ",
    # society
    "government": "รัฐบาล", "election": "การเลือกตั้ง", "vote": "ลงคะแนนเสียง", "law": "กฎหมาย", "rights": "สิทธิ", "poverty": "ความยากจน",
    "equality": "ความเท่าเทียม", "democracy": "ประชาธิปไตย", "citizen": "พลเมือง", "volunteer": "อาสาสมัคร", "charity": "องค์กรการกุศล",
    "community": "ชุมชน", "protest": "การประท้วง", "opinion": "ความคิดเห็น", "discrimination": "การเลือกปฏิบัติ", "tolerance": "ความอดกลั้น",
    "freedom of speech": "เสรีภาพในการพูด", "politician": "นักการเมือง",
    # technology
    "invention": "สิ่งประดิษฐ์", "research": "การวิจัย", "scientist": "นักวิทยาศาสตร์", "artificial intelligence": "ปัญญาประดิษฐ์", "robot": "หุ่นยนต์",
    "data": "ข้อมูล", "privacy": "ความเป็นส่วนตัว", "device": "อุปกรณ์", "experiment": "การทดลอง", "discovery": "การค้นพบ", "software": "ซอฟต์แวร์",
    "network": "เครือข่าย", "cyberbullying": "การกลั่นแกล้งทางออนไลน์", "fake news": "ข่าวปลอม", "online banking": "ธนาคารออนไลน์", "screen time": "เวลาที่ใช้หน้าจอ",
    "virtual reality": "ความเป็นจริงเสมือน", "update": "อัปเดต",
    # colours
    "red": "สีแดง", "blue": "สีน้ำเงิน", "green": "สีเขียว", "yellow": "สีเหลือง", "orange": "สีส้ม", "purple": "สีม่วง", "pink": "สีชมพู",
    "brown": "สีน้ำตาล", "black": "สีดำ", "white": "สีขาว", "grey": "สีเทา",
    # school
    "pen": "ปากกา", "pencil": "ดินสอ", "rubber": "ยางลบ", "ruler": "ไม้บรรทัด", "book": "หนังสือ", "exercise book": "สมุด", "schoolbag": "กระเป๋านักเรียน",
    "pencil case": "กล่องดินสอ", "desk": "โต๊ะเรียน", "chair": "เก้าอี้", "board": "กระดาน", "scissors": "กรรไกร", "glue": "กาว",
    "sharpener": "กบเหลาดินสอ", "classroom": "ห้องเรียน", "teacher": "ครู", "timetable": "ตารางเรียน", "felt tip": "ปากกาเมจิก", "calculator": "เครื่องคิดเลข",
    "dictionary": "พจนานุกรม",
    # animals
    "dog": "สุนัข", "cat": "แมว", "horse": "ม้า", "cow": "วัว", "pig": "หมู", "sheep": "แกะ", "mouse": "หนู", "rabbit": "กระต่าย",
    "bird": "นก", "fish": "ปลา", "duck": "เป็ด", "frog": "กบ", "lion": "สิงโต", "tiger": "เสือ", "elephant": "ช้าง",
    "monkey": "ลิง", "giraffe": "ยีราฟ", "snake": "งู", "bear": "หมี", "guinea pig": "หนูตะเภา", "hamster": "หนูแฮมสเตอร์",
    "chicken": "ไก่", "bee": "ผึ้ง", "butterfly": "ผีเสื้อ", "squirrel": "กระรอก", "owl": "นกฮูก",
    # family
    "mother": "แม่", "father": "พ่อ", "sister": "พี่สาว, น้องสาว", "brother": "พี่ชาย, น้องชาย", "grandmother": "ย่า, ยาย",
    "grandfather": "ปู่, ตา", "aunt": "ป้า, น้า, อา (ผู้หญิง)", "uncle": "ลุง, น้า, อา (ผู้ชาย)", "cousin": "ลูกพี่ลูกน้อง", "parents": "พ่อแม่",
    "son": "ลูกชาย", "daughter": "ลูกสาว", "baby": "ทารก", "grandparents": "ปู่ย่าตายาย", "twins": "ฝาแฝด",
    # body
    "head": "ศีรษะ", "hair": "ผม", "eye": "ตา", "ear": "หู", "nose": "จมูก", "mouth": "ปาก", "tooth": "ฟัน", "arm": "แขน",
    "hand": "มือ", "finger": "นิ้วมือ", "leg": "ขา", "foot": "เท้า", "knee": "เข่า", "back": "หลัง", "stomach": "ท้อง",
    "neck": "คอ", "shoulder": "ไหล่", "face": "ใบหน้า", "toe": "นิ้วเท้า",
    # food
    "bread": "ขนมปัง", "butter": "เนย", "cheese": "ชีส", "milk": "นม", "water": "น้ำ", "juice": "น้ำผลไม้", "apple": "แอปเปิล",
    "banana": "กล้วย", "orange juice": "น้ำส้ม", "egg": "ไข่", "potato": "มันฝรั่ง", "carrot": "แครอท", "tomato": "มะเขือเทศ",
    "rice": "ข้าว", "cake": "เค้ก", "chocolate": "ช็อกโกแลต", "ice cream": "ไอศกรีม", "sandwich": "แซนด์วิช", "soup": "ซุป",
    "tea": "ชา", "sausage": "ไส้กรอก", "salad": "สลัด", "strawberry": "สตรอว์เบอร์รี", "honey": "น้ำผึ้ง", "jam": "แยม", "pasta": "พาสต้า",
    "biscuit": "ขนมปังกรอบ", "pear": "สาลี่", "grapes": "องุ่น", "onion": "หัวหอม", "meat": "เนื้อสัตว์", "sweets": "ลูกอม",
    # clothes
    "T-shirt": "เสื้อยืด", "jumper": "เสื้อกันหนาวไหมพรม", "trousers": "กางเกงขายาว", "jeans": "กางเกงยีนส์", "skirt": "กระโปรง", "dress": "ชุดเดรส",
    "shoes": "รองเท้า", "socks": "ถุงเท้า", "jacket": "เสื้อแจ็กเก็ต", "coat": "เสื้อโค้ต", "hat": "หมวก", "cap": "หมวกแก๊ป", "scarf": "ผ้าพันคอ",
    "gloves": "ถุงมือ", "boots": "รองเท้าบูต", "shorts": "กางเกงขาสั้น", "shirt": "เสื้อเชิ้ต", "pyjamas": "ชุดนอน", "trainers": "รองเท้ากีฬา", "swimsuit": "ชุดว่ายน้ำ",
    # weather
    "sunny": "แดดออก", "rainy": "ฝนตก", "snowy": "หิมะตก", "windy": "ลมแรง", "cloudy": "มีเมฆมาก", "foggy": "มีหมอก",
    "stormy": "มีพายุ", "hot": "ร้อน", "cold": "หนาว", "warm": "อบอุ่น", "rain": "ฝน", "snow": "หิมะ", "wind": "ลม",
    "cloud": "เมฆ", "thunderstorm": "พายุฝนฟ้าคะนอง", "rainbow": "รุ้ง",
    "spring": "ฤดูใบไม้ผลิ", "summer": "ฤดูร้อน", "autumn": "ฤดูใบไม้ร่วง", "winter": "ฤดูหนาว",
    # house
    "kitchen": "ห้องครัว", "bathroom": "ห้องน้ำ", "bedroom": "ห้องนอน", "living room": "ห้องนั่งเล่น", "garden": "สวน", "hall": "โถงทางเดิน",
    "stairs": "บันได", "window": "หน้าต่าง", "door": "ประตู", "wall": "ผนัง", "floor": "พื้น", "roof": "หลังคา", "garage": "โรงรถ",
    "bed": "เตียง", "sofa": "โซฟา", "table": "โต๊ะ", "cupboard": "ตู้เก็บของ", "wardrobe": "ตู้เสื้อผ้า", "shelf": "ชั้นวางของ", "lamp": "โคมไฟ",
    "fridge": "ตู้เย็น", "cooker": "เตาทำอาหาร", "shower": "ฝักบัว", "bath": "อ่างอาบน้ำ", "armchair": "เก้าอี้นวม", "carpet": "พรม",
    # free time
    "football": "ฟุตบอล", "tennis": "เทนนิส", "swimming": "การว่ายน้ำ", "riding": "การขี่ม้า", "reading": "การอ่านหนังสือ", "dancing": "การเต้นรำ",
    "painting": "การวาดภาพระบายสี", "cycling": "การปั่นจักรยาน", "skating": "การเล่นสเก็ต", "chess": "หมากรุก", "guitar": "กีตาร์", "piano": "เปียโน",
    "drums": "กลองชุด", "basketball": "บาสเกตบอล", "hockey": "ฮอกกี้", "volleyball": "วอลเลย์บอล", "judo": "ยูโด", "climbing": "การปีนเขา",
    "gymnastics": "ยิมนาสติก", "skiing": "การเล่นสกี",
    # town
    "station": "สถานีรถไฟ", "bus stop": "ป้ายรถเมล์", "supermarket": "ซูเปอร์มาร์เก็ต", "baker’s": "ร้านเบเกอรี่", "library": "ห้องสมุด",
    "museum": "พิพิธภัณฑ์", "hospital": "โรงพยาบาล", "police station": "สถานีตำรวจ", "post office": "ที่ทำการไปรษณีย์", "cinema": "โรงภาพยนตร์",
    "park": "สวนสาธารณะ", "church": "โบสถ์", "swimming pool": "สระว่ายน้ำ", "café": "ร้านกาแฟ", "bank": "ธนาคาร", "sports centre": "ศูนย์กีฬา",
    "shopping centre": "ห้างสรรพสินค้า", "bridge": "สะพาน", "street": "ถนน", "zoo": "สวนสัตว์", "town hall": "ศาลาว่าการเมือง", "chemist’s": "ร้านขายยา",
    # transport
    "car": "รถยนต์", "bus": "รถเมล์", "train": "รถไฟ", "bike": "จักรยาน", "plane": "เครื่องบิน", "ship": "เรือเดินสมุทร", "underground": "รถไฟใต้ดิน",
    "taxi": "แท็กซี่", "tram": "รถราง", "motorbike": "รถจักรยานยนต์", "lorry": "รถบรรทุก", "boat": "เรือ", "helicopter": "เฮลิคอปเตอร์",
    "scooter": "สกูตเตอร์",
    # jobs
    "doctor": "แพทย์", "nurse": "พยาบาล", "police officer": "ตำรวจ", "firefighter": "พนักงานดับเพลิง", "vet": "สัตวแพทย์", "farmer": "เกษตรกร",
    "cook": "พ่อครัว, แม่ครัว", "baker": "คนทำขนมปัง", "shop assistant": "พนักงานขาย", "pilot": "นักบิน", "bus driver": "คนขับรถเมล์",
    "mechanic": "ช่างซ่อมรถ", "hairdresser": "ช่างทำผม", "waiter": "พนักงานเสิร์ฟ", "engineer": "วิศวกร", "artist": "ศิลปิน",
    "journalist": "นักข่าว", "dentist": "ทันตแพทย์", "lawyer": "ทนายความ",
    # feelings
    "happy": "มีความสุข", "sad": "เศร้า", "angry": "โกรธ", "tired": "เหนื่อย", "hungry": "หิว", "thirsty": "กระหายน้ำ",
    "bored": "เบื่อ", "excited": "ตื่นเต้น", "scared": "กลัว", "nervous": "ประหม่า", "proud": "ภูมิใจ", "surprised": "ประหลาดใจ",
    "worried": "กังวล", "lonely": "เหงา",
    # subjects
    "maths": "วิชาคณิตศาสตร์", "English": "วิชาภาษาอังกฤษ", "German": "วิชาภาษาเยอรมัน", "art": "วิชาศิลปะ", "music": "วิชาดนตรี", "PE": "วิชาพลศึกษา", "history": "วิชาประวัติศาสตร์",
    "geography": "วิชาภูมิศาสตร์", "biology": "วิชาชีววิทยา", "chemistry": "วิชาเคมี", "physics": "วิชาฟิสิกส์", "French": "วิชาภาษาฝรั่งเศส", "RE": "วิชาศาสนา",
    "drama": "วิชาการละคร", "computing": "วิชาคอมพิวเตอร์",
    # routine
    "get up": "ตื่นนอน", "get dressed": "แต่งตัว", "have breakfast": "กินอาหารเช้า", "go to school": "ไปโรงเรียน", "have lunch": "กินอาหารกลางวัน",
    "do homework": "ทำการบ้าน", "watch TV": "ดูโทรทัศน์", "go to bed": "เข้านอน", "brush your teeth": "แปรงฟัน", "have a shower": "อาบน้ำฝักบัว",
    "tidy your room": "จัดห้อง", "feed the cat": "ให้อาหารแมว", "walk the dog": "พาสุนัขไปเดินเล่น", "make your bed": "จัดที่นอน", "have dinner": "กินอาหารเย็น",
    # holidays
    "beach": "ชายหาด", "sea": "ทะเล", "mountain": "ภูเขา", "river": "แม่น้ำ", "lake": "ทะเลสาบ", "forest": "ป่า", "island": "เกาะ",
    "tent": "เต็นท์", "suitcase": "กระเป๋าเดินทาง", "passport": "หนังสือเดินทาง", "ticket": "ตั๋ว", "map": "แผนที่", "hotel": "โรงแรม", "campsite": "ลานกางเต็นท์",
    "sightseeing": "การเที่ยวชมสถานที่", "souvenir": "ของที่ระลึก", "sunglasses": "แว่นกันแดด", "postcard": "ไปรษณียบัตร",
    # media
    "smartphone": "สมาร์ตโฟน", "laptop": "แล็ปท็อป", "screen": "หน้าจอ", "keyboard": "แป้นพิมพ์", "app": "แอป", "website": "เว็บไซต์",
    "password": "รหัสผ่าน", "message": "ข้อความ", "download": "ดาวน์โหลด", "charger": "ที่ชาร์จ", "headphones": "หูฟัง",
    "social media": "โซเชียลมีเดีย", "selfie": "ภาพเซลฟี", "printer": "เครื่องพิมพ์", "search engine": "เครื่องมือค้นหา", "battery": "แบตเตอรี่",
    # environment
    "pollution": "มลพิษ", "rubbish": "ขยะ", "recycling": "การรีไซเคิล", "climate change": "การเปลี่ยนแปลงสภาพภูมิอากาศ", "energy": "พลังงาน",
    "waste": "ของเสีย, การสิ้นเปลือง", "plastic": "พลาสติก", "solar power": "พลังงานแสงอาทิตย์", "flood": "น้ำท่วม", "drought": "ภัยแล้ง", "environment": "สิ่งแวดล้อม",
    "protect": "ปกป้อง", "wind farm": "ฟาร์มกังหันลม", "greenhouse gas": "ก๊าซเรือนกระจก", "deforestation": "การตัดไม้ทำลายป่า",
    "endangered species": "สัตว์ใกล้สูญพันธุ์", "public transport": "ขนส่งสาธารณะ", "renewable energy": "พลังงานหมุนเวียน",
    # health
    "headache": "ปวดศีรษะ", "a cold": "ไข้หวัด", "fever": "ไข้", "cough": "ไอ", "sore throat": "เจ็บคอ", "medicine": "ยา",
    "appointment": "การนัดหมาย", "injury": "การบาดเจ็บ", "stomach ache": "ปวดท้อง", "plaster": "พลาสเตอร์ปิดแผล", "temperature": "อุณหภูมิร่างกาย",
    "toothache": "ปวดฟัน", "healthy": "สุขภาพดี", "ill": "ป่วย",
    # shopping
    "price": "ราคา", "cheap": "ถูก", "expensive": "แพง", "receipt": "ใบเสร็จ", "size": "ขนาด", "try on": "ลองสวม",
    "change": "เงินทอน", "sale": "การลดราคา", "cash": "เงินสด", "credit card": "บัตรเครดิต", "customer": "ลูกค้า", "changing room": "ห้องลองเสื้อ",
    "discount": "ส่วนลด", "pay": "จ่ายเงิน", "queue": "เข้าคิว",
    # verbs
    "run": "วิ่ง", "jump": "กระโดด", "swim": "ว่ายน้ำ", "sing": "ร้องเพลง", "dance": "เต้นรำ", "read": "อ่าน", "write": "เขียน", "draw": "วาด",
    "eat": "กิน", "drink": "ดื่ม", "sleep": "นอนหลับ", "play": "เล่น", "listen": "ฟัง", "speak": "พูด", "open": "เปิด", "close": "ปิด",
    "help": "ช่วย", "buy": "ซื้อ", "ride": "ขี่", "climb": "ปีน",
    # adjectives
    "big": "ใหญ่", "small": "เล็ก", "old": "แก่, เก่า", "new": "ใหม่", "young": "อายุน้อย", "long": "ยาว", "short": "สั้น",
    "fast": "เร็ว", "slow": "ช้า", "easy": "ง่าย", "difficult": "ยาก", "loud": "เสียงดัง", "quiet": "เงียบ",
    "clean": "สะอาด", "dirty": "สกปรก", "full": "เต็ม", "empty": "ว่างเปล่า", "heavy": "หนัก", "light": "เบา", "strong": "แข็งแรง",
    "weak": "อ่อนแอ", "friendly": "เป็นมิตร", "funny": "ตลก",
    # icons
    "flower": "ดอกไม้", "ball": "ลูกบอล", "cup": "ถ้วย", "star": "ดาว", "moon": "ดวงจันทร์", "umbrella": "ร่ม", "tree": "ต้นไม้",
    "house": "บ้าน", "heart": "หัวใจ", "button": "กระดุม",
    # global
    "globalisation": "โลกาภิวัตน์", "migration": "การย้ายถิ่น", "refugee": "ผู้ลี้ภัย", "immigrant": "ผู้อพยพเข้าเมือง", "asylum": "การลี้ภัย",
    "border": "พรมแดน", "citizenship": "การเป็นพลเมือง", "human rights": "สิทธิมนุษยชน", "developing country": "ประเทศกำลังพัฒนา",
    "inequality": "ความเหลื่อมล้ำ", "free trade": "การค้าเสรี", "multinational company": "บริษัทข้ามชาติ", "cultural diversity": "ความหลากหลายทางวัฒนธรรม",
    "identity": "อัตลักษณ์", "integration": "การผสมกลมกลืน", "prejudice": "อคติ", "minority": "ชนกลุ่มน้อย", "emigrate": "ย้ายไปอยู่ต่างประเทศ",
    "native speaker": "เจ้าของภาษา", "heritage": "มรดก",
    # economy
    "economy": "เศรษฐกิจ", "inflation": "เงินเฟ้อ", "unemployment": "การว่างงาน", "tax": "ภาษี", "income": "รายได้", "profit": "กำไร",
    "debt": "หนี้", "loan": "เงินกู้", "interest rate": "อัตราดอกเบี้ย", "budget": "งบประมาณ", "consumer": "ผู้บริโภค",
    "supply and demand": "อุปสงค์และอุปทาน", "market": "ตลาด", "investment": "การลงทุน", "shareholder": "ผู้ถือหุ้น", "recession": "ภาวะเศรษฐกิจถดถอย",
    "wage": "ค่าแรง", "economic growth": "การเติบโตทางเศรษฐกิจ", "industry": "อุตสาหกรรม", "bankruptcy": "การล้มละลาย",
}

# คำที่มักสับสน: (ภาษาไทย, คำภาษาอังกฤษที่ถูก, คำที่สับสน, ความหมายของคำที่สับสน)
FALSE_FRIENDS = [
    ("ยืม (จากคนอื่น)", "borrow", "lend", "ให้ยืม"), ("ดู (ทีวี การแข่งขัน)", "watch", "see", "มองเห็น"),
    ("พูด (ภาษาหนึ่ง)", "speak", "tell", "เล่า, บอก"), ("ได้ยิน", "hear", "listen", "ตั้งใจฟัง"),
    ("นำมา", "bring", "take", "นำไป"), ("ชนะ (การแข่งขัน)", "win", "beat", "เอาชนะ (ใครบางคน)"),
    ("ทำหาย", "lose", "loose", "หลวม"), ("เงียบ", "quiet", "quite", "ค่อนข้าง"),
    ("ของหวาน", "dessert", "desert", "ทะเลทราย"), ("คำแนะนำ (คำนาม)", "advice", "advise", "แนะนำ (กริยา)"),
    ("ส่งผลต่อ (กริยา)", "affect", "effect", "ผลกระทบ (คำนาม)"), ("หลักการ", "principle", "principal", "ผู้อำนวยการโรงเรียน"),
    ("เครื่องเขียน", "stationery", "stationary", "หยุดนิ่ง"), ("ทะลุผ่าน", "through", "though", "แม้ว่า"),
    ("ผ่านไปแล้ว (อดีต)", "passed", "past", "อดีต"), ("เชื่อ (กริยา)", "believe", "belief", "ความเชื่อ (คำนาม)"),
    ("ใช้ (เวลา)", "spend", "cost", "มีราคา (ประธานเป็นสิ่งของ)"), ("หลับไป", "fall asleep", "sleep", "นอนหลับ"),
    ("มาถึง (เมือง)", "arrive in", "reach", "ไปถึง (ตามด้วยสถานที่โดยตรง)"), ("เสื้อผ้า", "clothes", "cloths", "ผ้าหลายผืน"),
    ("พอดี (ขนาด)", "fit", "suit", "เข้ากับ (สี แบบ)"), ("กุญแจ", "key", "keyboard", "แป้นพิมพ์"),
    ("ร้านขายยา", "chemist’s", "chemistry", "วิชาเคมี"), ("ร้านอาหาร", "restaurant", "canteen", "โรงอาหาร"),
    ("สำเร็จการศึกษา", "graduate", "grade", "ระดับชั้น, คะแนน"), ("การเดินทางระยะสั้น (คำนาม)", "trip", "trap", "กับดัก"),
    ("ประสบการณ์", "experience", "experiment", "การทดลอง"), ("ประดิษฐ์", "invent", "discover", "ค้นพบ (สิ่งที่มีอยู่แล้ว)"),
    ("ที่อยู่", "address", "dress", "ชุดเดรส"), ("การจราจร", "traffic", "transport", "การขนส่ง"),
    ("ห้องครัว", "kitchen", "chicken", "ไก่"), ("สามสิบ", "thirty", "thirteen", "สิบสาม"),
    ("เครื่องแต่งกาย (โดยรวม)", "clothing", "cloth", "ผ้า"), ("เหมาะสม, ถูกต้อง", "proper", "property", "ทรัพย์สิน"),
    ("ยกขึ้น", "raise", "rise", "สูงขึ้น (ไม่มีกรรม)"), ("นอนลง", "lie", "lay", "วาง"),
]

# Phrasal verb: ความหมายภาษาไทย
PHRASAL_L1 = {
    "look after": "ดูแล", "give up": "เลิก, ยอมแพ้", "find out": "ค้นพบ, หาคำตอบ", "put on": "สวมใส่", "take off": "ถอดออก",
    "turn on": "เปิด (เครื่องใช้ไฟฟ้า)", "turn off": "ปิด (เครื่องใช้ไฟฟ้า)", "look up": "เปิดหา (ในพจนานุกรม)", "get on with": "เข้ากันได้ดีกับ",
    "run out of": "หมด, ใช้จนหมด", "come across": "พบโดยบังเอิญ", "set off": "ออกเดินทาง", "pick up": "ไปรับ (ใครบางคน)",
    "look forward to": "ตั้งตารอ", "grow up": "เติบโต", "break down": "เสีย (เครื่องยนต์)", "fill in": "กรอก", "go on": "ทำต่อไป",
    "wake up": "ตื่น", "get up": "ลุกจากที่นอน", "sit down": "นั่งลง", "call back": "โทรกลับ", "throw away": "ทิ้ง",
    "put off": "เลื่อนออกไป", "carry on": "ทำต่อไป", "show off": "อวด", "make up": "แต่งเรื่อง", "check in": "เช็กอิน",
    "turn down": "ลดเสียง", "look for": "มองหา",
}

# ข้อผิดพลาดที่พบบ่อย: ประโยคภาษาอังกฤษเหมือน en_cn (นักเรียนไทยกับนักเรียนจีนผิดคล้ายกัน)
ERR = [(a.replace("Beijing", "Bangkok"), [x.replace("Beijing", "Bangkok") for x in b], k) for a, b, k in en_cn.ERR]
SIT = en_cn.SIT

# บทสนทนา: คำตอบเปลี่ยนเป็นประเทศไทย
DIA_FIX = {"I’m from Germany.": "I’m from Thailand."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "th"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return TH.get(w)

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
        return clock(h % 12 or 12, m, 170, label="นาฬิกา")

    def label_svg(self, svg):
        return svg


P = Pack()
