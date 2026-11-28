# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 4（SGK Toán 4 Kết nối tri thức với cuộc sống の順）。
多位数（hàng và lớp、triệu）、角（độ）、yến/tạ/tấn、dm²/m²、giây/thế kỉ、性質、和差算、垂直と平行、平行四辺形・ひし形、
2 けたの掛け算・割り算、平均、棒グラフ、分数（約分・通分・四則）。
"""
import math
from fractions import Fraction as Fr
import gen_au_maths_y5_angles as AU
from vn_common import (ri, ch, name, two_names, num, doc, cap, mcq, pic, tia_so, dat_tinh, bieu_do_cot,
                       svg_wrap, text, line, INK, GREEN, RED, FILL, BLUE, NB, dong, fig)
from vn_p import (named, add, sub, missing_add, missing_sub, mul, div, div_rem, find_factor, word_mul, word_div,
                  place_value, expand, doc_so, compare_big, lam_tron, word_add, word_sub)
from vn_l1 import U, R_sample, m_xep, m_lon_nhat
from vn_l2 import _bank_h
from vn_l3 import rect_svg


def fq(f, mixed=False):
    f = Fr(f)
    if f.denominator == 1:
        return num(f.numerator)
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (f.numerator, f.denominator)


def fr(a, b):
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (a, b)


# ------------------------------------------------------------ 1. Góc
def m_loai_goc():
    d = ch([30, 40, 45, 60, 70, 80, 90, 100, 110, 120, 135, 150, 180])
    rot = ri(0, 7) * 45 if d != 180 else ch([0, 90])
    f = pic(fig(AU.angle_fig(d, rot, "một góc")), "một góc")
    t = "Góc nhọn" if d < 90 else "Góc vuông" if d == 90 else "Góc tù" if d < 180 else "Góc bẹt"
    return mcq("Góc dưới đây là góc gì?%s" % f, t, [x for x in ("Góc nhọn", "Góc vuông", "Góc tù", "Góc bẹt") if x != t],
               {"Góc nhọn": "Góc nhọn bé hơn góc vuông.", "Góc vuông": "Góc vuông bằng 90°.", "Góc tù": "Góc tù lớn hơn góc vuông, bé hơn góc bẹt.",
                "Góc bẹt": "Góc bẹt bằng 180°, hai cạnh nằm trên một đường thẳng."}[t])


def m_do_goc():
    d = ri(3, 35) * 5
    rays = [0, d] if ri(0, 1) else [180, 180 - d]
    f = pic(fig(AU.protractor_svg(rays)), "thước đo góc", lg=True)
    return mcq("Dùng thước đo góc. Góc có số đo bao nhiêu độ?%s" % f, "%d°" % d, ["%d°" % (180 - d) if 180 - d != d else "%d°" % (d + 10), "%d°" % (d + 10), "%d°" % (d - 10)],
               "Một cạnh trùng vạch 0°; đọc số đo trên cùng vòng số đó ở cạnh kia: %d°." % d)


def m_goc_so():
    d = ri(5, 175)
    if d == 90:
        return None
    t = "Góc nhọn" if d < 90 else "Góc tù"
    return mcq("Góc có số đo %d° là góc gì?" % d, t, [x for x in ("Góc nhọn", "Góc vuông", "Góc tù", "Góc bẹt") if x != t],
               "%d° %s 90°." % (d, "&lt;" if d < 90 else "&gt;"))


GOC_LT = [("Góc vuông có số đo bao nhiêu độ?", "90°", ["180°", "45°", "100°"], "Góc vuông bằng 90°."),
          ("Góc bẹt có số đo bao nhiêu độ?", "180°", ["90°", "360°", "100°"], "Góc bẹt bằng 180°."),
          ("Góc bẹt bằng mấy góc vuông?", "2 góc vuông", ["1 góc vuông", "3 góc vuông", "4 góc vuông"], "180° = 90° + 90°."),
          ("Lúc 3 giờ, kim giờ và kim phút tạo thành góc gì?", "Góc vuông", ["Góc nhọn", "Góc tù", "Góc bẹt"], "Lúc 3 giờ hai kim tạo góc 90°."),
          ("Lúc 6 giờ, kim giờ và kim phút tạo thành góc gì?", "Góc bẹt", ["Góc vuông", "Góc nhọn", "Góc tù"], "Hai kim thẳng hàng: 180°."),
          ("Lúc 1 giờ, kim giờ và kim phút tạo thành góc gì?", "Góc nhọn", ["Góc vuông", "Góc tù", "Góc bẹt"], "Lúc 1 giờ góc là 30°."),
          ("Lúc 5 giờ, kim giờ và kim phút tạo thành góc gì?", "Góc tù", ["Góc nhọn", "Góc vuông", "Góc bẹt"], "Lúc 5 giờ góc là 150°."),
          ("Dụng cụ nào dùng để đo góc?", "Thước đo góc", ["Ê-ke", "Com-pa", "Thước kẻ"], "Thước đo góc có vạch từ 0° đến 180°."),
          ("Đơn vị đo góc là gì?", "Độ (°)", ["Xăng-ti-mét", "Gam", "Phút"], "Góc được đo bằng độ."),
          ("Góc nhọn có số đo thế nào?", "Bé hơn 90°", ["Bằng 90°", "Lớn hơn 90°", "Bằng 180°"], "Góc nhọn bé hơn góc vuông."),
          ("Góc tù có số đo thế nào?", "Lớn hơn 90° và bé hơn 180°", ["Bé hơn 90°", "Bằng 90°", "Bằng 180°"], "Góc tù lớn hơn góc vuông, bé hơn góc bẹt."),
          ("Lúc 9 giờ, kim giờ và kim phút tạo thành góc gì?", "Góc vuông", ["Góc bẹt", "Góc nhọn", "Góc tù"], "Lúc 9 giờ góc là 90°.")]


def u1():
    return U("goc-nhon-goc-tu-goc-bet-do-goc", "H",
             "Nhận biết góc nhọn, góc tù, góc bẹt; đơn vị đo góc là độ; sử dụng thước đo góc để đo góc.",
             "Góc nhọn, góc tù, góc bẹt. Đo góc", "Góc nhọn, góc tù, góc bẹt",
             "Phiếu bài tập Toán lớp 4: góc nhọn, góc tù, góc bẹt, đơn vị đo góc là độ, dùng thước đo góc. 100 câu có hình và đáp án.",
             "Nhọn < 90° = vuông < tù < 180° = bẹt", "Đặt tâm thước đo góc trùng đỉnh, một cạnh trùng vạch 0°.",
             ["Góc nhọn bé hơn góc vuông; góc tù lớn hơn góc vuông nhưng bé hơn góc bẹt.",
              "Góc vuông bằng 90°, góc bẹt bằng 180°.",
              "Đo góc: đặt tâm thước trùng đỉnh góc, một cạnh trùng vạch 0°, đọc số ở cạnh kia trên cùng vòng số."],
             [("Góc 120° là góc gì?", ["120° &gt; 90° và &lt; 180°."], "Góc tù."),
              ("Lúc 2 giờ hai kim tạo góc bao nhiêu độ?", ["Mỗi số trên mặt đồng hồ cách nhau 30°.", "2 × 30° = 60°."], "60°, góc nhọn.")],
             [("Đọc nhầm vòng số trên thước đo góc", "Đọc ở vòng có số 0 trùng với cạnh thứ nhất của góc."),
              ("Cho góc bẹt là «không phải góc»", "Hai cạnh trên một đường thẳng vẫn tạo góc bẹt 180°.")],
             [("Vì sao thước đo góc có hai vòng số?", "Để đo được góc dù cạnh thứ nhất nằm bên trái hay bên phải."),
              ("Góc lớn hơn 180° có học ở lớp 4 không?", "Không, lớp 4 chỉ học góc từ nhọn đến bẹt.")],
             [("Nhận dạng góc", [(named(m_loai_goc, "loai_goc"), 20)]),
              ("Đo góc", [(named(m_do_goc, "do_goc"), 16)] + [(named(m_goc_so, "goc_so"), 4)]),
              ("Góc theo số đo", [(named(m_goc_so, "goc_so"), 20)]),
              ("Góc trong đời sống", [(named(_bank_h(GOC_LT), "goc_lt"), 10), (named(m_loai_goc, "loai_goc"), 10)]),
              ("Luyện tập chung", [(named(m_do_goc, "do_goc"), 10), (named(m_loai_goc, "loai_goc"), 5), (named(m_goc_so, "goc_so"), 5)])])


# ------------------------------------------------------------ 2-4. Số có nhiều chữ số
LOP = {0: "lớp đơn vị", 1: "lớp nghìn", 2: "lớp triệu"}


def m_hang_lop():
    n = ri(1000000, 999999999)
    s = str(n)
    i = ri(0, len(s) - 1)
    pos = len(s) - 1 - i
    d = int(s[i])
    if d == 0 or s.count(s[i]) > 1:
        return None
    return mcq("Trong số %s, chữ số %d thuộc lớp nào?" % (num(n), d), cap(LOP[pos // 3]), [cap(x) for x in LOP.values() if x != LOP[pos // 3]] + ["Lớp tỉ"],
               "Mỗi lớp gồm ba hàng: đơn vị – chục – trăm. Chữ số %d ở hàng thứ %d từ phải sang nên thuộc %s." % (d, pos + 1, LOP[pos // 3]))


def m_trieu():
    k = ri(0, 3)
    if k == 0:
        x = ri(1, 9)
        return mcq("%d triệu viết là số nào?" % x, num(x * 1000000), [num(x * 100000), num(x * 10000000), num(x * 1000)], "%d triệu = %s." % (x, num(x * 1000000)))
    if k == 1:
        x = ri(2, 9)
        return mcq("%d chục triệu viết là số nào?" % x, num(x * 10000000), [num(x * 1000000), num(x * 100000000), num(x * 100000)], "%d chục triệu = %s." % (x, num(x * 10000000)))
    if k == 2:
        x = ri(11, 99)
        return mcq("Số %s gồm bao nhiêu triệu?" % num(x * 1000000), "%d triệu" % x, ["%d triệu" % (x * 10), "%d nghìn" % x, "%d triệu" % (x + 1)], "%s = %d triệu." % (num(x * 1000000), x))
    x = ri(1, 9)
    return mcq("%d trăm nghìn viết là số nào?" % x, num(x * 100000), [num(x * 10000), num(x * 1000000), num(x * 1000)], "%d trăm nghìn = %s." % (x, num(x * 100000)))


def u2():
    return U("so-co-nhieu-chu-so-hang-va-lop", "S",
             "Đọc, viết các số có nhiều chữ số (đến lớp triệu); nhận biết hàng và lớp; giá trị của chữ số theo vị trí; viết số thành tổng.",
             "Số có nhiều chữ số. Hàng và lớp", "Hàng và lớp, số đến lớp triệu",
             "Phiếu bài tập Toán lớp 4: số có sáu chữ số, số 1 000 000, hàng và lớp, lớp triệu, giá trị chữ số, viết số thành tổng. 100 câu có đáp án.",
             "Mỗi lớp có ba hàng: đơn vị, chục, trăm", "Lớp đơn vị, lớp nghìn, lớp triệu: đọc từng lớp từ trái sang phải.",
             ["Tách số thành từng lớp ba chữ số từ phải sang trái: lớp đơn vị, lớp nghìn, lớp triệu.",
              "Đọc từng lớp từ trái sang phải, thêm tên lớp: «… triệu … nghìn …».",
              "Giá trị của chữ số phụ thuộc vào hàng của nó."],
             [("Đọc số 25 306 070.", ["25 triệu, 306 nghìn, 70."], "Hai mươi lăm triệu ba trăm linh sáu nghìn không trăm bảy mươi."),
              ("Trong số 4 832 165, chữ số 8 có giá trị?", ["8 ở hàng trăm nghìn."], "800 000.")],
             [("Đọc số không tách lớp nên nhầm hàng", "Tách lớp bằng khoảng trống: 25 306 070."),
              ("Viết thiếu chữ số 0", "Lớp nào cũng phải đủ ba chữ số (trừ lớp đầu): 5 006 007.")],
             [("Số lớn nhất có sáu chữ số là số nào?", "999 999. Thêm 1 được 1 000 000 (một triệu)."),
              ("Vì sao viết cách khoảng giữa các lớp?", "Để đọc nhanh và không nhầm hàng.")],
             [("Đọc, viết số", [(doc_so(100000, 999999), 20)]),
              ("Hàng và lớp", [(named(m_hang_lop, "hang_lop"), 14), (named(m_trieu, "trieu"), 6)]),
              ("Giá trị của chữ số", [(place_value(100000, 99999999), 20)]),
              ("Viết số thành tổng", [(expand(100000, 9999999), 20)]),
              ("Số đến lớp triệu", [(doc_so(1000000, 99999999), 20)])])


def u3():
    return U("so-sanh-va-lam-tron-so-co-nhieu-chu-so", "S",
             "So sánh, sắp xếp các số có nhiều chữ số; làm tròn số đến hàng trăm nghìn; dãy số tự nhiên.",
             "So sánh và làm tròn số có nhiều chữ số", "So sánh, làm tròn số",
             "Phiếu bài tập Toán lớp 4: so sánh số có nhiều chữ số, sắp xếp số, làm tròn số đến hàng nghìn, chục nghìn, trăm nghìn. 100 câu có đáp án.",
             "So sánh từ hàng cao nhất", "Làm tròn đến hàng trăm nghìn: xét chữ số hàng chục nghìn.",
             ["Số nào có nhiều chữ số hơn thì lớn hơn.",
              "Cùng số chữ số: so sánh lần lượt từ hàng cao nhất.",
              "Làm tròn: xét chữ số ngay bên phải hàng cần làm tròn; từ 5 trở lên thì làm tròn lên."],
             [("So sánh 589 302 và 591 001.", ["Hàng trăm nghìn bằng nhau (5).", "Hàng chục nghìn: 8 &lt; 9."], "589 302 &lt; 591 001."),
              ("Làm tròn 2 456 789 đến hàng trăm nghìn.", ["Chữ số hàng chục nghìn là 5."], "2 500 000.")],
             [("Thấy số có chữ số 9 nhiều hơn thì cho là lớn hơn", "So sánh từ hàng cao nhất, không đếm chữ số 9."),
              ("Làm tròn rồi giữ nguyên các chữ số bên phải", "Các chữ số bên phải hàng làm tròn đều thành 0.")],
             [("Làm tròn số có ích gì?", "Ước lượng nhanh: dân số 2 456 789 người khoảng 2,5 triệu người."),
              ("Số tự nhiên bé nhất là số nào?", "Số 0. Không có số tự nhiên lớn nhất.")],
             [("So sánh số", [(compare_big(100000, 9999999), 20)]),
              ("Số lớn nhất, bé nhất", [(m_lon_nhat(100000, 999999), 20)]),
              ("Sắp xếp các số", [(m_xep(100000, 999999), 20)]),
              ("Làm tròn số", [(lam_tron(100000, 9999999, [1000, 10000, 100000]), 20)]),
              ("Luyện tập", [(lam_tron(10000, 999999, [10000, 100000]), 10), (compare_big(1000000, 99999999), 10)])])


# ------------------------------------------------------------ 5. Yến, tạ, tấn
KL = {"g": 1, "kg": 1000, "yến": 10000, "tạ": 100000, "tấn": 1000000}


def m_doi_kl():
    pairs = [("yến", "kg"), ("tạ", "kg"), ("tấn", "kg"), ("tạ", "yến"), ("tấn", "tạ"), ("tấn", "yến"), ("kg", "g")]
    a, b = ch(pairs)
    x = ri(1, 9)
    f = KL[a] // KL[b]
    if ri(0, 1):
        return mcq("Đổi: %d %s = ? %s" % (x, a, b), "%s %s" % (num(x * f), b), ["%s %s" % (num(x * f // 10 if f >= 10 else x * f * 10), b), "%s %s" % (num(x * f * 10), b), "%s %s" % (num(x + f), b)],
                   "1 %s = %s %s nên %d %s = %s %s." % (a, num(f), b, x, a, num(x * f), b))
    y = ri(1, 9)
    return mcq("Đổi: %d %s %d %s = ? %s" % (x, a, y, b, b), "%s %s" % (num(x * f + y), b), ["%s %s" % (num(x * 10 + y), b), "%s %s" % (num(x * f + y * 10), b), "%s %s" % (num(x * f), b)],
               "%d %s = %s %s; %s + %d = %s." % (x, a, num(x * f), b, num(x * f), y, num(x * f + y))) if f > 10 or y < f else None


def m_kl_bai():
    rows = [("Một con voi nặng {a} tấn, một con bò nặng {b} tạ. Con voi nặng hơn con bò bao nhiêu tạ?", "tạ"),
            ("Một xe chở {a} tấn gạo, xe thứ hai chở {b} tạ gạo. Cả hai xe chở bao nhiêu tạ gạo?", "tạ"),
            ("Mẹ mua {a} yến gạo và {b} kg đường. Mẹ mua tất cả bao nhiêu ki-lô-gam?", "kg")]
    t, u_ = ch(rows)
    a, b = ri(2, 9), ri(1, 9)
    if "tấn" in t and "hơn" in t:
        r = a * 10 - b
        e = "%d tấn = %d tạ; %d − %d = %d (tạ)." % (a, a * 10, a * 10, b, r)
    elif "tấn" in t:
        r = a * 10 + b
        e = "%d tấn = %d tạ; %d + %d = %d (tạ)." % (a, a * 10, a * 10, b, r)
    else:
        r = a * 10 + b
        e = "%d yến = %d kg; %d + %d = %d (kg)." % (a, a * 10, a * 10, b, r)
    return mcq(t.format(a=a, b=b), "%d %s" % (r, u_), ["%d %s" % (x, u_) for x in (a + b, abs(a - b), r + 10 if r + 10 != a + b else r + 1)],
               e)


def m_kl_cmp():
    a, b = ch([("yến", "kg"), ("tạ", "kg"), ("tấn", "kg"), ("tấn", "tạ")])
    x = ri(1, 9)
    f = KL[a] // KL[b]
    y = x * f + ch([-1, 0, 1]) * ch([1, 10]) if f > 10 else x * f + ch([-1, 0, 1])
    sg = "&gt;" if x * f > y else "&lt;" if x * f < y else "="
    right = "%d %s %s %s %s" % (x, a, sg, num(y), b)
    return mcq("So sánh: %d %s … %s %s" % (x, a, num(y), b), right, ["%d %s %s %s %s" % (x, a, s_, num(y), b) for s_ in ("&gt;", "&lt;", "=") if s_ != sg] + ["Không so sánh được"],
               "%d %s = %s %s." % (x, a, num(x * f), b))


def u4():
    return U("yen-ta-tan", "H",
             "Nhận biết các đơn vị đo khối lượng yến, tạ, tấn; quan hệ giữa các đơn vị; chuyển đổi, so sánh, tính toán với số đo khối lượng.",
             "Yến, tạ, tấn. Bảng đơn vị đo khối lượng", "Yến, tạ, tấn",
             "Phiếu bài tập Toán lớp 4: yến, tạ, tấn, đổi đơn vị đo khối lượng, so sánh số đo, bài toán. 100 câu có đáp án.",
             "1 yến = 10 kg; 1 tạ = 100 kg; 1 tấn = 1000 kg", "Hai đơn vị liền nhau hơn kém nhau 10 lần (từ kg đến tấn).",
             ["Bảng đơn vị: tấn – tạ – yến – kg – hg – dag – g.",
              "1 tấn = 10 tạ = 100 yến = 1000 kg.",
              "Muốn so sánh hai số đo, đổi về cùng một đơn vị."],
             [("3 tạ = ? kg", ["1 tạ = 100 kg.", "3 × 100 = 300."], "300 kg."),
              ("2 tấn 5 tạ = ? tạ", ["2 tấn = 20 tạ.", "20 + 5 = 25."], "25 tạ.")],
             [("1 tạ = 10 kg", "1 tạ = 100 kg; 1 yến mới bằng 10 kg."),
              ("So sánh 2 tấn và 1500 kg bằng cách so 2 và 1500", "Đổi 2 tấn = 2000 kg rồi mới so sánh.")],
             [("Yến, tạ, tấn dùng ở đâu?", "Cân gạo, thóc, lợn, voi, xe tải… những vật nặng."),
              ("Có mẹo nhớ bảng đơn vị không?", "Đọc thuộc «tấn, tạ, yến, ki-lô-gam, héc-tô-gam, đề-ca-gam, gam»; mỗi bậc gấp 10 lần.")],
             [("Đổi đơn vị", [(named(m_doi_kl, "doi_kl"), 20)]),
              ("So sánh số đo", [(named(m_kl_cmp, "kl_cmp"), 20)]),
              ("Đổi đơn vị (tiếp)", [(named(m_doi_kl, "doi_kl"), 20)]),
              ("Tính với số đo", [(named(m_kl_bai, "kl_bai"), 20)]),
              ("Bài toán", [(named(m_kl_bai, "kl_bai"), 20)])])


# ------------------------------------------------------------ 6. dm², m², mm²
def m_dt_doi():
    rows = [("m²", "dm²", 100), ("dm²", "cm²", 100), ("cm²", "mm²", 100), ("m²", "cm²", 10000)]
    a, b, f = ch(rows)
    x = ri(1, 9)
    if ri(0, 1):
        return mcq("Đổi: %d %s = ? %s" % (x, a, b), "%s %s" % (num(x * f), b), ["%s %s" % (num(x * f // 10), b), "%s %s" % (num(x * f * 10), b), "%s %s" % (num(x * 10), b) if f > 10 else "%s %s" % (num(x), b)],
                   "1 %s = %s %s." % (a, num(f), b))
    y = ri(1, 99) if f == 100 else ri(1, 9999)
    return mcq("Đổi: %d %s %s %s = ? %s" % (x, a, num(y), b, b), "%s %s" % (num(x * f + y), b), ["%s %s" % (num(x * 10 + y), b), "%s %s" % (num(x * f * 10 + y), b), "%s %s" % (num(x + y), b)],
               "%d %s = %s %s; cộng thêm %s: %s %s." % (x, a, num(x * f), b, num(y), num(x * f + y), b)) if f == 100 else None


def m_dt_chon():
    rows = [("Diện tích phòng học khoảng 60 …", "m²"), ("Diện tích một con tem khoảng 4 …", "cm²"), ("Diện tích mặt bàn học khoảng 50 …", "dm²"),
            ("Diện tích sân bóng đá khoảng 7000 …", "m²"), ("Diện tích móng tay khoảng 80 …", "mm²"), ("Diện tích trang vở khoảng 6 …", "dm²"),
            ("Diện tích bảng lớp khoảng 4 …", "m²"), ("Diện tích một viên gạch lát nền khoảng 16 …", "dm²"), ("Diện tích đầu chiếc đinh khoảng 3 …", "mm²")]
    t, a = ch(rows)
    return mcq("Chọn đơn vị thích hợp: %s" % t, a, [x for x in ("mm²", "cm²", "dm²", "m²") if x != a], "%s %s là hợp lí." % (t.replace(" …", ""), a))


def m_dt_hcn_m():
    a, b = ri(2, 30), ri(2, 20)
    u_ = ch(["m", "dm"])
    if a <= b:
        return None
    return mcq("Một mảnh %s hình chữ nhật có chiều dài %d %s, chiều rộng %d %s. Tính diện tích." % ("vườn" if u_ == "m" else "bìa", a, u_, b, u_),
               "%d %s²" % (a * b, u_), ["%d %s" % (2 * (a + b), u_), "%d %s²" % (2 * (a + b), u_), "%d %s²" % (a + b, u_)], "%d × %d = %d (%s²)." % (a, b, a * b, u_))


def u5():
    return U("de-xi-met-vuong-met-vuong-mi-li-met-vuong", "H",
             "Nhận biết đơn vị đo diện tích đề-xi-mét vuông, mét vuông, mi-li-mét vuông; chuyển đổi đơn vị; tính diện tích hình chữ nhật, hình vuông.",
             "Đề-xi-mét vuông, mét vuông, mi-li-mét vuông", "dm², m², mm²",
             "Phiếu bài tập Toán lớp 4: đề-xi-mét vuông, mét vuông, mi-li-mét vuông, đổi đơn vị diện tích, chọn đơn vị phù hợp. 100 câu có đáp án.",
             "Hai đơn vị diện tích liền nhau gấp 100 lần", "1 m² = 100 dm²; 1 dm² = 100 cm²; 1 cm² = 100 mm².",
             ["1 dm² là diện tích hình vuông cạnh 1 dm; 1 m² là diện tích hình vuông cạnh 1 m.",
              "1 m² = 100 dm² = 10 000 cm²; 1 cm² = 100 mm².",
              "Diện tích hình chữ nhật = dài × rộng (cùng đơn vị đo)."],
             [("5 m² = ? dm²", ["1 m² = 100 dm².", "5 × 100 = 500."], "500 dm²."),
              ("3 dm² 25 cm² = ? cm²", ["3 dm² = 300 cm².", "300 + 25 = 325."], "325 cm².")],
             [("1 m² = 10 dm²", "1 m² = 100 dm² vì hình vuông cạnh 1 m gồm 10 × 10 ô 1 dm²."),
              ("Nhân hai số đo khác đơn vị", "Đổi về cùng đơn vị rồi mới nhân.")],
             [("Vì sao đơn vị diện tích gấp 100 lần mà không phải 10 lần?", "Vì diện tích có hai chiều: 10 × 10 = 100."),
              ("Mét vuông viết thế nào?", "Viết m² (chữ m kèm số 2 nhỏ ở trên).")],
             [("Đổi đơn vị diện tích", [(named(m_dt_doi, "dt_doi"), 20)]),
              ("Chọn đơn vị", [(named(m_dt_chon, "dt_chon"), 9), (named(m_dt_doi, "dt_doi"), 11)]),
              ("Diện tích hình chữ nhật", [(named(m_dt_hcn_m, "dt_hcn_m"), 20)]),
              ("Luyện tập", [(named(m_dt_doi, "dt_doi"), 10), (named(m_dt_hcn_m, "dt_hcn_m"), 10)]),
              ("Bài toán", [(named(m_dt_hcn_m, "dt_hcn_m"), 20)])])


# ------------------------------------------------------------ 7. Giây, thế kỉ
def m_giay():
    k = ri(0, 3)
    if k == 0:
        x = ri(2, 9)
        return mcq("%d phút = ? giây" % x, "%d giây" % (60 * x), ["%d giây" % (100 * x), "%d giây" % (10 * x), "%d giây" % (60 + x)], "1 phút = 60 giây.")
    if k == 1:
        x, y = ri(1, 4), ri(1, 59)
        return mcq("%d phút %d giây = ? giây" % (x, y), "%d giây" % (60 * x + y), ["%d giây" % (100 * x + y), "%d giây" % (60 * x), "%d giây" % (x + y)], "%d × 60 + %d = %d." % (x, y, 60 * x + y))
    if k == 2:
        x = ri(1, 5)
        return mcq("%d thế kỉ = ? năm" % x, "%d năm" % (100 * x), ["%d năm" % (10 * x), "%d năm" % (1000 * x), "%d năm" % (60 * x)], "1 thế kỉ = 100 năm.")
    y = ri(1001, 2100)
    c = (y - 1) // 100 + 1
    return mcq("Năm %d thuộc thế kỉ thứ mấy?" % y, "Thế kỉ %s" % roman(c), ["Thế kỉ %s" % roman(x) for x in (c - 1, c + 1, c - 2)],
               "Thế kỉ %s gồm các năm từ %d đến %d." % (roman(c), (c - 1) * 100 + 1, c * 100))


def roman(n):
    s = ""
    for v_, sym in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v_:
            s += sym
            n -= v_
    return "XX" + s if False else s


def roman_full(n):
    s = ""
    for v_, sym in ((20, "XX"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v_:
            s += sym
            n -= v_
    return s


roman = roman_full


SUKIEN = [("Năm 938, Ngô Quyền đánh thắng quân Nam Hán trên sông Bạch Đằng.", 938, 10), ("Năm 1010, Lý Thái Tổ dời đô về Thăng Long.", 1010, 11),
          ("Năm 1945, Chủ tịch Hồ Chí Minh đọc Tuyên ngôn Độc lập.", 1945, 20), ("Năm 1288, Trần Hưng Đạo đánh tan quân Nguyên trên sông Bạch Đằng.", 1288, 13),
          ("Năm 1789, vua Quang Trung đại phá quân Thanh.", 1789, 18), ("Năm 1428, Lê Lợi lên ngôi vua, mở đầu nhà Hậu Lê.", 1428, 15),
          ("Năm 1975, đất nước thống nhất.", 1975, 20), ("Năm 2000 là năm cuối cùng của thế kỉ thứ hai mươi.", 2000, 20)]


def m_su_kien():
    t, y, c = ch(SUKIEN)
    return mcq("%s Sự kiện đó thuộc thế kỉ nào?" % t, "Thế kỉ %s" % roman(c), ["Thế kỉ %s" % roman(x) for x in (c - 1, c + 1, c + 2 if c < 20 else c - 2)],
               "Thế kỉ %s gồm các năm từ %d đến %d." % (roman(c), (c - 1) * 100 + 1, c * 100))


def m_tg_bai():
    A, B = two_names()
    a, b = ri(40, 90), ri(40, 90)
    if a == b:
        return None
    return mcq("%s chạy 100 m hết %d giây, %s chạy hết %d giây. Ai chạy nhanh hơn và nhanh hơn bao nhiêu giây?" % (A, a, B, b),
               "%s, nhanh hơn %d giây" % (A if a < b else B, abs(a - b)), ["%s, nhanh hơn %d giây" % (B if a < b else A, abs(a - b)), "%s, nhanh hơn %d giây" % (A if a < b else B, a + b), "Hai bạn nhanh như nhau"],
               "Chạy hết ít thời gian hơn thì nhanh hơn: %d − %d = %d (giây)." % (max(a, b), min(a, b), abs(a - b)))


def u6():
    return U("giay-the-ki", "H",
             "Nhận biết giây, thế kỉ; quan hệ phút – giây, thế kỉ – năm; xác định năm thuộc thế kỉ nào; giải bài toán về thời gian.",
             "Giây, thế kỉ", "Giây, thế kỉ",
             "Phiếu bài tập Toán lớp 4: giây, thế kỉ, đổi phút ra giây, năm thuộc thế kỉ nào, bài toán thời gian. 100 câu có đáp án.",
             "1 phút = 60 giây; 1 thế kỉ = 100 năm", "Năm 1 đến năm 100 là thế kỉ I; năm 2001 đến 2100 là thế kỉ XXI.",
             ["1 phút = 60 giây. 1 thế kỉ = 100 năm.",
              "Năm thuộc thế kỉ nào: bỏ hai chữ số cuối rồi cộng 1 (trừ năm tròn trăm). Năm 1945 thuộc thế kỉ XX.",
              "Năm tròn trăm là năm cuối của thế kỉ: năm 2000 thuộc thế kỉ XX."],
             [("Năm 1010 thuộc thế kỉ nào?", ["10 + 1 = 11."], "Thế kỉ XI."),
              ("2 phút 15 giây = ? giây", ["2 × 60 + 15 = 135."], "135 giây.")],
             [("Năm 1945 thuộc thế kỉ XIX", "Năm 1901–2000 thuộc thế kỉ XX."),
              ("1 phút = 100 giây", "1 phút = 60 giây.")],
             [("Thế kỉ viết bằng chữ số gì?", "Thường viết bằng chữ số La Mã: thế kỉ XXI."),
              ("Chúng ta đang sống ở thế kỉ nào?", "Thế kỉ XXI (từ năm 2001 đến năm 2100).")],
             [("Phút và giây", [(named(m_giay, "giay"), 20)]),
              ("Thế kỉ", [(named(m_giay, "giay"), 20)]),
              ("Sự kiện lịch sử", [(named(m_su_kien, "su_kien"), 8), (named(m_giay, "giay"), 12)]),
              ("Luyện tập", [(named(m_giay, "giay"), 20)]),
              ("Bài toán", [(named(m_tg_bai, "tg_bai"), 20)])])


# ------------------------------------------------------------ 8. Tính chất phép cộng, nhân; tính thuận tiện
def m_thuan_tien():
    k = ri(0, 3)
    if k == 0:
        a = ri(1, 9) * 100 + ri(1, 99)
        b = ri(1, 99)
        c = 100 - b if ri(0, 1) else ri(1, 9) * 100 - b
        if c <= 0:
            return None
        r = a + b + c
        return mcq("Tính bằng cách thuận tiện: %d + %d + %d" % (b, a, c), num(r), [num(r + 10), num(r - 100), num(r + 1)],
                   "Nhóm %d + %d = %d trước rồi cộng %d: %d." % (b, c, b + c, a, r))
    if k == 1:
        a = ri(11, 99)
        p = ch([(25, 4), (5, 2), (50, 2), (125, 8), (20, 5)])
        r = a * p[0] * p[1]
        return mcq("Tính bằng cách thuận tiện: %d × %d × %d" % (p[0], a, p[1]), num(r), [num(r + p[0] * p[1]), num(a * (p[0] + p[1])), num(r // 10)],
                   "%d × %d = %d, rồi %d × %d = %d." % (p[0], p[1], p[0] * p[1], a, p[0] * p[1], r))
    if k == 2:
        a, b, c = ri(11, 99), ri(11, 60), ri(11, 60)
        if (b + c) % 10:
            return None
        r = a * (b + c)
        return mcq("Tính bằng cách thuận tiện: %d × %d + %d × %d" % (a, b, a, c), num(r), [num(a * b + c), num(r + a), num(a + b + c)],
                   "Áp dụng tính chất nhân một số với một tổng: %d × (%d + %d) = %d × %d = %d." % (a, b, c, a, b + c, r))
    a, b, c = ri(11, 99), ri(30, 99), ri(11, 60)
    if b <= c or (b - c) % 10:
        return None
    r = a * (b - c)
    return mcq("Tính bằng cách thuận tiện: %d × %d − %d × %d" % (a, b, a, c), num(r), [num(a * b - c), num(r + a), num(a * (b + c))],
               "%d × (%d − %d) = %d × %d = %d." % (a, b, c, a, b - c, r))


def m_tinh_chat():
    a, b, c = ri(10, 99), ri(10, 99), ri(2, 9)
    rows = [("%d + %d = %d + ?" % (a, b, b), num(a), "Tính chất giao hoán: đổi chỗ các số hạng, tổng không đổi."),
            ("(%d + %d) + %d = %d + (? + %d)" % (a, b, c, a, c), num(b), "Tính chất kết hợp của phép cộng."),
            ("%d × %d = %d × ?" % (a, c, c), num(a), "Tính chất giao hoán của phép nhân."),
            ("%d × (%d + %d) = %d × %d + %d × ?" % (c, a, b, c, a, c), num(b), "Nhân một số với một tổng."),
            ("%d + 0 = ?" % a, num(a), "Số nào cộng với 0 cũng bằng chính nó."),
            ("%d × 1 = ?" % a, num(a), "Số nào nhân với 1 cũng bằng chính nó.")]
    q, a_, e = ch(rows)
    v_ = int(a_)
    return mcq("Tìm số thích hợp: " + q, a_, [num(x) for x in (v_ + 1, v_ * 2, v_ - 1, c, b if a_ != num(b) else a) if x != v_ and x > 0][:3], e)


def u7():
    return U("tinh-chat-phep-cong-phep-nhan-tinh-thuan-tien", "S",
             "Vận dụng tính chất giao hoán, kết hợp của phép cộng và phép nhân, tính chất nhân một số với một tổng (hiệu) để tính thuận tiện.",
             "Tính chất phép cộng, phép nhân. Tính thuận tiện", "Tính chất phép tính, tính thuận tiện",
             "Phiếu bài tập Toán lớp 4: tính chất giao hoán, kết hợp, nhân một số với một tổng, tính bằng cách thuận tiện. 100 câu có đáp án.",
             "Nhóm các số tròn chục, tròn trăm để tính nhanh", "a × b + a × c = a × (b + c).",
             ["Giao hoán: a + b = b + a; a × b = b × a.",
              "Kết hợp: (a + b) + c = a + (b + c); (a × b) × c = a × (b × c).",
              "Nhân một số với một tổng: a × (b + c) = a × b + a × c."],
             [("25 × 37 × 4 = ?", ["25 × 4 = 100.", "37 × 100 = 3700."], "3700."),
              ("36 × 72 + 36 × 28 = ?", ["36 × (72 + 28) = 36 × 100."], "3600.")],
             [("25 × 37 × 4 tính lần lượt từ trái sang phải rồi sai số", "Ghép 25 × 4 = 100 trước cho nhanh và ít sai."),
              ("a × b + a × c = a × b + c", "Phải đặt (b + c) trong ngoặc: a × (b + c).")],
             [("Tính thuận tiện có bắt buộc không?", "Không bắt buộc, nhưng giúp tính nhẩm nhanh và ít sai."),
              ("Cặp số nào hay ghép?", "25 và 4, 125 và 8, 5 và 2, các số có tổng tròn chục, tròn trăm.")],
             [("Tìm số theo tính chất", [(named(m_tinh_chat, "tinh_chat"), 20)]),
              ("Tính thuận tiện", [(named(m_thuan_tien, "thuan_tien"), 20)]),
              ("Luyện tập", [(named(m_thuan_tien, "thuan_tien"), 20)]),
              ("Luyện tập (tiếp)", [(named(m_thuan_tien, "thuan_tien"), 14), (named(m_tinh_chat, "tinh_chat"), 6)]),
              ("Luyện tập chung", [(named(m_thuan_tien, "thuan_tien"), 20)])])


# ------------------------------------------------------------ 9. Tìm hai số biết tổng và hiệu
def m_tong_hieu():
    big, small = ri(15, 500), ri(5, 400)
    if big <= small:
        return None
    s, d = big + small, big - small
    k = ri(0, 2)
    if k == 0:
        return mcq("Tổng của hai số là %d, hiệu của chúng là %d. Tìm số lớn." % (s, d), num(big), [num(small), num(s - d), num((s + d))],
                   "Số lớn = (tổng + hiệu) : 2 = (%d + %d) : 2 = %d." % (s, d, big))
    if k == 1:
        return mcq("Tổng của hai số là %d, hiệu của chúng là %d. Tìm số bé." % (s, d), num(small), [num(big), num(s - d), num(small + d // 2 if d % 2 == 0 else small + 1)],
                   "Số bé = (tổng − hiệu) : 2 = (%d − %d) : 2 = %d." % (s, d, small))
    A, B = two_names()
    rows = [("{A} và {B} có tất cả {s} viên bi. {A} có nhiều hơn {B} {d} viên. Hỏi {A} có bao nhiêu viên bi?", "viên bi", big),
            ("Hai thùng có {s} l dầu. Thùng thứ nhất ít hơn thùng thứ hai {d} l. Hỏi thùng thứ nhất có bao nhiêu lít dầu?", "l", small),
            ("Lớp 4A có {s} học sinh, số học sinh nữ nhiều hơn số học sinh nam {d} bạn. Hỏi lớp có bao nhiêu học sinh nam?", "học sinh", small)]
    t, u_, ans = ch(rows)
    if u_ == "học sinh" and not (24 <= s <= 40 and d <= 8):
        return None
    return mcq(t.format(A=A, B=B, s=s, d=d), "%d %s" % (ans, u_), ["%d %s" % (x, u_) for x in (s - ans, s - d, ans + d) if x != ans],
               "Số lớn = (%d + %d) : 2 = %d; số bé = %d − %d = %d." % (s, d, big, big, d, small))


def u8():
    return U("tim-hai-so-khi-biet-tong-va-hieu", "S",
             "Giải bài toán tìm hai số khi biết tổng và hiệu của hai số đó.",
             "Tìm hai số khi biết tổng và hiệu", "Tìm hai số biết tổng và hiệu",
             "Phiếu bài tập Toán lớp 4: bài toán tìm hai số khi biết tổng và hiệu, sơ đồ đoạn thẳng, bài toán thực tế. 100 câu có lời giải và đáp án.",
             "Số lớn = (tổng + hiệu) : 2", "Số bé = (tổng − hiệu) : 2.",
             ["Vẽ sơ đồ: số lớn dài hơn số bé một đoạn bằng hiệu.",
              "Bớt phần hơn ở số lớn thì còn hai lần số bé: số bé = (tổng − hiệu) : 2.",
              "Hoặc thêm vào số bé phần hiệu: số lớn = (tổng + hiệu) : 2."],
             [("Tổng 70, hiệu 16. Tìm hai số.", ["Số lớn: (70 + 16) : 2 = 43.", "Số bé: 43 − 16 = 27."], "43 và 27."),
              ("Hai bạn có 50 viên bi, An hơn Bình 8 viên.", ["An: (50 + 8) : 2 = 29.", "Bình: 29 − 8 = 21."], "An 29, Bình 21.")],
             [("Số lớn = tổng : 2 + hiệu", "Số lớn = (tổng + hiệu) : 2."),
              ("Quên chia 2", "Sau khi cộng hoặc trừ hiệu phải chia cho 2.")],
             [("Làm sao kiểm tra kết quả?", "Cộng hai số phải bằng tổng, trừ hai số phải bằng hiệu."),
              ("Vì sao nên vẽ sơ đồ?", "Sơ đồ đoạn thẳng giúp thấy rõ phần hơn và hai phần bằng nhau.")],
             [("Tìm số lớn", [(named(m_tong_hieu, "tong_hieu"), 20)]),
              ("Tìm số bé", [(named(m_tong_hieu, "tong_hieu"), 20)]),
              ("Luyện tập", [(named(m_tong_hieu, "tong_hieu"), 20)]),
              ("Luyện tập (tiếp)", [(named(m_tong_hieu, "tong_hieu"), 20)]),
              ("Bài toán", [(named(m_tong_hieu, "tong_hieu"), 20)])])


# ------------------------------------------------------------ 10-11. Vuông góc, song song; hình bình hành, hình thoi
HH4 = [("Hai đường thẳng cắt nhau tạo thành bốn góc vuông gọi là gì?", "Hai đường thẳng vuông góc", ["Hai đường thẳng song song", "Hai đường thẳng trùng nhau", "Hai đoạn thẳng bằng nhau"], "Đó là hai đường thẳng vuông góc."),
       ("Hai đường thẳng không bao giờ cắt nhau (trên cùng mặt phẳng) gọi là gì?", "Hai đường thẳng song song", ["Hai đường thẳng vuông góc", "Hai đường thẳng cắt nhau", "Đường gấp khúc"], "Đó là hai đường thẳng song song."),
       ("Hình chữ nhật ABCD có cạnh AB và cạnh DC thế nào với nhau?", "Song song", ["Vuông góc", "Cắt nhau", "Không liên quan"], "Hai cạnh đối diện của hình chữ nhật song song."),
       ("Hình chữ nhật ABCD có cạnh AB và cạnh BC thế nào với nhau?", "Vuông góc", ["Song song", "Trùng nhau", "Bằng nhau luôn luôn"], "Hai cạnh kề nhau của hình chữ nhật vuông góc."),
       ("Hình bình hành có các cặp cạnh đối diện thế nào?", "Song song và bằng nhau", ["Vuông góc", "Không bằng nhau", "Chỉ một cặp song song"], "Hình bình hành có hai cặp cạnh đối diện song song và bằng nhau."),
       ("Hình thoi có bốn cạnh thế nào?", "Bằng nhau", ["Hai cạnh dài, hai cạnh ngắn", "Không cạnh nào bằng nhau", "Ba cạnh bằng nhau"], "Hình thoi có bốn cạnh bằng nhau."),
       ("Hình thoi có hai đường chéo thế nào?", "Vuông góc với nhau", ["Song song với nhau", "Không cắt nhau", "Bằng nhau trong mọi trường hợp"], "Hai đường chéo hình thoi vuông góc và cắt nhau tại trung điểm mỗi đường."),
       ("Dùng dụng cụ nào để vẽ hai đường thẳng vuông góc?", "Ê-ke", ["Com-pa", "Thước đo góc chỉ đo 30°", "Cân"], "Dùng ê-ke và thước thẳng."),
       ("Hình vuông có phải là hình thoi không?", "Có", ["Không", "Chỉ khi cạnh dài 1 cm", "Chỉ khi đặt nghiêng"], "Hình vuông có bốn cạnh bằng nhau nên cũng là hình thoi."),
       ("Hình chữ nhật có phải là hình bình hành không?", "Có", ["Không", "Chỉ khi có cạnh bằng nhau", "Chỉ khi là hình vuông"], "Hình chữ nhật có hai cặp cạnh đối diện song song và bằng nhau."),
       ("Hai đường ray tàu hỏa trên đoạn đường thẳng là hai đường thế nào?", "Song song", ["Vuông góc", "Cắt nhau", "Trùng nhau"], "Hai ray luôn cách đều nhau, không cắt nhau."),
       ("Mép bảng và mép tường đứng của lớp học (ở góc bảng) thường thế nào?", "Vuông góc", ["Song song", "Trùng nhau", "Cắt nhau tạo góc tù"], "Góc bảng là góc vuông."),
       ("Hình bình hành có mấy cặp cạnh song song?", "2 cặp", ["1 cặp", "3 cặp", "Không có cặp nào"], "Hai cặp cạnh đối diện song song."),
       ("Hình thoi có mấy cặp cạnh song song?", "2 cặp", ["1 cặp", "4 cặp", "Không có cặp nào"], "Hình thoi là hình bình hành có bốn cạnh bằng nhau."),
       ("Kẻ thêm qua một điểm được bao nhiêu đường thẳng song song với một đường thẳng cho trước?", "1 đường thẳng", ["2 đường thẳng", "Vô số đường thẳng", "Không kẻ được"], "Qua một điểm chỉ kẻ được đúng một đường thẳng song song với đường thẳng đã cho."),
       ("Hai đường thẳng vuông góc tạo thành mấy góc vuông?", "4 góc vuông", ["2 góc vuông", "1 góc vuông", "3 góc vuông"], "Tạo thành 4 góc vuông chung đỉnh.")]


def bh_svg(kind):
    """hình bình hành / hình thoi / hình thang / hình chữ nhật ngẫu nhiên"""
    if kind == "bh":
        w, h, sh = ri(90, 140), ri(50, 80), ri(20, 45)
        pts = [(20 + sh, 15), (20 + sh + w, 15), (20 + w, 15 + h), (20, 15 + h)]
    elif kind == "thoi":
        a, b = ri(45, 75), ri(30, 55)
        pts = [(20 + a, 10), (20 + 2 * a, 10 + b), (20 + a, 10 + 2 * b), (20, 10 + b)]
    elif kind == "thang":
        w, h, s1, s2 = ri(110, 160), ri(50, 80), ri(10, 40), ri(15, 45)
        pts = [(20 + s1, 15), (20 + w - s2, 15), (20 + w, 15 + h), (20, 15 + h)]
    else:
        w, h = ri(90, 150), ri(45, 80)
        pts = [(20, 15), (20 + w, 15), (20 + w, 15 + h), (20, 15 + h)]
    W = max(p[0] for p in pts) + 24
    H = max(p[1] for p in pts) + 18
    s = "<polygon points='%s' fill='%s' stroke='%s' stroke-width='2.2'/>" % (" ".join("%d,%d" % p for p in pts), FILL, GREEN)
    return pic(svg_wrap(W, H, s, "một hình tứ giác"), "một hình tứ giác")


def m_nhan_bh():
    k = ch(["bh", "thoi", "thang", "hcn"])
    nm = {"bh": "Hình bình hành", "thoi": "Hình thoi", "thang": "Hình thang", "hcn": "Hình chữ nhật"}
    return mcq("Hình dưới đây là hình gì? (chọn tên đúng nhất)%s" % bh_svg(k), nm[k], [v_ for x, v_ in nm.items() if x != k],
               {"bh": "Hai cặp cạnh đối diện song song, các góc không vuông, cạnh kề không bằng nhau: hình bình hành.",
                "thoi": "Bốn cạnh bằng nhau, góc không vuông: hình thoi.", "thang": "Chỉ một cặp cạnh đối diện song song: hình thang.",
                "hcn": "Bốn góc vuông: hình chữ nhật."}[k])


def m_cv_bh():
    a, b = ri(3, 25), ri(2, 20)
    if ri(0, 1):
        return mcq("Hình bình hành có hai cạnh kề dài %d cm và %d cm. Tính chu vi." % (a, b), "%d cm" % (2 * (a + b)), ["%d cm" % x for x in (a + b, a * b, 2 * a + b)],
                   "Chu vi = (%d + %d) × 2 = %d (cm)." % (a, b, 2 * (a + b)))
    return mcq("Hình thoi có cạnh dài %d cm. Tính chu vi." % a, "%d cm" % (4 * a), ["%d cm" % x for x in (2 * a, a * a if a * a != 4 * a else a + 4, a + 4)],
               "Chu vi hình thoi = cạnh × 4 = %d (cm)." % (4 * a))


def u9():
    return U("duong-thang-vuong-goc-song-song-hinh-binh-hanh-hinh-thoi", "H",
             "Nhận biết hai đường thẳng vuông góc, hai đường thẳng song song; nhận biết hình bình hành, hình thoi và đặc điểm của chúng.",
             "Vuông góc, song song. Hình bình hành, hình thoi", "Song song, vuông góc, hình thoi",
             "Phiếu bài tập Toán lớp 4: hai đường thẳng vuông góc, song song, hình bình hành, hình thoi, chu vi. 100 câu có hình và đáp án.",
             "Hình thoi: bình hành có 4 cạnh bằng nhau", "Vuông góc: cắt nhau tạo 4 góc vuông. Song song: không bao giờ cắt nhau.",
             ["Hai đường thẳng vuông góc cắt nhau và tạo thành bốn góc vuông.",
              "Hai đường thẳng song song không bao giờ cắt nhau.",
              "Hình bình hành có hai cặp cạnh đối diện song song và bằng nhau. Hình thoi là hình bình hành có bốn cạnh bằng nhau."],
             [("Hình có hai cặp cạnh song song, bốn cạnh bằng nhau, góc không vuông.", ["Bốn cạnh bằng nhau."], "Hình thoi."),
              ("Hình thoi cạnh 7 cm. Chu vi?", ["7 × 4 = 28."], "28 cm.")],
             [("Cho rằng hai đường thẳng không cắt nhau trong hình vẽ là song song", "Phải kéo dài ra mà vẫn không cắt nhau mới là song song."),
              ("Gọi hình thoi đặt nghiêng là hình vuông", "Hình vuông phải có góc vuông.")],
             [("Hình vuông là hình gì trong các hình đã học?", "Hình vuông vừa là hình chữ nhật, vừa là hình thoi, vừa là hình bình hành."),
              ("Song song có ở đâu quanh em?", "Hai mép đối diện của quyển sách, hai đường ray, các dòng kẻ trong vở.")],
             [("Vuông góc và song song", [(named(_bank_h(HH4), "hh4"), 12), (named(m_nhan_bh, "nhan_bh"), 8)]),
              ("Nhận dạng hình", [(named(m_nhan_bh, "nhan_bh"), 20)]),
              ("Chu vi", [(named(m_cv_bh, "cv_bh"), 20)]),
              ("Luyện tập", [(named(m_nhan_bh, "nhan_bh"), 10), (named(m_cv_bh, "cv_bh"), 10)]),
              ("Luyện tập chung", [(named(m_nhan_bh, "nhan_bh"), 10), (named(m_cv_bh, "cv_bh"), 10)])])


# ------------------------------------------------------------ 12-14. Nhân, chia
def m_nhan10():
    a = ri(11, 9999)
    k = ch([10, 100, 1000])
    if ri(0, 1):
        return mcq("Tính nhẩm: %s × %s = ?" % (num(a), num(k)), num(a * k), [num(a * k // 10), num(a * k * 10), num(a + k)], "Nhân với %s: viết thêm %d chữ số 0 vào bên phải." % (num(k), len(str(k)) - 1))
    a = a * k
    return mcq("Tính nhẩm: %s : %s = ?" % (num(a), num(k)), num(a // k), [num(a // k * 10), num(a // k // 10) if a // k >= 100 else num(a // k + 1), num(a - k)], "Chia cho %s: bỏ bớt %d chữ số 0 ở bên phải." % (num(k), len(str(k)) - 1))


def m_nhan2cs():
    a, b = ri(100, 9999), ri(11, 99)
    r = a * b
    w = [a * (b // 10) + a * (b % 10), r + a, r - a, a * (b // 10) * 10]   # quên dịch tích riêng
    f = dat_tinh([str(a), str(b)], "×")
    return mcq("Đặt tính rồi tính: %s × %d%s" % (num(a), b, f), num(r), [num(x) for x in w if x != r],
               "Tích riêng thứ nhất: %s × %d = %s; tích riêng thứ hai: %s × %d = %s, viết lùi sang trái một cột. Cộng lại: %s." % (
                   num(a), b % 10, num(a * (b % 10)), num(a), b // 10, num(a * (b // 10)), num(r)))


def m_chia2cs():
    d = ri(12, 99)
    q = ri(11, 999)
    n = d * q
    if ri(0, 2) == 0:
        r = ri(1, d - 1)
        return mcq("Tính: %s : %d = ?" % (num(n + r), d), "%s (dư %d)" % (num(q), r), ["%s (dư %d)" % (num(q + 1), r), "%s (dư %d)" % (num(q), r + d), "%s (dư %d)" % (num(q - 1), r)],
                   "%s × %d = %s; %s − %s = %d." % (num(q), d, num(n), num(n + r), num(n), r))
    w = [q + 1, q - 1, q * 10, q + 10]
    if "0" in str(q)[1:]:
        w.insert(0, int(str(q).replace("0", "", 1)))
    return mcq("Tính: %s : %d = ?" % (num(n), d), num(q), [num(x) for x in w if x > 0], "Ước lượng thương từng lượt. Thử lại: %s × %d = %s." % (num(q), d, num(n)))


def u10():
    return U("nhan-voi-so-co-mot-chu-so-va-nhan-voi-10-100-1000", "S",
             "Nhân số có nhiều chữ số với số có một chữ số; nhân, chia nhẩm với 10, 100, 1000; giải bài toán.",
             "Nhân với số có một chữ số. Nhân, chia với 10, 100, 1000", "Nhân với số có một chữ số",
             "Phiếu bài tập Toán lớp 4: nhân số có nhiều chữ số với số có một chữ số, nhân chia nhẩm với 10, 100, 1000, bài toán. 100 câu có đáp án.",
             "Nhân với 10, 100, 1000: thêm 1, 2, 3 chữ số 0", "Chia cho 10, 100, 1000 (số tròn chục, trăm, nghìn): bỏ bớt chữ số 0.",
             ["Nhân với số có một chữ số: nhân lần lượt từ phải sang trái, nhớ sang hàng tiếp theo.",
              "Nhân với 10, 100, 1000: viết thêm 1, 2, 3 chữ số 0 vào bên phải.",
              "Chia số tròn chục, tròn trăm, tròn nghìn cho 10, 100, 1000: bỏ bớt 1, 2, 3 chữ số 0."],
             [("345 × 100 = ?", ["Viết thêm hai chữ số 0."], "34 500."),
              ("21 405 × 3 = ?", ["Nhân lần lượt từ phải sang trái."], "64 215.")],
             [("345 × 100 = 3450", "Nhân với 100 phải thêm hai chữ số 0: 34 500."),
              ("Quên số nhớ", "Mỗi lần được 10 trở lên phải nhớ sang hàng trên.")],
             [("Nhân với 20, 300 thế nào?", "Nhân với 2, 3 rồi viết thêm chữ số 0: 45 × 20 = 90 × 10 = 900."),
              ("Làm sao ước lượng tích?", "Làm tròn thừa số: 21 405 × 3 khoảng 21 000 × 3 = 63 000.")],
             [("Nhân, chia nhẩm với 10, 100, 1000", [(named(m_nhan10, "nhan10"), 20)]),
              ("Nhân với số có một chữ số", [(mul(10000, 99999, 2, 9, swap=False), 20)]),
              ("Luyện tập", [(mul(1000, 99999, 2, 9, swap=False), 10), (named(m_nhan10, "nhan10"), 10)]),
              ("Tính thuận tiện", [(named(m_thuan_tien, "thuan_tien"), 20)]),
              ("Bài toán", [(word_mul(1000, 50000, 2, 9), 20)])])


def u11():
    return U("nhan-voi-so-co-hai-chu-so", "S",
             "Nhân số có nhiều chữ số với số có hai chữ số; tích riêng; vận dụng tính chất phép nhân; giải bài toán.",
             "Nhân với số có hai chữ số", "Nhân với số có hai chữ số",
             "Phiếu bài tập Toán lớp 4: nhân với số có hai chữ số, tích riêng thứ nhất, thứ hai, đặt tính, bài toán. 100 câu có đáp án.",
             "Tích riêng thứ hai viết lùi sang trái một cột", "36 × 23 = 36 × 3 + 36 × 20 = 108 + 720 = 828.",
             ["Nhân với chữ số hàng đơn vị được tích riêng thứ nhất.",
              "Nhân với chữ số hàng chục được tích riêng thứ hai, viết lùi sang trái một cột.",
              "Cộng hai tích riêng."],
             [("36 × 23 = ?", ["36 × 3 = 108.", "36 × 2 = 72, viết lùi một cột (720).", "108 + 720 = 828."], "828."),
              ("Nhân nhẩm 45 × 11.", ["4 + 5 = 9, viết 9 vào giữa 4 và 5."], "495.")],
             [("Không viết lùi tích riêng thứ hai: 36 × 23 = 180", "Tích riêng thứ hai là 72 chục, phải viết lùi một cột."),
              ("Cộng tích riêng sai cột", "Thẳng hàng từ phải sang trái sau khi đã lùi.")],
             [("Vì sao phải viết lùi?", "Vì chữ số hàng chục có giá trị là chục, nên tích của nó là số chục."),
              ("Nhân với số có hai chữ số tận cùng là 0 thế nào?", "Nhân với chữ số hàng chục rồi viết thêm 0: 34 × 20 = 680.")],
             [("Đặt tính rồi tính", [(named(m_nhan2cs, "nhan2cs"), 20)]),
              ("Tính", [(mul(100, 999, 11, 99, swap=False), 20)]),
              ("Tính thuận tiện", [(named(m_thuan_tien, "thuan_tien"), 20)]),
              ("Luyện tập", [(mul(1000, 9999, 11, 99, swap=False), 20)]),
              ("Bài toán", [(word_mul(100, 2000, 11, 50), 20)])])


def u12():
    return U("chia-cho-so-co-mot-chu-so-va-hai-chu-so", "S",
             "Chia số có nhiều chữ số cho số có một chữ số, cho số có hai chữ số (chia hết và chia có dư); ước lượng thương; giải bài toán.",
             "Chia cho số có một chữ số, hai chữ số", "Chia cho số có hai chữ số",
             "Phiếu bài tập Toán lớp 4: chia cho số có một chữ số, chia cho số có hai chữ số, ước lượng thương, chia có dư, bài toán. 100 câu có đáp án.",
             "Ước lượng thương rồi nhân, trừ, hạ", "Ước lượng: 179 : 64 → 17 : 6 được 2.",
             ["Chia từ trái sang phải; lấy đủ chữ số để chia được.",
              "Ước lượng thương bằng cách làm tròn: 179 : 64 → 18 : 6 = 3, thử 3 × 64 = 192 &gt; 179 nên lấy 2.",
              "Số dư luôn bé hơn số chia."],
             [("672 : 21 = ?", ["67 : 21 được 3, dư 4.", "Hạ 2: 42 : 21 = 2."], "32."),
              ("9450 : 35 = ?", ["94 : 35 được 2, dư 24.", "Hạ 5: 245 : 35 = 7.", "Hạ 0: 0 : 35 = 0."], "270.")],
             [("Quên viết chữ số 0 cuối thương", "Hạ chữ số cuối mà không chia được vẫn phải viết 0: 270."),
              ("Số dư lớn hơn số chia", "Thương còn tăng được nữa; thử lại thương lớn hơn 1.")],
             [("Ước lượng thương có cách nào nhanh?", "Che bớt chữ số cuối của số bị chia và số chia: 4672 : 32 → 467 : 3."),
              ("Thử lại phép chia thế nào?", "Thương × số chia + số dư = số bị chia.")],
             [("Chia cho số có một chữ số", [(div(1000, 20000, 2, 9), 20)]),
              ("Chia cho số có hai chữ số", [(named(m_chia2cs, "chia2cs"), 20)]),
              ("Chia có dư", [(div_rem(100, 9999, 12, 99), 20)]),
              ("Tìm thành phần", [(find_factor(11, 999, 12, 60), 20)]),
              ("Bài toán", [(word_div(10, 999, 12, 50), 20)])])


# ------------------------------------------------------------ 15. Số trung bình cộng
def m_tbc():
    k = ri(2, 5)
    avg = ri(10, 200)
    xs = [avg + ri(-20, 20) for _ in range(k - 1)]
    last = avg * k - sum(xs)
    if last <= 0 or len(set(xs + [last])) < k:
        return None
    xs.append(last)
    return mcq("Tìm số trung bình cộng của các số: %s." % ", ".join(num(x) for x in xs), num(avg), [num(sum(xs)), num(avg + 1), num(sum(xs) // (k + 1)) if sum(xs) // (k + 1) != avg else num(avg - 1)],
               "(%s) : %d = %s : %d = %s." % (" + ".join(num(x) for x in xs), k, num(sum(xs)), k, num(avg)))


def m_tbc_bai():
    rows = [("Ba bạn cân nặng lần lượt {xs} kg. Hỏi trung bình mỗi bạn nặng bao nhiêu ki-lô-gam?", "kg", 3, (25, 40)),
            ("Một cửa hàng bán được trong {k} ngày lần lượt {xs} kg gạo. Hỏi trung bình mỗi ngày bán được bao nhiêu ki-lô-gam gạo?", "kg", 4, (40, 120)),
            ("Bốn lớp quyên góp lần lượt {xs} quyển sách. Hỏi trung bình mỗi lớp quyên góp bao nhiêu quyển sách?", "quyển sách", 4, (20, 60)),
            ("Nhiệt độ buổi trưa {k} ngày liền lần lượt là {xs} °C. Hỏi nhiệt độ trung bình là bao nhiêu?", "°C", 3, (26, 36))]
    t, u_, k, (lo, hi) = ch(rows)
    avg = ri(lo + 3, hi - 3)
    xs = [avg + ri(-3, 3) for _ in range(k - 1)]
    xs.append(avg * k - sum(xs))
    if not lo <= xs[-1] <= hi:
        return None
    return mcq(t.format(k=k, xs=", ".join(map(str, xs))), "%d %s" % (avg, u_), ["%d %s" % (x, u_) for x in (sum(xs), avg + 1, avg - 2)],
               "(%s) : %d = %d (%s)." % (" + ".join(map(str, xs)), k, avg, u_))


def m_tbc_nguoc():
    k = ri(2, 4)
    avg = ri(20, 90)
    xs = [avg + ri(-10, 10) for _ in range(k - 1)]
    last = avg * k - sum(xs)
    if last <= 0:
        return None
    return mcq("Trung bình cộng của %d số là %d. Biết %s số đầu là %s. Tìm số còn lại." % (k, avg, "các" if k > 2 else "", ", ".join(map(str, xs))),
               num(last), [num(x) for x in (avg, last + 1, avg * k)], "Tổng %d số: %d × %d = %d. Số còn lại: %d − %d = %d." % (k, avg, k, avg * k, avg * k, sum(xs), last))


def u13():
    return U("so-trung-binh-cong", "S",
             "Tìm số trung bình cộng của nhiều số; giải bài toán về số trung bình cộng.",
             "Số trung bình cộng", "Số trung bình cộng",
             "Phiếu bài tập Toán lớp 4: tìm số trung bình cộng của nhiều số, bài toán trung bình cộng, tìm số còn lại. 100 câu có đáp án.",
             "Trung bình cộng = tổng : số các số hạng", "Biết trung bình cộng: tổng = trung bình cộng × số các số.",
             ["Cộng tất cả các số lại.",
              "Chia tổng cho số các số hạng.",
              "Ngược lại, tổng = số trung bình cộng × số các số hạng."],
             [("Trung bình cộng của 36, 42, 57.", ["36 + 42 + 57 = 135.", "135 : 3 = 45."], "45."),
              ("TBC hai số là 30, một số là 25.", ["Tổng: 30 × 2 = 60.", "60 − 25 = 35."], "35.")],
             [("Chia cho số sai: có 4 số mà chia 3", "Đếm đúng số các số hạng."),
              ("Quên cộng hết các số", "Cộng đủ tất cả các số trước khi chia.")],
             [("Trung bình cộng dùng để làm gì?", "Để biết «trung bình mỗi phần» khi các phần không bằng nhau, ví dụ điểm trung bình, nhiệt độ trung bình."),
              ("Trung bình cộng có thể không phải số tự nhiên không?", "Có thể. Lớp 4 chủ yếu làm với các bài chia hết.")],
             [("Tìm trung bình cộng", [(named(m_tbc, "tbc"), 20)]),
              ("Luyện tập", [(named(m_tbc, "tbc"), 20)]),
              ("Tìm số còn lại", [(named(m_tbc_nguoc, "tbc_nguoc"), 20)]),
              ("Bài toán", [(named(m_tbc_bai, "tbc_bai"), 20)]),
              ("Luyện tập chung", [(named(m_tbc_bai, "tbc_bai"), 10), (named(m_tbc_nguoc, "tbc_nguoc"), 10)])])


# ------------------------------------------------------------ 16. Dãy số liệu, biểu đồ cột
def m_bieu_do_cot():
    names = R_sample(["4A", "4B", "4C", "4D", "4E"], 4)
    vs = [ri(2, 18) * 5 for _ in range(4)]
    if len(set(vs)) < 4:
        return None
    f = bieu_do_cot(list(zip(names, vs)), "Số cây", 10)
    k = ri(0, 3)
    pre = "Biểu đồ cho biết số cây mỗi lớp trồng được.%s" % f
    if k == 0:
        i = ri(0, 3)
        return mcq(pre + " Lớp %s trồng được bao nhiêu cây?" % names[i], "%d cây" % vs[i], ["%d cây" % x for x in vs if x != vs[i]], "Đọc đỉnh cột %s: %d." % (names[i], vs[i]))
    if k == 1:
        t = max(vs) if ri(0, 1) else min(vs)
        return mcq(pre + " Lớp nào trồng được %s cây nhất?" % ("nhiều" if t == max(vs) else "ít"), "Lớp " + names[vs.index(t)],
                   ["Lớp " + x for x in names if x != names[vs.index(t)]], "Cột %s nhất là của lớp %s." % ("cao" if t == max(vs) else "thấp", names[vs.index(t)]))
    if k == 2:
        return mcq(pre + " Trung bình mỗi lớp trồng được bao nhiêu cây?", "%s cây" % (num(sum(vs) // 4) if sum(vs) % 4 == 0 else "%s" % (str(sum(vs) / 4).replace(".", ","))),
                   ["%d cây" % sum(vs), "%d cây" % max(vs), "%d cây" % min(vs)], "(%s) : 4 = %s." % (" + ".join(map(str, vs)), str(sum(vs) / 4).replace(".", ",").replace(",0", ""))) if sum(vs) % 4 == 0 else None
    return mcq(pre + " Cả bốn lớp trồng được bao nhiêu cây?", "%d cây" % sum(vs), ["%d cây" % (sum(vs) + x) for x in (5, -5, 10)], "%s = %d." % (" + ".join(map(str, vs)), sum(vs)))


def m_day_so_lieu():
    xs = [ri(120, 160) for _ in range(5)]
    names = ["An", "Bình", "Chi", "Dũng", "Hà"]
    k = ri(0, 2)
    pre = "Chiều cao (cm) của 5 bạn An, Bình, Chi, Dũng, Hà lần lượt là: %s." % ", ".join(map(str, xs))
    if k == 0:
        i = ri(0, 4)
        return mcq(pre + " Bạn %s cao bao nhiêu?" % names[i], "%d cm" % xs[i], ["%d cm" % x for x in xs if x != xs[i]][:3] + ["%d cm" % (xs[i] + 1)], "Số thứ %d trong dãy là %d." % (i + 1, xs[i]))
    if k == 1:
        if len(set(xs)) < 5:
            return None
        t = max(xs)
        return mcq(pre + " Bạn nào cao nhất?", names[xs.index(t)], [n for n in names if n != names[xs.index(t)]][:3], "%d cm là lớn nhất." % t)
    return mcq(pre + " Bạn cao nhất hơn bạn thấp nhất bao nhiêu xăng-ti-mét?", "%d cm" % (max(xs) - min(xs)), ["%d cm" % x for x in (max(xs), max(xs) - min(xs) + 1, min(xs))],
               "%d − %d = %d." % (max(xs), min(xs), max(xs) - min(xs))) if max(xs) > min(xs) else None


def m_so_lan():
    n = ri(10, 30)
    k = ri(2, n - 2)
    return mcq("Tung đồng xu %d lần, có %d lần xuất hiện mặt sấp. Hỏi có bao nhiêu lần xuất hiện mặt ngửa?" % (n, k), "%d lần" % (n - k),
               ["%d lần" % x for x in (k, n, n - k + 1)] if n - k != k else ["%d lần" % x for x in (n, n - k + 1, n - k - 1)], "%d − %d = %d." % (n, k, n - k))


def u14():
    return U("day-so-lieu-bieu-do-cot", "T",
             "Đọc, mô tả dãy số liệu thống kê; đọc biểu đồ cột; tính toán từ số liệu; kiểm đếm số lần lặp lại của một khả năng.",
             "Dãy số liệu thống kê. Biểu đồ cột", "Dãy số liệu, biểu đồ cột",
             "Phiếu bài tập Toán lớp 4: dãy số liệu thống kê, đọc biểu đồ cột, so sánh số liệu, số lần xuất hiện của một sự kiện. 100 câu có đáp án.",
             "Đọc đỉnh cột trên trục số để biết số liệu", "Cột cao nhất ứng với số liệu lớn nhất.",
             ["Dãy số liệu: các số liệu xếp theo thứ tự; số thứ nhất ứng với đối tượng thứ nhất…",
              "Biểu đồ cột: mỗi cột ứng với một đối tượng; đọc đỉnh cột trên trục đứng.",
              "Từ số liệu có thể tính tổng, hiệu, trung bình cộng để trả lời câu hỏi."],
             [("Cột lớp 4A cao đến vạch 40.", ["Đọc trên trục đứng."], "4A trồng 40 cây."),
              ("Tung xúc xắc 20 lần, 4 lần ra mặt 6.", ["Số lần ra mặt khác 6: 20 − 4 = 16."], "16 lần.")],
             [("Đọc nhầm vạch chia trên trục", "Xem mỗi vạch chia ứng với bao nhiêu đơn vị trước khi đọc."),
              ("Nhầm thứ tự trong dãy số liệu", "Đối chiếu đúng tên với vị trí của số liệu.")],
             [("Biểu đồ cột khác biểu đồ tranh thế nào?", "Biểu đồ cột dùng cột cao thấp và trục số, đọc được số lớn; biểu đồ tranh dùng hình."),
              ("Số lần xuất hiện dùng để làm gì?", "Để làm quen với xác suất: ước đoán khả năng xảy ra của sự kiện.")],
             [("Đọc biểu đồ cột", [(named(m_bieu_do_cot, "bdc"), 20)]),
              ("So sánh trên biểu đồ", [(named(m_bieu_do_cot, "bdc"), 20)]),
              ("Dãy số liệu", [(named(m_day_so_lieu, "dsl"), 20)]),
              ("Số lần xuất hiện", [(named(m_so_lan, "so_lan"), 20)]),
              ("Luyện tập chung", [(named(m_bieu_do_cot, "bdc"), 10), (named(m_day_so_lieu, "dsl"), 10)])])


# ------------------------------------------------------------ 17-20. Phân số
def frac_rect(a, b):
    W = 240
    w = W / b
    s = "".join("<rect x='%.1f' y='10' width='%.1f' height='50' fill='%s' stroke='%s' stroke-width='2'/>" % (10 + i * w, w, FILL if i < a else "#ffffff", GREEN) for i in range(b))
    return pic(svg_wrap(W + 20, 70, s, "băng giấy"), "băng giấy chia %d phần, tô %d phần" % (b, a))


def m_ps_hinh():
    b = ri(2, 10)
    a = ri(1, b - 1)
    return mcq("Phân số chỉ phần đã tô màu là bao nhiêu?%s" % frac_rect(a, b), fr(a, b), [fr(b, a), fr(b - a, b) if b - a != a else fr(a, b + 1), fr(a, b - a) if b - a != a and b - a > 0 else fr(a + 1, b)],
               "Băng giấy chia %d phần bằng nhau, tô %d phần: %s." % (b, a, fr(a, b)))


def m_ps_doc():
    b = ri(2, 12)
    a = ri(1, 15)
    if a == b:
        return None
    k = ri(0, 2)
    if k == 0:
        return mcq("Phân số %s có tử số là bao nhiêu?" % fr(a, b), num(a), [num(b), num(a + b), num(a + 1)], "Tử số viết trên gạch ngang: %d." % a)
    if k == 1:
        return mcq("Phân số %s có mẫu số là bao nhiêu?" % fr(a, b), num(b), [num(a), num(a + b), num(b + 1)], "Mẫu số viết dưới gạch ngang: %d." % b)
    return mcq("Phân số %s so với 1 thế nào?" % fr(a, b), "Bé hơn 1" if a < b else "Lớn hơn 1", ["Lớn hơn 1" if a < b else "Bé hơn 1", "Bằng 1", "Bằng 0"],
               "Tử số %s mẫu số nên phân số %s 1." % ("bé hơn" if a < b else "lớn hơn", "bé hơn" if a < b else "lớn hơn"))


def m_rut_gon():
    b = ri(2, 12)
    a = ri(1, b - 1)
    g = Fr(a, b)
    a, b = g.numerator, g.denominator
    k = ri(2, 9)
    A_, B_ = a * k, b * k
    return mcq("Rút gọn phân số %s." % fr(A_, B_), fr(a, b), [fr(A_ // 2, B_ // 2) if A_ % 2 == 0 and B_ % 2 == 0 and (A_ // 2, B_ // 2) != (a, b) else fr(a + 1, b), fr(b, a), fr(A_ - B_ + B_, B_ - 1) if False else fr(a, b + 1)],
               "Chia cả tử số và mẫu số cho %d: %s = %s (phân số tối giản)." % (k, fr(A_, B_), fr(a, b)))


def m_ps_bang():
    b = ri(2, 9)
    a = ri(1, b - 1)
    k = ri(2, 6)
    if ri(0, 1):
        return mcq("Tìm số thích hợp: %s = <span class='fr'><span class='fn'>?</span><span class='fd'>%d</span></span>" % (fr(a, b), b * k), num(a * k),
                   [num(a + k), num(a * k + 1), num(b * k - a)], "Mẫu số nhân %d thì tử số cũng nhân %d: %d × %d = %d." % (k, k, a, k, a * k))
    cands = [(a + k, b + k), (a * k, b + k), (a + 1, b * k), (a * k + 1, b * k), (a * k, b * k + 1)]
    return mcq("Phân số nào bằng %s?" % fr(a, b), fr(a * k, b * k), [fr(x, y) for x, y in cands if Fr(x, y) != Fr(a, b)],
               "Nhân cả tử và mẫu với %d: %s = %s." % (k, fr(a, b), fr(a * k, b * k)))


def m_qd_ss():
    b1, b2 = ri(2, 9), ri(2, 9)
    if b1 == b2:
        return None
    a1, a2 = ri(1, b1 - 1), ri(1, b2 - 1)
    f1, f2 = Fr(a1, b1), Fr(a2, b2)
    if f1 == f2:
        return None
    sg = "&gt;" if f1 > f2 else "&lt;"
    right = "%s %s %s" % (fr(a1, b1), sg, fr(a2, b2))
    m = b1 * b2 // math.gcd(b1, b2)
    return mcq("So sánh hai phân số: %s và %s" % (fr(a1, b1), fr(a2, b2)), right,
               ["%s %s %s" % (fr(a1, b1), "&lt;" if sg == "&gt;" else "&gt;", fr(a2, b2)), "%s = %s" % (fr(a1, b1), fr(a2, b2)), "Không so sánh được"],
               "Quy đồng mẫu số %d: %s và %s." % (m, fr(a1 * m // b1, m), fr(a2 * m // b2, m)))


def m_qd():
    b1, b2 = ri(2, 9), ri(2, 9)
    if b1 == b2 or max(b1, b2) % min(b1, b2) != 0:
        return None
    a1, a2 = ri(1, b1 - 1), ri(1, b2 - 1)
    if math.gcd(a1, b1) > 1 or math.gcd(a2, b2) > 1:
        return None
    m = max(b1, b2)
    small_first = b1 < b2
    a_s, b_s = (a1, b1) if small_first else (a2, b2)
    a_b = a2 if small_first else a1
    k = m // b_s
    alts = [a_s * k]
    for x in (a_s, a_s + m - b_s, a_s * (k + 1), a_s * k + 1, a_s * k + 2, a_s * k - 1, a_s * k + 3):
        if x > 0 and x not in alts:
            alts.append(x)
    opts = []
    for x in alts:
        pair = (fr(x, m), fr(a_b, m)) if small_first else (fr(a_b, m), fr(x, m))
        opts.append("%s và %s" % pair)
    return mcq("Quy đồng mẫu số hai phân số %s và %s (lấy mẫu số chung là %d)." % (fr(a1, b1), fr(a2, b2), m), opts[0], opts[1:],
               "Nhân cả tử số và mẫu số của %s với %d: %s." % (fr(a_s, b_s), k, fr(a_s * k, m)))


def ps_op(op):
    def mk():
        if op in "+-":
            same = ri(0, 1)
            b1 = ri(2, 12)
            b2 = b1 if same else b1 * ri(2, 3)
            if b2 > 24:
                return None
            a1, a2 = ri(1, b1 - 1), ri(1, b2 - 1)
            if math.gcd(a1, b1) > 1 or math.gcd(a2, b2) > 1:
                return None
            f1, f2 = Fr(a1, b1), Fr(a2, b2)
            r = f1 + f2 if op == "+" else f1 - f2
            if r <= 0:
                return None
            wrong = Fr(a1 + a2, b1 + b2) if op == "+" else (Fr(abs(a1 - a2), abs(b1 - b2)) if b1 != b2 else Fr(a1 + a2, b1))
            return mcq("Tính: %s %s %s" % (fr(a1, b1), "+" if op == "+" else "−", fr(a2, b2)), fq(r), [fq(x) for x in (wrong, r + Fr(1, max(b1, b2)), abs(f1 - f2) if op == "+" else f1 + f2, r + Fr(2, max(b1, b2)), r * 2,
                                                                                   r - Fr(1, max(b1, b2)), r + Fr(3, max(b1, b2))) if x != r and x > 0],
                       ("Cùng mẫu số: %s tử số, giữ nguyên mẫu số." % ("cộng" if op == "+" else "trừ") if same else "Quy đồng mẫu số rồi %s." % ("cộng" if op == "+" else "trừ")) + " Kết quả (rút gọn): %s." % fq(r))
        a1, b1, a2, b2 = ri(1, 9), ri(2, 9), ri(1, 9), ri(2, 9)
        if a1 >= b1 or a2 >= b2 or math.gcd(a1, b1) > 1 or math.gcd(a2, b2) > 1:
            return None
        f1, f2 = Fr(a1, b1), Fr(a2, b2)
        if op == "×":
            r = f1 * f2
            return mcq("Tính: %s × %s" % (fr(a1, b1), fr(a2, b2)), fq(r), [fq(x) for x in (Fr(a1 * a2, b1 + b2), f1 / f2, Fr(a1 + a2, b1 * b2), f1 + f2, r * 2) if x != r],
                       "Nhân tử với tử, mẫu với mẫu: %s = %s." % (fr(a1 * a2, b1 * b2), fq(r)))
        r = f1 / f2
        return mcq("Tính: %s : %s" % (fr(a1, b1), fr(a2, b2)), fq(r), [fq(x) for x in (f1 * f2, Fr(a1 * b2, b1), f2 / f1, r * 2, r + 1) if x != r],
                   "Nhân với phân số đảo ngược: %s × %s = %s." % (fr(a1, b1), fr(b2, a2), fq(r)))
    return named(mk, "ps" + op)


def m_ps_cua_so():
    b = ri(2, 9)
    a = ri(1, b - 1)
    n = b * ri(2, 15)
    t = ch(["học sinh", "quả cam", "kg gạo", "m vải", "quyển sách"])
    return mcq("Tìm %s của %d %s." % (fr(a, b), n, t), "%d %s" % (n * a // b, t), ["%d %s" % (x, t) for x in (n // b, n * a, n - n * a // b) if x != n * a // b],
               "%d × %s = %d (%s)." % (n, fr(a, b), n * a // b, t))


def m_ps_bai():
    A = name()
    rows = [("Một tấm vải dài {n} m, đã may {f} tấm vải. Hỏi đã may bao nhiêu mét vải?", "m"),
            ("Lớp có {n} học sinh, {f} số học sinh thích bóng đá. Hỏi có bao nhiêu học sinh thích bóng đá?", "học sinh"),
            ("Vườn có {n} cây ăn quả, {f} số cây là cây cam. Hỏi vườn có bao nhiêu cây cam?", "cây cam")]
    t, u_ = ch(rows)
    b = ri(2, 6)
    a = ri(1, b - 1)
    if Fr(a, b).denominator != b:
        return None
    n = b * ri(3, 8)
    if u_ == "học sinh" and not 24 <= n <= 42:
        return None
    return mcq(t.format(n=n, f=fr(a, b)), "%d %s" % (n * a // b, u_), ["%d %s" % (x, u_) for x in (n // b, n - n * a // b, n * a) if x != n * a // b],
               "%d × %s = %d (%s)." % (n, fr(a, b), n * a // b, u_))


def u15():
    return U("phan-so-tinh-chat-co-ban-rut-gon", "S",
             "Nhận biết phân số, tử số, mẫu số; phân số và phép chia; tính chất cơ bản của phân số; rút gọn phân số.",
             "Phân số. Tính chất cơ bản, rút gọn phân số", "Phân số, rút gọn phân số",
             "Phiếu bài tập Toán lớp 4: phân số, tử số và mẫu số, phân số bằng nhau, tính chất cơ bản, rút gọn phân số. 100 câu có hình và đáp án.",
             "Nhân hoặc chia cả tử và mẫu cho cùng một số", "Rút gọn: chia cả tử và mẫu cho cùng một số lớn hơn 1 đến khi tối giản.",
             ["Phân số a/b: mẫu số b là số phần bằng nhau, tử số a là số phần được lấy.",
              "Nhân (hoặc chia) cả tử số và mẫu số với cùng một số khác 0, được phân số bằng phân số đã cho.",
              "Rút gọn đến khi tử số và mẫu số không cùng chia hết cho số nào lớn hơn 1."],
             [("Rút gọn 18/24.", ["Chia cả tử và mẫu cho 6."], "3/4."),
              ("2/3 = ?/12", ["3 × 4 = 12 nên 2 × 4 = 8."], "8/12.")],
             [("Chỉ chia tử số khi rút gọn", "Phải chia cả tử số và mẫu số cho cùng một số."),
              ("Cộng thêm cùng một số vào tử và mẫu", "Cộng thêm không giữ được giá trị; chỉ nhân hoặc chia.")],
             [("Phân số tối giản là gì?", "Là phân số mà tử số và mẫu số không cùng chia hết cho số nào lớn hơn 1, ví dụ 3/4."),
              ("Phân số có tử số lớn hơn mẫu số thì sao?", "Phân số đó lớn hơn 1, ví dụ 7/4.")],
             [("Phân số qua hình", [(named(m_ps_hinh, "ps_hinh"), 20)]),
              ("Tử số, mẫu số", [(named(m_ps_doc, "ps_doc"), 20)]),
              ("Phân số bằng nhau", [(named(m_ps_bang, "ps_bang"), 20)]),
              ("Rút gọn phân số", [(named(m_rut_gon, "rut_gon"), 20)]),
              ("Luyện tập chung", [(named(m_rut_gon, "rut_gon"), 10), (named(m_ps_bang, "ps_bang"), 10)])])


def u16():
    return U("quy-dong-mau-so-so-sanh-phan-so", "S",
             "Quy đồng mẫu số các phân số; so sánh hai phân số cùng mẫu số, khác mẫu số; sắp xếp phân số.",
             "Quy đồng mẫu số. So sánh phân số", "Quy đồng, so sánh phân số",
             "Phiếu bài tập Toán lớp 4: quy đồng mẫu số hai phân số, so sánh phân số cùng mẫu, khác mẫu, so sánh với 1. 100 câu có đáp án.",
             "Cùng mẫu: tử lớn hơn thì phân số lớn hơn", "Khác mẫu: quy đồng mẫu số rồi so sánh tử số.",
             ["Cùng mẫu số: phân số nào có tử số lớn hơn thì lớn hơn.",
              "Khác mẫu số: quy đồng mẫu số rồi so sánh.",
              "Cùng tử số: phân số nào có mẫu số bé hơn thì lớn hơn."],
             [("So sánh 3/4 và 5/8.", ["3/4 = 6/8.", "6/8 &gt; 5/8."], "3/4 &gt; 5/8."),
              ("So sánh 2/5 và 2/7.", ["Cùng tử số, mẫu 5 &lt; 7."], "2/5 &gt; 2/7.")],
             [("Cho 2/7 &gt; 2/5 vì 7 &gt; 5", "Cùng tử số thì mẫu bé hơn phân số lớn hơn: 2/5 &gt; 2/7."),
              ("Quy đồng chỉ nhân mẫu số", "Phải nhân cả tử số với cùng số đó.")],
             [("Chọn mẫu số chung thế nào?", "Nếu mẫu này chia hết cho mẫu kia thì lấy mẫu lớn làm mẫu chung; nếu không, lấy tích hai mẫu."),
              ("Có cách so sánh nhanh không?", "So sánh với 1 hoặc với 1/2: 3/7 &lt; 1/2 &lt; 5/8.")],
             [("Quy đồng mẫu số", [(named(m_qd, "qd"), 20)]),
              ("So sánh phân số", [(named(m_qd_ss, "qd_ss"), 20)]),
              ("Phân số bằng nhau", [(named(m_ps_bang, "ps_bang"), 20)]),
              ("Luyện tập", [(named(m_qd_ss, "qd_ss"), 10), (named(m_qd, "qd"), 10)]),
              ("Luyện tập chung", [(named(m_qd_ss, "qd_ss"), 10), (named(m_rut_gon, "rut_gon"), 10)])])


def u17():
    return U("phep-cong-phep-tru-phan-so", "S",
             "Cộng, trừ hai phân số cùng mẫu số và khác mẫu số (mẫu số này chia hết cho mẫu số kia); giải bài toán.",
             "Phép cộng, phép trừ phân số", "Cộng, trừ phân số",
             "Phiếu bài tập Toán lớp 4: cộng, trừ phân số cùng mẫu số, khác mẫu số, rút gọn kết quả, bài toán. 100 câu có đáp án.",
             "Quy đồng mẫu số rồi cộng (trừ) tử số", "Giữ nguyên mẫu số chung, không cộng mẫu số.",
             ["Cùng mẫu số: cộng (trừ) tử số, giữ nguyên mẫu số.",
              "Khác mẫu số: quy đồng mẫu số rồi làm như trên.",
              "Rút gọn kết quả nếu được."],
             [("2/9 + 4/9 = ?", ["2 + 4 = 6.", "6/9 = 2/3."], "2/3."),
              ("5/6 − 1/3 = ?", ["1/3 = 2/6.", "5/6 − 2/6 = 3/6 = 1/2."], "1/2.")],
             [("2/9 + 4/9 = 6/18", "Không cộng mẫu số: 6/9."),
              ("Trừ khác mẫu mà không quy đồng", "Phải quy đồng mẫu số trước.")],
             [("Kết quả cần rút gọn không?", "Nên rút gọn về phân số tối giản."),
              ("Cộng phân số với số tự nhiên thế nào?", "Viết số tự nhiên thành phân số có cùng mẫu: 2 + 1/3 = 6/3 + 1/3 = 7/3.")],
             [("Cộng phân số", [(ps_op("+"), 20)]),
              ("Trừ phân số", [(ps_op("-"), 20)]),
              ("Quy đồng rồi tính", [(ps_op("+"), 10), (ps_op("-"), 10)]),
              ("Luyện tập", [(ps_op("+"), 10), (ps_op("-"), 10)]),
              ("So sánh và tính", [(named(m_qd_ss, "qd_ss"), 10), (ps_op("+"), 10)])])


def u18():
    return U("phep-nhan-phep-chia-phan-so", "S",
             "Nhân, chia hai phân số; tìm phân số của một số; giải bài toán.",
             "Phép nhân, phép chia phân số. Tìm phân số của một số", "Nhân, chia phân số",
             "Phiếu bài tập Toán lớp 4: nhân phân số, chia phân số, phân số đảo ngược, tìm phân số của một số, bài toán. 100 câu có đáp án.",
             "Nhân: tử × tử, mẫu × mẫu", "Chia: nhân với phân số đảo ngược. Tìm 2/3 của 18: 18 × 2/3 = 12.",
             ["Nhân hai phân số: nhân tử số với tử số, mẫu số với mẫu số.",
              "Chia hai phân số: lấy phân số thứ nhất nhân với phân số thứ hai đảo ngược.",
              "Tìm a/b của một số: lấy số đó nhân với a/b."],
             [("2/3 × 4/5 = ?", ["2 × 4 = 8, 3 × 5 = 15."], "8/15."),
              ("3/4 : 2/5 = ?", ["3/4 × 5/2 = 15/8."], "15/8.")],
             [("Chia mà không đảo ngược phân số thứ hai", "Đảo ngược phân số thứ hai rồi nhân."),
              ("Nhân phân số mà lại quy đồng mẫu số", "Nhân phân số không cần quy đồng.")],
             [("Phân số đảo ngược là gì?", "Đổi chỗ tử số và mẫu số: đảo ngược của 2/5 là 5/2."),
              ("Tìm phân số của một số có giống tìm một phần mấy không?", "Giống, chỉ thêm bước nhân với tử số: 2/3 của 18 = 18 : 3 × 2 = 12.")],
             [("Nhân phân số", [(ps_op("×"), 20)]),
              ("Chia phân số", [(ps_op(":"), 20)]),
              ("Tìm phân số của một số", [(named(m_ps_cua_so, "ps_cua_so"), 20)]),
              ("Luyện tập", [(ps_op("×"), 10), (ps_op(":"), 10)]),
              ("Bài toán", [(named(m_ps_bai, "ps_bai"), 20)])])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14, u15, u16, u17, u18]
