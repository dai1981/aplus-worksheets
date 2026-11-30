# -*- coding: utf-8 -*-
"""
Language pack: Türkçe for the English generators (en_core, en_vocab, en_read).
Yönergeler ve açıklamalar Türkçe, öğrenciye “sen” diye hitap, kısa cümleler. Tırnak “ … ”.
Değişkenlerin ({w}, {form}, {n} …) hemen arkasına ek getirmiyoruz (“{w}” kelimesinin … gibi araya bir isim koyuyoruz).
"""
from ws_common import svg_wrap  # noqa: F401

T = {
    # yönergeler
    "fill": "Boşluğu doldur:", "fill_neg": "Olumsuz biçimle tamamla:", "fill_q": "Soruyu tamamla:", "fill_fact": "Boşluğu doldur:",
    "fill_wh": "Hangi soru kelimesi eksik?", "fill_plural": "“{w}” kelimesinin çoğuluyla tamamla:", "fill_tag": "Question tag ile tamamla:",
    "fill_article": "Doğru artikelle tamamla:", "no_article": "artikel yok",
    "which_right": "Hangi cümle doğru?", "which_q": "Hangi soru doğru?", "which_order": "Hangi cümlenin sözcük sırası doğru?",
    "answer": "Hangi cevap uygun?", "ff_to_en": "“{w}” İngilizcede nasıl söylenir?", "ff_to_l1": "İngilizce “{w}” kelimesinin anlamı nedir?",
    "ff_e": "“{w}” = {good}. Yanıltıcı kelime: {false} = “{l1f}”.", "ff_e2": "{w} = “{l1f}”. Yanıltıcı kelime: “{l1}” İngilizcede {good} olur.",
    "which_word": "Tanıma uyan kelime hangisi?", "look": "Resme bak:", "what_time": "Saat kaç?",
    "plural": "“{w}” kelimesinin çoğulu nedir?", "he_form": "he, she ve it ile “{w}” fiilinin biçimi nedir?",
    "ing_form": "“{w}” fiilinin -ing biçimi nedir?", "past_of": "“{w}” fiilinin simple past biçimi nedir?",
    "pp_of": "“{w}” fiilinin past participle (üçüncü hâl) biçimi nedir?", "comp_of": "“{w}” sıfatının comparative biçimi nedir?",
    "sup_of": "“{w}” sıfatının superlative biçimi nedir?", "a_an_q": "Hangi biçim doğru?",
    "num_word": "Bu sayı İngilizcede nasıl yazılır? {n}", "word_num": "“{w}” hangi sayı?", "ord_word": "Bu sıra sayısı yazıyla nasıl yazılır? {n}",
    "ord_short": "“{w}” kelimesinin kısaltması nedir?", "say_date": "Bu tarih İngilizcede nasıl söylenir? {d}", "say_price": "Bu fiyat nasıl söylenir? {n}",
    "day_after": "Şu günden sonra hangi gün gelir? {w}", "month_after": "Şu aydan sonra hangi ay gelir? {w}", "month_n": "Yılın şu numaralı ayının adı nedir? {n}",
    "spell_right": "Hangi kelime doğru yazılmış?", "to_passive": "Bu cümlenin edilgen (passive) hâli hangisi? “{s}”",
    "report": "{n} diyor ki: “{d}”", "report_q": "{n} soruyor: “{d}”", "report_cmd": "{n} diyor ki: “{d}”",
    "near": "yakında", "far": "daha uzakta", "plural_w": "çoğul", "singular_w": "tekil",
    # be, have got
    "be": "Özne “{subj}” olunca be fiili “{form}” olur: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "be fiilinin olumsuzu: am not, isn’t, aren’t. {s}",
    "be_q": "Soruda be fiili özneden önce gelir: {s}",
    "be_short": "be ile kısa cevap: {s} Yes ile sonda kısaltma kullanılmaz (Yes, I am).",
    "have_got": "he, she ve it ile has got; diğerleriyle have got: {s}",
    "have_got_neg": "Olumsuz: hasn’t got (he, she, it); diğerleriyle haven’t got. {s}",
    "have_got_q": "have got ile soru: Has/Have başa gelir, got özneden sonra kalır. {s}",
    # çoğul
    "plural_s": "Genellikle -s eklenir: {sg} → {pl}.",
    "plural_es": "s, x, ch, sh ve o ile bitenlere -es eklenir: {sg} → {pl}.",
    "plural_ies": "Ünsüz + y: y harfi -ies olur. {sg} → {pl}.",
    "plural_ves": "-f veya -fe ile biten bazı kelimeler -ves olur: {sg} → {pl}.",
    "plural_irr": "Düzensiz çoğul, ezberlenmeli: {sg} → {pl}.",
    "plural_same": "Tekil ve çoğul aynı: one {sg}, two {pl}.",
    # a / an
    "a_an_an": "Ünlü sesle başlayan kelimeden önce “an”: {s}.", "a_an_a": "Ünsüz sesle başlayan kelimeden önce “a”: {s}. Harf değil, ses önemlidir.",
    # iyelik
    "poss_det": "Özne “{who}” için iyelik sıfatı “{form}” olur.",
    "gen_sg": "’s ile sahiplik: {s}.", "gen_pl": "-s ile biten çoğulda yalnızca kesme işareti konur: {s}.", "gen_irr": "-s ile bitmeyen çoğul ’s alır: {s}.",
    "demonstr": "{near}, {pl} → {form}. (this/that = tekil, these/those = çoğul; this/these = yakında, that/those = daha uzakta)",
    # present simple
    "ps_3sg": "He, she, it: -s takısını unutma! {s}",
    "ps_base": "Bu öznede fiil -s almaz ({subj}): {s}",
    "ps_spell": "{w} → {form}. s, x, ch, sh, o ile bitenlerde -es; ünsüz + y olunca -ies.",
    "ps_neg": "Present simple olumsuz: doesn’t (he, she, it) veya don’t + fiilin yalın hâli. {s}",
    "ps_q": "Present simple soru: Does (he, she, it) veya Do + fiilin yalın hâli: {s}",
    "ps_short": "do/does ile kısa cevap: {s}",
    "freq": "Sıklık zarfları fiilden önce gelir: {s}",
    "freq_be": "be (am, is, are) ile sıklık zarfı fiilden sonra gelir: {s}",
    # can
    "can_fact": "{s}", "can_form": "can fiilinden sonra yalın hâl gelir; to ve -s yok: {s}",
    "can_q": "can ile soru: can başa gelir, do kullanılmaz: {s}", "can_short": "can ile kısa cevap: {s}",
    # soru kelimeleri
    "wh_what": "What = ne, hangi. {s}", "wh_where": "Where = nerede. {s}", "wh_when": "When = ne zaman. {s}", "wh_who": "Who = kim. {s}",
    "wh_why": "Why = neden. Cevap genellikle Because ile başlar. {s}", "wh_how": "How = nasıl. {s}", "wh_how_old": "How old = kaç yaşında. {s}",
    "wh_how_many": "How many = kaç tane (sayılabilen). {s}", "wh_how_much": "How much = ne kadar / kaça. {s}", "wh_whose": "Whose = kimin. {s}",
    "wh_which": "Which = hangisi (birkaç seçenek arasından). {s}", "wh_what_time": "What time = saat kaçta. {s}", "wh_how_often": "How often = ne sıklıkla. {s}",
    "wh_how_long": "How long = ne kadar süre. {s}",
    # edatlar
    "pt_at": "Saatler ve belirli anlar için at (at night, at the weekend): {s}",
    "pt_on": "Günler ve tarihler için on: {s}", "pt_in": "Aylar, yıllar, mevsimler ve günün bölümleri için in: {s}",
    "pp_place": "Yer için doğru kelime: “{w}”.",
    # present continuous
    "prog": "Present continuous: şu anda olan bir eylem için am/is/are + -ing. {s}",
    "ing_spell": "{w} → {form}. Okunmayan -e düşer, -ie → -y olur, kısa ve vurgulu ünlüden sonra son ünsüz ikilenir.",
    "prog_q": "Soru: am/is/are özneden önce: {s}", "prog_neg": "Olumsuz: am not, isn’t, aren’t + -ing: {s}",
    "sop_now": "“{sig}” şu anda olan bir eylemi gösterir → present continuous.",
    "sop_hab": "“{sig}” bir alışkanlığı gösterir → present simple.",
    # geçmiş zaman
    "was_were": "be fiilinin simple past hâli: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Düzenli fiil: -ed eklenir ({w} → {form}). {s}", "past_irr": "Düzensiz fiil: {w} → {form}. {s}",
    "past_neg": "Simple past olumsuz: didn’t + fiilin yalın hâli. {s}", "past_q": "Simple past soru: Did + fiilin yalın hâli. {s}",
    "past_prog": "Past continuous (was/were + -ing): o sırada devam eden uzun eylem için: {s}",
    "when_while_when": "when genellikle kısa ve ani eylemi başlatır: {s}",
    "when_while_while": "while devam eden uzun eylemi başlatır: {s}",
    # some / any, much / many
    "sa_pos": "Olumlu cümlede some: {s}", "sa_neg": "Olumsuz cümlede any: {s}", "sa_q": "Soru cümlesinde any: {s}",
    "sa_offer": "Bir şey ikram ederken ya da isterken some: {s}",
    "mm_count": "“{w}” sayılabilen bir isim → many.", "mm_unc": "“{w}” sayılamayan bir isim → much.",
    "mm_lot": "Olumlu cümlede genellikle a lot of denir: a lot of {w}.",
    "fl_count": "“{w}” sayılabilen bir isim → (a) few. a few = birkaç, few = çok az.", "fl_unc": "“{w}” sayılamayan bir isim → (a) little. a little = biraz, little = çok az.",
    # karşılaştırma
    "comp_short": "Kısa sıfat: -er. {w} → {form}.", "comp_y": "Ünsüz + y → -ier: {w} → {form}.",
    "comp_double": "Kısa ünlü + ünsüz: son ünsüz ikilenir: {w} → {form}.", "comp_e": "-e ile bitiyorsa yalnızca -r eklenir: {w} → {form}.",
    "comp_long": "Uzun sıfat: more + sıfat: {w} → {form}.", "comp_irr": "Düzensiz: {w} → {form}.",
    "sup_short": "Kısa sıfat: the …-est. {w} → {form}.", "sup_y": "Ünsüz + y → -iest: {w} → {form}.",
    "sup_double": "Kısa ünlü + ünsüz: son ünsüz ikilenir: {w} → {form}.", "sup_e": "-e ile bitiyorsa yalnızca -st eklenir: {w} → {form}.",
    "sup_long": "Uzun sıfat: the most + sıfat: {w} → {form}.", "sup_irr": "Düzensiz: {w} → {form}.",
    "than": "Karşılaştırmada “-den daha” için than kullanılır (then değil): {s}", "as_as": "“… kadar …” = as … as: {s}",
    # gelecek zaman
    "going_to": "Plan için going to: am/is/are going to + fiilin yalın hâli. {s}",
    "going_sign": "Olacağı şimdiden belli → going to.",
    "will_pred": "Tahmin için will: {s}", "will_offer": "Bir şeyi yapmayı teklif ederken will: {s}",
    "will_spont": "O anda verilen karar için will: {s}", "will_promise": "Söz verirken will: {s}", "will_fact": "Gelecekteki bir gerçek için will: {s}",
    "fut_arr": "Önceden ayarlanmış bir buluşma için present continuous: {s}",
    "fut_timetable": "Tarifeler ve sabit programlar için present simple: {s}",
    # zamirler
    "obj_pron": "Özne “{w}” için nesne zamiri “{form}” olur.", "poss_pron": "“{form}” tek başına (isim olmadan) kullanılır: It’s {det} {w} → It’s {form}.",
    "reflex": "Dönüşlülük zamiri: {form}. {s}",
    # present perfect
    "presperf": "Present perfect: have/has + past participle ({w} → {form}). {s}",
    "pp_irr": "Düzensiz fiil: {w} – {p} – {form}.",
    "since": "since + başlangıç noktası (ne zamandan beri?): since {w}. {s}", "for": "for + süre (ne kadar zamandır?): for {w}. {s}",
    "adv_ever": "ever = hiç (soru cümlelerinde): {s}", "adv_never": "never = asla, hiç (olumsuz anlam): {s}", "adv_already": "already = zaten, çoktan: {s}",
    "adv_yet_q": "yet = henüz, -dı mı (soruda, sonda): {s}", "adv_yet_neg": "not … yet = henüz … -madı: {s}", "adv_just": "just = az önce, yeni: {s}",
    "pop_past": "“{sig}” geçmişte belirli bir zamanı gösterir → simple past.",
    "pop_perf": "“{sig}” present perfect işaretidir.",
    "ppp": "Şimdiye kadar süren bir eylem için present perfect continuous: have/has been + -ing ({form}).",
    "pastperf": "Daha önce olmuş olan için past perfect (had + past participle): {s}",
    # koşul cümleleri
    "if1_if": "Type 1 koşul cümlesi: if bölümünde present simple kullanılır (will değil): {s}",
    "if1_main": "Type 1 koşul cümlesi: ana cümlede will + fiilin yalın hâli: {s}",
    "if2_if": "Type 2 koşul cümlesi: if bölümünde simple past kullanılır: {s}", "if2_main": "Type 2 koşul cümlesi: ana cümlede would + fiilin yalın hâli: {s}",
    "if3_if": "Type 3 koşul cümlesi: if bölümünde past perfect (had + past participle): {s}",
    "if3_main": "Type 3 koşul cümlesi: ana cümlede would have + past participle: {s}",
    # zarflar
    "adv_ly": "Zarf, bir işin nasıl yapıldığını anlatır: {w} → {form}.", "adv_irr": "Düzensiz zarf: {w} → {form}.",
    "aoa_link": "be, look, feel, taste, smell gibi fiillerden sonra sıfat gelir: {s}",
    "aoa_verb": "Zarf bir fiili niteler: {s}", "aoa_noun": "İsimden önce sıfat gelir: {s}",
    # sıfat cümlecikleri
    "rel_person": "İnsanlar için who: {s}", "rel_thing": "Eşyalar ve hayvanlar için which: {s}", "rel_whose": "whose = kimin … olduğu (+ isim): {s}",
    "rel_place": "Yerler için where: {s}",
    "contact_ok": "Burada ilgi zamiri nesne konumunda: atılabilir. {s}",
    "contact_no": "Burada ilgi zamiri özne konumunda: atılamaz. {s}",
    # kip belirteçleri
    "mod_mustnt": "mustn’t = yasak (yapmamalısın): {s}", "mod_donthave": "don’t have to = zorunlu değil: {s}", "mod_must": "must = -meli, -malı: {s}",
    "mod_can_perm": "Can/May I …? = … yapabilir miyim? {s}", "mod_neednt": "needn’t = gerek yok: {s}",
    "mod_have_to": "have to/has to = zorunda olmak: {s}", "mod_could": "could = -ebildi, -ebilirdi (can fiilinin geçmişi): {s}", "mod_had_to": "had to = zorunda kaldı: {s}",
    "mod_should": "should = -meli (tavsiye): {s}", "mod_shouldnt": "shouldn’t = -memeli: {s}",
    "mod_be_able": "Gelecekte can yerine will be able to: {s}", "mod_be_able_past": "Geçmişte başarabildiğin bir şey için: was/were able to. {s}",
    "mod_cant": "can’t = -emez: {s}", "mod_not_allowed": "not be allowed to = izin verilmemek: {s}", "mod_be_allowed": "Gelecekte izin: will be allowed to. {s}",
    # edilgen çatı
    "pass_pres": "Present simple passive: am/is/are + past participle. {s}", "pass_past": "Simple past passive: was/were + past participle. {s}",
    "pass_fut": "Gelecek zaman passive: will be + past participle. {s}", "pass_prog": "Present continuous passive: am/is/are being + past participle. {s}",
    "pass_perf": "Present perfect passive: has/have been + past participle. {s}", "pass_mod": "Kip belirteciyle passive: modal + be + past participle. {s}",
    "pass_pastprog": "Past continuous passive: was/were being + past participle. {s}", "pass_pastperf": "Past perfect passive: had been + past participle. {s}",
    "pass_rule": "Nesne özne olur, be fiili aynı zamanda kalır, ardından past participle gelir; eylemi yapan by ile söylenir: {s}",
    # dolaylı anlatım
    "rs_is_was": "Zaman kayması: am/is → was. Zamirler de değişir. {s}", "rs_pres_past": "Present simple → simple past. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Simple past → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Dolaylı soru: düz cümle sırası (özne fiilden önce); evet/hayır sorularında if kullanılır. {s}",
    "rs_cmd": "Dolaylı emir: told + kişi + to + fiilin yalın hâli; yasak için not to. {s}",
    # gerund / infinitive
    "gerund_verb": "Bu fiilden sonra -ing biçimi gelir ({w}): {s}", "inf_verb": "Bu fiilden sonra to + yalın hâl gelir ({w}): {s}",
    "gerund_prep": "Edattan sonra -ing biçimi gelir (burada edat: {w}): {s}",
    # question tags
    "tag_pos": "Olumlu cümle → aynı yardımcı fiille olumsuz question tag: {s}",
    "tag_neg": "Olumsuz cümle → olumlu question tag: {s}", "tag_special": "Özel durum: {s}",
    # bağlaçlar
    "link_reason": "because = çünkü: {s}", "link_contrast": "but = ama: {s}", "link_although": "although/even though = -e rağmen, -diği hâlde (+ cümle): {s}",
    "link_however": "However = ancak, bununla birlikte (başta, virgülle): {s}", "link_despite": "despite = -e rağmen (+ isim veya -ing): {s}",
    "link_result": "so = bu yüzden: {s}", "link_or": "or = veya: {s}", "link_therefore": "Therefore = bu nedenle: {s}",
    "link_whereas": "whereas = oysa, -iken (karşıtlık): {s}", "link_so_that": "so that = -sin diye: {s}", "link_then": "Then = sonra, ardından: {s}",
    "link_moreover": "Moreover = üstelik, ayrıca: {s}", "link_unless": "unless = -medikçe, -mezse: {s}",
    "word_order": "Sözcük sırası: özne – fiil – nesne – yer – zaman: {s}",
    # artikeller
    "art_general": "Genel bir anlamda artikel kullanılmaz: {s}", "art_general_pl": "Çoğulla genel konuşurken artikel yok: {s}",
    "art_unique": "Tek olan bir şey için the: {s}", "art_sport": "Spor adlarından önce artikel yok: {s}",
    "art_instrument": "Çalgı adlarından önce the: {s}", "art_institution": "go to school, be in hospital: artikel yok: {s}",
    "art_specific": "Bilinen, belirli bir şey için the: {s}", "art_job": "Meslek adından önce a/an: {s}", "art_meal": "Öğün adlarından önce artikel yok: {s}",
    "art_river": "Nehir adları the alır: {s}", "art_country": "Çoğu ülke adı artikelsiz kullanılır: {s}", "art_country_the": "States, Kingdom veya Republic içeren ülke adları the alır: {s}",
    # sayılar, tarihler, saat, para
    "num": "{n} = {w}", "ord": "{n} = {w}. İstisnalar: first, second, third, fifth, ninth, twelfth.",
    "date": "Tarih sıra sayısıyla söylenir: {s}", "days_list": "Günler: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
    "months_list": "Aylar: January, February, March, April, May, June, July, August, September, October, November, December.",
    "cap_days": "İngilizcede gün ve ay adları büyük harfle yazılır: {w}.",
    "time_oclock": "Tam saat: … o’clock.", "time_half": "Dikkat: half past three = üç buçuk (3.30).",
    "time_qtr": "quarter past = … çeyrek geçiyor, quarter to = … çeyrek var.", "time_5": "Yarım saate kadar … past; sonrasında … to.",
    "price": "Fiyatlar: {s}",
    # kelime bilgisi
    "v_to_en": "“{w}” İngilizcede nasıl söylenir?", "v_to_l1": "“{w}” ne demek?", "v_means": "{w} = {tr}",
    "v_odd": "Hangi kelime gruba uymuyor?", "v_odd_e": "“{w}” → konu: {g}; diğerleri → konu: {g2}.",
    "v_group": "“{w}” hangi konuya ait?", "v_group_e": "{w} = {tr} (konu: {g})",
    "v_spell": "“{tr}” İngilizcede nasıl doğru yazılır?", "v_spell_e": "Doğru yazılışı: “{w}” ({tr}).",
    # okuma, diyaloglar, durumlar
    "read": "Metni oku ve soruyu cevapla:", "rd_e": "Metinde şöyle yazıyor: “{s}”", "rd_true": "Yalnızca bu cümle metne uyuyor.",
    "rd_text": "Cevap metinde var.",
    "dia": "Hangi cevap uygun?", "dia_e": "“{a}” sözüne verilecek cevap: “{b}”",
    "sit_q": "{s} Ne dersin?", "sit_e": "Doğru cevap: “{s}” {why}",
    "sit_cola": "Bir kafedesin ve kola istiyorsun.", "sit_late": "Derse geç kaldın.",
    "sit_way_station": "Bir kadına istasyona nasıl gidileceğini soruyorsun.", "sit_price": "Bir şeyin kaç para olduğunu öğrenmek istiyorsun.",
    "sit_name": "Yeni bir arkadaşının adını öğrenmek istiyorsun.", "sit_repeat": "Anlamadın ve tekrar etmesini rica ediyorsun.",
    "sit_spell": "Bir kelimenin nasıl yazıldığını öğrenmek istiyorsun.", "sit_help": "Yardıma ihtiyacın var ve yardım istiyorsun.",
    "sit_birthday": "Bugün arkadaşının doğum günü.", "sit_toilet": "Tuvaleti arıyorsun.",
    "sit_open_window": "Hava sıcak. Pencereyi açıp açamayacağını soruyorsun.", "sit_understand": "Bir soruyu anlamıyorsun.",
    "sit_meet": "Biriyle tanışıyorsun ve onu selamlıyorsun.", "sit_thanks": "Çok teşekkür ediyorsun.",
    "sit_weather": "Bugün havanın nasıl olduğunu soruyorsun.", "sit_hungry": "Acıktığını söylüyorsun.", "sit_cold_room": "Üşüdüğünü söylüyorsun.",
    "sit_age": "On üç yaşında olduğunu söylüyorsun.", "sit_like_better": "Çayı kahveye tercih ettiğini söylüyorsun.",
    "sit_look_forward": "Mektup arkadaşınla tanışmayı dört gözle beklediğini yazıyorsun.", "sit_borrow": "Arkadaşının bisikletini ödünç almak istiyorsun.",
    "sit_since_years": "Üç yıldır burada yaşadığını söylüyorsun.", "sit_become": "Veteriner olmak istediğini söylüyorsun.",
    "sit_get_present": "Doğum gününde hediye olarak bisiklet aldığını anlatıyorsun.", "sit_mobile": "Bir arkadaşının cep telefonunu kısa bir süre kullanmak istiyorsun.",
    "sit_ticket": "Londra’ya tek yön bilet alıyorsun.", "sit_menu": "Restoranda menüyü görmek istiyorsunuz.",
    "sit_cheaper": "Bir mağazada bir şey çok pahalı. Daha ucuz bir şey olup olmadığını soruyorsun.", "sit_ill": "Kendini iyi hissetmediğini söylüyorsun.",
    "sit_agree": "Katıldığını söylüyorsun.", "sit_opinion": "Sence fikrin harika olduğunu söylüyorsun.",
    "sit_wait": "Birinden kibarca biraz beklemesini rica ediyorsun.",
    "why_cola": "please ile rica kibar olur.", "why_name": "“How do you call yourself?” İngilizcede bu anlamda kullanılmaz; ad What’s your name? ile sorulur.",
    "why_price": "“kaç para”: How much is …? “How much costs …” sırası yanlıştır.",
    "why_weather": "What’s the weather like? denir (How … like değil).", "why_hungry": "İngilizcede I’m hungry denir (“I have hunger” değil).",
    "why_cold_room": "İngilizcede üşümek be ile söylenir: I’m cold.", "why_age": "Yaş be ile söylenir: I’m thirteen (years old); “I have thirteen years” yanlıştır.",
    "why_like_better": "prefer … to … = …-i …-e tercih etmek.", "why_look_forward": "look forward to ifadesinden sonra -ing biçimi gelir.",
    "why_borrow": "borrow = ödünç almak, lend = ödünç vermek.", "why_since_years": "“… yıldır” süre bildirir: for + present perfect.",
    "why_become": "İngilizcede meslekten önce a/an gelir: become a vet.", "why_get_present": "“Hediye olarak aldım” = I got a present; “I had” değil.",
    "why_mobile": "İngiliz İngilizcesinde cep telefonu mobile (phone), Amerika’da cell phone; “cellular” bu anlamda kullanılmaz.", "why_menu": "Restoranın yemek listesi = the menu (a letter = mektup).",
    "why_agree": "agree bir fiildir: I agree (am yok).", "why_opinion": "“bence” = in my opinion.",
    "why_ill": "I don’t feel well denir (me yok).", "why_thanks": "Thank you very much en yaygın biçimdir.",
    "why_meet": "meet = tanışmak, buluşmak; meat = et.", "why_understand": "Olumsuz don’t ile yapılır: I don’t understand.",
    "v_colour_q": "Bu ne renk?", "v_what_is": "İngilizcede nasıl söylenir?", "v_weather_q": "Hava nasıl?", "v_pic_label": "resim",
}

T.update({
    "phrasal_q": "Phrasal verb ile tamamla ({de}):", "phrasal": "{w} = {de}. Edat, fiilin anlamını değiştirir: {s}",
    "wf_noun": "Şu kelimenin isim hâli hangisi? “{w}”", "wf_adj": "Şu kelimenin sıfat hâli hangisi? “{w}”", "wf_opp": "Şu kelimenin zıt anlamlısı hangisi? “{w}”",
    "wf_person": "Şu kelimeyle ilgili kişiye ne denir? “{w}”",
    "wf_e_noun": "{w} → {form}. İsimler çoğunlukla -tion, -ment, -ness, -ity, -dom, -ship veya -hood ile yapılır.",
    "wf_e_adj": "{w} → {form}. Sıfatlar çoğunlukla -ful, -ous, -able, -al veya -y ile yapılır.",
    "wf_e_opp": "{w} → {form}. Zıt anlam un-, in-, im-, il-, ir-, dis- veya mis- ile yapılır; doğru önek öğrenilmeli.",
    "wf_e_person": "{w} → {form}. Kişi adları -er, -or, -ist veya -ian ile yapılır.",
    "part_q": "Ortaçlı (participle) hangi cümle aynı anlamdadır? “{s}”",
    "part_pres": "Etken anlam (who is … / who …): present participle (-ing): {s}",
    "part_past": "Edilgen anlam (which was … / which are …): past participle: {s}",
    "part_adv": "İki bölümün öznesi aynıysa yan cümle -ing biçimine dönüşür (olumsuz: Not + -ing): {s}",
    "part_adv_perf": "Önce olan eylem (after he had …): Having + past participle: {s}",
    "coll": "Kalıp olarak öğrenilen ifade (collocation): {s}",
    "wish_now": "Şimdiki zaman için dilek: I wish + simple past (be ile çoğunlukla were): {s}",
    "wish_past": "Geçmişle ilgili pişmanlık: I wish + past perfect (had + past participle): {s}",
    "wish_would": "Başkasının yaptığı bir şeyden şikâyet: I wish + would + fiilin yalın hâli: {s}",
    "report_time": "Dolaylı anlatım: {d}",
    "rs_time": "Dolaylı anlatımda zaman ve yer kelimeleri çoğunlukla değişir: {w} → {form}.",
    "formal_q": "Resmî bir mektup veya e-postada hangi kalıp uygundur?",
    "formal_greet": "Adını bilmediğin kişiye resmî hitap: {s}",
    "formal_close_ff": "“Dear Sir or Madam” ile başlayan mektup “Yours faithfully” ile biter: {s}",
    "formal_close_s": "“Dear Mr/Ms …” (soyadıyla) ile başlayan mektup “Yours sincerely” ile biter: {s}",
    "formal_purpose": "Mektubun amacı kibarca ve tam cümleyle söylenir: {s}",
    "formal_end": "Sık kullanılan resmî kapanış cümlesi: {s}",
    "formal_request": "Emir yerine would/could ile kibar rica: {s}",
    "formal_decline": "“I am afraid …” ile ve kısaltma kullanmadan kibar ret: {s}",
    "formal_thanks": "Gelen mektuba değinen resmî teşekkür: {s}",
    "formal_complain": "Kaba kelimeler olmadan, nesnel şikâyet: {s}",
    "formal_attach": "Ekten resmî biçimde söz etme: {s}",
    "formal_apology": "“apologise” ile resmî özür: {s}",
    "formal_offer": "Soruları cevaplamayı resmî biçimde teklif etme: {s}",
    "err_since_for": "“… yıldır” süre bildirir: for + present perfect (present simple değil); since + başlangıç noktası: {s}",
    "err_look_forward": "look forward to + -ing (buradaki to bir edattır): {s}",
    "err_good_at": "“… konusunda iyi” = good at: {s}", "err_past": "yesterday ile simple past kullanılır; did ifadesinden sonra yalın hâl gelir: {s}",
    "err_ps_neg": "he/she/it: doesn’t + yalın hâl (-s yok): {s}", "err_there_are": "“var” = there is/there are; people çoğuldur: {s}",
    "err_interested": "“… ile ilgili, …-e meraklı” = interested in (interesting = ilginç): {s}", "err_discuss": "discuss fiili about almaz (“… hakkında tartışmak”): {s}",
    "err_age": "Yaş be ile söylenir: I’m 15 (years old); “I have 15 years” yanlıştır: {s}", "err_if1": "if bölümünde will kullanılmaz: {s}",
    "err_word_order": "Sözcük sırası: özne – fiil – nesne/yer – nasıl – ne zaman; fiil ile nesne ayrılmaz (Türkçede fiil sonda, İngilizcede değil): {s}",
    "err_explain": "explain something to somebody (“explain me” yanlış): {s}",
    "err_than": "Karşılaştırmada “-den daha” = than (as veya then değil): {s}", "err_news": "news İngilizcede tekildir: {s}",
    "err_information": "information çoğul olmaz ve a almaz: {s}", "err_advice": "advice çoğul olmaz; “bir tavsiye” = a piece of advice: {s}",
    "err_used_to": "be used to + -ing = alışkın olmak: {s}", "err_everybody": "everybody tekil fiil alır: {s}",
    "err_agree": "agree bir fiildir, am kullanılmaz: I agree with you (“katılıyorum” → I am agree değil): {s}", "err_make_let": "make/let + kişi + yalın hâl, to yok: {s}",
    "err_want_you": "want + kişi + to + yalın hâl (“want that” değil): {s}", "err_afraid": "“…-den korkmak” = be afraid of: {s}",
    "err_depend": "“…-e bağlı olmak” = depend on (of, from veya to değil): {s}", "err_enjoy": "enjoy bir nesne ister; “eğlenmek” = enjoy yourself: {s}",
    "err_any": "İngilizcede çift olumsuz yoktur: don’t … any: {s}", "err_lend": "lend = ödünç vermek, borrow = ödünç almak: {s}",
    "err_people": "people çoğuldur: people are: {s}", "err_job": "İngilizcede meslekten önce a/an gelir: {s}",
    "err_since_when": "“ne zamandan beri?” = How long have you … ? (present perfect): {s}",
    "err_listen": "listen to (bir şeyi dinlemek; “müzik dinlemek” = listen to music): {s}", "err_wait": "wait for (birini beklemek): {s}",
    "err_say_tell": "tell + kişi; say kişi almaz: {s}", "err_adj_plural": "İngilizcede sıfat çoğul olmaz: {s}",
    "err_adj_place": "Sıfat isimden önce gelir: {s}", "err_ago": "“… önce” (geçmiş) = … ago, simple past ile: {s}",
    "err_hair": "hair sayılamaz (saç): {s}", "err_furniture": "furniture sayılamaz (mobilya): {s}",
    "err_homework": "homework sayılamaz (ödev): {s}", "err_married": "“… ile evli” = married to (with değil): {s}",
    "err_arrive": "arrive at (belirli bir yer) / arrive in (şehir, ülke): {s}", "err_possessive": "İngilizcede vücut bölümlerinde iyelik sıfatı kullanılır: {s}",
    "mperf_must": "must have + past participle = -miş olmalı (geçmişle ilgili güçlü tahmin): {s}",
    "mperf_cant": "can’t have + past participle = -miş olamaz (imkânsız): {s}",
    "mperf_might": "might/may have + past participle = -miş olabilir: {s}",
    "mperf_should": "should have + past participle = -meliydi (eleştiri, pişmanlık): {s}",
    "mperf_shouldnt": "shouldn’t have + past participle = -memeliydi: {s}",
    "mperf_could": "could have + past participle = -ebilirdi (olmayan bir olasılık): {s}",
    "num_sum": "İngilizce hesapla:", "num_sum_e": "{s}: İngilizcede {w}",
    "err_when_as": "Geçmişte “-dığı zaman” = when: {s}",
    "err_make_do": "“ödev yapmak / hata yapmak” = do homework / make a mistake: {s}",
    "err_bored": "Sıkılan kişi bored, sıkıcı olan şey boring: {s}",
    "err_contact": "contact fiilinden sonra to veya with gelmez, doğrudan kişi gelir: {s}",
    "err_enter": "enter fiilinden sonra into veya to gelmez, doğrudan yer gelir: {s}",
    "err_go_home": "home ile to kullanılmaz: go home, come home: {s}",
    "err_go_shopping": "Etkinliklerde go + -ing, to yok: go shopping, go swimming: {s}",
    "err_resemble": "resemble fiilinden sonra with veya to gelmez, doğrudan kişi gelir: {s}",
})

T.update({
    "adv_choose": "Hangi cümle doğru?",
    "rv_q": "Doğru aktarma fiiliyle aktar: {d}",
    "pr_q": "Görüş bildiren bir fiille passive yap: {d}",
    "inv": "Başta olumsuz ya da kısıtlayıcı bir kelime varsa (never, rarely, little, at no time, under no circumstances…) soru cümlesi gibi devrik olur (yardımcı fiil özneden önce): {s}",
    "inv_only": "Only then / Only when / Only by / Not until başta olunca ana cümle soru sırasına geçer: {s}",
    "inv_notonly": "Not only başta: yardımcı fiil özneden önce, sonra but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + devrik past perfect (… -er -mez): {s}",
    "inv_so": "Başta So + sıfat: fiil özneden önce, sonra that: {s}",
    "inv_cond": "if olmadan resmî koşul: başta Had, Should veya Were: {s}",
    "cleft_it": "It is/was … that/who ile vurgulu cümle: vurgulanan kısım It is/was ifadesinden sonra gelir: {s}",
    "cleft_what": "What/All … + is/was ile vurgulu cümle: “İhtiyacım olan şey …” = What I need is…: {s}",
    "mixed_pn": "Karma koşul: koşul geçmişte (if + past perfect), sonuç şimdide (would + yalın hâl): {s}",
    "mixed_np": "Karma koşul: kalıcı durum şimdide (if + simple past), sonuç geçmişte (would have + past participle): {s}",
    "unreal_time": "It’s (high/about) time + özne + simple past = … zamanı geldi de geçiyor: {s}",
    "unreal_rather": "I’d rather + başka biri + simple past = … -mesini tercih ederim: {s}",
    "unreal_rather_self": "Kendinden söz ederken I’d rather + yalın hâl (to yok): {s}",
    "unreal_better": "had better (’d better) + to olmadan yalın hâl = … -sen iyi olur: {s}",
    "unreal_asif": "Gerçek olmayan bir şey için as if / as though + simple past (şimdi) veya past perfect (geçmiş): {s}",
    "unreal_suppose": "Hayalî bir durum için Suppose / Imagine + simple past, sonra would: {s}",
    "fperf": "Future perfect (will have + past participle): eylem gelecekteki bir andan önce bitmiş olacak, çoğunlukla by ile: {s}",
    "fprog": "Future continuous (will be + -ing): eylem gelecekteki bir anda sürüyor olacak: {s}",
    "rv_ing": "deny, admit, suggest + -ing biçimi: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + yalın hâl: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + kişi + (not) to + yalın hâl: {s}",
    "rv_prep": "Fiil + edat (apologise for, accuse of, congratulate on, insist on, dream of) + -ing biçimi: {s}",
    "rv_that": "complain, claim + that + zaman kayması (simple past → past perfect): {s}",
    "pr_inf": "Görüş fiiliyle passive: özne + is said/believed/expected + to + yalın hâl (aynı anda veya gelecekte): {s}",
    "pr_perf": "Olay daha önceyse to have + past participle (passive: to have been + past participle): {s}",
    "pr_prog": "Süren bir eylem için to be + -ing: {s}",
    "pr_it": "Kişisiz yapı: It is said/thought/known that… (… olduğu söyleniyor): {s}",
    "dc_contrast": "Karşıtlık: however, on the other hand, whereas: {s}",
    "dc_add": "Ekleme: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Sonuç: as a result, therefore, so: {s}",
    "dc_cause": "Sebep: because, since + cümle; because of, due to + isim: {s}",
    "dc_concession": "Karşıt sebep: although, even though + cümle; despite, in spite of + isim; başta nevertheless: {s}",
    "dc_example": "Örnek: for example, for instance, such as: {s}",
    "dc_conclusion": "Sonuç bölümü: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Amaç: so that + cümle, in order to + yalın hâl: {s}",
    "dc_condition": "Koşul: unless (= if not), provided that: {s}",
})

THEME = {"colours": "renkler", "school": "okul eşyaları", "animals": "hayvanlar", "family": "aile", "body": "vücut", "food": "yiyecek ve içecekler",
         "clothes": "giysiler", "weather": "hava durumu", "seasons": "mevsimler", "house": "ev", "free_time": "boş zaman ve spor",
         "town": "şehir", "transport": "ulaşım araçları", "jobs": "meslekler", "feelings": "duygular", "subjects": "dersler",
         "routine": "günlük işler", "holidays": "tatil ve yolculuk", "media": "medya ve teknoloji", "environment": "çevre",
         "health": "sağlık", "shopping": "alışveriş", "verbs_basic": "eylemler", "adjectives": "sıfatlar",
         "work": "iş hayatı", "society": "toplum ve siyaset", "technology": "bilim ve teknoloji",
         "global": "küreselleşme ve göç", "economy": "ekonomi ve finans"}

TR = {
    # work
    "job application": "iş başvurusu", "interview": "iş görüşmesi", "CV": "özgeçmiş", "salary": "maaş", "experience": "deneyim",
    "colleague": "iş arkadaşı", "boss": "patron", "employee": "çalışan", "part-time job": "yarı zamanlı iş",
    "full-time job": "tam zamanlı iş", "skills": "beceriler", "career": "kariyer", "work experience": "staj",
    "training": "eğitim (mesleki)", "company": "şirket", "office": "ofis", "apply": "başvurmak", "earn": "kazanmak (para)", "unemployed": "işsiz",
    "qualifications": "nitelikler ve belgeler",
    # society
    "government": "hükümet", "election": "seçim", "vote": "oy vermek", "law": "kanun", "rights": "haklar", "poverty": "yoksulluk",
    "equality": "eşitlik", "democracy": "demokrasi", "citizen": "vatandaş", "volunteer": "gönüllü",
    "charity": "yardım kuruluşu", "community": "topluluk", "protest": "protesto", "opinion": "görüş",
    "discrimination": "ayrımcılık", "tolerance": "hoşgörü", "freedom of speech": "ifade özgürlüğü", "politician": "siyasetçi",
    # technology
    "invention": "icat", "research": "araştırma", "scientist": "bilim insanı", "artificial intelligence": "yapay zekâ",
    "robot": "robot", "data": "veri", "privacy": "mahremiyet", "device": "cihaz", "experiment": "deney", "discovery": "keşif",
    "software": "yazılım", "network": "ağ", "cyberbullying": "siber zorbalık", "fake news": "yalan haber", "online banking": "internet bankacılığı",
    "screen time": "ekran süresi", "virtual reality": "sanal gerçeklik", "update": "güncelleme",
    # colours
    "red": "kırmızı", "blue": "mavi", "green": "yeşil", "yellow": "sarı", "orange": "turuncu", "purple": "mor", "pink": "pembe", "brown": "kahverengi",
    "black": "siyah", "white": "beyaz", "grey": "gri",
    # school
    "pen": "tükenmez kalem", "pencil": "kurşun kalem", "rubber": "silgi", "ruler": "cetvel", "book": "kitap", "exercise book": "defter",
    "schoolbag": "okul çantası", "pencil case": "kalem kutusu", "desk": "sıra", "chair": "sandalye", "board": "yazı tahtası",
    "scissors": "makas", "glue": "yapıştırıcı", "sharpener": "kalemtıraş", "classroom": "sınıf", "teacher": "öğretmen",
    "timetable": "ders programı", "felt tip": "keçeli kalem", "calculator": "hesap makinesi", "dictionary": "sözlük",
    # animals
    "dog": "köpek", "cat": "kedi", "horse": "at", "cow": "inek", "pig": "domuz", "sheep": "koyun", "mouse": "fare",
    "rabbit": "tavşan", "bird": "kuş", "fish": "balık", "duck": "ördek", "frog": "kurbağa", "lion": "aslan", "tiger": "kaplan",
    "elephant": "fil", "monkey": "maymun", "giraffe": "zürafa", "snake": "yılan", "bear": "ayı", "guinea pig": "kobay",
    "hamster": "hamster", "chicken": "tavuk", "bee": "arı", "butterfly": "kelebek", "squirrel": "sincap", "owl": "baykuş",
    # family
    "mother": "anne", "father": "baba", "sister": "kız kardeş", "brother": "erkek kardeş", "grandmother": "büyükanne",
    "grandfather": "büyükbaba", "aunt": "teyze, hala", "uncle": "amca, dayı", "cousin": "kuzen", "parents": "anne baba",
    "son": "oğul", "daughter": "kız evlat", "baby": "bebek", "grandparents": "büyükanne ve büyükbaba", "twins": "ikizler",
    # body
    "head": "baş", "hair": "saç", "eye": "göz", "ear": "kulak", "nose": "burun", "mouth": "ağız", "tooth": "diş",
    "arm": "kol", "hand": "el", "finger": "parmak", "leg": "bacak", "foot": "ayak", "knee": "diz", "back": "sırt",
    "stomach": "karın", "neck": "boyun", "shoulder": "omuz", "face": "yüz", "toe": "ayak parmağı",
    # food
    "bread": "ekmek", "butter": "tereyağı", "cheese": "peynir", "milk": "süt", "water": "su", "juice": "meyve suyu",
    "apple": "elma", "banana": "muz", "orange juice": "portakal suyu", "egg": "yumurta", "potato": "patates",
    "carrot": "havuç", "tomato": "domates", "rice": "pirinç", "cake": "kek", "chocolate": "çikolata", "ice cream": "dondurma",
    "sandwich": "sandviç", "soup": "çorba", "tea": "çay", "sausage": "sosis", "salad": "salata", "strawberry": "çilek",
    "honey": "bal", "jam": "reçel", "pasta": "makarna", "biscuit": "bisküvi", "pear": "armut", "grapes": "üzüm",
    "onion": "soğan", "meat": "et", "sweets": "şekerleme",
    # clothes
    "T-shirt": "tişört", "jumper": "kazak", "trousers": "pantolon", "jeans": "kot pantolon", "skirt": "etek", "dress": "elbise",
    "shoes": "ayakkabı", "socks": "çorap", "jacket": "ceket", "coat": "palto", "hat": "şapka", "cap": "kep",
    "scarf": "atkı", "gloves": "eldiven", "boots": "çizme", "shorts": "şort", "shirt": "gömlek",
    "pyjamas": "pijama", "trainers": "spor ayakkabı", "swimsuit": "mayo",
    # weather, seasons
    "sunny": "güneşli", "rainy": "yağmurlu", "snowy": "karlı", "windy": "rüzgârlı", "cloudy": "bulutlu", "foggy": "sisli", "stormy": "fırtınalı",
    "hot": "çok sıcak", "cold": "soğuk", "warm": "ılık", "rain": "yağmur", "snow": "kar", "wind": "rüzgâr", "cloud": "bulut",
    "thunderstorm": "gök gürültülü fırtına", "rainbow": "gökkuşağı",
    "spring": "ilkbahar", "summer": "yaz", "autumn": "sonbahar", "winter": "kış",
    # house
    "kitchen": "mutfak", "bathroom": "banyo", "bedroom": "yatak odası", "living room": "oturma odası", "garden": "bahçe",
    "hall": "antre", "stairs": "merdiven", "window": "pencere", "door": "kapı", "wall": "duvar", "floor": "zemin", "roof": "çatı",
    "garage": "garaj", "bed": "yatak", "sofa": "kanepe", "table": "masa", "cupboard": "mutfak dolabı", "wardrobe": "gardırop",
    "shelf": "raf", "lamp": "lamba", "fridge": "buzdolabı", "cooker": "ocak", "shower": "duş", "bath": "küvet",
    "armchair": "koltuk", "carpet": "halı",
    # free time
    "football": "futbol", "tennis": "tenis", "swimming": "yüzme", "riding": "binicilik", "reading": "okuma", "dancing": "dans",
    "painting": "resim yapma", "cycling": "bisiklet sürme", "skating": "paten kayma", "chess": "satranç", "guitar": "gitar", "piano": "piyano",
    "drums": "davul", "basketball": "basketbol", "hockey": "hokey", "volleyball": "voleybol", "judo": "judo", "climbing": "tırmanış",
    "gymnastics": "jimnastik", "skiing": "kayak",
    # town
    "station": "istasyon", "bus stop": "otobüs durağı", "supermarket": "süpermarket", "baker’s": "fırın", "library": "kütüphane",
    "museum": "müze", "hospital": "hastane", "police station": "karakol", "post office": "postane", "cinema": "sinema",
    "park": "park", "church": "kilise", "swimming pool": "yüzme havuzu", "café": "kafe", "bank": "banka", "sports centre": "spor merkezi",
    "shopping centre": "alışveriş merkezi", "bridge": "köprü", "street": "sokak", "zoo": "hayvanat bahçesi", "town hall": "belediye binası",
    "chemist’s": "eczane",
    # transport
    "car": "araba", "bus": "otobüs", "train": "tren", "bike": "bisiklet", "plane": "uçak", "ship": "gemi",
    "underground": "metro", "taxi": "taksi", "tram": "tramvay", "motorbike": "motosiklet", "lorry": "kamyon", "boat": "tekne",
    "helicopter": "helikopter", "scooter": "scooter",
    # jobs
    "doctor": "doktor", "nurse": "hemşire", "police officer": "polis memuru",
    "firefighter": "itfaiyeci", "vet": "veteriner", "farmer": "çiftçi",
    "cook": "aşçı", "baker": "fırıncı", "shop assistant": "satış görevlisi", "pilot": "pilot",
    "bus driver": "otobüs şoförü", "mechanic": "tamirci", "hairdresser": "kuaför",
    "waiter": "garson", "engineer": "mühendis", "artist": "sanatçı", "journalist": "gazeteci",
    "dentist": "diş hekimi", "lawyer": "avukat",
    # feelings
    "happy": "mutlu", "sad": "üzgün", "angry": "kızgın", "tired": "yorgun", "hungry": "aç", "thirsty": "susamış", "bored": "canı sıkılmış",
    "excited": "heyecanlı", "scared": "korkmuş", "nervous": "gergin", "proud": "gururlu", "surprised": "şaşırmış", "worried": "endişeli",
    "lonely": "yalnız (kendini yalnız hisseden)",
    # subjects
    "maths": "matematik", "English": "İngilizce", "German": "Almanca", "art": "görsel sanatlar", "music": "müzik", "PE": "beden eğitimi", "history": "tarih",
    "geography": "coğrafya", "biology": "biyoloji", "chemistry": "kimya", "physics": "fizik", "French": "Fransızca", "RE": "din kültürü",
    "drama": "drama", "computing": "bilişim teknolojileri",
    # routine
    "get up": "kalkmak", "get dressed": "giyinmek", "have breakfast": "kahvaltı yapmak", "go to school": "okula gitmek", "have lunch": "öğle yemeği yemek",
    "do homework": "ödev yapmak", "watch TV": "televizyon izlemek", "go to bed": "yatmak", "brush your teeth": "dişlerini fırçalamak", "have a shower": "duş almak",
    "tidy your room": "odanı toplamak", "feed the cat": "kediyi beslemek", "walk the dog": "köpeği gezdirmek", "make your bed": "yatağını toplamak",
    "have dinner": "akşam yemeği yemek",
    # holidays
    "beach": "plaj", "sea": "deniz", "mountain": "dağ", "river": "nehir", "lake": "göl", "forest": "orman", "island": "ada",
    "tent": "çadır", "suitcase": "bavul", "passport": "pasaport", "ticket": "bilet", "map": "harita", "hotel": "otel",
    "campsite": "kamp alanı", "sightseeing": "gezip görme", "souvenir": "hediyelik eşya", "sunglasses": "güneş gözlüğü", "postcard": "kartpostal",
    # media
    "smartphone": "akıllı telefon", "laptop": "dizüstü bilgisayar", "screen": "ekran", "keyboard": "klavye", "app": "uygulama", "website": "web sitesi",
    "password": "şifre", "message": "mesaj", "download": "indirmek", "charger": "şarj aleti", "headphones": "kulaklık",
    "social media": "sosyal medya", "selfie": "özçekim", "printer": "yazıcı", "search engine": "arama motoru", "battery": "pil",
    # environment
    "pollution": "kirlilik", "rubbish": "çöp", "recycling": "geri dönüşüm", "climate change": "iklim değişikliği", "energy": "enerji",
    "waste": "atık", "plastic": "plastik", "solar power": "güneş enerjisi", "flood": "sel", "drought": "kuraklık",
    "environment": "çevre", "protect": "korumak", "wind farm": "rüzgâr santrali", "greenhouse gas": "sera gazı", "deforestation": "ormansızlaşma",
    "endangered species": "nesli tükenmekte olan tür", "public transport": "toplu taşıma", "renewable energy": "yenilenebilir enerji",
    # health
    "headache": "baş ağrısı", "a cold": "nezle", "fever": "ateş", "cough": "öksürük", "sore throat": "boğaz ağrısı",
    "medicine": "ilaç", "appointment": "randevu", "injury": "yaralanma", "stomach ache": "karın ağrısı", "plaster": "yara bandı",
    "temperature": "vücut ısısı", "toothache": "diş ağrısı", "healthy": "sağlıklı", "ill": "hasta",
    # shopping
    "price": "fiyat", "cheap": "ucuz", "expensive": "pahalı", "receipt": "fiş", "size": "beden", "try on": "denemek (giysi)",
    "change": "para üstü", "sale": "indirim dönemi", "cash": "nakit", "credit card": "kredi kartı", "customer": "müşteri",
    "changing room": "deneme kabini", "discount": "indirim", "pay": "ödemek", "queue": "kuyruk",
    # verbs
    "run": "koşmak", "jump": "zıplamak", "swim": "yüzmek", "sing": "şarkı söylemek", "dance": "dans etmek", "read": "okumak", "write": "yazmak", "draw": "çizmek",
    "eat": "yemek yemek", "drink": "içmek", "sleep": "uyumak", "play": "oynamak", "listen": "dinlemek", "speak": "konuşmak", "open": "açmak",
    "close": "kapatmak", "help": "yardım etmek", "buy": "satın almak", "ride": "binmek (ata, bisiklete)", "climb": "tırmanmak",
    # adjectives
    "big": "büyük", "small": "küçük", "old": "yaşlı, eski", "new": "yeni", "young": "genç", "long": "uzun", "short": "kısa", "fast": "hızlı", "slow": "yavaş",
    "easy": "kolay", "difficult": "zor", "loud": "gürültülü", "quiet": "sessiz", "clean": "temiz", "dirty": "kirli",
    "full": "dolu", "empty": "boş", "heavy": "ağır", "light": "hafif", "strong": "güçlü", "weak": "zayıf", "friendly": "cana yakın", "funny": "komik",
    # pictures
    "flower": "çiçek", "ball": "top", "cup": "fincan", "star": "yıldız", "moon": "ay (gök cismi)", "umbrella": "şemsiye", "tree": "ağaç",
    "house": "ev (bina)", "heart": "kalp", "button": "düğme",
    # global
    "globalisation": "küreselleşme", "migration": "göç", "refugee": "mülteci", "immigrant": "göçmen",
    "asylum": "sığınma", "border": "sınır", "citizenship": "vatandaşlık", "human rights": "insan hakları",
    "developing country": "gelişmekte olan ülke", "inequality": "eşitsizlik", "free trade": "serbest ticaret", "multinational company": "çok uluslu şirket",
    "cultural diversity": "kültürel çeşitlilik", "identity": "kimlik", "integration": "uyum", "prejudice": "önyargı",
    "minority": "azınlık", "emigrate": "göç etmek (yurt dışına)", "native speaker": "anadili İngilizce olan kişi", "heritage": "kültürel miras",
    # economy
    "economy": "ekonomi", "inflation": "enflasyon", "unemployment": "işsizlik", "tax": "vergi", "income": "gelir",
    "profit": "kâr", "debt": "borç", "loan": "kredi (borç para)", "interest rate": "faiz oranı", "budget": "bütçe",
    "consumer": "tüketici", "supply and demand": "arz ve talep", "market": "piyasa", "investment": "yatırım",
    "shareholder": "hissedar", "recession": "durgunluk", "wage": "ücret (saatlik veya haftalık)", "economic growth": "ekonomik büyüme",
    "industry": "sanayi", "bankruptcy": "iflas",
}

# yanıltıcı kelimeler: (Türkçe kelime, doğru İngilizce, yanıltıcı kelime, yanıltıcı kelimenin anlamı)
# Türkçeye girmiş ama İngilizcede başka anlama gelen kelimeler
FALSE_FRIENDS = [
    ("sempatik", "likeable / nice", "sympathetic", "anlayışlı, halden anlayan"), ("aktüel", "current / topical", "actual", "gerçek, asıl"),
    ("pasta (doğum günü pastası)", "cake", "pasta", "makarna"), ("spiker", "newsreader / announcer", "speaker", "konuşmacı, hoparlör"),
    ("roman (kitap)", "novel", "Roman", "Romalı"), ("kolej (özel okul)", "private school", "college", "üniversite, yüksekokul"),
    ("klima", "air conditioner", "climate", "iklim"), ("magazin (dedikodu haberi)", "celebrity news / gossip", "magazine", "dergi"),
    ("ekonomik (ucuz)", "cheap / economical", "economic", "ekonomiyle ilgili"), ("pansiyon", "guest house", "pension", "emekli maaşı"),
    ("tost", "toasted sandwich", "toast", "kızarmış ekmek"), ("puro", "cigar", "cigarette", "sigara"),
    ("mont", "jacket / coat", "mount", "dağ; binmek"), ("kartvizit", "business card", "visit card", "İngilizcede kullanılmaz"),
    ("lokanta", "restaurant", "locanda", "İngilizcede yok"), ("prezervatif", "condom", "preservative", "koruyucu katkı maddesi"),
    ("enteresan", "interesting", "interested", "ilgili, meraklı"), ("entelektüel", "intellectual", "intelligent", "zeki"),
    ("kontrol etmek", "check", "control", "yönetmek, denetim altında tutmak"), ("otobüs terminali", "coach station", "terminal (hastalık)", "ölümcül"),
    ("mobilya", "furniture", "mobile", "cep telefonu; hareketli"), ("karton", "cardboard", "carton", "süt veya meyve suyu kutusu"),
    ("ajanda", "diary / planner", "agenda", "toplantı gündemi"), ("kompozisyon (ödev)", "essay", "composition", "beste; bileşim"),
    ("şarj", "charge", "change", "değişiklik; para üstü"), ("realize etmek", "carry out", "realize", "fark etmek"),
    ("lise", "high school", "lease", "kira sözleşmesi"), ("fabrika", "factory", "fabric", "kumaş"),
    ("aksesuar (otomobil)", "car parts", "accessory", "takı, aksesuar; suç ortağı"), ("hostes", "flight attendant", "hostess", "ev sahibesi"),
    ("ödünç almak", "borrow", "lend", "ödünç vermek"), ("hatırlatmak", "remind", "remember", "hatırlamak"),
    ("oldukça", "quite", "quiet", "sessiz"), ("tatlı (yemek sonrası)", "dessert", "desert", "çöl"),
    ("artırmak (fiyatı)", "raise", "rise", "yükselmek (kendi kendine)"), ("kaybetmek", "lose", "loose", "gevşek, bol"),
]
FALSE_FRIENDS = [x for x in FALSE_FRIENDS if x[2] and x[3] and x[1] != x[2]
                 and x[0] not in ("lokanta", "kartvizit", "otobüs terminali", "prezervatif", "lise")]

# phrasal verbs: Türkçe anlamı
PHRASAL_L1 = {
    "look after": "bakmak, ilgilenmek", "give up": "vazgeçmek, bırakmak", "find out": "öğrenmek, ortaya çıkarmak", "put on": "giymek", "take off": "çıkarmak (giysi)",
    "turn on": "açmak (cihaz)", "turn off": "kapatmak (cihaz)", "look up": "(sözlükte) aramak", "get on with": "iyi geçinmek",
    "run out of": "tükenmek, bitmek", "come across": "rastlamak", "set off": "yola çıkmak", "pick up": "almak, alıp götürmek",
    "look forward to": "dört gözle beklemek", "grow up": "büyümek", "break down": "bozulmak", "fill in": "doldurmak (form)", "go on": "devam etmek",
    "wake up": "uyanmak", "get up": "kalkmak", "sit down": "oturmak", "call back": "geri aramak", "throw away": "atmak (çöpe)",
    "put off": "ertelemek", "carry on": "sürdürmek", "show off": "hava atmak", "make up": "uydurmak", "check in": "giriş yapmak (otel, havalimanı)",
    "turn down": "kısmak (sesi)", "look for": "aramak",
}

# Türkçe konuşanların sık hataları: en_mx ile aynı anahtarlar + Türkçeden gelen birkaç hata
from en_mx import ERR as _ERR  # noqa: E402
from en_ko import ERR as _KO  # noqa: E402
ERR = list(_ERR) + [e for e in _KO if e[2] in ("bored", "contact", "enter", "go_home", "go_shopping", "resemble")]

# durumlar: en_read.Read.SIT ile aynı anahtarlar
from en_mx import SIT as _SIT  # noqa: E402
SIT = [(k, ok, ["Happy birth day!" if w == "Happy cumpleaños!" else w for w in bad]) for k, ok, bad in _SIT]

# diyaloglar: cevap Türkiye’ye uyarlandı
DIA_FIX = {"I’m from Germany.": "I’m from Turkey."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "tr"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return TR.get(w)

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
        return _clock(h % 12 or 12, m, 170, label="analog saat")

    def label_svg(self, svg):
        return svg


P = Pack()
