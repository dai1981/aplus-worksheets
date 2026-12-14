# -*- coding: utf-8 -*-
"""Tiếng Việt lớp 1–3。UNITS(grade) → [I(...)]"""
from vn_tv import I, S5
import vn_tv_gen as G
from vn_sci import it

TW = ["ba", "bà", "bá", "bả", "bã", "bạ", "mẹ", "cá", "cỏ", "nhà", "lá", "hoa", "mưa", "gà", "vở", "bút", "cây", "sữa", "bé", "đỏ", "nghỉ", "ngõ", "vẽ",
      "trường", "lớp", "bạn", "chó", "mèo", "cửa", "quả", "gỗ", "rổ", "kẹo", "mũ", "tủ", "ngựa", "sông", "núi", "biển", "trăng"]
CK = ["kẹo", "kim", "kể", "kênh", "kiến", "cá", "cô", "cũ", "cờ", "cua", "cái", "củ", "gà", "gỗ", "gấu", "gối", "ghế", "ghi", "ghẹ", "ghép",
      "nghỉ", "nghe", "nghé", "nghĩ", "ngủ", "ngõ", "ngà", "ngựa", "ngô", "kéo", "ghen", "nghiêng", "kìa", "kem", "kệ", "kiếm", "ké", "con", "cỏ", "cầu", "cành", "cửa", "cơm", "gương", "gọi", "gần", "gạo", "gió", "ghim", "ghềnh", "ghé", "ghi chép", "nghìn", "nghệ", "nghiêm", "nghề", "ngọt", "ngồi", "ngày", "ngỗng", "ngón", "gầy", "gừng", "gạch", "gói", "ghi nhớ", "ghé thăm", "ngắn", "ngon", "nguồn", "nghịch", "nghiền", "nghẹn", "nghé ọ"]
VAN = [("hoa", "oa"), ("mưa", "ưa"), ("bàn", "an"), ("hoa", "oa"), ("lá", "a"), ("cây", "ây"), ("sông", "ông"), ("mèo", "eo"), ("trăng", "ăng"), ("bút", "ut"),
       ("đèn", "en"), ("nhà", "a"), ("chim", "im"), ("lửa", "ưa"), ("buồm", "uôm"), ("tiếng", "iêng"), ("vườn", "ươn"), ("chuối", "uôi"), ("khoai", "oai"),
       ("xoan", "oan"), ("bánh", "anh"), ("thuyền", "uyên"), ("lạnh", "anh"), ("mặt", "ăt")]
VAN = sorted(set(VAN))
ABCW = ["an", "bé", "cô", "dê", "đi", "em", "gà", "hoa", "kẹo", "lá", "mẹ", "nai", "ong", "phở", "quà", "rổ", "sao", "tôm", "voi", "xe", "yêu", "ăn", "ấm", "ốc", "ơi", "ủng", "ước"]
ABCORD = ["a", "ă", "â", "b", "c", "d", "đ", "e", "ê", "g", "h", "i", "k", "l", "m", "n", "o", "ô", "ơ", "p", "q", "r", "s", "t", "u", "ư", "v", "x", "y"]


def abc_key(w):
    out = []
    for ch in w:
        import unicodedata as ud
        base = "".join(c for c in ud.normalize("NFD", ch) if c not in G.TONE_MARK)
        base = ud.normalize("NFC", base)
        out.append(ABCORD.index(base) if base in ABCORD else 99)
    return out


def abc_first(R, last=False):
    ws = R.sample(ABCW, 4)
    if len({abc_key(w)[0] for w in ws}) < 4:
        return None
    srt = sorted(ws, key=abc_key)
    a = srt[-1] if last else srt[0]
    return it("Theo thứ tự bảng chữ cái, tiếng nào đứng %s?" % ("cuối" if last else "đầu"), a, [w for w in ws if w != a], "Thứ tự: %s." % ", ".join(srt))


def van_q(R):
    w, v = R.choice(VAN)
    ws = G.pick4(R, v, sorted({x for _, x in VAN if x != v}))
    return it("Tiếng %s có vần gì?" % G.b(w), v, ws, "Tiếng “%s” có vần “%s”." % (w, v)) if ws else None


def _init(w, v):
    b = G.strip_tone(w)
    return b[:len(b) - len(v)]


def dau_thanh(R):
    w, v = R.choice(VAN)
    if R.random() < 0.5:
        a = _init(w, v)
        ws = sorted({_init(x, y) for x, y in VAN if _init(x, y) != a and _init(x, y)})
        return it("Tiếng %s có âm đầu là gì?" % G.b(w), a, R.sample(ws, 3), "Tiếng “%s” = %s + %s." % (w, a, v))
    t = G.thanh(w)
    return it("Tiếng %s mang thanh gì?" % G.b(w), t, R.sample([x for x in G.TONES if x != t], 3), "Tiếng “%s” mang %s." % (w, t))


def cau_hoi(R):
    g = R.choice(sorted(CAU3))
    s = R.choice(CAU3[g])
    a = g[g.index("(") + 1:-1]
    return it("Câu %s trả lời cho câu hỏi nào?" % G.b(s), a, [x for x in ["Ai là gì?", "Ai làm gì?", "Ai thế nào?", "Ở đâu?"] if x != a], "Câu này là %s." % g)


def ck_spell(R):
    w = R.choice(CK)
    x, rest = G.am_dau(w)
    fam = {"c": "k", "k": "c", "g": "gh", "gh": "g", "ng": "ngh", "ngh": "ng"}
    bad = [fam[x] + rest] if not (fam[x] + rest).startswith("gi") else []
    for o in R.sample([y for y in CK if y != w], 6):
        a, r = G.am_dau(o)
        if fam[a] + r not in bad and not (fam[a] + r).startswith("gi"):
            bad.append(fam[a] + r)
    return it("Từ nào viết đúng chính tả?", w, bad[:3], "Viết đúng: %s." % w)


def van_pick(R):
    w, v = R.choice(VAN)
    ws = G.pick4(R, w, [x for x, y in VAN if y != v])
    return it("Tiếng nào có vần %s?" % G.b(v), w, ws, "Tiếng “%s” có vần “%s”." % (w, v)) if ws else None


CAP = [("Bé Na đi học.", ["bé Na đi học.", "Bé na đi học."], "Chữ đầu câu và tên riêng viết hoa."),
       ("Mẹ em là cô giáo.", ["mẹ em là cô giáo.", "Mẹ em là cô giáo"], "Đầu câu viết hoa, cuối câu có dấu chấm."),
       ("Bạn Lan ở Hà Nội.", ["Bạn lan ở Hà Nội.", "Bạn Lan ở hà nội."], "Tên người và tên địa danh viết hoa."),
       ("Hôm nay trời nắng.", ["hôm nay trời nắng.", "Hôm nay trời nắng"], "Đầu câu viết hoa, cuối câu có dấu chấm."),
       ("Anh Nam học lớp ba.", ["Anh nam học lớp ba.", "anh Nam học lớp ba."], "Tên riêng và chữ đầu câu viết hoa."),
       ("Sông Hồng chảy qua Hà Nội.", ["Sông hồng chảy qua Hà Nội.", "Sông Hồng chảy qua hà Nội."], "Tên sông, tên thành phố viết hoa."),
       ("Bà em ở Huế.", ["Bà em ở huế.", "bà em ở Huế."], "Tên thành phố viết hoa."),
       ("Chú mèo tên là Mướp.", ["Chú mèo tên là mướp.", "chú mèo tên là Mướp."], "Tên riêng của con vật viết hoa."),
       ("Em yêu Việt Nam.", ["Em yêu việt nam.", "em yêu Việt Nam."], "Tên nước viết hoa."),
       ("Bố đưa Minh đến trường.", ["Bố đưa minh đến trường.", "bố đưa Minh đến trường."], "Tên người viết hoa."),
       ("Chị Hoa thích đọc sách.", ["Chị hoa thích đọc sách.", "chị Hoa thích đọc sách."], "Tên người và đầu câu viết hoa."),
       ("Đà Nẵng có biển đẹp.", ["Đà nẵng có biển đẹp.", "đà Nẵng có biển đẹp."], "Tên thành phố viết hoa."),
       ("Mùa xuân, hoa đào nở.", ["mùa xuân, hoa đào nở.", "Mùa xuân, hoa đào nở"], "Đầu câu viết hoa, cuối câu có dấu chấm."),
       ("Cô Lan dạy em hát.", ["Cô lan dạy em hát.", "cô Lan dạy em hát."], "Tên người và đầu câu viết hoa.")]
END = [("Em đi học", "."), ("Bạn tên là gì", "?"), ("Ôi, đẹp quá", "!"), ("Mẹ nấu cơm", "."), ("Con mèo ở đâu", "?"), ("Chà, bông hoa thơm quá", "!"),
       ("Bé ngủ say", "."), ("Bạn mấy tuổi", "?"), ("A, mẹ về rồi", "!"), ("Trời mưa to", "."), ("Bao giờ bố về", "?"), ("Hoan hô, đội em thắng rồi", "!"),
       ("Lan học bài", "."), ("Ai đang hát thế", "?"), ("Ôi, con cá to quá", "!"), ("Cây táo sai quả", "."), ("Bạn có thích bơi không", "?"),
       ("Trời ơi, muộn rồi", "!"), ("Bà kể chuyện cổ tích", "."), ("Nhà bạn ở đâu", "?"), ("Ồ, cầu vồng kìa", "!"), ("Con gà gáy sáng", "."),
       ("Vì sao lá cây màu xanh", "?"), ("Tuyệt quá", "!"), ("Bố đọc báo", "."), ("Cái bút này của ai", "?"), ("Ôi, vui quá", "!")]
WHYEND = {".": "Câu kể cuối câu đặt dấu chấm.", "?": "Câu hỏi cuối câu đặt dấu chấm hỏi.", "!": "Câu bộc lộ cảm xúc cuối câu đặt dấu chấm than."}


def end_mark(R):
    s, a = R.choice(END)
    return it("Cuối câu sau cần đặt dấu gì?<br>%s…" % s, a, [x for x in [".", "?", "!", ","] if x != a], WHYEND[a])


NAMES = ["Lan", "Nam", "Minh", "Hoa", "Mai", "Hà Nội", "Huế", "Đà Nẵng", "Việt Nam", "Sông Hồng", "Mướp", "Cần Thơ", "Hải Phòng", "Tuấn", "Linh", "Sài Gòn",
         "Hạ Long", "Đà Lạt", "Quang", "Thảo", "Phú Quốc", "Bình", "Nga", "Sơn La", "Hùng", "Cửu Long", "Thu"]
COMMON = ["mèo", "bàn", "sông", "cây", "nhà", "trường", "bút", "hoa", "chim", "sách", "biển", "núi", "bánh", "cửa", "ghế", "lá"]


def cap_pick(R):
    from ela_common import item_cs
    a = R.choice(NAMES)
    return item_cs("Từ nào phải viết hoa?", a.lower(), R.sample(COMMON, 3), "“%s” là tên riêng nên viết hoa: %s." % (a, a))


ANT = [("to", "nhỏ"), ("cao", "thấp"), ("dài", "ngắn"), ("nóng", "lạnh"), ("vui", "buồn"), ("nhanh", "chậm"), ("sáng", "tối"), ("đen", "trắng"),
       ("khỏe", "yếu"), ("béo", "gầy"), ("mới", "cũ"), ("xa", "gần"), ("đầy", "vơi"), ("sạch", "bẩn"), ("cứng", "mềm"), ("ngọt", "đắng"), ("ồn ào", "yên lặng"),
       ("chăm chỉ", "lười biếng"), ("thật thà", "dối trá"), ("trên", "dưới"), ("trước", "sau"), ("mở", "đóng"), ("khóc", "cười"), ("đến", "đi"), ("thắng", "thua")]

POS2 = {"từ chỉ sự vật": ["bàn", "con mèo", "cái bút", "cây bàng", "mặt trời", "bác sĩ", "quyển sách", "ngôi nhà", "chú bộ đội", "con sông", "bông hoa", "học sinh"],
        "từ chỉ hoạt động": ["chạy", "hát", "đọc", "viết", "nhảy", "bơi", "học", "nấu", "quét", "vẽ", "múa", "trồng"],
        "từ chỉ đặc điểm": ["xanh", "đỏ", "cao", "thấp", "chăm chỉ", "hiền lành", "ngọt", "thơm", "đẹp", "nhanh", "tròn", "mềm"]}
POS2_S = ["[Bạn Lan|sv] [đọc|hd] [chăm chú|dd] quyển truyện mới.", "Con [mèo|sv] [mướp|dd] [nằm|hd] sưởi nắng trên hiên.", "[Bông hoa|sv] hồng [nở|hd] [rực rỡ|dd] trong vườn.",
          "[Chú gà trống|sv] [gáy|hd] [vang|dd] cả xóm nhỏ.", "Các bạn [học sinh|sv] [hát|hd] [vui vẻ|dd] dưới sân trường.", "[Mẹ|sv] [nấu|hd] một nồi canh [ngọt|dd] lành.",
          "[Dòng sông|sv] quê em [chảy|hd] [hiền hòa|dd] qua cánh đồng.", "[Bé Na|sv] [vẽ|hd] một ông mặt trời [đỏ|dd] rực.", "[Cây bàng|sv] [cao|dd] sừng sững [đứng|hd] giữa sân.",
          "[Bố|sv] [trồng|hd] mấy khóm hoa [vàng|dd] trước nhà.", "Đàn [chim|sv] [nhỏ|dd] [hót|hd] líu lo trên cành.", "[Anh Nam|sv] [chạy|hd] rất [nhanh|dd] trên đường đua.",
          "Chiếc [lá|sv] [vàng|dd] [rơi|hd] xuống mặt hồ.", "[Cô giáo|sv] [giảng|hd] bài rất [dễ hiểu|dd] cho chúng em.", "[Chú cún|sv] [nhỏ|dd] [vẫy|hd] đuôi chào em."]
POS2_ASK = {"sv": "từ chỉ sự vật", "hd": "từ chỉ hoạt động", "dd": "từ chỉ đặc điểm"}

CAU3 = {"câu giới thiệu (Ai là gì?)": ["Mẹ em là bác sĩ.", "Bạn Lan là lớp trưởng.", "Đây là ngôi trường của em.", "Bố em là kĩ sư.", "Hà Nội là thủ đô của Việt Nam.", "Mướp là con mèo nhà em.", "Cô Hoa là cô giáo của em.", "Huế là thành phố cổ."],
        "câu nêu hoạt động (Ai làm gì?)": ["Bé đang tưới cây.", "Các bạn chơi đá cầu.", "Ông em đọc báo.", "Mẹ đi chợ mua rau.", "Chú gà trống gáy vang.", "Lan quét nhà sạch sẽ.", "Đàn cá bơi dưới hồ.", "Chị em giặt áo."],
        "câu nêu đặc điểm (Ai thế nào?)": ["Bông hoa rất đẹp.", "Bà em rất hiền.", "Con đường làng sạch sẽ.", "Bầu trời xanh trong.", "Chú mèo béo tròn.", "Dòng sông quê em hiền hòa.", "Bạn Nam rất chăm chỉ.", "Quả cam chín vàng."]}
DAU2 = [("Lớp em có Lan___ Nam và Minh.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các bộ phận giống nhau trong câu."),
        ("Em thích ăn cam___ quýt và bưởi.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
        ("Mẹ mua rau___ thịt và cá.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
        ("Bạn đã làm bài tập chưa___", "?", [".", ",", "!"], "Câu hỏi đặt dấu chấm hỏi."),
        ("Ôi___ hoa đẹp quá!", ",", [".", "?", ":"], "Sau từ cảm thán “ôi” đặt dấu phẩy."),
        ("Trong vườn có hoa hồng___ hoa cúc và hoa lan.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
        ("Hôm nay em đi học sớm___", ".", ["?", ",", "!"], "Câu kể đặt dấu chấm."),
        ("Chà___ bánh ngon quá!", ",", [".", "?", ":"], "Sau từ cảm thán đặt dấu phẩy."),
        ("Ai là lớp trưởng lớp em___", "?", [".", ",", "!"], "Câu hỏi đặt dấu chấm hỏi."),
        ("Bé vẽ mặt trời___ cây xanh và ngôi nhà.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
        ("Mùa hè năm nay___ em được về quê.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách bộ phận chỉ thời gian với phần sau."),
        ("Hoan hô, chúng ta thắng rồi___", "!", [".", "?", ","], "Câu cảm đặt dấu chấm than."),
        ("Ở trường, em học Tiếng Việt___ Toán và Âm nhạc.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
        ("Sáng nay___ trời mưa rất to.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách bộ phận chỉ thời gian."),
        ("Bao giờ chúng ta đi tham quan___", "?", [".", ",", "!"], "Câu hỏi đặt dấu chấm hỏi."),
    ("Vườn nhà em có cam___ bưởi và nhãn.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
    ("Sáng nay___ em dậy sớm.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách bộ phận chỉ thời gian."),
    ("Bạn có thích đọc truyện không___", "?", [".", ",", "!"], "Câu hỏi kết thúc bằng dấu chấm hỏi."),
    ("Ôi, bông hoa đẹp quá___", "!", [".", ",", "?"], "Câu bộc lộ cảm xúc kết thúc bằng dấu chấm than."),
    ("Mẹ em là giáo viên___", ".", [",", "?", "!"], "Câu kể kết thúc bằng dấu chấm."),
    ("Trong lớp___ các bạn chăm chú nghe giảng.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách bộ phận chỉ nơi chốn."),
    ("Bao giờ bạn về quê___", "?", [".", ",", "!"], "Câu hỏi kết thúc bằng dấu chấm hỏi."),
    ("Chà, chiếc diều bay cao quá___", "!", [".", ",", "?"], "Câu cảm kết thúc bằng dấu chấm than."),
    ("Em có bút chì___ thước kẻ và tẩy.", ",", [".", "?", "!"], "Dấu phẩy ngăn cách các từ cùng loại."),
    ("Ông em thường đọc báo vào buổi sáng___", ".", [",", "?", "!"], "Câu kể kết thúc bằng dấu chấm.")]

CT2 = [("trung thu", ""), ("trường học", ""), ("chăm chỉ", ""), ("cây tre", ""), ("che chở", ""), ("trò chơi", ""), ("chú ý", ""), ("trái cây", ""),
       ("con trâu", ""), ("chạy nhảy", ""), ("sạch sẽ", ""), ("xinh xắn", ""), ("sân trường", ""), ("xe đạp", ""), ("sáng sớm", ""), ("xôi gấc", ""),
       ("sông suối", ""), ("xa xôi", ""), ("chiếc lá", ""), ("trang sách", ""), ("quả chuối", ""), ("cái chổi", ""), ("chậu cây", ""), ("trăng sáng", ""), ("chuyện cổ", ""), ("trưa hè", ""), ("chong chóng", ""), ("trống trường", ""), ("xanh xao", ""), ("sung sướng", ""), ("xào xạc", ""), ("sẵn sàng", ""), ("chăn trâu", ""), ("trong sạch", ""), ("trùng trục", ""), ("sửa chữa", "")]

SS = [("Mặt trăng tròn như cái đĩa.", "mặt trăng", "cái đĩa"), ("Lá bàng đỏ như ngọn lửa.", "lá bàng", "ngọn lửa"), ("Mắt bé sáng như sao.", "mắt bé", "sao"),
      ("Tiếng suối trong như tiếng hát xa.", "tiếng suối", "tiếng hát xa"), ("Trẻ em như búp trên cành.", "trẻ em", "búp trên cành"),
      ("Mặt hồ phẳng như tấm gương.", "mặt hồ", "tấm gương"), ("Quả bóng tròn như quả cam.", "quả bóng", "quả cam"), ("Hoa gạo đỏ như đốm lửa.", "hoa gạo", "đốm lửa"),
      ("Đôi má em hồng như quả táo.", "đôi má em", "quả táo"), ("Cánh diều như con chim lượn.", "cánh diều", "con chim lượn"), ("Tóc bà trắng như cước.", "tóc bà", "cước"),
      ("Giọng cô giáo ấm như lời mẹ.", "giọng cô giáo", "lời mẹ"), ("Nước suối mát như nước đá.", "nước suối", "nước đá"), ("Cánh đồng lúa như tấm thảm vàng.", "cánh đồng lúa", "tấm thảm vàng"),
      ("Bầu trời xanh như tấm lụa.", "bầu trời", "tấm lụa"), ("Mặt trời như quả bóng đỏ.", "mặt trời", "quả bóng đỏ"), ("Quả bóng tròn như quả cam.", "quả bóng", "quả cam"), ("Đôi mắt mèo sáng như hai hòn bi.", "đôi mắt mèo", "hai hòn bi"),
    ("Hoa phượng đỏ như lửa.", "hoa phượng", "lửa"), ("Giọng bà ấm như nắng xuân.", "giọng bà", "nắng xuân"), ("Cánh đồng lúa như tấm thảm vàng.", "cánh đồng lúa", "tấm thảm vàng"),
    ("Tiếng suối trong như tiếng hát.", "tiếng suối", "tiếng hát"), ("Đám mây trắng như bông.", "đám mây", "bông"), ("Con đường như dải lụa.", "con đường", "dải lụa"),
    ("Cầu Long Biên như con rồng sắt.", "cầu Long Biên", "con rồng sắt"), ("Bàn tay em bé như búp hoa.", "bàn tay em bé", "búp hoa")]
SS_W = ["như", "là", "tựa", "giống như", "tựa như", "bằng", "hơn", "chẳng bằng"]


def ss_with(R):
    s, a, c = R.choice(SS)
    return it("Trong câu “%s”, sự vật nào được so sánh với %s?" % (s.rstrip("."), G.b(c)), a, R.sample([x for _, x, _ in SS if x != a], 3), "“%s” được so sánh với “%s”." % (a, c))


def ss_to(R):
    s, a, c = R.choice(SS)
    return it("Trong câu “%s”, %s được so sánh với gì?" % (s.rstrip("."), G.b(a)), c, R.sample([x for _, _, x in SS if x != c], 3), "“%s” được so sánh với “%s”." % (a, c))


NH = {"câu có nhân hóa": ["Ông mặt trời thức dậy.", "Chị gió hát vi vu.", "Cây bàng giơ tay đón nắng.", "Bác chổi rơm chăm chỉ quét nhà.", "Chú gà trống gọi mọi người dậy.",
                          "Mây trắng rủ nhau đi chơi.", "Con đường làng mỉm cười chào em.", "Hoa hồng e thẹn nép bên lá."],
      "câu có so sánh": ["Mặt hồ phẳng như tấm gương.", "Lá bàng đỏ như ngọn lửa.", "Tóc bà trắng như cước.", "Mắt bé sáng như sao.", "Quả bóng tròn như quả cam.",
                         "Cánh đồng như tấm thảm vàng.", "Giọng cô ấm như lời mẹ.", "Hoa gạo đỏ như đốm lửa."]}
NH_CACH = [("Gọi sự vật bằng từ ngữ dùng để gọi người", "ông mặt trời, chị gió, bác chổi"), ("Tả sự vật bằng từ ngữ tả người", "cây bàng giơ tay, hoa e thẹn"),
           ("Nói với sự vật như nói với người", "Trâu ơi, ta bảo trâu này!")]
NH_S = ["[Ông|go] mặt trời [thức dậy|ta] sau rặng tre.", "[Chị|go] gió [hát|ta] vi vu ngoài cửa.", "[Bác|go] chổi rơm [chăm chỉ quét|ta] nhà.", "[Cô|go] mây [rủ nhau|ta] đi dạo.",
        "[Anh|go] đom đóm [lên đèn|ta] đi gác.", "Cây bàng [giơ tay|ta] đón những giọt mưa.", "[Chú|go] chuồn chuồn [ngẩn ngơ|ta] bay trên ao.", "Những bông hoa [mỉm cười|ta] với nắng sớm.",
        "[Bà|go] trăng [soi đường|ta] cho em về.", "[Cậu|go] gà trống [gọi|ta] cả xóm thức dậy.", "Con sông [hát|ta] suốt ngày đêm.", "[Chị|go] cò [đứng ngẫm nghĩ|ta] bên bờ ruộng.", "[Anh|go] trăng [mỉm cười|ta] trên cao.", "[Chú|go] ếch [ngồi học bài|ta] bên bờ ao.", "[Bà|go] mặt trời [đi ngủ|ta] sau núi.", "[Cô|go] chim sẻ [rủ bạn|ta] đi kiếm mồi."]
_GO, _TA, _NOI = "gọi sự vật bằng từ ngữ dùng để gọi người", "tả sự vật bằng từ ngữ tả hoạt động, tính nết của người", "nói với sự vật như nói với người"
NH_EX = [("ông mặt trời", _GO), ("chị gió", _GO), ("bác chổi rơm", _GO), ("cô mây", _GO), ("anh trăng", _GO), ("chú ếch", _GO), ("bà mặt trời", _GO), ("cậu gà trống", _GO),
         ("cây bàng giơ tay", _TA), ("hoa e thẹn", _TA), ("dòng sông mải miết đi", _TA), ("ngọn gió thì thầm", _TA), ("hàng cây đứng nghiêm", _TA), ("cánh diều vui sướng", _TA),
         ("đồng hồ chăm chỉ làm việc", _TA), ("trăng mỉm cười", _TA),
         ("Trâu ơi, ta bảo trâu này!", _NOI), ("Mèo ơi, đừng ngủ nữa!", _NOI), ("Mưa ơi, mưa nhỏ thôi!", _NOI), ("Sách ơi, cảm ơn bạn!", _NOI), ("Chim ơi, hót nữa đi!", _NOI),
         ("Gió ơi, thổi nhẹ thôi!", _NOI), ("Trăng ơi, từ đâu đến?", _NOI), ("Hoa ơi, nở đi nào!", _NOI)]
NH_LAB = {"go": "từ dùng để gọi người", "ta": "từ tả hoạt động, tính nết của người"}

KIEU = {"câu kể": ["Em là học sinh lớp ba.", "Mẹ đang nấu cơm.", "Hôm nay trời nắng.", "Bạn Nam đá bóng rất giỏi.", "Quê em có cánh đồng rộng.", "Cây phượng nở hoa đỏ rực."],
        "câu hỏi": ["Bạn tên là gì?", "Khi nào chúng ta đi?", "Ai đã vẽ bức tranh này?", "Vì sao bạn khóc?", "Nhà bạn ở đâu?", "Bạn có thích đọc truyện không?"],
        "câu cảm": ["Ôi, đẹp quá!", "Chà, bông hoa thơm quá!", "Trời ơi, muộn mất rồi!", "Hay quá!", "Ồ, cầu vồng kìa!", "Vui quá!"],
        "câu khiến": ["Em hãy đóng cửa lại.", "Các bạn trật tự nhé!", "Mời bạn ngồi xuống.", "Đừng chạy ngoài hành lang!", "Hãy giữ gìn vệ sinh chung.", "Bạn cho mình mượn bút nhé!"]}
KIEU_D = [("câu kể", "dùng để kể, tả hoặc giới thiệu"), ("câu hỏi", "dùng để hỏi điều chưa biết"), ("câu cảm", "dùng để bộc lộ cảm xúc"), ("câu khiến", "dùng để yêu cầu, đề nghị, ra lệnh"),
          ("dấu chấm hỏi", "đặt ở cuối câu hỏi"), ("dấu chấm than", "đặt ở cuối câu cảm hoặc câu khiến"), ("dấu chấm", "đặt ở cuối câu kể")]
DGR = [("dòng sông", ""), ("giản dị", ""), ("rực rỡ", ""), ("dịu dàng", ""), ("gió thổi", ""), ("rộn ràng", ""), ("giữ gìn", ""), ("dạy dỗ", ""), ("rung rinh", ""),
       ("giòn tan", ""), ("dũng cảm", ""), ("rau muống", ""), ("giọt mưa", ""), ("dễ dàng", ""), ("rì rào", ""), ("gia đình", ""), ("dây diều", ""), ("rừng núi", ""),
       ("giặt giũ", ""), ("ríu rít", ""), ("dư dả", ""), ("già yếu", ""), ("rơm rạ", ""), ("cái giỏ", ""), ("giành giật", ""), ("dỗ dành", ""), ("róc rách", ""), ("dập dờn", ""), ("gian dối", ""), ("rộng rãi", ""), ("giận dữ", ""), ("dồi dào", ""), ("reo rắc", "")]
LN = [("lo lắng", ""), ("no nê", ""), ("lấp lánh", ""), ("nắng nóng", ""), ("lung linh", ""), ("nồi niêu", ""), ("long lanh", ""), ("nề nếp", ""), ("lơ lửng", ""),
      ("náo nức", ""), ("lạnh lẽo", ""), ("nóng nực", ""), ("lúa non", ""), ("nước lã", ""), ("lẫn lộn", ""), ("nết na", ""), ("lim dim", ""), ("năn nỉ", ""),
      ("làng nghề", ""), ("nông dân", ""), ("lá non", ""), ("nắn nót", ""), ("lóng lánh", ""), ("nũng nịu", ""), ("lấp ló", ""), ("nặng nề", ""), ("lúng túng", ""), ("no ấm", ""), ("long đong", ""), ("nóng nảy", ""), ("lọ lem", ""), ("nồng nàn", ""), ("lộng lẫy", "")]


def UNITS(grade):
    n = int(grade.split("-")[1])
    return {1: L1, 2: L2, 3: L3}[n]()


def L1():
    return [
        I("L", "bang-chu-cai", "Bảng chữ cái tiếng Việt", "Bảng chữ cái",
          "Nhận biết và đọc đúng 29 chữ cái; biết thứ tự các chữ cái trong bảng chữ cái.",
          "chữ cái đứng trước, đứng sau và thứ tự bảng chữ cái",
          "Bảng chữ cái có 29 chữ: từ a đến y.", "Ă, Â đứng sau A; Đ đứng sau D; Ê sau E; Ô, Ơ sau O; Ư sau U.",
          ["Bảng chữ cái tiếng Việt có 29 chữ cái, bắt đầu là a, kết thúc là y.",
           "Các chữ có dấu phụ đứng ngay sau chữ gốc: a – ă – â, d – đ, e – ê, o – ô – ơ, u – ư.",
           "Muốn xếp các tiếng theo thứ tự bảng chữ cái, em nhìn chữ cái đầu tiên."],
          [("Chữ nào đứng sau chữ d?", ["Thứ tự: c, d, đ."], "đ"), ("Tiếng nào đứng đầu: mẹ, bé, cô?", ["Chữ đầu: m, b, c.", "b đứng trước c và m."], "bé")],
          [("Sau chữ o là chữ p.", "Sau chữ o là chữ ô."), ("Bảng chữ cái có 26 chữ.", "Bảng chữ cái có 29 chữ.")],
          [("Bảng chữ cái tiếng Việt có bao nhiêu chữ?", "29 chữ cái."), ("Các chữ f, j, w, z có trong bảng chữ cái không?", "Không có trong bảng 29 chữ cái tiếng Việt.")],
          lambda K: S5(K, [("Chữ cái đứng sau", [(K.F(G.chu_sau), 20)]),
                           ("Chữ cái đứng trước", [(K.F(G.chu_sau, True), 20)]),
                           ("Thứ tự chữ cái", [(K.F(abc_first), 10), (K.F(abc_first, True), 10)])],
                       ["Bảng chữ cái tiếng Việt có 29 chữ.", "Chữ đầu tiên là a.", "Chữ cuối cùng là y.", "Chữ ă đứng sau chữ a.", "Chữ đ đứng sau chữ d.", "Chữ ư đứng sau chữ u."],
                       [("Bảng chữ cái có 26 chữ.", "Có 29 chữ."), ("Chữ cuối cùng là z.", "Chữ cuối cùng là y."), ("Chữ đ đứng trước chữ d.", "Chữ đ đứng sau chữ d."),
                        ("Sau chữ o là chữ p.", "Sau chữ o là chữ ô."), ("Chữ â đứng trước chữ a.", "Chữ â đứng sau chữ ă."), ("Sau chữ e là chữ g.", "Sau chữ e là chữ ê.")],
                       "bảng chữ cái", mix=[(K.F(abc_first), 10), (K.F(abc_first, True), 10)])),
        I("L", "thanh-dieu", "Năm dấu thanh và thanh ngang", "Thanh điệu",
          "Nhận biết sáu thanh của tiếng Việt và các dấu thanh: huyền, sắc, hỏi, ngã, nặng.",
          "thanh ngang, huyền, sắc, hỏi, ngã, nặng",
          "Tiếng Việt có 6 thanh.", "Ba – bà – bá – bả – bã – bạ: ngang, huyền, sắc, hỏi, ngã, nặng.",
          ["Tiếng Việt có 6 thanh: ngang (không dấu), huyền, sắc, hỏi, ngã, nặng.",
           "Dấu huyền ( ` ), dấu sắc ( ´ ), dấu hỏi ( ̉ ), dấu ngã ( ~ ) đặt trên chữ; dấu nặng đặt dưới chữ.",
           "Ví dụ: ba, bà, bá, bả, bã, bạ."],
          [("Tiếng mẹ mang thanh gì?", ["Có dấu chấm dưới chữ e."], "thanh nặng"), ("Tiếng nào mang thanh hỏi: cỏ, cò, có?", ["Dấu hỏi trên chữ o."], "cỏ")],
          [("cá – thanh huyền", "cá – thanh sắc"), ("ba – có dấu", "ba – thanh ngang, không dấu")],
          [("Tiếng nào mang thanh ngang?", "Tiếng không có dấu thanh, ví dụ: ba, hoa, cây."), ("Dấu nặng đặt ở đâu?", "Dưới âm chính, ví dụ: mẹ, bạn.")],
          lambda K: S5(K, [("Tiếng mang thanh gì?", [(K.F(G.thanh_q, TW), 20)]),
                           ("Tìm tiếng theo thanh", [(K.F(G.thanh_pick, TW), 20)]),
                           ("Tên các dấu thanh", [("thanh huyền", "dấu huyền ( ` )"), ("thanh sắc", "dấu sắc ( ´ )"), ("thanh hỏi", "dấu hỏi ( ̉ )"), ("thanh ngã", "dấu ngã ( ~ )"),
                                                  ("thanh nặng", "dấu nặng, đặt dưới chữ"), ("thanh ngang", "không có dấu")],
                            "{k} được ghi bằng dấu nào?", "Dấu thanh này ghi thanh nào: {v}?", dict(fe="{k}: {v}"))],
                       ["Tiếng Việt có 6 thanh.", "Tiếng bà mang thanh huyền.", "Tiếng mẹ mang thanh nặng.", "Tiếng ba mang thanh ngang.", "Dấu nặng đặt dưới chữ.", "Tiếng cỏ mang thanh hỏi."],
                       [("Tiếng Việt có 5 thanh.", "Có 6 thanh, kể cả thanh ngang."), ("Tiếng cá mang thanh huyền.", "Mang thanh sắc."), ("Thanh ngang có dấu.", "Thanh ngang không có dấu."),
                        ("Dấu nặng đặt trên chữ.", "Dấu nặng đặt dưới chữ."), ("Tiếng vẽ mang thanh hỏi.", "Mang thanh ngã."), ("Tiếng nhà mang thanh sắc.", "Mang thanh huyền.")],
                       "thanh điệu", mix=[(K.F(G.thanh_q, TW), 10), (K.F(G.thanh_pick, TW), 10)])),
        I("W", "c-k-g-gh-ng-ngh", "Viết c hay k, g hay gh, ng hay ngh", "c/k, g/gh, ng/ngh",
          "Viết đúng chính tả các chữ c/k, g/gh, ng/ngh theo quy tắc.",
          "quy tắc viết k, gh, ngh trước i, e, ê",
          "Trước i, e, ê viết k, gh, ngh.", "Trước các âm khác viết c, g, ng: cá, gà, ngô – kẹo, ghế, nghỉ.",
          ["Âm “cờ” viết là k khi đứng trước i, e, ê (kim, kẹo, kể); viết là c trước các âm khác (cá, cô, cũ).",
           "Âm “gờ” viết là gh trước i, e, ê (ghi, ghế, ghẹ); viết là g trước các âm khác (gà, gỗ).",
           "Âm “ngờ” viết là ngh trước i, e, ê (nghỉ, nghe); viết là ng trước các âm khác (ngô, ngựa)."],
          [("Điền c hay k: _ẹo", ["Sau là e.", "Trước e viết k."], "kẹo"), ("Điền g hay gh: _ế", ["Sau là ê.", "Trước ê viết gh."], "ghế")],
          [("cẹo", "kẹo"), ("gế", "ghế")],
          [("Khi nào viết k?", "Khi đứng trước i, e, ê: kim, kẹo, kể."), ("Có viết “ghà” không?", "Không. Trước a viết g: gà.")],
          lambda K: S5(K, [("c hay k?", [(K.F(G.fill_ck, [w for w in CK if G.am_dau(w)[0] in ("c", "k")]), 20)]),
                           ("g hay gh?", [(K.F(G.fill_ck, [w for w in CK if G.am_dau(w)[0] in ("g", "gh")]), 20)]),
                           ("ng hay ngh?", [(K.F(G.fill_ck, [w for w in CK if G.am_dau(w)[0] in ("ng", "ngh")]), 20)])],
                       ["Trước e viết k: kẹo.", "Trước a viết c: cá.", "Trước ê viết gh: ghế.", "Trước i viết ngh: nghỉ.", "Trước ô viết ng: ngô.", "Trước o viết g: gỗ."],
                       [("Trước e viết c: cẹo.", "Viết k: kẹo."), ("Trước a viết k: ká.", "Viết c: cá."), ("Trước ê viết g: gế.", "Viết gh: ghế."),
                        ("Trước i viết ng: ngỉ.", "Viết ngh: nghỉ."), ("Trước ô viết ngh: nghô.", "Viết ng: ngô."), ("Trước a viết gh: ghà.", "Viết g: gà.")],
                       "chính tả c/k, g/gh, ng/ngh", mix=[(K.F(ck_spell), 20)])),
        I("L", "van", "Vần trong tiếng", "Vần",
          "Nhận biết vần trong tiếng, tìm tiếng có vần cho trước.",
          "vần của tiếng, tiếng có vần cho trước",
          "Tiếng = âm đầu + vần + thanh.", "Hoa: âm đầu h, vần oa. Bánh: âm đầu b, vần anh, thanh sắc.",
          ["Mỗi tiếng thường có âm đầu, vần và thanh: hoa = h + oa.",
           "Muốn tìm vần, em bỏ âm đầu và dấu thanh: bánh → anh.",
           "Có tiếng không có âm đầu: an, ăn, ốc – cả tiếng là vần."],
          [("Tiếng sông có vần gì?", ["Bỏ âm đầu s."], "ông"), ("Tiếng nào có vần eo: mèo, mưa, mây?", ["m + eo"], "mèo")],
          [("bánh – vần ánh", "bánh – vần anh (không tính dấu thanh)"), ("hoa – vần hoa", "hoa – vần oa")],
          [("Vần có tính dấu thanh không?", "Không, dấu thanh tách riêng."), ("Tiếng “an” có âm đầu không?", "Không, tiếng “an” chỉ có vần.")],
          lambda K: S5(K, [("Tiếng có vần gì?", [(K.F(van_q), 20)]),
                           ("Tìm tiếng có vần", [(K.F(van_pick), 20)]),
                           ("Âm đầu và thanh", [(K.F(dau_thanh), 20)])],
                       ["Tiếng hoa có vần oa.", "Tiếng sông có vần ông.", "Tiếng bánh có âm đầu b.", "Vần không tính dấu thanh.", "Tiếng mèo có vần eo.", "Tiếng an không có âm đầu."],
                       [("Tiếng hoa có vần hoa.", "Vần là oa."), ("Vần có tính dấu thanh.", "Dấu thanh tách riêng."), ("Tiếng sông có vần sông.", "Vần là ông."),
                        ("Tiếng bánh có vần ánh.", "Vần là anh."), ("Mọi tiếng đều có âm đầu.", "Có tiếng không có âm đầu, như an."), ("Tiếng mưa có vần ua.", "Vần là ưa.")],
                       "vần", mix=[(K.F(dau_thanh), 20)])),
        I("W", "viet-hoa-va-dau-cau", "Viết hoa đầu câu, tên riêng và dấu câu", "Viết hoa, dấu câu",
          "Viết hoa chữ cái đầu câu và tên riêng; đặt dấu chấm, dấu chấm hỏi, dấu chấm than cuối câu.",
          "viết hoa đầu câu, viết hoa tên riêng, dấu cuối câu",
          "Đầu câu viết hoa, cuối câu có dấu.", "Tên người, tên sông, tên thành phố cũng viết hoa: Lan, Hà Nội.",
          ["Chữ cái đầu câu phải viết hoa.",
           "Tên riêng của người, con vật, sông núi, thành phố, đất nước viết hoa: Lan, Mướp, sông Hồng, Huế, Việt Nam.",
           "Cuối câu kể đặt dấu chấm, câu hỏi đặt dấu chấm hỏi, câu cảm đặt dấu chấm than."],
          [("Viết lại cho đúng: bạn lan ở huế.", ["Đầu câu: Bạn.", "Tên riêng: Lan, Huế."], "Bạn Lan ở Huế."), ("Cuối câu “Bạn tên là gì” đặt dấu gì?", ["Đây là câu hỏi."], "dấu chấm hỏi")],
          [("bé na đi học.", "Bé Na đi học."), ("Bạn tên là gì.", "Bạn tên là gì?")],
          [("Những từ nào phải viết hoa?", "Chữ đầu câu và tên riêng."), ("Câu hỏi kết thúc bằng dấu gì?", "Dấu chấm hỏi.")],
          lambda K: S5(K, [("Câu viết đúng", [(K.F(G.sent_right, CAP), 10), (K.F(G.sent_wrong, CAP), 10)]),
                           ("Dấu cuối câu", [(K.F(end_mark), 20)]),
                           ("Từ phải viết hoa", [(K.F(cap_pick), 20)])],
                       ["Chữ đầu câu phải viết hoa.", "Tên người phải viết hoa.", "Câu hỏi kết thúc bằng dấu chấm hỏi.", "Tên thành phố Huế viết hoa.", "Câu kể kết thúc bằng dấu chấm.", "Câu cảm kết thúc bằng dấu chấm than."],
                       [("Tên người viết thường.", "Tên người viết hoa."), ("Câu hỏi kết thúc bằng dấu chấm.", "Kết thúc bằng dấu chấm hỏi."), ("Chữ đầu câu viết thường.", "Chữ đầu câu viết hoa."),
                        ("Từ “mèo” phải viết hoa.", "“mèo” là từ chung, viết thường."), ("Tên nước Việt Nam viết thường.", "Viết hoa: Việt Nam."), ("Câu cảm kết thúc bằng dấu phẩy.", "Kết thúc bằng dấu chấm than.")],
                       "viết hoa và dấu câu", mix=[(K.F(G.sent_wrong, CAP), 10), (K.F(end_mark), 5), (K.F(cap_pick), 5)])),
    ]


def L2():
    return [
        I("L", "tu-chi-su-vat-hoat-dong-dac-diem", "Từ chỉ sự vật, hoạt động, đặc điểm", "Từ chỉ sự vật, hoạt động",
          "Nhận biết từ chỉ sự vật, từ chỉ hoạt động và từ chỉ đặc điểm.",
          "từ chỉ sự vật, hoạt động, đặc điểm trong từ và trong câu",
          "Sự vật: con mèo. Hoạt động: chạy.", "Đặc điểm: xanh, cao, chăm chỉ – cho biết sự vật như thế nào.",
          ["Từ chỉ sự vật gọi tên người, con vật, đồ vật, cây cối: bác sĩ, con mèo, cái bàn, cây bàng.",
           "Từ chỉ hoạt động cho biết người, vật đang làm gì: chạy, hát, đọc.",
           "Từ chỉ đặc điểm cho biết sự vật như thế nào: màu sắc, hình dáng, tính nết: xanh, cao, hiền lành."],
          [("“hiền lành” là từ chỉ gì?", ["Cho biết tính nết."], "đặc điểm"), ("Tìm từ chỉ hoạt động: Bé vẽ tranh.", ["Bé làm gì?"], "vẽ")],
          [("chạy – từ chỉ sự vật", "chạy – từ chỉ hoạt động"), ("xanh – từ chỉ hoạt động", "xanh – từ chỉ đặc điểm")],
          [("Làm sao biết từ chỉ hoạt động?", "Trả lời câu hỏi “làm gì?”."), ("Từ chỉ đặc điểm trả lời câu hỏi gì?", "“Thế nào?”.")],
          lambda K: S5(K, [("Xếp từ vào nhóm", POS2, "Từ nào là {g}?", "Từ nào không phải là {g}?"),
                           ("Tìm từ trong câu", [(K.F(G.mark_find, POS2_S, POS2_ASK), 20)]),
                           ("Từ in đậm là từ gì?", [(K.F(G.mark_name, POS2_S, POS2_ASK, "Từ được gạch chân trong câu sau là gì?<br>%s", ("từ chỉ thời gian",)), 20)])],
                       ["“Con mèo” là từ chỉ sự vật.", "“Chạy” là từ chỉ hoạt động.", "“Xanh” là từ chỉ đặc điểm.", "Từ chỉ hoạt động trả lời câu hỏi làm gì?",
                        "Từ chỉ đặc điểm cho biết sự vật như thế nào.", "“Bác sĩ” là từ chỉ sự vật."],
                       [("“Chạy” là từ chỉ sự vật.", "Là từ chỉ hoạt động."), ("“Xanh” là từ chỉ hoạt động.", "Là từ chỉ đặc điểm."), ("“Cái bàn” là từ chỉ đặc điểm.", "Là từ chỉ sự vật."),
                        ("Từ chỉ sự vật trả lời câu hỏi thế nào?", "Từ chỉ đặc điểm trả lời câu hỏi thế nào?"), ("“Hát” là từ chỉ đặc điểm.", "Là từ chỉ hoạt động."), ("“Hiền lành” là từ chỉ sự vật.", "Là từ chỉ đặc điểm.")],
                       "từ chỉ sự vật, hoạt động, đặc điểm")),
        I("L", "cau-gioi-thieu-hoat-dong-dac-diem", "Câu giới thiệu, nêu hoạt động, nêu đặc điểm", "Kiểu câu",
          "Nhận biết câu giới thiệu (Ai là gì?), câu nêu hoạt động (Ai làm gì?), câu nêu đặc điểm (Ai thế nào?).",
          "câu Ai là gì?, Ai làm gì?, Ai thế nào?",
          "Ai là gì? – Ai làm gì? – Ai thế nào?", "Mẹ em là bác sĩ. Mẹ đi chợ. Mẹ rất hiền.",
          ["Câu giới thiệu trả lời câu hỏi “Ai là gì?”: Mẹ em là bác sĩ.",
           "Câu nêu hoạt động trả lời câu hỏi “Ai làm gì?”: Bé tưới cây.",
           "Câu nêu đặc điểm trả lời câu hỏi “Ai thế nào?”: Bông hoa rất đẹp."],
          [("“Bà em rất hiền.” là kiểu câu nào?", ["Bà em thế nào?"], "câu nêu đặc điểm"), ("“Lan quét nhà.” là kiểu câu nào?", ["Lan làm gì?"], "câu nêu hoạt động")],
          [("Bố em là kĩ sư – câu nêu hoạt động", "Bố em là kĩ sư – câu giới thiệu"), ("Bầu trời xanh – câu giới thiệu", "Bầu trời xanh – câu nêu đặc điểm")],
          [("Câu giới thiệu thường có từ nào?", "Từ “là”: Hà Nội là thủ đô."), ("Câu nêu đặc điểm trả lời câu hỏi nào?", "Ai (cái gì, con gì) thế nào?")],
          lambda K: S5(K, [("Câu thuộc kiểu nào?", CAU3, "Câu nào là {g}?", "Câu nào không phải là {g}?"),
                           ("Dấu câu trong câu", [(K.F(G.gap, DAU2), 20)]),
                           ("Câu trả lời cho câu hỏi nào?", [(K.F(cau_hoi), 20)])],
                       ["Câu “Mẹ em là bác sĩ.” là câu giới thiệu.", "Câu “Bé tưới cây.” là câu nêu hoạt động.", "Câu “Bông hoa rất đẹp.” là câu nêu đặc điểm.",
                        "Câu giới thiệu trả lời câu hỏi Ai là gì?", "Câu nêu đặc điểm trả lời câu hỏi Ai thế nào?", "Dấu phẩy ngăn cách các từ cùng loại trong câu."],
                       [("Câu “Mẹ đi chợ.” là câu giới thiệu.", "Là câu nêu hoạt động."), ("Câu “Bà em rất hiền.” là câu nêu hoạt động.", "Là câu nêu đặc điểm."),
                        ("Câu giới thiệu trả lời câu hỏi Ai làm gì?", "Trả lời câu hỏi Ai là gì?"), ("Câu “Hà Nội là thủ đô.” là câu nêu đặc điểm.", "Là câu giới thiệu."),
                        ("Dấu phẩy đặt ở cuối câu kể.", "Cuối câu kể đặt dấu chấm."), ("Câu nêu hoạt động không có từ chỉ hoạt động.", "Câu nêu hoạt động có từ chỉ hoạt động.")],
                       "các kiểu câu")),
        I("L", "tu-trai-nghia", "Từ có nghĩa trái ngược nhau", "Từ trái nghĩa",
          "Tìm từ có nghĩa trái ngược nhau và dùng trong câu.",
          "cặp từ trái nghĩa về đặc điểm, hoạt động, vị trí",
          "To – nhỏ, cao – thấp là cặp từ trái nghĩa.", "Từ trái nghĩa có nghĩa ngược nhau, giúp so sánh sự vật rõ hơn.",
          ["Từ trái nghĩa là những từ có nghĩa trái ngược nhau: to – nhỏ, vui – buồn, mở – đóng.",
           "To và lớn có nghĩa giống nhau, không phải từ trái nghĩa.",
           "Dùng từ trái nghĩa giúp nói rõ sự khác nhau: Con voi to, con kiến nhỏ."],
          [("Từ trái nghĩa với “nóng” là gì?", ["Nóng – nhiệt độ cao.", "Ngược lại: lạnh."], "lạnh"), ("Từ trái nghĩa với “chăm chỉ” là gì?", ["Ngược với chăm chỉ."], "lười biếng")],
          [("to – lớn (trái nghĩa)", "to – nhỏ (trái nghĩa)"), ("vui – mừng (trái nghĩa)", "vui – buồn (trái nghĩa)")],
          [("Từ trái nghĩa là gì?", "Là những từ có nghĩa trái ngược nhau."), ("“To” và “lớn” có phải từ trái nghĩa không?", "Không, đó là từ cùng nghĩa.")],
          lambda K: S5(K, [("Tìm từ trái nghĩa (1)", ANT[:13], "Từ nào trái nghĩa với “{k}”?", "Từ nào trái nghĩa với “{v}”?", dict(fe="“{k}” – “{v}”")),
                           ("Tìm từ trái nghĩa (2)", ANT[12:], "Từ nào trái nghĩa với “{k}”?", "Từ nào trái nghĩa với “{v}”?", dict(fe="“{k}” – “{v}”")),
                           ("Cặp từ trái nghĩa", {"cặp từ trái nghĩa": ["to – nhỏ", "cao – thấp", "vui – buồn", "mở – đóng", "sáng – tối", "khóc – cười", "đầy – vơi"],
                                                   "cặp từ cùng nghĩa": ["to – lớn", "nhanh – mau", "vui – mừng", "chăm chỉ – siêng năng", "đẹp – xinh", "bé – nhỏ", "hiền – lành"]},
                            "Đâu là {g}?", "Đâu không phải là {g}?")],
                       ["To và nhỏ là cặp từ trái nghĩa.", "Từ trái nghĩa với “vui” là “buồn”.", "Từ trái nghĩa với “cao” là “thấp”.", "Mở và đóng là cặp từ trái nghĩa.",
                        "Từ trái nghĩa có nghĩa trái ngược nhau.", "Từ trái nghĩa với “sạch” là “bẩn”."],
                       [("To và lớn là cặp từ trái nghĩa.", "Đó là từ cùng nghĩa."), ("Từ trái nghĩa với “vui” là “mừng”.", "Là “buồn”."), ("Từ trái nghĩa có nghĩa giống nhau.", "Có nghĩa trái ngược nhau."),
                        ("Từ trái nghĩa với “nóng” là “ấm”.", "Là “lạnh”."), ("Nhanh và mau là cặp từ trái nghĩa.", "Đó là từ cùng nghĩa."), ("Từ trái nghĩa với “đến” là “tới”.", "Là “đi”.")],
                       "từ trái nghĩa")),
        I("W", "chinh-ta-tr-ch-s-x", "Chính tả: tr hay ch, s hay x", "tr/ch, s/x",
          "Viết đúng chính tả các tiếng có âm đầu tr/ch, s/x và vần dễ lẫn.",
          "phân biệt tr/ch, s/x, viết đúng từ thường gặp",
          "Trăng, trường – tr. Chăm chỉ, chơi – ch.", "Sạch sẽ, sân – s. Xinh xắn, xe – x. Nhớ mặt chữ qua nghĩa của từ.",
          ["Âm tr và ch, s và x dễ viết nhầm vì nhiều nơi đọc giống nhau.",
           "Em nhớ nghĩa của từ để viết đúng: trăng (trên trời), chăng (dây chăng); sẻ (chim sẻ), xẻ (xẻ gỗ).",
           "Đọc kĩ cả từ, không chỉ một tiếng: sạch sẽ, xinh xắn, trung thu, chăm chỉ."],
          [("Từ nào viết đúng: sạch sẽ hay xạch sẽ?", ["Sạch: không bẩn."], "sạch sẽ"), ("Từ nào viết đúng: chung thu hay trung thu?", ["Tết trung thu."], "trung thu")],
          [("xạch sẽ", "sạch sẽ"), ("chung thu", "trung thu")],
          [("Làm thế nào để viết đúng tr/ch?", "Nhớ nghĩa của từ, đọc nhiều và tra từ điển."), ("“xinh xắn” viết bằng s hay x?", "Cả hai tiếng đều viết x.")],
          lambda K: S5(K, [("Từ nào viết đúng?", [(K.F(G.spell, CT2), 20)]),
                           ("Từ nào viết sai?", [(K.F(G.spell_wrong, CT2), 20)]),
                           ("Điền tr hay ch, s hay x", [(K.F(G.gap, [("Đêm rằm, ___ăng sáng vằng vặc.", "tr", ["ch", "s", "x"], "trăng"), ("Em ___ăm chỉ học bài.", "ch", ["tr", "s", "x"], "chăm chỉ"),
                                                                    ("Chim ___ẻ hót trên cành.", "s", ["x", "tr", "ch"], "chim sẻ"), ("Bố đạp ___e đưa em đi học.", "x", ["s", "tr", "ch"], "xe đạp"),
                                                                    ("Con ___âu kéo cày ngoài đồng.", "tr", ["ch", "s", "x"], "con trâu"), ("Em ___ơi nhảy dây.", "ch", ["tr", "s", "x"], "chơi"),
                                                                    ("Sân ___ường rợp bóng phượng.", "tr", ["ch", "s", "x"], "sân trường"), ("Bé mặc áo mới rất ___inh.", "x", ["s", "tr", "ch"], "xinh"),
                                                                    ("Dòng ___ông chảy hiền hòa.", "s", ["x", "tr", "ch"], "sông"), ("Mẹ mua một nải ___uối.", "ch", ["tr", "s", "x"], "chuối"),
                                                                    ("Ông trồng cây ___e trước ngõ.", "tr", ["ch", "s", "x"], "cây tre"), ("Bà nấu ___ôi gấc.", "x", ["s", "tr", "ch"], "xôi gấc"),
                                                                    ("Trời ___áng, gà gáy.", "s", ["x", "tr", "ch"], "sáng"), ("Cái ___ổi để quét nhà.", "ch", ["tr", "s", "x"], "chổi"),
                                                                    ("Em đọc từng ___ang sách.", "tr", ["ch", "s", "x"], "trang sách"), ("Nhà bà ở rất ___a.", "x", ["s", "tr", "ch"], "xa"),
                                                                    ("Chiếc ___ống trường vang lên.", "tr", ["ch", "s", "x"], "trống"), ("Bé ___ếp hàng ra về.", "x", ["s", "tr", "ch"], "xếp hàng"),
                                                                    ("___áng nay em dậy sớm.", "S", ["X", "Tr", "Ch"], "Sáng nay"), ("Mẹ ___ải tóc cho bé.", "ch", ["tr", "s", "x"], "chải tóc"),
                                                                    ("Quả ___anh rất chua.", "ch", ["tr", "s", "x"], "quả chanh"), ("Cô giáo ___ấm bài cho em.", "ch", ["tr", "s", "x"], "chấm bài"),
                                                                    ("Hoa ___en nở trong đầm.", "s", ["x", "tr", "ch"], "hoa sen"), ("Bé ___ả rác đúng chỗ.", "x", ["s", "tr", "ch"], "xả rác")]), 20)])],
                       ["“Sạch sẽ” viết đúng chính tả.", "“Trung thu” viết bằng tr.", "“Xinh xắn” viết bằng x.", "“Chăm chỉ” viết bằng ch.", "“Sân trường” viết đúng chính tả.", "“Xe đạp” viết bằng x."],
                       [("“Xạch sẽ” viết đúng chính tả.", "Viết đúng: sạch sẽ."), ("“Chung thu” viết đúng chính tả.", "Viết đúng: trung thu."), ("“Sinh xắn” viết đúng chính tả.", "Viết đúng: xinh xắn."),
                        ("“Trăm chỉ” viết đúng chính tả.", "Viết đúng: chăm chỉ."), ("“Sân chường” viết đúng chính tả.", "Viết đúng: sân trường."), ("“Se đạp” viết đúng chính tả.", "Viết đúng: xe đạp.")],
                       "chính tả tr/ch, s/x")),
        I("W", "dau-cham-dau-phay", "Dấu chấm, dấu phẩy, dấu chấm hỏi", "Dấu câu",
          "Sử dụng đúng dấu chấm, dấu phẩy, dấu chấm hỏi, dấu chấm than.",
          "dấu cuối câu, dấu phẩy ngăn cách từ cùng loại",
          "Dấu phẩy ngăn cách các từ cùng loại.", "Cuối câu kể – dấu chấm, câu hỏi – dấu chấm hỏi, câu cảm – dấu chấm than.",
          ["Dấu chấm đặt cuối câu kể. Dấu chấm hỏi đặt cuối câu hỏi. Dấu chấm than đặt cuối câu bộc lộ cảm xúc.",
           "Dấu phẩy ngăn cách các từ cùng loại trong câu: cam, quýt và bưởi.",
           "Dấu phẩy còn ngăn cách bộ phận chỉ thời gian, nơi chốn với phần còn lại: Sáng nay, trời mưa."],
          [("Điền dấu: Em thích cam___ quýt và bưởi.", ["Các từ cùng loại."], "dấu phẩy"), ("Điền dấu: Bạn đã làm bài chưa___", ["Câu hỏi."], "dấu chấm hỏi")],
          [("Em thích cam quýt, và bưởi.", "Em thích cam, quýt và bưởi."), ("Bạn tên là gì.", "Bạn tên là gì?")],
          [("Trước chữ “và” có đặt dấu phẩy không?", "Thường không: cam, quýt và bưởi."), ("Dấu phẩy có dùng sau từ chỉ thời gian không?", "Có: Sáng nay, em đi học.")],
          lambda K: S5(K, [("Điền dấu thích hợp", [(K.F(G.gap, DAU2), 20)]),
                           ("Dấu cuối câu", [(K.F(end_mark), 20)]),
                           ("Công dụng của dấu câu", [("dấu chấm", "đặt cuối câu kể"), ("dấu chấm hỏi", "đặt cuối câu hỏi"), ("dấu chấm than", "đặt cuối câu bộc lộ cảm xúc"),
                                                       ("dấu phẩy", "ngăn cách các từ cùng loại trong câu"), ("dấu hai chấm", "báo hiệu phần liệt kê hoặc lời nói phía sau")],
                            "Công dụng của {k} là gì?", "Dấu câu nào {v}?", dict(fe="{k}: {v}"))],
                       ["Câu hỏi kết thúc bằng dấu chấm hỏi.", "Dấu phẩy ngăn cách các từ cùng loại.", "Câu kể kết thúc bằng dấu chấm.", "Câu cảm kết thúc bằng dấu chấm than.",
                        "Dấu phẩy ngăn cách bộ phận chỉ thời gian.", "Trước chữ “và” thường không đặt dấu phẩy."],
                       [("Câu hỏi kết thúc bằng dấu chấm.", "Kết thúc bằng dấu chấm hỏi."), ("Dấu phẩy đặt cuối câu kể.", "Cuối câu kể đặt dấu chấm."),
                        ("Câu cảm kết thúc bằng dấu phẩy.", "Kết thúc bằng dấu chấm than."), ("Dấu chấm ngăn cách các từ cùng loại.", "Dấu phẩy làm việc đó."),
                        ("Câu kể kết thúc bằng dấu chấm hỏi.", "Câu kể kết thúc bằng dấu chấm."), ("Luôn đặt dấu phẩy trước chữ “và”.", "Thường không đặt dấu phẩy trước “và”.")],
                       "dấu câu")),
    ]


def L3():
    return [
        I("L", "bien-phap-so-sanh", "Biện pháp so sánh", "So sánh",
          "Nhận biết sự vật được so sánh, từ so sánh và tác dụng của biện pháp so sánh.",
          "sự vật được so sánh, hình ảnh so sánh, từ so sánh",
          "Mặt hồ phẳng như tấm gương.", "So sánh dùng từ như, là, tựa, giống như để làm câu văn sinh động.",
          ["So sánh là đối chiếu sự vật này với sự vật khác có nét giống nhau: Mặt hồ phẳng như tấm gương.",
           "Câu so sánh thường có: sự vật được so sánh (mặt hồ), từ so sánh (như), hình ảnh so sánh (tấm gương).",
           "Từ so sánh thường gặp: như, là, tựa, giống như, tựa như, hơn, chẳng bằng."],
          [("Trong câu “Mắt bé sáng như sao”, mắt bé được so sánh với gì?", ["Từ so sánh: như."], "sao"), ("Từ so sánh trong câu “Tóc bà trắng như cước” là gì?", ["Từ nối hai hình ảnh."], "như")],
          [("Mặt hồ phẳng như tấm gương – so sánh “phẳng” với “gương”", "so sánh “mặt hồ” với “tấm gương”"), ("Câu nào có “như” cũng là so sánh", "Phải có hai sự vật giống nhau")],
          [("So sánh có tác dụng gì?", "Làm cho sự vật được tả sinh động, gợi hình, dễ hình dung."), ("Từ so sánh thường gặp là gì?", "Như, là, tựa, giống như, hơn, chẳng bằng.")],
          lambda K: S5(K, [("Sự vật được so sánh", [(K.F(ss_with), 20)]),
                           ("Hình ảnh so sánh", [(K.F(ss_to), 20)]),
                           ("Câu có so sánh", {"câu có so sánh": [s for s, _, _ in SS[:10]],
                                                "câu không có so sánh": ["Mặt hồ rất phẳng.", "Lá bàng đã đỏ.", "Mắt bé rất sáng.", "Tóc bà đã bạc.", "Quả bóng tròn xoe.",
                                                                         "Cánh đồng lúa chín vàng.", "Hoa gạo nở đỏ.", "Đôi má em ửng hồng.", "Bầu trời trong xanh.", "Mặt trời mọc rồi."]},
                            "Câu nào là {g}?", "Câu nào không phải là {g}?")],
                       ["So sánh là đối chiếu sự vật này với sự vật khác có nét giống nhau.", "“Như” là từ so sánh.", "Câu “Mắt bé sáng như sao.” có so sánh.",
                        "So sánh làm câu văn sinh động hơn.", "“Tựa” cũng là từ so sánh.", "Trong câu “Tóc bà trắng như cước”, tóc bà được so sánh với cước."],
                       [("Câu “Mặt hồ rất phẳng.” có so sánh.", "Câu này không có hình ảnh so sánh."), ("“Và” là từ so sánh.", "“Và” là từ nối, không phải từ so sánh."),
                        ("So sánh làm câu văn khó hiểu hơn.", "So sánh làm câu văn sinh động, dễ hình dung."), ("Trong câu “Mắt bé sáng như sao”, sao được so sánh với mắt.", "Mắt bé được so sánh với sao."),
                        ("Câu so sánh không cần hai sự vật.", "Cần có hai sự vật có nét giống nhau."), ("“Rất” là từ so sánh.", "“Rất” chỉ mức độ.")],
                       "biện pháp so sánh")),
        I("L", "bien-phap-nhan-hoa", "Biện pháp nhân hóa", "Nhân hóa",
          "Nhận biết biện pháp nhân hóa và các cách nhân hóa trong câu văn, câu thơ.",
          "gọi sự vật bằng từ gọi người, tả sự vật bằng từ tả người",
          "Ông mặt trời, chị gió: gọi sự vật như gọi người.", "Nhân hóa làm cho cây cối, con vật, đồ vật trở nên gần gũi như con người.",
          ["Nhân hóa là gọi hoặc tả con vật, cây cối, đồ vật bằng những từ ngữ vốn dùng cho người.",
           "Cách 1: gọi sự vật bằng từ gọi người: ông mặt trời, chị gió, bác chổi.",
           "Cách 2: tả sự vật bằng từ tả hoạt động, tính nết của người: cây bàng giơ tay, hoa e thẹn. Cách 3: nói với sự vật như nói với người: Trâu ơi!"],
          [("Câu “Chị gió hát vi vu” nhân hóa bằng cách nào?", ["Gọi gió là chị.", "Gió hát như người."], "gọi và tả gió như người"), ("Từ nào dùng để gọi người trong “Bác chổi rơm”?", ["Bác."], "bác")],
          [("Lá bàng đỏ như ngọn lửa – nhân hóa", "Lá bàng đỏ như ngọn lửa – so sánh"), ("con mèo – nhân hóa", "chú mèo – nhân hóa")],
          [("Nhân hóa khác so sánh thế nào?", "So sánh đặt hai sự vật cạnh nhau (như); nhân hóa làm sự vật có đặc điểm của người."), ("Tác dụng của nhân hóa là gì?", "Làm sự vật sinh động, gần gũi, có hồn như con người.")],
          lambda K: S5(K, [("Nhân hóa hay so sánh?", NH, "Câu nào là {g}?", "Câu nào không phải là {g}?"),
                           ("Từ ngữ nhân hóa trong câu", [(K.F(G.mark_name, NH_S, NH_LAB, "Từ ngữ được gạch chân là gì?<br>%s", ("từ so sánh", "từ chỉ màu sắc")), 20)]),
                           ("Các cách nhân hóa", NH_EX, "“{k}” nhân hóa theo cách nào?", None, dict(fe="“{k}”: {v}", match=False, extra=("không có nhân hóa (đây là so sánh)",)))],
                       ["Nhân hóa là gọi hoặc tả sự vật bằng từ ngữ dùng cho người.", "“Ông mặt trời” là cách gọi nhân hóa.", "Câu “Cây bàng giơ tay đón nắng.” có nhân hóa.",
                        "Nhân hóa làm sự vật gần gũi như con người.", "“Trâu ơi” là nói với con vật như nói với người.", "“Chị gió” là cách gọi sự vật như gọi người."],
                       [("Câu “Lá bàng đỏ như ngọn lửa.” có nhân hóa.", "Câu này dùng so sánh."), ("Nhân hóa là đặt hai sự vật cạnh nhau bằng từ “như”.", "Đó là so sánh."),
                        ("“Con gà” là cách gọi nhân hóa.", "“Chú gà” mới là cách gọi nhân hóa."), ("Nhân hóa làm câu văn khô khan.", "Nhân hóa làm câu văn sinh động."),
                        ("Chỉ có con vật mới được nhân hóa.", "Cây cối, đồ vật, hiện tượng tự nhiên cũng được nhân hóa."), ("“Tóc bà trắng như cước” là nhân hóa.", "Đó là so sánh.")],
                       "biện pháp nhân hóa")),
        I("L", "cau-ke-hoi-cam-khien", "Câu kể, câu hỏi, câu cảm, câu khiến", "Câu kể, hỏi, cảm, khiến",
          "Nhận biết câu kể, câu hỏi, câu cảm, câu khiến và dấu câu tương ứng.",
          "bốn kiểu câu theo mục đích nói và dấu cuối câu",
          "Câu kể, câu hỏi, câu cảm, câu khiến.", "Mỗi kiểu câu có mục đích riêng và dấu cuối câu riêng.",
          ["Câu kể dùng để kể, tả, giới thiệu; cuối câu đặt dấu chấm.",
           "Câu hỏi dùng để hỏi; thường có ai, gì, đâu, bao giờ, vì sao…; cuối câu đặt dấu chấm hỏi.",
           "Câu cảm bộc lộ cảm xúc (ôi, chà, quá); câu khiến dùng để yêu cầu, đề nghị (hãy, đừng, mời, nhé); cuối câu thường đặt dấu chấm than."],
          [("“Hãy giữ gìn vệ sinh chung.” là câu gì?", ["Có từ “hãy” – yêu cầu."], "câu khiến"), ("“Ồ, cầu vồng kìa!” là câu gì?", ["Bộc lộ cảm xúc."], "câu cảm")],
          [("Bạn tên là gì. – câu hỏi", "Bạn tên là gì? – câu hỏi"), ("Hãy đóng cửa lại – câu kể", "Hãy đóng cửa lại – câu khiến")],
          [("Từ nào thường có trong câu khiến?", "Hãy, đừng, chớ, mời, nhé."), ("Câu cảm thường có từ nào?", "Ôi, chà, trời ơi, quá, lắm.")],
          lambda K: S5(K, [("Đây là kiểu câu nào?", KIEU, "Câu nào là {g}?", "Câu nào không phải là {g}?"),
                           ("Mục đích của câu", KIEU_D, "{k} dùng để làm gì?", "Kiểu câu hoặc dấu câu nào {v}?", dict(fe="{k}: {v}")),
                           ("Dấu cuối câu", [(K.F(end_mark), 20)])],
                       ["Câu hỏi dùng để hỏi điều chưa biết.", "Câu khiến dùng để yêu cầu, đề nghị.", "Câu cảm dùng để bộc lộ cảm xúc.", "Câu kể kết thúc bằng dấu chấm.",
                        "“Bạn tên là gì?” là câu hỏi.", "“Hãy đóng cửa lại.” là câu khiến."],
                       [("Câu khiến dùng để hỏi.", "Câu khiến dùng để yêu cầu, đề nghị."), ("“Ôi, đẹp quá!” là câu kể.", "Là câu cảm."), ("Câu hỏi kết thúc bằng dấu chấm.", "Kết thúc bằng dấu chấm hỏi."),
                        ("“Mẹ đang nấu cơm.” là câu khiến.", "Là câu kể."), ("Câu cảm dùng để ra lệnh.", "Câu cảm bộc lộ cảm xúc."), ("“Bạn tên là gì?” là câu cảm.", "Là câu hỏi.")],
                       "các kiểu câu")),
        I("W", "chinh-ta-d-gi-r", "Chính tả: d, gi hay r", "d/gi/r",
          "Viết đúng chính tả các tiếng có âm đầu d, gi, r.",
          "phân biệt d, gi, r trong từ thường gặp",
          "Dịu dàng, giữ gìn, rực rỡ.", "Nhiều nơi đọc d, gi, r giống nhau, nên phải nhớ mặt chữ qua nghĩa.",
          ["Âm đầu d, gi, r dễ viết nhầm. Em ghi nhớ từ theo nghĩa: dòng sông, giọt mưa, rau muống.",
           "Nhiều từ láy có âm đầu lặp lại: dịu dàng, giữ gìn, rực rỡ, rì rào.",
           "Khi không chắc chắn, em tra từ điển."],
          [("Từ nào viết đúng: rịu ràng hay dịu dàng?", ["Từ láy âm đầu d."], "dịu dàng"), ("Từ nào viết đúng: dữ dìn hay giữ gìn?", ["Âm đầu gi."], "giữ gìn")],
          [("rực dỡ", "rực rỡ"), ("dữ gìn", "giữ gìn")],
          [("Từ láy giúp nhớ chính tả thế nào?", "Từ láy thường lặp âm đầu: rực rỡ, dịu dàng, giữ gìn."), ("“gia đình” viết bằng gì?", "Viết bằng gi: gia đình.")],
          lambda K: S5(K, [("Từ nào viết đúng?", [(K.F(G.spell, DGR), 20)]),
                           ("Từ nào viết sai?", [(K.F(G.spell_wrong, DGR), 20)]),
                           ("Nhóm từ", {"từ có âm đầu d": ["dòng sông", "dịu dàng", "dạy dỗ", "dũng cảm", "dễ dàng", "dây diều"], "từ có âm đầu gi": ["giản dị", "gió thổi", "giữ gìn", "giọt mưa", "gia đình", "giòn tan"],
                                         "từ có âm đầu r": ["rực rỡ", "rộn ràng", "rung rinh", "rau muống", "rì rào", "rừng núi"]}, "Từ nào thuộc nhóm {g}?", "Từ nào không thuộc nhóm {g}?")],
                       ["“Dịu dàng” viết bằng d.", "“Giữ gìn” viết bằng gi.", "“Rực rỡ” viết bằng r.", "“Gia đình” viết bằng gi.", "“Rau muống” viết bằng r.", "“Dòng sông” viết bằng d."],
                       [("“Dịu dàng” viết bằng r.", "Viết bằng d."), ("“Giữ gìn” viết bằng d.", "Viết bằng gi."), ("“Rực rỡ” viết bằng d.", "Viết bằng r."),
                        ("“Gia đình” viết bằng d.", "Viết bằng gi."), ("“Rau muống” viết bằng gi.", "Viết bằng r."), ("“Dòng sông” viết bằng gi.", "Viết bằng d.")],
                       "chính tả d/gi/r")),
        I("W", "chinh-ta-l-n", "Chính tả: l hay n", "l/n",
          "Viết đúng chính tả các tiếng có âm đầu l và n.",
          "phân biệt l và n trong từ thường gặp",
          "Lo lắng, lấp lánh – l. No nê, nắng nóng – n.", "Đọc kĩ và nhớ nghĩa của từ để không viết nhầm l và n.",
          ["Ở một số nơi, l và n được đọc lẫn với nhau, nên dễ viết sai.",
           "Nhiều từ láy lặp lại âm đầu: lo lắng, lấp lánh (l); no nê, náo nức (n).",
           "Có từ chứa cả l và n: lúa non, nước lã, nông dân, làng nghề."],
          [("Từ nào viết đúng: nấp lánh hay lấp lánh?", ["Từ láy âm đầu l."], "lấp lánh"), ("Từ nào viết đúng: lo nê hay no nê?", ["No: ăn đủ."], "no nê")],
          [("nấp lánh", "lấp lánh"), ("lắng nóng", "nắng nóng")],
          [("Cách nhớ l/n?", "Dựa vào nghĩa và từ láy: lo lắng, no nê."), ("“nước lã” viết thế nào?", "Nước (n) và lã (l): nước lã.")],
          lambda K: S5(K, [("Từ nào viết đúng?", [(K.F(G.spell, LN), 20)]),
                           ("Từ nào viết sai?", [(K.F(G.spell_wrong, LN), 20)]),
                           ("Nhóm từ", {"từ láy âm đầu l": ["lo lắng", "lấp lánh", "lung linh", "long lanh", "lơ lửng", "lạnh lẽo", "lóng lánh", "lim dim"],
                                         "từ láy âm đầu n": ["no nê", "nắng nóng", "nồi niêu", "nề nếp", "náo nức", "nóng nực", "nết na", "nắn nót"]}, "Từ nào là {g}?", "Từ nào không phải là {g}?")],
                       ["“Lo lắng” viết bằng l.", "“No nê” viết bằng n.", "“Lấp lánh” là từ láy âm đầu l.", "“Nắng nóng” là từ láy âm đầu n.", "“Lúa non” có cả l và n.", "“Náo nức” viết bằng n."],
                       [("“Lo lắng” viết bằng n.", "Viết bằng l."), ("“No nê” viết bằng l.", "Viết bằng n."), ("“Lấp lánh” là từ láy âm đầu n.", "Là từ láy âm đầu l."),
                        ("“Nắng nóng” viết bằng l.", "Viết bằng n."), ("“Long lanh” viết là “nong nanh”.", "Viết đúng: long lanh."), ("“Náo nức” viết là “láo lức”.", "Viết đúng: náo nức.")],
                       "chính tả l/n")),
    ]
