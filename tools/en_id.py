# -*- coding: utf-8 -*-
"""
Language pack: bahasa Indonesia for the English generators (en_core, en_vocab, en_read).
Petunjuk dan penjelasan dalam bahasa Indonesia, kalimat pendek, kamu, tanda kutip “ ”.
ERR・SIT の英語の文は en_cn と同じ（インドネシア語話者も同じ間違いが多い：meskipun… tetapi, karena… maka, nyalakan lampu, sangat suka, minum obat → drink/eat medicine, ada → there have, dia → he/she）。
"""
from ws_common import svg_wrap  # noqa: F401
import en_cn

T = {
    # petunjuk
    "fill": "Isilah titik-titik:", "fill_neg": "Isilah dengan bentuk negatif:", "fill_q": "Lengkapilah pertanyaan:", "fill_fact": "Isilah titik-titik:",
    "fill_wh": "Kata tanya apa yang hilang?", "fill_plural": "Isilah dengan bentuk jamak dari “{w}”:", "fill_tag": "Isilah question tag:",
    "fill_article": "Isilah article:", "no_article": "tanpa article",
    "which_right": "Kalimat mana yang benar?", "which_q": "Pertanyaan mana yang benar?", "which_order": "Kalimat mana yang urutan katanya benar?",
    "answer": "Jawaban mana yang tepat?", "ff_to_en": "Apa bahasa Inggrisnya “{w}”?", "ff_to_l1": "Apa arti kata bahasa Inggris “{w}”?",
    "ff_e": "“{w}” adalah {good}. Jangan tertukar: {false} artinya “{l1f}”.", "ff_e2": "{w} = “{l1f}”. Jangan tertukar: “{l1}” dalam bahasa Inggris adalah {good}.",
    "which_word": "Kata mana yang sesuai dengan penjelasan ini?", "look": "Lihat gambar:", "what_time": "Jam berapa sekarang?",
    "plural": "Apa bentuk jamak dari “{w}”?", "he_form": "Dengan he, she, it, kata “{w}” menjadi apa?",
    "ing_form": "Apa bentuk -ing dari “{w}”?", "past_of": "Apa bentuk lampau (past) dari “{w}”?",
    "pp_of": "Apa bentuk ketiga (past participle) dari “{w}”?", "comp_of": "Apa bentuk perbandingan (comparative) dari “{w}”?",
    "sup_of": "Apa bentuk paling (superlative) dari “{w}”?", "a_an_q": "Bentuk mana yang benar?",
    "num_word": "Bagaimana menulis {n} dalam bahasa Inggris?", "word_num": "“{w}” itu angka berapa?", "ord_word": "Bagaimana menulis {n} dengan kata bahasa Inggris?",
    "ord_short": "Apa bentuk singkat dari “{w}”?", "say_date": "Bagaimana mengucapkan tanggal {d} dalam bahasa Inggris?", "say_price": "Bagaimana membaca {n}?",
    "day_after": "Hari apa sesudah {w}?", "month_after": "Bulan apa sesudah {w}?", "month_n": "Apa nama bulan ke-{n}?",
    "spell_right": "Kata mana yang ejaannya benar?", "to_passive": "Bagaimana bentuk pasif kalimat ini? “{s}”",
    "report": "{n} berkata: “{d}”", "report_q": "{n} bertanya: “{d}”", "report_cmd": "{n} berkata: “{d}”",
    "near": "dekat", "far": "jauh", "plural_w": "jamak", "singular_w": "tunggal",
    # be, have got
    "be": "Subjeknya “{subj}”, jadi pakai “{form}”: {s} (I → am, he/she/it → is, you/we/they → are)",
    "be_neg": "Bentuk negatif be: am not, isn’t, aren’t. {s}",
    "be_q": "Dalam pertanyaan, be diletakkan di depan subjek: {s}",
    "be_short": "Jawaban singkat dengan be: {s} Jawaban Yes tidak disingkat di akhir (Yes, I am).",
    "have_got": "he, she, it memakai has got; subjek lain memakai have got: {s}",
    "have_got_neg": "Bentuk negatif: hasn’t got (he, she, it); subjek lain haven’t got. {s}",
    "have_got_q": "Pertanyaan dengan have got: mulai dengan Has/Have, lalu got sesudah subjek. {s}",
    # jamak
    "plural_s": "Biasanya tambah -s: {sg} → {pl}",
    "plural_es": "Kata yang berakhiran s, x, ch, sh, o mendapat -es: {sg} → {pl}",
    "plural_ies": "Konsonan + y: y menjadi i, lalu tambah -es. {sg} → {pl}",
    "plural_ves": "Beberapa kata berakhiran -f atau -fe menjadi -ves: {sg} → {pl}",
    "plural_irr": "Bentuk jamak tidak beraturan, harus dihafal: {sg} → {pl}",
    "plural_same": "Bentuk tunggal dan jamaknya sama: one {sg}, two {pl}",
    # a / an
    "a_an_an": "Di depan kata yang diawali bunyi vokal pakai “an”: {s}", "a_an_a": "Di depan kata yang diawali bunyi konsonan pakai “a”: {s} Yang dilihat bunyinya, bukan hurufnya.",
    # kepemilikan
    "poss_det": "Kata kepemilikan untuk “{who}” adalah “{form}”.",
    "gen_sg": "Kepemilikan dengan ’s: {s}", "gen_pl": "Kata benda jamak berakhiran -s hanya mendapat tanda ’: {s}", "gen_irr": "Kata benda jamak yang tidak berakhiran -s mendapat ’s: {s}",
    "demonstr": "{near}, {pl} → {form} (this/that untuk tunggal, these/those untuk jamak; this/these untuk yang dekat, that/those untuk yang jauh)",
    # Present simple
    "ps_3sg": "he, she, it: jangan lupa -s! {s}",
    "ps_base": "Subjeknya {subj}, jadi kata kerja tanpa -s: {s}",
    "ps_spell": "{w} → {form}. Kata yang berakhiran s, x, ch, sh, o mendapat -es; konsonan + y menjadi -ies.",
    "ps_neg": "Negatif present simple: doesn’t (he, she, it), subjek lain don’t + kata kerja bentuk dasar. {s}",
    "ps_q": "Pertanyaan present simple: Does (he, she, it) atau Do + kata kerja bentuk dasar: {s}",
    "ps_short": "Jawaban singkat dengan do/does: {s}",
    "freq": "Kata keterangan frekuensi diletakkan di depan kata kerja utama: {s}",
    "freq_be": "Dengan be (am, is, are), kata keterangan frekuensi diletakkan sesudah be: {s}",
    # can
    "can_fact": "{s}", "can_form": "Sesudah can pakai kata kerja bentuk dasar, tanpa to dan tanpa -s: {s}",
    "can_q": "Pertanyaan dengan can: mulai dengan can, tanpa do: {s}", "can_short": "Jawaban singkat dengan can: {s}",
    # kata tanya
    "wh_what": "What = apa. {s}", "wh_where": "Where = di mana. {s}", "wh_when": "When = kapan. {s}", "wh_who": "Who = siapa. {s}",
    "wh_why": "Why = mengapa; jawabannya sering mulai dengan Because. {s}", "wh_how": "How = bagaimana. {s}", "wh_how_old": "How old = berapa umur. {s}",
    "wh_how_many": "How many = berapa banyak (bisa dihitung). {s}", "wh_how_much": "How much = berapa banyak (tidak bisa dihitung), berapa harga. {s}", "wh_whose": "Whose = milik siapa. {s}",
    "wh_which": "Which = yang mana (memilih dari beberapa). {s}", "wh_what_time": "What time = jam berapa. {s}", "wh_how_often": "How often = seberapa sering. {s}",
    "wh_how_long": "How long = berapa lama. {s}",
    # kata depan
    "pt_at": "at untuk jam dan waktu tertentu (at night, at the weekend): {s}",
    "pt_on": "on untuk hari dan tanggal: {s}", "pt_in": "in untuk bulan, tahun, musim, dan bagian hari: {s}",
    "pp_place": "Kata depan tempat yang benar adalah “{w}”.",
    # Present progressive
    "prog": "Present continuous: am/is/are + V-ing untuk kegiatan yang sedang terjadi. {s}",
    "ing_spell": "{w} → {form}. Huruf e yang tidak dibaca dihapus, -ie menjadi -y, suku kata bertekanan dengan satu vokal + satu konsonan menggandakan konsonan akhir.",
    "prog_q": "Pertanyaan: am/is/are di depan subjek. {s}", "prog_neg": "Negatif: am not, isn’t, aren’t + V-ing. {s}",
    "sop_now": "“{sig}” menunjukkan kegiatan yang sedang terjadi → present continuous.",
    "sop_hab": "“{sig}” menunjukkan kebiasaan atau rutinitas → present simple.",
    # lampau
    "was_were": "Bentuk lampau be: was (I, he, she, it), were (you, we, they). {s}",
    "past_reg": "Kata kerja beraturan: tambah -ed ({w} → {form}). {s}", "past_irr": "Kata kerja tidak beraturan: {w} → {form}. {s}",
    "past_neg": "Negatif past simple: didn’t + kata kerja bentuk dasar. {s}", "past_q": "Pertanyaan past simple: Did + kata kerja bentuk dasar. {s}",
    "past_prog": "Past continuous (was/were + V-ing) untuk kegiatan yang sedang berlangsung pada waktu itu: {s}",
    "when_while_when": "when sering dipakai untuk kegiatan singkat yang menyela: {s}",
    "when_while_while": "while dipakai untuk kegiatan panjang yang sedang berlangsung: {s}",
    # some / any, much / many
    "sa_pos": "Kalimat positif memakai some: {s}", "sa_neg": "Kalimat negatif memakai any: {s}", "sa_q": "Kalimat tanya memakai any: {s}",
    "sa_offer": "Saat menawarkan atau meminta sesuatu pakai some: {s}",
    "mm_count": "“{w}” bisa dihitung → many", "mm_unc": "“{w}” tidak bisa dihitung → much",
    "mm_lot": "Dalam kalimat positif sering dipakai a lot of: a lot of {w}",
    "fl_count": "“{w}” bisa dihitung → (a) few: a few = beberapa, few = sangat sedikit", "fl_unc": "“{w}” tidak bisa dihitung → (a) little: a little = sedikit, little = sangat sedikit",
    # perbandingan
    "comp_short": "Kata sifat pendek: tambah -er. {w} → {form}", "comp_y": "Konsonan + y: y menjadi i, lalu -er. {w} → {form}",
    "comp_double": "Satu vokal + satu konsonan: konsonan akhir digandakan. {w} → {form}", "comp_e": "Berakhiran -e: cukup tambah -r. {w} → {form}",
    "comp_long": "Kata sifat panjang: more + kata sifat. {w} → {form}", "comp_irr": "Tidak beraturan: {w} → {form}",
    "sup_short": "Kata sifat pendek: the …-est. {w} → {form}", "sup_y": "Konsonan + y: y menjadi i, lalu -est. {w} → {form}",
    "sup_double": "Satu vokal + satu konsonan: konsonan akhir digandakan. {w} → {form}", "sup_e": "Berakhiran -e: cukup tambah -st. {w} → {form}",
    "sup_long": "Kata sifat panjang: the most + kata sifat. {w} → {form}", "sup_irr": "Tidak beraturan: {w} → {form}",
    "than": "Dalam perbandingan, “daripada” adalah than (bukan then): {s}", "as_as": "“sama … dengan” memakai as … as: {s}",
    # masa depan
    "going_to": "going to untuk rencana: am/is/are going to + kata kerja bentuk dasar. {s}",
    "going_sign": "Tandanya sudah terlihat sekarang → going to.",
    "will_pred": "will untuk perkiraan: {s}", "will_offer": "will untuk menawarkan bantuan: {s}",
    "will_spont": "will untuk keputusan yang diambil saat berbicara: {s}", "will_promise": "will untuk janji: {s}", "will_fact": "will untuk hal yang akan terjadi: {s}",
    "fut_arr": "Present continuous untuk hal yang sudah dijanjikan atau diatur: {s}",
    "fut_timetable": "Present simple untuk jadwal yang sudah pasti: {s}",
    # kata ganti
    "obj_pron": "Kata ganti objek dari “{w}” adalah “{form}”.", "poss_pron": "“{form}” berdiri sendiri (tanpa kata benda sesudahnya): It’s {det} {w} → It’s {form}",
    "reflex": "Kata ganti refleksif: {form}. {s}",
    # Present perfect
    "presperf": "Present perfect: have/has + V3 ({w} → {form}). {s}",
    "pp_irr": "Kata kerja tidak beraturan: {w} – {p} – {form}",
    "since": "since + titik awal waktu (sejak kapan): since {w}. {s}", "for": "for + lamanya waktu (berapa lama): for {w}. {s}",
    "adv_ever": "ever = pernah (dalam pertanyaan): {s}", "adv_never": "never = tidak pernah: {s}", "adv_already": "already = sudah: {s}",
    "adv_yet_q": "yet = sudah … belum? (di akhir pertanyaan): {s}", "adv_yet_neg": "not … yet = belum: {s}", "adv_just": "just = baru saja: {s}",
    "pop_past": "“{sig}” menunjukkan waktu tertentu di masa lalu → past simple.",
    "pop_perf": "“{sig}” adalah kata penanda present perfect.",
    "ppp": "Present perfect continuous untuk kegiatan yang berlangsung terus sampai sekarang: have/has been + V-ing ({form})",
    "pastperf": "Past perfect (had + V3) untuk hal yang terjadi sebelum waktu tertentu di masa lalu: {s}",
    # kalimat pengandaian
    "if1_if": "Conditional tipe 1: bagian if memakai present simple (tanpa will). {s}",
    "if1_main": "Conditional tipe 1: induk kalimat memakai will + kata kerja bentuk dasar. {s}",
    "if2_if": "Conditional tipe 2: bagian if memakai past simple. {s}", "if2_main": "Conditional tipe 2: induk kalimat memakai would + kata kerja bentuk dasar. {s}",
    "if3_if": "Conditional tipe 3: bagian if memakai past perfect (had + V3). {s}",
    "if3_main": "Conditional tipe 3: induk kalimat memakai would have + V3. {s}",
    # kata keterangan
    "adv_ly": "Kata keterangan menjelaskan bagaimana sesuatu dilakukan: {w} → {form}", "adv_irr": "Kata keterangan tidak beraturan: {w} → {form}",
    "aoa_link": "Sesudah kata kerja penghubung seperti be, look, feel, taste, smell pakai kata sifat: {s}",
    "aoa_verb": "Kata keterangan menjelaskan kata kerja: {s}", "aoa_noun": "Di depan kata benda pakai kata sifat: {s}",
    # Relative clause
    "rel_person": "who untuk orang: {s}", "rel_thing": "which untuk benda dan hewan: {s}", "rel_whose": "whose = yang … -nya (+ kata benda): {s}",
    "rel_place": "where untuk tempat: {s}",
    "contact_ok": "Di sini relative pronoun berfungsi sebagai objek, jadi boleh dihilangkan. {s}",
    "contact_no": "Di sini relative pronoun berfungsi sebagai subjek, jadi tidak boleh dihilangkan. {s}",
    # Modal verb
    "mod_mustnt": "mustn’t = tidak boleh (dilarang): {s}", "mod_donthave": "don’t have to = tidak perlu: {s}", "mod_must": "must = harus: {s}",
    "mod_can_perm": "Can/May I …? = Bolehkah saya …? {s}", "mod_neednt": "needn’t = tidak perlu: {s}",
    "mod_have_to": "have to/has to = harus (karena keadaan): {s}", "mod_could": "could = bisa, dulu bisa (bentuk lampau can): {s}", "mod_had_to": "had to = waktu itu harus: {s}",
    "mod_should": "should = sebaiknya (saran): {s}", "mod_shouldnt": "shouldn’t = sebaiknya tidak: {s}",
    "mod_be_able": "Untuk masa depan, can menjadi will be able to: {s}", "mod_be_able_past": "Berhasil melakukan sesuatu di masa lalu: was/were able to. {s}",
    "mod_cant": "can’t = tidak bisa: {s}", "mod_not_allowed": "not be allowed to = tidak diizinkan: {s}", "mod_be_allowed": "“akan diizinkan”: will be allowed to. {s}",
    # Passive
    "pass_pres": "Pasif present simple: am/is/are + V3. {s}", "pass_past": "Pasif past simple: was/were + V3. {s}",
    "pass_fut": "Pasif future simple: will be + V3. {s}", "pass_prog": "Pasif present continuous: am/is/are being + V3. {s}",
    "pass_perf": "Pasif present perfect: has/have been + V3. {s}", "pass_mod": "Pasif dengan modal verb: modal + be + V3. {s}",
    "pass_pastprog": "Pasif past continuous: was/were being + V3. {s}", "pass_pastperf": "Pasif past perfect: had been + V3. {s}",
    "pass_rule": "Objek menjadi subjek, be memakai tense yang sama dengan kalimat asal, lalu V3. Pelaku ditulis sesudah by: {s}",
    # Reported speech
    "rs_is_was": "Tense mundur: am/is → was. Kata ganti juga berubah. {s}", "rs_pres_past": "Present simple → past simple. {s}",
    "rs_can_could": "can → could. {s}", "rs_will_would": "will → would. {s}", "rs_perf_pastperf": "Present perfect → past perfect. {s}",
    "rs_past_pastperf": "Past simple → past perfect. {s}", "rs_prog": "Present continuous → past continuous. {s}", "rs_must": "must → had to. {s}",
    "rs_q": "Pertanyaan dalam kalimat tidak langsung memakai urutan kalimat berita (subjek di depan kata kerja); pertanyaan Yes/No memakai if. {s}",
    "rs_cmd": "Perintah dalam kalimat tidak langsung: told + orang + to + kata kerja bentuk dasar; negatifnya not to. {s}",
    # Gerund / to V
    "gerund_verb": "Sesudah “{w}” pakai V-ing: {s}", "inf_verb": "Sesudah “{w}” pakai to + kata kerja bentuk dasar: {s}",
    "gerund_prep": "Sesudah kata depan (di sini “{w}”) pakai V-ing: {s}",
    # Question tag
    "tag_pos": "Kalimat positif → tag negatif dengan kata kerja bantu yang sama: {s}",
    "tag_neg": "Kalimat negatif → tag positif: {s}", "tag_special": "Kasus khusus: {s}",
    # kata penghubung
    "link_reason": "because = karena: {s}", "link_contrast": "but = tetapi: {s}", "link_although": "although/even though = meskipun (+ klausa): {s}",
    "link_however": "However = namun (di awal kalimat, diikuti koma): {s}", "link_despite": "despite = meskipun (+ kata benda atau V-ing): {s}",
    "link_result": "so = jadi, sehingga: {s}", "link_or": "or = atau: {s}", "link_therefore": "Therefore = oleh karena itu: {s}",
    "link_whereas": "whereas = sedangkan (berlawanan): {s}", "link_so_that": "so that = supaya: {s}", "link_then": "Then = lalu, kemudian: {s}",
    "link_moreover": "Moreover = selain itu: {s}", "link_unless": "unless = kecuali jika, jika tidak: {s}",
    "word_order": "Urutan kata: subjek – kata kerja – objek – tempat – waktu: {s}",
    # Article
    "art_general": "Untuk hal umum tidak pakai article: {s}", "art_general_pl": "Kata benda jamak yang bermakna umum tidak pakai article: {s}",
    "art_unique": "Sesuatu yang hanya ada satu memakai the: {s}", "art_sport": "Di depan nama olahraga tidak pakai article: {s}",
    "art_instrument": "Di depan alat musik pakai the: {s}", "art_institution": "go to school, be in hospital tanpa article: {s}",
    "art_specific": "Benda yang sudah jelas mana yang dimaksud memakai the: {s}", "art_job": "Di depan nama pekerjaan pakai a/an: {s}", "art_meal": "Di depan nama waktu makan tidak pakai article: {s}",
    "art_river": "Di depan nama sungai pakai the: {s}", "art_country": "Kebanyakan nama negara tidak pakai article: {s}", "art_country_the": "Nama negara dengan States, Kingdom, Republic memakai the: {s}",
    # angka, tanggal, jam, uang
    "num": "{n} = {w}", "ord": "{n} = {w}. Yang harus dihafal: first, second, third, fifth, ninth, twelfth",
    "date": "Tanggal dibaca dengan bilangan tingkat: {s}", "days_list": "Hari: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
    "months_list": "Bulan: January, February, March, April, May, June, July, August, September, October, November, December",
    "cap_days": "Dalam bahasa Inggris nama hari dan bulan ditulis dengan huruf besar: {w}",
    "time_oclock": "Jam tepat: … o’clock", "time_half": "Hati-hati: half past three = jam setengah empat (3.30)",
    "time_qtr": "quarter past = lewat 15 menit, quarter to = kurang 15 menit", "time_5": "Sebelum menit ke-30 pakai … past, sesudahnya … to",
    "price": "Harga: {s}",
    # kosakata
    "v_to_en": "Apa bahasa Inggrisnya “{w}”?", "v_to_l1": "Apa arti “{w}”?", "v_means": "{w} = {tr}",
    "v_odd": "Kata mana yang tidak termasuk kelompoknya?", "v_odd_e": "“{w}” termasuk kelompok “{g}”, kata yang lain termasuk “{g2}”.",
    "v_group": "“{w}” termasuk kelompok apa?", "v_group_e": "{w} = {tr} (kelompok: {g})",
    "v_spell": "Bagaimana ejaan kata bahasa Inggris yang artinya “{tr}”?", "v_spell_e": "Ejaan yang benar adalah “{w}” ({tr}).",
    # membaca, dialog, situasi
    "read": "Bacalah teks, lalu jawablah:", "rd_e": "Dalam teks tertulis: “{s}”", "rd_true": "Hanya kalimat ini yang sesuai dengan isi teks.",
    "rd_text": "Jawabannya ada di dalam teks.",
    "dia": "Jawaban mana yang tepat?", "dia_e": "Jawaban untuk “{a}” adalah “{b}”.",
    "sit_q": "{s}. Apa yang kamu katakan?", "sit_e": "Kamu berkata: “{s}” {why}",
    "sit_cola": "Kamu di kafe dan ingin segelas cola", "sit_late": "Kamu terlambat datang ke sekolah",
    "sit_way_station": "Kamu bertanya kepada seorang perempuan jalan ke stasiun", "sit_price": "Kamu ingin tahu harga sebuah barang",
    "sit_name": "Kamu ingin tahu nama teman baru", "sit_repeat": "Kamu kurang jelas mendengar dan meminta orang itu mengulang",
    "sit_spell": "Kamu ingin tahu ejaan sebuah kata", "sit_help": "Kamu butuh bantuan dan meminta tolong",
    "sit_birthday": "Hari ini ulang tahun temanmu", "sit_toilet": "Kamu mencari toilet",
    "sit_open_window": "Udara sangat panas dan kamu bertanya apakah boleh membuka jendela", "sit_understand": "Kamu tidak mengerti pertanyaannya",
    "sit_meet": "Kamu berkenalan dengan teman baru dan menyapanya", "sit_thanks": "Kamu sangat berterima kasih kepada seseorang",
    "sit_weather": "Kamu bertanya bagaimana cuaca hari ini", "sit_hungry": "Kamu mengatakan bahwa kamu lapar", "sit_cold_room": "Kamu mengatakan bahwa kamu kedinginan",
    "sit_age": "Kamu mengatakan bahwa umurmu tiga belas tahun", "sit_like_better": "Kamu mengatakan bahwa kamu lebih suka teh daripada kopi",
    "sit_look_forward": "Kamu menulis surat kepada sahabat pena bahwa kamu tidak sabar bertemu dengannya", "sit_borrow": "Kamu ingin meminjam sepeda temanmu",
    "sit_since_years": "Kamu mengatakan bahwa kamu sudah tiga tahun tinggal di sini", "sit_become": "Kamu mengatakan bahwa kamu ingin menjadi dokter hewan",
    "sit_get_present": "Kamu mengatakan bahwa kamu mendapat sepeda sebagai hadiah ulang tahun", "sit_mobile": "Kamu ingin meminjam ponsel temanmu sebentar",
    "sit_ticket": "Kamu membeli tiket sekali jalan ke London", "sit_menu": "Di restoran, kamu ingin melihat menu",
    "sit_cheaper": "Barang di toko terlalu mahal dan kamu bertanya apakah ada yang lebih murah", "sit_ill": "Kamu mengatakan bahwa kamu merasa tidak enak badan",
    "sit_agree": "Kamu mengatakan bahwa kamu setuju", "sit_opinion": "Kamu mengatakan bahwa menurutmu ide itu sangat bagus",
    "sit_wait": "Kamu meminta orang itu menunggu sebentar dengan sopan",
    "why_cola": "Tambahkan please supaya sopan.", "why_name": "Untuk menanyakan nama pakai What’s your name? Jangan terjemahkan kata per kata dari bahasa Indonesia.",
    "why_price": "Menanyakan harga: How much is …? Urutan “How much costs …” salah.",
    "why_weather": "Katakan What’s the weather like? (bukan How … like).", "why_hungry": "Dalam bahasa Inggris: I’m hungry (hungry adalah kata sifat, di depannya pakai be).",
    "why_cold_room": "Dalam bahasa Inggris: I’m cold (pakai be, bukan have).", "why_age": "Umur memakai be: I’m thirteen (years old).",
    "why_like_better": "prefer … to … = lebih suka … daripada ….", "why_look_forward": "Sesudah look forward to pakai V-ing.",
    "why_borrow": "borrow = meminjam (dari orang lain), lend = meminjamkan.", "why_since_years": "Lamanya waktu memakai for dengan present perfect.",
    "why_become": "Di depan nama pekerjaan harus ada a/an: become a vet.", "why_get_present": "“mendapat hadiah” = I got a present.",
    "why_mobile": "Ponsel dalam bahasa Inggris adalah mobile (phone), bukan handphone.", "why_menu": "Menu di restoran adalah the menu.",
    "why_agree": "agree adalah kata kerja: I agree (tanpa am).", "why_opinion": "“menurut saya” = in my opinion.",
    "why_ill": "Katakan I don’t feel well (tanpa me).", "why_thanks": "Thank you very much adalah ungkapan yang umum.",
    "why_meet": "meet = bertemu, berkenalan; meat = daging.", "why_understand": "Negatifnya memakai don’t: I don’t understand.",
    "v_colour_q": "Warna apa ini?", "v_what_is": "Apa namanya dalam bahasa Inggris?", "v_weather_q": "Bagaimana cuacanya?", "v_pic_label": "Gambar",
}

T.update({
    "phrasal_q": "Isilah dengan phrasal verb ({de}):", "phrasal": "{w} = {de}. Kata sesudahnya mengubah arti kata kerja: {s}",
    "wf_noun": "Apa kata benda dari “{w}”?", "wf_adj": "Apa kata sifat dari “{w}”?", "wf_opp": "Apa lawan kata dari “{w}”?",
    "wf_person": "Apa kata benda untuk orang dari “{w}”?",
    "wf_e_noun": "{w} → {form}. Kata benda sering berakhiran -tion, -ment, -ness, -ity, -dom, -ship, -hood.",
    "wf_e_adj": "{w} → {form}. Kata sifat sering berakhiran -ful, -ous, -able, -al, -y.",
    "wf_e_opp": "{w} → {form}. Lawan kata sering memakai awalan un-, in-, im-, il-, ir-, dis-, mis-; awalan mana yang dipakai harus dihafal.",
    "wf_e_person": "{w} → {form}. Kata benda untuk orang sering berakhiran -er, -or, -ist, -ian.",
    "part_q": "Kalimat dengan participle mana yang artinya sama? “{s}”",
    "part_pres": "Makna aktif (who is … / who …): pakai present participle (V-ing): {s}",
    "part_past": "Makna pasif (which was … / which are …): pakai past participle (V3): {s}",
    "part_adv": "Jika kedua bagian memiliki subjek yang sama, kalimat bisa diringkas dengan V-ing (negatif: Not + V-ing): {s}",
    "part_adv_perf": "Kegiatan yang terjadi lebih dulu (after he had …): Having + V3: {s}",
    "coll": "Kata-kata yang selalu dipakai bersama, hafalkan sebagai satu kesatuan: {s}",
    "wish_now": "Keinginan yang tidak nyata sekarang: I wish + past simple (be biasanya were): {s}",
    "wish_past": "Menyesali hal di masa lalu: I wish + past perfect (had + V3): {s}",
    "wish_would": "Kesal dengan perbuatan orang lain: I wish + would + kata kerja bentuk dasar: {s}",
    "report_time": "Kalimat tidak langsung: {d}",
    "rs_time": "Dalam kalimat tidak langsung, keterangan waktu dan tempat sering berubah: {w} → {form}",
    "formal_q": "Ungkapan mana yang tepat dalam surat atau e-mail resmi?",
    "formal_greet": "Salam pembuka resmi jika tidak tahu nama penerima: {s}",
    "formal_close_ff": "Dibuka dengan “Dear Sir or Madam”, ditutup dengan “Yours faithfully”: {s}",
    "formal_close_s": "Dibuka dengan “Dear Mr/Ms …” (nama diketahui), ditutup dengan “Yours sincerely”: {s}",
    "formal_purpose": "Sampaikan tujuan surat dengan sopan dan lengkap: {s}",
    "formal_end": "Kalimat penutup resmi yang sering dipakai: {s}",
    "formal_request": "Pakai would/could untuk meminta dengan sopan, bukan memerintah: {s}",
    "formal_decline": "Pakai “I am afraid …” untuk menolak dengan sopan, tanpa bentuk singkat: {s}",
    "formal_thanks": "Berterima kasih atas surat secara resmi: {s}",
    "formal_complain": "Mengeluh dengan netral, tanpa kata-kata kasar: {s}",
    "formal_attach": "Menyebut lampiran secara resmi: {s}",
    "formal_apology": "Meminta maaf secara resmi dengan “apologise”: {s}",
    "formal_offer": "Menyatakan bersedia menjawab pertanyaan secara resmi: {s}",
    "err_since_for": "“sudah … berapa lama” memakai for + lamanya waktu dengan present perfect (bukan present simple); since + titik awal waktu: {s}",
    "err_look_forward": "look forward to + V-ing (to di sini adalah kata depan): {s}",
    "err_good_at": "“pandai …” = good at: {s}", "err_past": "Ada yesterday → past simple; sesudah did pakai kata kerja bentuk dasar: {s}",
    "err_ps_neg": "he/she/it: doesn’t + kata kerja bentuk dasar (tanpa -s): {s}", "err_there_are": "“ada” = there is/there are, bukan have; people adalah jamak: {s}",
    "err_interested": "“tertarik” = interested in (interesting = menarik): {s}", "err_discuss": "Sesudah discuss langsung objek, tanpa about: {s}",
    "err_age": "Umur memakai be: I’m 15 (years old), bukan “I have 15 years”: {s}", "err_if1": "Bagian if tidak memakai will: {s}",
    "err_word_order": "Urutan kata: subjek – kata kerja – objek/tempat – cara – waktu. Jangan pisahkan kata kerja dari objeknya: {s}",
    "err_explain": "explain something to somebody (bukan “explain me”): {s}",
    "err_than": "Dalam perbandingan “daripada” memakai than (bukan as atau then): {s}", "err_news": "news dalam bahasa Inggris adalah tunggal: {s}",
    "err_information": "information tidak bisa dihitung: tanpa bentuk jamak dan tanpa a: {s}", "err_advice": "advice tidak bisa dihitung; “satu saran” = a piece of advice: {s}",
    "err_used_to": "be used to + V-ing = sudah terbiasa dengan: {s}", "err_everybody": "Sesudah everybody kata kerjanya tunggal: {s}",
    "err_agree": "agree adalah kata kerja, tanpa am: I agree with you: {s}", "err_make_let": "make/let + orang + kata kerja bentuk dasar tanpa to: {s}",
    "err_want_you": "want + orang + to + kata kerja bentuk dasar (bukan “want that”): {s}", "err_afraid": "“takut” = be afraid of: {s}",
    "err_depend": "“tergantung pada” = depend on (bukan from): {s}", "err_enjoy": "Sesudah enjoy harus ada objek; “bersenang-senang” = enjoy yourself: {s}",
    "err_any": "Bahasa Inggris tidak memakai negatif ganda: don’t … any: {s}", "err_lend": "lend = meminjamkan, borrow = meminjam: {s}",
    "err_people": "people adalah jamak: people are: {s}", "err_job": "Di depan nama pekerjaan harus ada a/an: {s}",
    "err_since_when": "“Sudah berapa lama …?” = How long have you …? (present perfect): {s}",
    "err_listen": "listen to (mendengarkan seseorang atau sesuatu): {s}", "err_wait": "wait for (menunggu seseorang): {s}",
    "err_say_tell": "tell + orang; say tidak langsung diikuti orang: {s}", "err_adj_plural": "Kata sifat bahasa Inggris tidak punya bentuk jamak: {s}",
    "err_adj_place": "Kata sifat di depan kata benda (kebalikan dari bahasa Indonesia): {s}", "err_ago": "“… yang lalu” = … ago, dengan past simple: {s}",
    "err_hair": "hair (rambut) biasanya tidak bisa dihitung: {s}", "err_furniture": "furniture (perabot) tidak bisa dihitung: {s}",
    "err_homework": "homework (PR) tidak bisa dihitung: {s}", "err_married": "“menikah dengan” = married to: {s}",
    "err_arrive": "arrive at (tempat kecil) / arrive in (kota, negara): {s}", "err_possessive": "Untuk anggota tubuh bahasa Inggris memakai kata kepemilikan: {s}",
    "mperf_must": "must have + V3 = pasti sudah … (dugaan kuat tentang masa lalu): {s}",
    "mperf_cant": "can’t have + V3 = tidak mungkin sudah …: {s}",
    "mperf_might": "might/may have + V3 = mungkin sudah …: {s}",
    "mperf_should": "should have + V3 = seharusnya …, tetapi tidak dilakukan (menyesal, menegur): {s}",
    "mperf_shouldnt": "shouldn’t have + V3 = seharusnya tidak …: {s}",
    "mperf_could": "could have + V3 = sebenarnya bisa … (tetapi tidak terjadi): {s}",
    "num_sum": "Hitunglah dalam bahasa Inggris:", "num_sum_e": "{s}: dalam bahasa Inggris {w}",
    "err_when_as": "“ketika …” di masa lalu = when: {s}",
    "err_make_do": "“mengerjakan PR / membuat kesalahan” = do homework / make a mistake: {s}",
    # kesalahan yang sering dibuat siswa Indonesia
    "err_although_but": "Dalam bahasa Indonesia ada “meskipun … tetapi …”, tetapi dalam bahasa Inggris although dan but tidak dipakai dalam satu kalimat. Pilih salah satu: {s}",
    "err_because_so": "Dalam bahasa Indonesia ada “karena … maka …”, tetapi dalam bahasa Inggris because dan so tidak dipakai dalam satu kalimat. Pilih salah satu: {s}",
    "err_open_light": "“menyalakan lampu, TV” = turn on the light / the TV (bukan open): {s}",
    "err_very_like": "“sangat suka” = like … very much atau really like (bukan very like): {s}",
    "err_see_book": "“membaca buku” = read a book, “menonton TV” = watch TV (bukan see): {s}",
    "err_play_ball": "“bermain sepak bola, basket” memakai play dan tanpa the di depan nama olahraga: {s}",
    "err_he_she": "Dalam bahasa Indonesia “dia” untuk laki-laki dan perempuan. Dalam bahasa Inggris perempuan she, laki-laki he: {s}",
    "err_take_medicine": "“minum obat” = take medicine (bukan drink medicine atau eat medicine): {s}",
})

T.update({
    "adv_choose": "Kalimat mana yang benar?",
    "rv_q": "Laporkan ucapan ini dengan reporting verb yang tepat: {d}",
    "pr_q": "Ubahlah menjadi pasif dengan kata kerja “dikatakan, diyakini”: {d}",
    "inv": "Jika kata bermakna negatif atau terbatas (never, rarely, little, at no time, under no circumstances…) di awal kalimat, urutan kata dibalik seperti pertanyaan (kata kerja bantu di depan subjek): {s}",
    "inv_only": "Only then / Only when / Only by / Not until di awal kalimat: induk kalimat memakai urutan pertanyaan: {s}",
    "inv_notonly": "Not only di awal kalimat: kata kerja bantu di depan subjek, lalu but … also: {s}",
    "inv_nosooner": "No sooner … than / Hardly … when / Scarcely … when + past perfect dengan inversi (baru saja … sudah …): {s}",
    "inv_so": "So + kata sifat di awal kalimat: kata kerja di depan subjek, lalu that: {s}",
    "inv_cond": "Pengandaian resmi tanpa if: mulai dengan Had, Should, atau Were: {s}",
    "cleft_it": "Cleft sentence It is/was … that/who: bagian yang ditekankan diletakkan sesudah It is/was: {s}",
    "cleft_what": "Penekanan dengan What/All + is/was: Yang saya butuhkan adalah … = What I need is …: {s}",
    "mixed_pn": "Mixed conditional: syarat di masa lalu (if + past perfect), akibat di masa kini (would + kata kerja bentuk dasar): {s}",
    "mixed_np": "Mixed conditional: syarat yang berlaku sekarang (if + past simple), akibat di masa lalu (would have + V3): {s}",
    "unreal_time": "It’s (high/about) time + subjek + past simple = sudah waktunya …: {s}",
    "unreal_rather": "I’d rather + orang lain + past simple = saya lebih suka kamu …: {s}",
    "unreal_rather_self": "Tentang diri sendiri: I’d rather + kata kerja bentuk dasar (tanpa to): {s}",
    "unreal_better": "had better (’d better) + kata kerja bentuk dasar tanpa to = sebaiknya …: {s}",
    "unreal_asif": "as if / as though + past simple (berlawanan dengan sekarang) atau past perfect (berlawanan dengan masa lalu) untuk hal yang tidak nyata: {s}",
    "unreal_suppose": "Suppose / Imagine + past simple untuk keadaan andaian, lalu would: {s}",
    "fperf": "Future perfect (will have + V3): kegiatan yang sudah selesai sebelum waktu tertentu di masa depan, sering dengan by: {s}",
    "fprog": "Future continuous (will be + V-ing): kegiatan yang sedang berlangsung pada waktu tertentu di masa depan: {s}",
    "rv_ing": "deny, admit, suggest + V-ing: {s}",
    "rv_to": "offer, refuse, promise, agree, threaten + to + kata kerja bentuk dasar: {s}",
    "rv_obj": "advise, ask, tell, warn, order, remind, beg, allow, encourage + orang + (not) to + kata kerja bentuk dasar: {s}",
    "rv_prep": "Kata kerja + kata depan (apologise for, accuse of, congratulate on, insist on, dream of) + V-ing: {s}",
    "rv_that": "complain, claim + that + tense mundur (past simple → past perfect): {s}",
    "pr_inf": "Pasif dengan reporting verb: subjek + is said/believed/expected + to + kata kerja bentuk dasar (waktu sama atau masa depan): {s}",
    "pr_perf": "Hal yang terjadi lebih dulu: to have + V3 (pasif: to have been + V3): {s}",
    "pr_prog": "Kegiatan yang sedang berlangsung: to be + V-ing: {s}",
    "pr_it": "Struktur dengan It: It is said/thought/known that … (dikatakan bahwa …): {s}",
    "dc_contrast": "Pertentangan: however, on the other hand, whereas: {s}",
    "dc_add": "Penambahan: furthermore, moreover, in addition, what is more: {s}",
    "dc_result": "Akibat: as a result, therefore, so: {s}",
    "dc_cause": "Sebab: because, since + klausa; because of, due to + kata benda: {s}",
    "dc_concession": "Pengakuan: although, even though + klausa; despite, in spite of + kata benda; nevertheless di awal kalimat: {s}",
    "dc_example": "Contoh: for example, for instance, such as: {s}",
    "dc_conclusion": "Kesimpulan: in conclusion, all things considered, to sum up: {s}",
    "dc_purpose": "Tujuan: so that + klausa, in order to + kata kerja bentuk dasar: {s}",
    "dc_condition": "Syarat: unless (= if not), provided that: {s}",
})

THEME = {"colours": "warna", "school": "alat sekolah", "animals": "hewan", "family": "keluarga", "body": "tubuh", "food": "makanan dan minuman",
         "clothes": "pakaian", "weather": "cuaca", "seasons": "musim", "house": "rumah", "free_time": "hobi dan olahraga",
         "town": "di kota", "transport": "kendaraan", "jobs": "pekerjaan", "feelings": "perasaan", "subjects": "mata pelajaran",
         "routine": "kegiatan sehari-hari", "holidays": "liburan dan perjalanan", "media": "media dan teknologi", "environment": "lingkungan",
         "health": "kesehatan", "shopping": "berbelanja", "verbs_basic": "kegiatan", "adjectives": "kata sifat",
         "work": "dunia kerja", "society": "masyarakat dan politik", "technology": "sains dan teknologi",
         "global": "globalisasi dan migrasi", "economy": "ekonomi dan keuangan"}

ID = {
    # work
    "job application": "lamaran kerja", "interview": "wawancara", "CV": "daftar riwayat hidup", "salary": "gaji", "experience": "pengalaman",
    "colleague": "rekan kerja", "boss": "atasan", "employee": "karyawan", "part-time job": "kerja paruh waktu", "full-time job": "kerja penuh waktu",
    "skills": "keterampilan", "career": "karier", "work experience": "magang", "training": "pelatihan", "company": "perusahaan",
    "office": "kantor", "apply": "melamar", "earn": "mendapat (uang)", "unemployed": "menganggur", "qualifications": "kualifikasi",
    # society
    "government": "pemerintah", "election": "pemilihan umum", "vote": "memberi suara", "law": "hukum", "rights": "hak", "poverty": "kemiskinan",
    "equality": "kesetaraan", "democracy": "demokrasi", "citizen": "warga negara", "volunteer": "relawan", "charity": "badan amal",
    "community": "masyarakat setempat", "protest": "unjuk rasa", "opinion": "pendapat", "discrimination": "diskriminasi", "tolerance": "toleransi",
    "freedom of speech": "kebebasan berpendapat", "politician": "politikus",
    # technology
    "invention": "penemuan (alat baru)", "research": "penelitian", "scientist": "ilmuwan", "artificial intelligence": "kecerdasan buatan", "robot": "robot",
    "data": "data", "privacy": "privasi", "device": "perangkat", "experiment": "percobaan", "discovery": "penemuan (hal yang sudah ada)", "software": "perangkat lunak",
    "network": "jaringan", "cyberbullying": "perundungan daring", "fake news": "berita bohong", "online banking": "perbankan daring", "screen time": "waktu di depan layar",
    "virtual reality": "realitas virtual", "update": "pembaruan",
    # colours
    "red": "merah", "blue": "biru", "green": "hijau", "yellow": "kuning", "orange": "oranye", "purple": "ungu", "pink": "merah muda",
    "brown": "cokelat", "black": "hitam", "white": "putih", "grey": "abu-abu",
    # school
    "pen": "pulpen", "pencil": "pensil", "rubber": "penghapus", "ruler": "penggaris", "book": "buku", "exercise book": "buku tulis", "schoolbag": "tas sekolah",
    "pencil case": "kotak pensil", "desk": "meja belajar", "chair": "kursi", "board": "papan tulis", "scissors": "gunting", "glue": "lem",
    "sharpener": "rautan", "classroom": "ruang kelas", "teacher": "guru", "timetable": "jadwal pelajaran", "felt tip": "spidol", "calculator": "kalkulator",
    "dictionary": "kamus",
    # animals
    "dog": "anjing", "cat": "kucing", "horse": "kuda", "cow": "sapi", "pig": "babi", "sheep": "domba", "mouse": "tikus", "rabbit": "kelinci",
    "bird": "burung", "fish": "ikan", "duck": "bebek", "frog": "katak", "lion": "singa", "tiger": "harimau", "elephant": "gajah",
    "monkey": "monyet", "giraffe": "jerapah", "snake": "ular", "bear": "beruang", "guinea pig": "marmut", "hamster": "hamster",
    "chicken": "ayam", "bee": "lebah", "butterfly": "kupu-kupu", "squirrel": "tupai", "owl": "burung hantu",
    # family
    "mother": "ibu", "father": "ayah", "sister": "kakak/adik perempuan", "brother": "kakak/adik laki-laki", "grandmother": "nenek",
    "grandfather": "kakek", "aunt": "bibi, tante", "uncle": "paman, om", "cousin": "sepupu", "parents": "orang tua",
    "son": "anak laki-laki", "daughter": "anak perempuan", "baby": "bayi", "grandparents": "kakek dan nenek", "twins": "anak kembar",
    # body
    "head": "kepala", "hair": "rambut", "eye": "mata", "ear": "telinga", "nose": "hidung", "mouth": "mulut", "tooth": "gigi", "arm": "lengan",
    "hand": "tangan", "finger": "jari tangan", "leg": "kaki (tungkai)", "foot": "kaki (telapak)", "knee": "lutut", "back": "punggung", "stomach": "perut",
    "neck": "leher", "shoulder": "bahu", "face": "wajah", "toe": "jari kaki",
    # food
    "bread": "roti", "butter": "mentega", "cheese": "keju", "milk": "susu", "water": "air", "juice": "jus", "apple": "apel",
    "banana": "pisang", "orange juice": "jus jeruk", "egg": "telur", "potato": "kentang", "carrot": "wortel", "tomato": "tomat",
    "rice": "nasi", "cake": "kue", "chocolate": "cokelat (makanan)", "ice cream": "es krim", "sandwich": "roti lapis", "soup": "sup",
    "tea": "teh", "sausage": "sosis", "salad": "salad", "strawberry": "stroberi", "honey": "madu", "jam": "selai", "pasta": "pasta",
    "biscuit": "biskuit", "pear": "pir", "grapes": "anggur", "onion": "bawang bombai", "meat": "daging", "sweets": "permen",
    # clothes
    "T-shirt": "kaus", "jumper": "sweter", "trousers": "celana panjang", "jeans": "celana jin", "skirt": "rok", "dress": "gaun",
    "shoes": "sepatu", "socks": "kaus kaki", "jacket": "jaket", "coat": "mantel", "hat": "topi", "cap": "topi pet", "scarf": "syal",
    "gloves": "sarung tangan", "boots": "sepatu bot", "shorts": "celana pendek", "shirt": "kemeja", "pyjamas": "piama", "trainers": "sepatu olahraga", "swimsuit": "baju renang",
    # weather
    "sunny": "cerah", "rainy": "hujan", "snowy": "bersalju", "windy": "berangin", "cloudy": "berawan", "foggy": "berkabut",
    "stormy": "badai", "hot": "panas", "cold": "dingin", "warm": "hangat", "rain": "hujan (kata benda)", "snow": "salju", "wind": "angin",
    "cloud": "awan", "thunderstorm": "hujan badai petir", "rainbow": "pelangi",
    "spring": "musim semi", "summer": "musim panas", "autumn": "musim gugur", "winter": "musim dingin",
    # house
    "kitchen": "dapur", "bathroom": "kamar mandi", "bedroom": "kamar tidur", "living room": "ruang keluarga", "garden": "kebun", "hall": "lorong",
    "stairs": "tangga", "window": "jendela", "door": "pintu", "wall": "dinding", "floor": "lantai", "roof": "atap", "garage": "garasi",
    "bed": "tempat tidur", "sofa": "sofa", "table": "meja", "cupboard": "lemari", "wardrobe": "lemari pakaian", "shelf": "rak", "lamp": "lampu",
    "fridge": "kulkas", "cooker": "kompor", "shower": "pancuran", "bath": "bak mandi", "armchair": "kursi berlengan", "carpet": "karpet",
    # free time
    "football": "sepak bola", "tennis": "tenis", "swimming": "berenang", "riding": "berkuda", "reading": "membaca", "dancing": "menari",
    "painting": "melukis", "cycling": "bersepeda", "skating": "bermain sepatu roda", "chess": "catur", "guitar": "gitar", "piano": "piano",
    "drums": "drum", "basketball": "bola basket", "hockey": "hoki", "volleyball": "bola voli", "judo": "judo", "climbing": "panjat tebing",
    "gymnastics": "senam", "skiing": "bermain ski",
    # town
    "station": "stasiun", "bus stop": "halte bus", "supermarket": "pasar swalayan", "baker’s": "toko roti", "library": "perpustakaan",
    "museum": "museum", "hospital": "rumah sakit", "police station": "kantor polisi", "post office": "kantor pos", "cinema": "bioskop",
    "park": "taman", "church": "gereja", "swimming pool": "kolam renang", "café": "kafe", "bank": "bank", "sports centre": "pusat olahraga",
    "shopping centre": "pusat perbelanjaan", "bridge": "jembatan", "street": "jalan", "zoo": "kebun binatang", "town hall": "balai kota", "chemist’s": "apotek",
    # transport
    "car": "mobil", "bus": "bus", "train": "kereta api", "bike": "sepeda", "plane": "pesawat terbang", "ship": "kapal laut", "underground": "kereta bawah tanah",
    "taxi": "taksi", "tram": "trem", "motorbike": "sepeda motor", "lorry": "truk", "boat": "perahu", "helicopter": "helikopter",
    "scooter": "skuter",
    # jobs
    "doctor": "dokter", "nurse": "perawat", "police officer": "polisi", "firefighter": "petugas pemadam kebakaran", "vet": "dokter hewan", "farmer": "petani",
    "cook": "juru masak", "baker": "pembuat roti", "shop assistant": "pramuniaga", "pilot": "pilot", "bus driver": "sopir bus",
    "mechanic": "montir", "hairdresser": "penata rambut", "waiter": "pelayan restoran", "engineer": "insinyur", "artist": "seniman",
    "journalist": "wartawan", "dentist": "dokter gigi", "lawyer": "pengacara",
    # feelings
    "happy": "senang", "sad": "sedih", "angry": "marah", "tired": "lelah", "hungry": "lapar", "thirsty": "haus",
    "bored": "bosan", "excited": "bersemangat", "scared": "takut", "nervous": "gugup", "proud": "bangga", "surprised": "terkejut",
    "worried": "khawatir", "lonely": "kesepian",
    # subjects
    "maths": "matematika", "English": "bahasa Inggris", "German": "bahasa Jerman", "art": "seni rupa", "music": "musik", "PE": "pendidikan jasmani", "history": "sejarah",
    "geography": "geografi", "biology": "biologi", "chemistry": "kimia", "physics": "fisika", "French": "bahasa Prancis", "RE": "pendidikan agama",
    "drama": "seni teater", "computing": "informatika",
    # routine
    "get up": "bangun tidur", "get dressed": "berpakaian", "have breakfast": "sarapan", "go to school": "berangkat ke sekolah", "have lunch": "makan siang",
    "do homework": "mengerjakan PR", "watch TV": "menonton TV", "go to bed": "pergi tidur", "brush your teeth": "menggosok gigi", "have a shower": "mandi (pancuran)",
    "tidy your room": "merapikan kamar", "feed the cat": "memberi makan kucing", "walk the dog": "mengajak anjing jalan-jalan", "make your bed": "merapikan tempat tidur", "have dinner": "makan malam",
    # holidays
    "beach": "pantai", "sea": "laut", "mountain": "gunung", "river": "sungai", "lake": "danau", "forest": "hutan", "island": "pulau",
    "tent": "tenda", "suitcase": "koper", "passport": "paspor", "ticket": "tiket", "map": "peta", "hotel": "hotel", "campsite": "tempat berkemah",
    "sightseeing": "jalan-jalan melihat tempat wisata", "souvenir": "oleh-oleh", "sunglasses": "kacamata hitam", "postcard": "kartu pos",
    # media
    "smartphone": "ponsel pintar", "laptop": "laptop", "screen": "layar", "keyboard": "papan ketik", "app": "aplikasi", "website": "situs web",
    "password": "kata sandi", "message": "pesan", "download": "mengunduh", "charger": "pengisi daya", "headphones": "headphone",
    "social media": "media sosial", "selfie": "swafoto", "printer": "printer", "search engine": "mesin pencari", "battery": "baterai",
    # environment
    "pollution": "polusi", "rubbish": "sampah", "recycling": "daur ulang", "climate change": "perubahan iklim", "energy": "energi",
    "waste": "limbah, pemborosan", "plastic": "plastik", "solar power": "tenaga surya", "flood": "banjir", "drought": "kekeringan", "environment": "lingkungan",
    "protect": "melindungi", "wind farm": "ladang turbin angin", "greenhouse gas": "gas rumah kaca", "deforestation": "penggundulan hutan",
    "endangered species": "spesies terancam punah", "public transport": "transportasi umum", "renewable energy": "energi terbarukan",
    # health
    "headache": "sakit kepala", "a cold": "pilek", "fever": "demam", "cough": "batuk", "sore throat": "sakit tenggorokan", "medicine": "obat",
    "appointment": "janji temu", "injury": "cedera", "stomach ache": "sakit perut", "plaster": "plester luka", "temperature": "suhu tubuh",
    "toothache": "sakit gigi", "healthy": "sehat", "ill": "sakit",
    # shopping
    "price": "harga", "cheap": "murah", "expensive": "mahal", "receipt": "struk", "size": "ukuran", "try on": "mencoba (pakaian)",
    "change": "uang kembalian", "sale": "obral", "cash": "uang tunai", "credit card": "kartu kredit", "customer": "pelanggan", "changing room": "kamar pas",
    "discount": "potongan harga", "pay": "membayar", "queue": "antre",
    # verbs
    "run": "berlari", "jump": "melompat", "swim": "berenang", "sing": "bernyanyi", "dance": "menari", "read": "membaca", "write": "menulis", "draw": "menggambar",
    "eat": "makan", "drink": "minum", "sleep": "tidur", "play": "bermain", "listen": "mendengarkan", "speak": "berbicara", "open": "membuka", "close": "menutup",
    "help": "menolong", "buy": "membeli", "ride": "mengendarai", "climb": "memanjat",
    # adjectives
    "big": "besar", "small": "kecil", "old": "tua, lama", "new": "baru", "young": "muda", "long": "panjang", "short": "pendek",
    "fast": "cepat", "slow": "lambat", "easy": "mudah", "difficult": "sulit", "loud": "keras (suara)", "quiet": "tenang",
    "clean": "bersih", "dirty": "kotor", "full": "penuh", "empty": "kosong", "heavy": "berat", "light": "ringan", "strong": "kuat",
    "weak": "lemah", "friendly": "ramah", "funny": "lucu",
    # icons
    "flower": "bunga", "ball": "bola", "cup": "cangkir", "star": "bintang", "moon": "bulan", "umbrella": "payung", "tree": "pohon",
    "house": "rumah", "heart": "hati", "button": "kancing",
    # global
    "globalisation": "globalisasi", "migration": "migrasi", "refugee": "pengungsi", "immigrant": "imigran", "asylum": "suaka",
    "border": "perbatasan", "citizenship": "kewarganegaraan", "human rights": "hak asasi manusia", "developing country": "negara berkembang",
    "inequality": "ketimpangan", "free trade": "perdagangan bebas", "multinational company": "perusahaan multinasional", "cultural diversity": "keberagaman budaya",
    "identity": "identitas", "integration": "integrasi", "prejudice": "prasangka", "minority": "kelompok minoritas", "emigrate": "pindah ke luar negeri",
    "native speaker": "penutur asli", "heritage": "warisan budaya",
    # economy
    "economy": "perekonomian", "inflation": "inflasi", "unemployment": "pengangguran", "tax": "pajak", "income": "pendapatan", "profit": "keuntungan",
    "debt": "utang", "loan": "pinjaman", "interest rate": "suku bunga", "budget": "anggaran", "consumer": "konsumen",
    "supply and demand": "penawaran dan permintaan", "market": "pasar", "investment": "investasi", "shareholder": "pemegang saham", "recession": "resesi",
    "wage": "upah", "economic growth": "pertumbuhan ekonomi", "industry": "industri", "bankruptcy": "kebangkrutan",
}

# Kata yang sering tertukar: (bahasa Indonesia, kata Inggris yang benar, kata yang tertukar, arti kata yang tertukar)
FALSE_FRIENDS = [
    ("meminjam (dari orang lain)", "borrow", "lend", "meminjamkan"), ("menonton (TV, pertandingan)", "watch", "see", "melihat"),
    ("berbicara (suatu bahasa)", "speak", "tell", "menceritakan"), ("mendengar", "hear", "listen", "mendengarkan dengan sengaja"),
    ("membawa (ke sini)", "bring", "take", "membawa (ke sana)"), ("memenangkan (lomba)", "win", "beat", "mengalahkan (seseorang)"),
    ("kehilangan", "lose", "loose", "longgar"), ("tenang, sepi", "quiet", "quite", "cukup, agak"),
    ("hidangan penutup", "dessert", "desert", "gurun"), ("saran (kata benda)", "advice", "advise", "menyarankan (kata kerja)"),
    ("memengaruhi (kata kerja)", "affect", "effect", "pengaruh, dampak (kata benda)"), ("prinsip", "principle", "principal", "kepala sekolah"),
    ("alat tulis", "stationery", "stationary", "tidak bergerak"), ("melalui", "through", "though", "walaupun"),
    ("telah lewat (bentuk lampau)", "passed", "past", "masa lalu"), ("percaya (kata kerja)", "believe", "belief", "kepercayaan (kata benda)"),
    ("menghabiskan (waktu)", "spend", "cost", "berharga (subjeknya benda)"), ("tertidur", "fall asleep", "sleep", "tidur"),
    ("tiba di (kota)", "arrive in", "reach", "mencapai (langsung diikuti tempat)"), ("pakaian", "clothes", "cloths", "kain-kain"),
    ("pas (ukuran)", "fit", "suit", "cocok (warna, model)"), ("kunci", "key", "keyboard", "papan ketik"),
    ("apotek", "chemist’s", "chemistry", "pelajaran kimia"), ("restoran", "restaurant", "canteen", "kantin"),
    ("lulus (sekolah, kuliah)", "graduate", "grade", "kelas, nilai"), ("perjalanan singkat", "trip", "trap", "jebakan"),
    ("pengalaman", "experience", "experiment", "percobaan"), ("menciptakan", "invent", "discover", "menemukan (yang sudah ada)"),
    ("alamat", "address", "dress", "gaun"), ("lalu lintas", "traffic", "transport", "pengangkutan"),
    ("dapur", "kitchen", "chicken", "ayam"), ("tiga puluh", "thirty", "thirteen", "tiga belas"),
    ("busana (secara umum)", "clothing", "cloth", "kain"), ("layak, benar", "proper", "property", "harta benda"),
    ("mengangkat", "raise", "rise", "naik (tanpa objek)"), ("berbaring", "lie", "lay", "meletakkan"),
]

# Phrasal verb: arti dalam bahasa Indonesia
PHRASAL_L1 = {
    "look after": "merawat, menjaga", "give up": "menyerah, berhenti", "find out": "mencari tahu", "put on": "mengenakan", "take off": "melepas",
    "turn on": "menyalakan", "turn off": "mematikan", "look up": "mencari (di kamus)", "get on with": "akur dengan",
    "run out of": "kehabisan", "come across": "menemukan secara kebetulan", "set off": "berangkat", "pick up": "menjemput",
    "look forward to": "tidak sabar menantikan", "grow up": "tumbuh besar", "break down": "mogok, rusak", "fill in": "mengisi (formulir)", "go on": "melanjutkan",
    "wake up": "bangun", "get up": "bangkit dari tempat tidur", "sit down": "duduk", "call back": "menelepon kembali", "throw away": "membuang",
    "put off": "menunda", "carry on": "terus melakukan", "show off": "pamer", "make up": "mengarang (cerita)", "check in": "check-in",
    "turn down": "mengecilkan (suara)", "look for": "mencari",
}

# Kesalahan yang sering dibuat: kalimat Inggrisnya sama dengan en_cn (siswa Indonesia membuat kesalahan yang mirip)
ERR = [(a.replace("Beijing", "Jakarta"), [x.replace("Beijing", "Jakarta") for x in b], k) for a, b, k in en_cn.ERR]
SIT = en_cn.SIT

# Dialog: jawabannya Indonesia
DIA_FIX = {"I’m from Germany.": "I’m from Indonesia."}


class Pack:
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "id"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return ID.get(w)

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
        return clock(h % 12 or 12, m, 170, label="Jam")

    def label_svg(self, svg):
        return svg


P = Pack()
