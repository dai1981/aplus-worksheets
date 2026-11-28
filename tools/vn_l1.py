# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 1（SGK Toán 1 Kết nối tri thức với cuộc sống の順）。
100 まで、計算は 10 まで → 100 まで（繰り上がり・繰り下がりなし）。とても短い文、ほぼ全問に絵。
"""
import k_pics as P
from vn_common import (ri, ch, name, two_names, num, doc, cap, mcq, pic, tia_so, dong_ho, fig, svg_wrap, text,
                       line, INK, GREEN, RED, FILL)
from vn_p import (named, add, sub, missing_add, missing_sub, compare_expr, word_add, word_sub, which_op)

VAT = {"apple": ("quả", "táo"), "star": ("ngôi", "sao"), "ball": ("quả", "bóng"), "button": ("cái", "cúc áo"),
       "fish": ("con", "cá"), "flower": ("bông", "hoa"), "heart": ("trái", "tim"), "duck": ("con", "vịt"),
       "cup": ("cái", "cốc"), "bug": ("con", "bọ rùa")}
KINDS = list(VAT)
HINH = {"circle": "hình tròn", "triangle": "hình tam giác", "square": "hình vuông", "rectangle": "hình chữ nhật"}
MAU = {"red": "đỏ", "blue": "xanh", "yellow": "vàng", "green": "xanh lá"}


def v(kind):
    return "%s %s" % VAT[kind]


def U(slug, dom, std, title, short, meta, kb, ks, think, ex, mist, faq, sets):
    return dict(slug=slug, dom=dom, std=std, title=title, short=short, meta=meta, kb=kb, ks=ks,
                think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def hang(n, kind):
    return pic(P.row_svg(n, kind, 10 if n > 5 else 5), "%d %s xếp thành hàng" % (n, v(kind)))


def ns(x, lo=0, hi=100, ds=(1, -1, 2, -2)):
    return [num(x + d) for d in ds if lo <= x + d <= hi]


# ------------------------------------------------------------ 1. Các số từ 0 đến 10
def m_dem(lo, hi):
    def mk():
        n, k = ri(lo, hi), ch(KINDS)
        return mcq("Có bao nhiêu %s?%s" % (v(k), hang(n, k)), num(n), ns(n, 0, 20),
                   "Đếm lần lượt từng %s: có %d %s." % (VAT[k][0], n, v(k)))
    return named(mk, "dem")


def m_doc(lo, hi):
    def mk():
        n = ri(lo, hi)
        if ri(0, 1):
            return mcq("Số %s đọc là gì?" % num(n), doc(n), [doc(x) for x in (n + 1, n - 1, (n % 10) * 10 + n // 10, n + 2, n - 2, n + 10, n - 10) if 0 <= x <= max(100, hi) and x != n],
                       "Số %s đọc là «%s»." % (num(n), doc(n)))
        return mcq("Số «%s» viết là số nào?" % doc(n), num(n), ns(n, 0, max(100, hi), (1, -1, 10, -10, 2)),
                   "«%s» viết là %s." % (cap(doc(n)), num(n)))
    return named(mk, "doc")


def m_khung(lo, hi):
    def mk():
        n = ri(lo, hi)
        f = pic(P.tenframe_svg(n), "khung mười ô có %d chấm tròn" % n)
        if ri(0, 1) and n < 10:
            return mcq("Cần thêm mấy chấm tròn nữa để đủ 10?%s" % f, num(10 - n), ns(10 - n, 0, 10) + [num(n)],
                       "Có %d chấm, 10 − %d = %d." % (n, n, 10 - n))
        return mcq("Khung có bao nhiêu chấm tròn?%s" % f, num(n), ns(n, 0, 10) + [num(10 - n)],
                   "Một hàng có 5 ô. Đếm được %d chấm tròn." % n)
    return named(mk, "khung")


def m_lien(lo, hi):
    def mk():
        k = ri(0, 2)
        n = ri(lo, hi)
        if k == 0 and n < hi:
            return mcq("Số liền sau của số %s là số nào?" % num(n), num(n + 1), ns(n, lo, hi + 1, (-1, 2, 10, 0)) ,
                       "Số liền sau thì hơn 1: %s + 1 = %s." % (num(n), num(n + 1)))
        if k == 1 and n > lo:
            return mcq("Số liền trước của số %s là số nào?" % num(n), num(n - 1), ns(n, lo, hi, (1, -2, 0, -10)),
                       "Số liền trước thì kém 1: %s − 1 = %s." % (num(n), num(n - 1)))
        if k == 2 and lo < n < hi:
            return mcq("Số nào ở giữa số %s và số %s?" % (num(n - 1), num(n + 1)), num(n), ns(n, lo, hi, (2, -2, 3, 10)),
                       "Đếm: %s, %s, %s." % (num(n - 1), num(n), num(n + 1)))
        return None
    return named(mk, "lien")


def m_day(lo, hi, step=1):
    def mk():
        up = ri(0, 1)
        a = ri(lo, hi - 4 * step)
        seq = [a + i * step for i in range(5)]
        if not up:
            seq = seq[::-1]
        miss = ri(1, 4)
        shown = ", ".join("?" if i == miss else num(x) for i, x in enumerate(seq))
        x = seq[miss]
        return mcq("Số nào thay cho dấu ?: %s" % shown, num(x), ns(x, 0, 120, (1, -1, step + 1, 2 * step, -2 * step) if step > 1 else (1, -1, 2, -2)),
                   "Dãy số %s %d: %s." % ("tăng thêm" if up else "giảm đi", step, ", ".join(num(y) for y in seq)))
    return named(mk, "day")


def m_them1():
    A = name()
    k = ch(["apple", "ball", "flower", "star", "duck", "fish"])
    n = ri(1, 9)
    if ri(0, 1):
        return mcq("%s có %d %s. %s được thêm 1 %s nữa. Hỏi %s có mấy %s?" % (A, n, v(k), A, VAT[k][0], A, v(k)),
                   num(n + 1), ns(n + 1, 0, 10, (-1, 1, -2)), "Thêm 1 là số liền sau: %d + 1 = %d." % (n, n + 1))
    n += 1
    return mcq("%s có %d %s. %s cho bạn 1 %s. Hỏi %s còn mấy %s?" % (A, n, v(k), A, VAT[k][0], A, v(k)),
               num(n - 1), ns(n - 1, 0, 10, (1, 2, -1)), "Bớt 1 là số liền trước: %d − 1 = %d." % (n, n - 1))


def u1():
    return U("cac-so-tu-0-den-10", "S",
             "Đếm, đọc, viết được các số trong phạm vi 10; nhận biết số liền trước, liền sau và thứ tự các số từ 0 đến 10.",
             "Các số từ 0 đến 10: đếm, đọc và viết số", "Các số từ 0 đến 10",
             "Phiếu bài tập Toán lớp 1: đếm, đọc, viết các số từ 0 đến 10, số liền trước, số liền sau. 100 câu có hình và đáp án.",
             "Đếm từng cái một, số cuối là số lượng", "Số liền sau hơn 1, số liền trước kém 1.",
             ["Chỉ tay vào từng đồ vật và đếm: một, hai, ba… Số cuối cùng em đếm là số đồ vật.",
              "Không có đồ vật nào thì viết số 0.",
              "Đếm thêm 1 thì được số liền sau. Đếm bớt 1 thì được số liền trước."],
             [("Có bao nhiêu quả táo?" + hang(6, "apple"), ["Chỉ tay và đếm: 1, 2, 3, 4, 5, 6."], "6 quả táo."),
              ("Số liền sau của 7 là số nào?", ["Đếm: 7, 8."], "8.")],
             [("Đếm một đồ vật hai lần", "Chỉ tay vào từng cái, mỗi cái đếm một lần."),
              ("Viết số 6 thành số 9", "Số 6 có vòng tròn ở dưới, số 9 có vòng tròn ở trên."),
              ("Số liền trước của 5 là 6", "Liền trước là kém 1: số liền trước của 5 là 4.")],
             [("Số 0 có nghĩa là gì?", "Số 0 cho biết không có đồ vật nào, ví dụ đĩa không có quả táo nào."),
              ("Làm sao để đếm không bị sót?", "Chỉ tay vào từng đồ vật, đếm từ trái sang phải, mỗi đồ vật chỉ đếm một lần.")],
             [("Đếm đồ vật", [(m_dem(1, 10), 20)]),
              ("Đọc và viết số", [(m_doc(0, 10), 14), (m_dem(1, 10), 6)]),
              ("Khung mười ô", [(m_khung(0, 10), 16), (m_dem(1, 10), 4)]),
              ("Số liền trước, số liền sau", [(m_lien(0, 10), 14), (m_day(0, 10), 6)]),
              ("Bài toán", [(m_them1, 14), (m_day(0, 10), 6)])])


# ------------------------------------------------------------ 2. Nhiều hơn, ít hơn, bằng nhau
def two_rows(a, ka, b, kb):
    W = 40 + max(a, b) * 34
    s = [text(14, 36, "A", 18, col=GREEN), text(14, 92, "B", 18, col=GREEN)]
    for i in range(a):
        s.append(P.obj(ka, 44 + i * 34, 30, 13))
    for i in range(b):
        s.append(P.obj(kb, 44 + i * 34, 86, 13))
    return pic(svg_wrap(W, 116, "".join(s), "hai hàng"), "hàng A có %d %s, hàng B có %d %s" % (a, v(ka), b, v(kb)))


def m_sosanh_hinh():
    a, b = ri(1, 9), ri(1, 9)
    ka, kb = ch(KINDS), ch(KINDS)
    if ka == kb or (a == b and ri(0, 2)):
        return None
    na, nb = VAT[ka][1], VAT[kb][1]
    st = {"gt": "Số %s nhiều hơn số %s." % (na, nb), "lt": "Số %s ít hơn số %s." % (na, nb),
          "eq": "Số %s bằng số %s." % (na, nb), "rev": "Số %s nhiều hơn số %s." % (nb, na)}
    right = "gt" if a > b else "lt" if a < b else "eq"
    w = [st[x] for x in ("gt", "lt", "eq") if x != right] + [st["rev"] if right != "lt" else "Số %s ít hơn số %s." % (nb, na)]
    return mcq("Nối mỗi %s với một %s. Câu nào đúng?%s" % (v(ka), v(kb), two_rows(a, ka, b, kb)), st[right], w,
               "Hàng A có %d, hàng B có %d. %s" % (a, b, st[right]))


def m_nhom_nhat():
    k = ch(KINDS)
    ns_ = R_sample(range(1, 10), 4)
    most = ri(0, 1)
    tgt = max(ns_) if most else min(ns_)
    ans = "ABCD"[ns_.index(tgt)]
    f = pic(P.lettered_groups_svg([(n, k) for n in ns_], 5), "bốn nhóm %s A, B, C, D" % v(k))
    return mcq("Nhóm nào có %s %s nhất?%s" % ("nhiều" if most else "ít", v(k), f), "Nhóm " + ans,
               ["Nhóm " + x for x in "ABCD" if x != ans],
               "Đếm: %s. Nhóm %s có %d %s, %s nhất." % (", ".join("%s có %d" % (x, n) for x, n in zip("ABCD", ns_)), ans, tgt, v(k), "nhiều" if most else "ít"))


def R_sample(xs, k):
    import vn_common as C
    return C.R.sample(list(xs), k)


def m_hon_bao_nhieu():
    a, b = ri(1, 9), ri(1, 9)
    ka, kb = ch(KINDS), ch(KINDS)
    if ka == kb or a == b:
        return None
    big, small = max(a, b), min(a, b)
    kbig = ka if a > b else kb
    ksm = kb if a > b else ka
    return mcq("Số %s nhiều hơn số %s mấy?%s" % (VAT[kbig][1], VAT[ksm][1], two_rows(a, ka, b, kb)), num(big - small),
               ns(big - small, 0, 10) + [num(big), num(a + b)],
               "Nối từng cặp, còn thừa %d %s: %d − %d = %d." % (big - small, v(kbig), big, small, big - small))


def m_cho_dung():
    A, B = two_names()
    a, b = ri(1, 9), ri(1, 9)
    k = ch(["apple", "ball", "flower", "star", "fish"])
    if a == b and ri(0, 1):
        return None
    right = ("%s có nhiều %s hơn." % (A, VAT[k][1]) if a > b else "%s có nhiều %s hơn." % (B, VAT[k][1]) if b > a
             else "Hai bạn có số %s bằng nhau." % VAT[k][1])
    w = ["%s có nhiều %s hơn." % (A, VAT[k][1]), "%s có nhiều %s hơn." % (B, VAT[k][1]), "Hai bạn có số %s bằng nhau." % VAT[k][1],
         "%s có ít %s hơn." % (A if a > b else B, VAT[k][1])]
    return mcq("%s có %d %s, %s có %d %s. Câu nào đúng?" % (A, a, v(k), B, b, v(k)), right, [x for x in w if x != right],
               "%d và %d: %s" % (a, b, right))


def u2():
    return U("nhieu-hon-it-hon-bang-nhau", "S",
             "So sánh số lượng hai nhóm đồ vật bằng cách ghép đôi: nhiều hơn, ít hơn, bằng nhau.",
             "Nhiều hơn, ít hơn, bằng nhau", "Nhiều hơn, ít hơn, bằng nhau",
             "Phiếu bài tập Toán lớp 1: so sánh số lượng hai nhóm đồ vật, nhiều hơn, ít hơn, bằng nhau. 100 câu có hình và đáp án.",
             "Ghép đôi từng cái: nhóm thừa ra là nhiều hơn", "Nếu ghép vừa đủ, không thừa cái nào thì hai nhóm bằng nhau.",
             ["Nối mỗi đồ vật ở nhóm này với một đồ vật ở nhóm kia.",
              "Nhóm còn thừa đồ vật là nhóm nhiều hơn. Nhóm kia là nhóm ít hơn.",
              "Nối vừa hết, không thừa cái nào: hai nhóm bằng nhau."],
             [("Có 5 quả táo và 3 con cá. Số nào nhiều hơn?", ["Nối 3 quả táo với 3 con cá.", "Còn thừa 2 quả táo."], "Số táo nhiều hơn số cá."),
              ("Có 4 cái cốc và 4 bông hoa.", ["Nối 4 cốc với 4 hoa, không thừa."], "Số cốc bằng số hoa.")],
             [("Nhìn hàng dài hơn thì cho là nhiều hơn", "Phải nối từng cặp hoặc đếm, không nhìn độ dài của hàng."),
              ("Nói «ít hơn» khi nhóm còn thừa", "Nhóm còn thừa là nhóm nhiều hơn.")],
             [("Vì sao phải ghép đôi?", "Ghép đôi giúp em so sánh hai nhóm mà không cần biết đếm số lớn."),
              ("Hai hàng dài bằng nhau có chắc là bằng nhau không?", "Không chắc. Đồ vật có thể to nhỏ khác nhau, hãy nối từng cặp hoặc đếm.")],
             [("Ghép đôi và so sánh", [(m_sosanh_hinh, 20)]),
              ("Nhóm nào nhiều nhất, ít nhất?", [(m_nhom_nhat, 20)]),
              ("Nhiều hơn mấy?", [(m_hon_bao_nhieu, 20)]),
              ("So sánh và đếm", [(m_sosanh_hinh, 8), (m_hon_bao_nhieu, 6), (m_nhom_nhat, 6)]),
              ("Bài toán", [(m_cho_dung, 20)])])


# ------------------------------------------------------------ 3. So sánh số
def m_dau(lo, hi):
    def mk():
        a, b = ri(lo, hi), ri(lo, hi)
        if a == b and ri(0, 2):
            return None
        sg = "&gt;" if a > b else "&lt;" if a < b else "="
        opts = ["%s %s %s" % (num(a), s, num(b)) for s in ("&gt;", "&lt;", "=")]
        right = "%s %s %s" % (num(a), sg, num(b))
        w = [o for o in opts if o != right] + ["%s %s %s" % (num(b), sg, num(a)) if sg != "=" else "%s &lt; %s" % (num(b), num(a))]
        return mcq("Chọn dấu đúng: %s … %s" % (num(a), num(b)), right, w,
                   "%s %s %s (%s)." % (num(a), sg, num(b), "lớn hơn" if a > b else "bé hơn" if a < b else "bằng"))
    return named(mk, "dau")


def m_lon_nhat(lo, hi, k=4):
    def mk():
        xs = R_sample(range(lo, hi + 1), k)
        big = ri(0, 1)
        t = max(xs) if big else min(xs)
        return mcq("Số nào %s nhất: %s?" % ("lớn" if big else "bé", ", ".join(num(x) for x in xs)), num(t),
                   [num(x) for x in xs if x != t],
                   "So sánh các số: %s là số %s nhất." % (num(t), "lớn" if big else "bé"))
    return named(mk, "lon_nhat")


def m_xep(lo, hi):
    def mk():
        xs = R_sample(range(lo, hi + 1), 4)
        up = ri(0, 1)
        r = sorted(xs, reverse=not up)
        J = lambda ys: ", ".join(num(y) for y in ys)
        cands = [J(xs), J(sorted(xs, reverse=up)), J([r[1], r[0], r[2], r[3]]), J([r[0], r[2], r[1], r[3]])]
        return mcq("Xếp các số %s theo thứ tự %s." % (J(xs), "từ bé đến lớn" if up else "từ lớn đến bé"), J(r), cands,
                   "Thứ tự %s: %s." % ("từ bé đến lớn" if up else "từ lớn đến bé", J(r)))
    return named(mk, "xep")


def m_dem_sosanh():
    a, b = ri(1, 10), ri(1, 10)
    ka, kb = ch(KINDS), ch(KINDS)
    if ka == kb or a == b:
        return None
    sg = "&gt;" if a > b else "&lt;"
    right = "%d %s %d" % (a, sg, b)
    return mcq("Đếm rồi so sánh số %s (A) với số %s (B).%s" % (VAT[ka][1], VAT[kb][1], two_rows(a, ka, b, kb)), right,
               ["%d %s %d" % (a, "&lt;" if a > b else "&gt;", b), "%d = %d" % (a, b), "%d %s %d" % (b, sg, a)],
               "A có %d, B có %d nên %s." % (a, b, right))


def m_lon_hon_k(lo, hi):
    def mk():
        k = ri(lo + 1, hi - 2)
        big = ri(0, 1)
        xs = R_sample([x for x in range(lo, hi + 1) if x != k], 4)
        good = [x for x in xs if (x > k if big else x < k)]
        if len(good) != 1:
            return None
        return mcq("Số nào %s %s?" % ("lớn hơn" if big else "bé hơn", num(k)) + " Chọn trong các số %s." % ", ".join(num(x) for x in xs),
                   num(good[0]), [num(x) for x in xs if x != good[0]],
                   "%s %s %s." % (num(good[0]), "&gt;" if big else "&lt;", num(k)))
    return named(mk, "lon_hon_k")


def u3():
    return U("so-sanh-so", "S",
             "So sánh các số trong phạm vi 10; sử dụng các dấu >, <, =; sắp xếp các số theo thứ tự.",
             "So sánh số trong phạm vi 10: dấu >, <, =", "So sánh số",
             "Phiếu bài tập Toán lớp 1: so sánh số trong phạm vi 10, dấu lớn hơn, bé hơn, bằng, số lớn nhất, bé nhất. 100 câu có đáp án.",
             "Đầu nhọn của dấu chỉ vào số bé", "5 > 3 đọc là năm lớn hơn ba; 3 < 5 đọc là ba bé hơn năm.",
             ["Đếm hoặc nhìn tia số: số đứng sau thì lớn hơn.",
              "Dấu &gt; và &lt; giống cái miệng mở về phía số lớn. Đầu nhọn chỉ vào số bé.",
              "Hai số bằng nhau thì dùng dấu =."],
             [("Chọn dấu: 7 … 4", ["7 đứng sau 4 khi đếm.", "7 lớn hơn 4."], "7 &gt; 4."),
              ("Số nào bé nhất: 6, 2, 9, 5?", ["2 đứng trước các số khác."], "2.")],
             [("Viết 3 &gt; 5", "Đầu nhọn chỉ vào số bé: 3 &lt; 5."),
              ("Nghĩ rằng số viết sau là số lớn hơn", "Hãy so sánh chính các số, không nhìn vị trí viết.")],
             [("Làm sao nhớ dấu > và <?", "Đầu nhọn của dấu luôn chỉ vào số bé hơn, phía mở rộng hướng về số lớn hơn."),
              ("Tia số giúp gì khi so sánh?", "Trên tia số, số ở bên phải lớn hơn số ở bên trái.")],
             [("Đếm và so sánh", [(m_dem_sosanh, 20)]),
              ("Dấu &gt;, &lt;, =", [(m_dau(0, 10), 20)]),
              ("Số lớn nhất, số bé nhất", [(m_lon_nhat(0, 10), 20)]),
              ("Sắp xếp các số", [(m_xep(0, 10), 14), (m_lon_hon_k(0, 10), 6)]),
              ("Bài toán", [(m_cho_dung, 12), (m_lon_hon_k(0, 10), 8)])])


# ------------------------------------------------------------ 4. Mấy và mấy
def m_tach(lo, hi):
    def mk():
        w = ri(max(2, lo), hi)
        a = ri(1, w - 1)
        b = w - a
        f = pic(P.bond_svg(w, a, None), "sơ đồ tách số: %d gồm %d và mấy" % (w, a))
        return mcq("%d gồm %d và mấy?%s" % (w, a, f), num(b), ns(b, 0, 10) + [num(w)],
                   "%d gồm %d và %d." % (w, a, b))
    return named(mk, "tach")


def m_gop(lo, hi):
    def mk():
        a, b = ri(1, hi - 1), ri(1, hi - 1)
        if a + b > hi or a + b < lo:
            return None
        ka, kb = ch(KINDS), ch(KINDS)
        f = pic(P.two_groups_svg(a, ka, b, kb, "và"), "%d %s và %d %s" % (a, v(ka), b, v(kb)))
        return mcq("Có tất cả bao nhiêu đồ vật?%s" % f, num(a + b), ns(a + b, 0, 10),
                   "%d và %d là %d." % (a, b, a + b))
    return named(mk, "gop")


def m_cach_tach(lo, hi):
    def mk():
        w = ri(max(3, lo), hi)
        b = ri(1, w - 1)
        return mcq("Điền số còn thiếu: %d gồm ? và %d." % (w, b), num(w - b), ns(w - b, 0, 10) + [num(w + b)],
                   "%d + %d = %d nên %d gồm %d và %d." % (w - b, b, w, w, w - b, b))
    return named(mk, "cach_tach")


def m_tach_ke():
    w = ri(3, 10)
    a = ri(1, w - 1)
    A = name()
    k = ch(["apple", "ball", "flower", "star"])
    return mcq("%s có %d %s, cất vào hai hộp. Hộp thứ nhất có %d %s. Hỏi hộp thứ hai có mấy %s?" % (A, w, v(k), a, VAT[k][0], VAT[k][0]),
               num(w - a), ns(w - a, 0, 10) + [num(w)], "%d gồm %d và %d." % (w, a, w - a))


def u4():
    return U("may-va-may", "S",
             "Nhận biết cấu tạo của các số trong phạm vi 10: tách một số thành hai phần, gộp hai phần thành một số.",
             "Mấy và mấy: tách và gộp số trong phạm vi 10", "Mấy và mấy",
             "Phiếu bài tập Toán lớp 1: tách và gộp số trong phạm vi 10, số 6 gồm 2 và mấy. 100 câu có hình và đáp án.",
             "Tách một số thành hai phần, gộp lại vẫn đủ", "7 gồm 3 và 4, gộp 3 và 4 được 7.",
             ["Một nhóm đồ vật có thể chia thành hai phần.",
              "Gộp hai phần lại, em được đúng số ban đầu.",
              "Muốn biết phần còn lại, đếm thêm từ phần đã biết đến số ban đầu."],
             [("6 gồm 2 và mấy?", ["Đếm thêm từ 2: 3, 4, 5, 6 là 4 bước."], "6 gồm 2 và 4."),
              ("Gộp 5 và 3 được mấy?", ["Đếm thêm từ 5: 6, 7, 8."], "8.")],
             [("6 gồm 2 và 6", "Phần còn lại phải nhỏ hơn 6: 6 gồm 2 và 4."),
              ("Quên một cách tách", "Có nhiều cách: 5 gồm 1 và 4, 2 và 3, 3 và 2, 4 và 1.")],
             [("Một số có thể tách theo mấy cách?", "Số 5 có 4 cách tách thành hai phần đều có đồ vật: 1 và 4, 2 và 3, 3 và 2, 4 và 1."),
              ("Mấy và mấy giúp gì khi học cộng trừ?", "Biết 7 gồm 3 và 4 thì em biết ngay 3 + 4 = 7 và 7 − 3 = 4.")],
             [("Gộp hai nhóm", [(m_gop(2, 10), 20)]),
              ("Tách số", [(m_tach(2, 10), 20)]),
              ("Số gồm mấy và mấy?", [(m_cach_tach(3, 10), 20)]),
              ("Tách và gộp", [(m_tach(2, 10), 8), (m_gop(2, 10), 6), (m_cach_tach(3, 10), 6)]),
              ("Bài toán", [(m_tach_ke, 20)])])


# ------------------------------------------------------------ 5. Hình phẳng
def m_hinh_gi():
    k = ch(list(HINH))
    c = ch(list(MAU))
    rot = ch([0, 0, 15, 30]) if k != "circle" else 0
    f = pic(P.one_shape_svg(k, c, 40, rot), "một hình màu %s" % MAU[c])
    return mcq("Đây là hình gì?%s" % f,
               cap(HINH[k]), [cap(x) for x in HINH.values() if x != HINH[k]],
               {"circle": "Hình tròn không có cạnh, không có góc.", "triangle": "Hình tam giác có 3 cạnh.",
                "square": "Hình vuông có 4 cạnh bằng nhau.", "rectangle": "Hình chữ nhật có 4 cạnh, hai cạnh dài, hai cạnh ngắn."}[k])


def m_dem_hinh():
    k = ch(list(HINH))
    items = []
    n = ri(1, 5)
    others = [x for x in HINH if x != k and not (k == "square" and x == "rectangle") and not (k == "rectangle" and x == "square")]
    for _ in range(n):
        items.append((k, ch(list(MAU))))
    for _ in range(ri(3, 7)):
        items.append((ch(others), ch(list(MAU))))
    import vn_common as C
    sd = C.R.randint(1, 99999)
    f = pic(P.shapes_mix_svg(items, sd), "nhiều hình phẳng")
    return mcq("Có bao nhiêu %s?%s" % (HINH[k], f), num(n), ns(n, 0, 12) + [num(len(items))],
               "Đếm các %s: có %d hình." % (HINH[k], n))


def m_chon_hinh():
    ks = R_sample(list(HINH), 4)
    t = ch(ks)
    items = [("flat", k, ch(list(MAU)), 0) for k in ks]
    f = pic(P.lettered_mix_svg(items, 26), "bốn hình A, B, C, D")
    ans = "ABCD"[ks.index(t)]
    return mcq("Hình nào là %s?%s" % (HINH[t], f), "Hình " + ans, ["Hình " + x for x in "ABCD" if x != ans],
               "Hình %s là %s." % (ans, HINH[t]))


CANH = [("Hình nào có 3 cạnh?", "Hình tam giác", "Hình tam giác có 3 cạnh và 3 góc."),
        ("Hình nào không có cạnh, không có góc?", "Hình tròn", "Hình tròn chỉ có một đường cong."),
        ("Hình nào có 4 cạnh bằng nhau?", "Hình vuông", "Hình vuông có 4 cạnh bằng nhau."),
        ("Hình nào có 4 cạnh, hai cạnh dài và hai cạnh ngắn?", "Hình chữ nhật", "Hình chữ nhật có hai cạnh dài bằng nhau và hai cạnh ngắn bằng nhau."),
        ("Mặt đồng hồ treo tường thường có dạng hình gì?", "Hình tròn", "Mặt đồng hồ tròn."),
        ("Viên gạch hoa vuông lát nền có dạng hình gì?", "Hình vuông", "Viên gạch vuông có 4 cạnh bằng nhau."),
        ("Quyển vở có dạng hình gì?", "Hình chữ nhật", "Quyển vở có hai cạnh dài, hai cạnh ngắn."),
        ("Lá cờ đuôi nheo hình ba góc có dạng hình gì?", "Hình tam giác", "Cờ đuôi nheo có 3 cạnh."),
        ("Bánh xe đạp có dạng hình gì?", "Hình tròn", "Bánh xe tròn để lăn được."),
        ("Bảng lớp học thường có dạng hình gì?", "Hình chữ nhật", "Bảng dài hơn rộng, có 4 góc vuông."),
        ("Miếng bánh chưng có dạng hình gì?", "Hình vuông", "Bánh chưng vuông, các cạnh bằng nhau."),
        ("Biển báo «Nguy hiểm» trên đường có dạng hình gì?", "Hình tam giác", "Biển báo nguy hiểm có 3 cạnh."),
        ("Đồng xu có dạng hình gì?", "Hình tròn", "Đồng xu tròn."),
        ("Phong bì thư có dạng hình gì?", "Hình chữ nhật", "Phong bì có hai cạnh dài, hai cạnh ngắn."),
        ("Ô cửa sổ có 4 cạnh dài bằng nhau có dạng hình gì?", "Hình vuông", "4 cạnh bằng nhau là hình vuông."),
        ("Hình nào có 3 góc?", "Hình tam giác", "Tam giác nghĩa là ba góc."),
        ("Cái đĩa ăn cơm có dạng hình gì?", "Hình tròn", "Cái đĩa tròn."),
        ("Cửa ra vào thường có dạng hình gì?", "Hình chữ nhật", "Cửa cao hơn rộng, có 4 góc vuông."),
        ("Miếng bánh mì sandwich cắt chéo làm đôi có dạng hình gì?", "Hình tam giác", "Cắt chéo hình vuông được hai hình tam giác."),
        ("Ô bàn cờ vua có dạng hình gì?", "Hình vuông", "Mỗi ô bàn cờ có 4 cạnh bằng nhau."),
        ("Hình tam giác có mấy cạnh?", "3 cạnh", "Hình tam giác có 3 cạnh."),
        ("Hình vuông có mấy cạnh?", "4 cạnh", "Hình vuông có 4 cạnh."),
        ("Hình chữ nhật có mấy góc?", "4 góc", "Hình chữ nhật có 4 góc."),
        ("Hình tròn có mấy cạnh?", "0 cạnh", "Hình tròn không có cạnh nào.")]


def bank(rows, pool):
    it = iter(R_sample(rows, len(rows)))
    state = {"it": it}

    def mk():
        try:
            q, a, e = next(state["it"])
        except StopIteration:
            return None
        return mcq(q, a, [x for x in pool if x != a], e)
    return mk


def u5():
    pool = ["Hình tròn", "Hình tam giác", "Hình vuông", "Hình chữ nhật"]
    pool2 = ["0 cạnh", "3 cạnh", "4 cạnh", "4 góc", "3 góc", "5 cạnh"]

    def mk_canh():
        return None
    rows1 = [r for r in CANH if r[1] in pool]
    rows2 = [r for r in CANH if r[1] not in pool]
    b1 = named(bank(rows1, pool), "canh")
    b2 = named(bank(rows2, pool2), "canh2")
    return U("hinh-phang", "H",
             "Nhận dạng hình vuông, hình tròn, hình tam giác, hình chữ nhật qua đồ vật thật và hình vẽ; đếm hình.",
             "Hình vuông, hình tròn, hình tam giác, hình chữ nhật", "Hình phẳng",
             "Phiếu bài tập Toán lớp 1: nhận dạng hình vuông, hình tròn, hình tam giác, hình chữ nhật, đếm hình. 100 câu có hình và đáp án.",
             "Đếm cạnh để biết tên hình", "Tròn: không có cạnh. Tam giác: 3 cạnh. Vuông, chữ nhật: 4 cạnh.",
             ["Hình tròn không có cạnh. Hình tam giác có 3 cạnh.",
              "Hình vuông có 4 cạnh dài bằng nhau.",
              "Hình chữ nhật có 4 cạnh: hai cạnh dài bằng nhau, hai cạnh ngắn bằng nhau.",
              "Hình xoay nghiêng vẫn giữ tên cũ."],
             [("Viên gạch có 4 cạnh dài bằng nhau là hình gì?", ["Đếm cạnh: 4 cạnh.", "Các cạnh dài bằng nhau."], "Hình vuông."),
              ("Lá cờ có 3 cạnh là hình gì?", ["3 cạnh là hình tam giác."], "Hình tam giác.")],
             [("Hình vuông xoay nghiêng thì gọi là hình khác", "Xoay hình không làm đổi tên hình."),
              ("Gọi mọi hình 4 cạnh là hình vuông", "Chỉ khi 4 cạnh dài bằng nhau mới là hình vuông.")],
             [("Hình vuông có phải là hình chữ nhật không?", "Ở lớp 1, em gọi hình có 4 cạnh bằng nhau là hình vuông, hình có hai cạnh dài, hai cạnh ngắn là hình chữ nhật."),
              ("Làm sao để nhớ tên các hình?", "Tìm đồ vật quanh em: đồng hồ tròn, vở hình chữ nhật, gạch hoa hình vuông.")],
             [("Đây là hình gì?", [(named(m_hinh_gi, "hinh_gi"), 20)]),
              ("Chọn đúng hình", [(named(m_chon_hinh, "chon_hinh"), 20)]),
              ("Đếm hình", [(named(m_dem_hinh, "dem_hinh"), 20)]),
              ("Cạnh và góc", [(b2, 4), (b1, 8), (named(m_hinh_gi, "hinh_gi"), 8)]),
              ("Hình quanh em", [(b1, 12), (named(m_dem_hinh, "dem_hinh"), 8)])])


# ------------------------------------------------------------ 6-8. Cộng, trừ trong phạm vi 10
def m_cong_hinh(hi):
    def mk():
        a, b = ri(1, hi - 1), ri(1, hi - 1)
        if a + b > hi:
            return None
        k = ch(KINDS)
        f = pic(P.two_groups_svg(a, k, b, k, "+"), "%d %s thêm %d %s" % (a, v(k), b, v(k)))
        return mcq("Viết phép tính thích hợp với hình: %d + %d = ?%s" % (a, b, f), num(a + b), ns(a + b, 0, 20) + [num(abs(a - b))],
                   "Có %d %s, thêm %d: %d + %d = %d." % (a, v(k), b, a, b, a + b))
    return named(mk, "cong_hinh")


def m_tru_hinh(hi):
    def mk():
        a = ri(2, hi)
        b = ri(1, a - 1)
        k = ch(KINDS)
        f = pic(P.crossed_row_svg(a, k, b, 5), "%d %s, gạch đi %d" % (a, v(k), b))
        return mcq("Có %d %s, gạch đi %d. Còn lại mấy?%s" % (a, v(k), b, f), num(a - b), ns(a - b, 0, 20) + [num(a + b)],
                   "%d − %d = %d." % (a, b, a - b))
    return named(mk, "tru_hinh")


def m_xuc_xac():
    a, b = ri(1, 6), ri(1, 6)
    if a + b > 10:
        return None
    f = pic(P.dice_svg([a, b]), "hai con xúc xắc: %d chấm và %d chấm" % (a, b))
    return mcq("Hai con xúc xắc có tất cả bao nhiêu chấm?%s" % f, num(a + b), ns(a + b, 0, 12),
               "%d + %d = %d." % (a, b, a + b))


def m_tinh_chat():
    a, b = ri(1, 9), ri(1, 9)
    if a + b > 10 or a == b:
        return None
    right = "%d + %d" % (b, a)
    return mcq("Biết %d + %d = %d. Phép tính nào cũng bằng %d?" % (a, b, a + b, a + b), right,
               ["%d − %d" % (max(a, b), min(a, b)), "%d + %d" % (b, a + 1), "%d + %d" % (a, a)],
               "Đổi chỗ hai số trong phép cộng, kết quả không đổi: %d + %d = %d + %d." % (a, b, b, a))


def m_cong0():
    a = ri(0, 10)
    if ri(0, 1):
        return mcq("Tính: %d + 0 = ?" % a, num(a), ns(a, 0, 11) + ["0"] if a else ["1", "2", "10"],
                   "Một số cộng với 0 bằng chính số đó.")
    return mcq("Tính: %d − 0 = ?" % a, num(a), ns(a, 0, 11) + ["0"] if a else ["1", "2", "10"],
               "Một số trừ đi 0 bằng chính số đó.")


def m_tru_het():
    a = ri(1, 10)
    return mcq("Tính: %d − %d = ?" % (a, a), "0", [num(a), "1", num(2 * a)], "Một số trừ đi chính nó thì bằng 0.")


def u6():
    return U("phep-cong-trong-pham-vi-10", "S",
             "Thực hiện phép cộng trong phạm vi 10; nhận biết ý nghĩa của phép cộng (gộp lại, thêm vào); viết phép tính thích hợp với tình huống.",
             "Phép cộng trong phạm vi 10", "Phép cộng trong phạm vi 10",
             "Phiếu bài tập Toán lớp 1: phép cộng trong phạm vi 10, gộp lại, thêm vào, tìm số còn thiếu, bài toán. 100 câu có hình và đáp án.",
             "Gộp lại hoặc thêm vào thì làm phép cộng", "3 + 4 = 7. Đổi chỗ: 4 + 3 = 7.",
             ["Có một nhóm, thêm một nhóm nữa: em làm phép cộng.",
              "Đếm thêm từ số lớn hơn sẽ nhanh hơn: 2 + 6, đếm 6, 7, 8.",
              "Một số cộng với 0 bằng chính số đó."],
             [("2 + 5 = ?", ["Bắt đầu từ 5, đếm thêm 2: 6, 7."], "7."),
              ("Có 4 con vịt, thêm 3 con vịt. Có tất cả mấy con?", ["Thêm vào: 4 + 3.", "4 + 3 = 7."], "7 con vịt.")],
             [("Đếm luôn cả số bắt đầu: 5 + 2 = 6", "Bắt đầu từ 5 rồi đếm thêm 2 bước: 6, 7."),
              ("Nghĩ 3 + 0 = 0", "Cộng với 0 thì số không đổi: 3 + 0 = 3.")],
             [("Vì sao nên đếm thêm từ số lớn?", "Ví dụ 1 + 8: đếm thêm 1 từ 8 nhanh hơn đếm thêm 8 từ 1."),
              ("Bảng cộng trong phạm vi 10 có cần học thuộc không?", "Nên nhớ các phép cộng có tổng đến 10. Phép tách số (mấy và mấy) giúp em nhớ nhanh.")],
             [("Cộng theo hình", [(m_cong_hinh(10), 14), (named(m_xuc_xac, "xuc_xac"), 6)]),
              ("Tính", [(add(0, 9, 10), 20)]),
              ("Số còn thiếu", [(missing_add(10), 14), (named(m_tinh_chat, "tinh_chat"), 6)]),
              ("Cộng với 0 và so sánh", [(named(m_cong0, "cong0"), 6), (compare_expr(10, "+"), 14)]),
              ("Bài toán", [(word_add(1, 9, 10), 20)])])


def u7():
    return U("phep-tru-trong-pham-vi-10", "S",
             "Thực hiện phép trừ trong phạm vi 10; nhận biết ý nghĩa của phép trừ (bớt đi, tách ra); viết phép tính thích hợp với tình huống.",
             "Phép trừ trong phạm vi 10", "Phép trừ trong phạm vi 10",
             "Phiếu bài tập Toán lớp 1: phép trừ trong phạm vi 10, bớt đi, tách ra, tìm số còn thiếu, bài toán. 100 câu có hình và đáp án.",
             "Bớt đi hoặc lấy ra thì làm phép trừ", "7 − 3 = 4. Lấy 7 gồm 3 và 4.",
             ["Có một nhóm, bớt đi một phần: em làm phép trừ.",
              "Đếm lùi: 8 − 2, đếm 7, 6. Kết quả là 6.",
              "Dùng mấy và mấy: 9 gồm 4 và 5 nên 9 − 4 = 5."],
             [("8 − 3 = ?", ["Đếm lùi 3 bước từ 8: 7, 6, 5."], "5."),
              ("Có 6 quả bóng, bay mất 2 quả. Còn mấy quả?", ["Bớt đi: 6 − 2.", "6 − 2 = 4."], "4 quả bóng.")],
             [("Đếm lùi cả số bắt đầu: 8 − 3 = 6", "Bắt đầu từ 8, lùi 3 bước: 7, 6, 5."),
              ("Lấy số bé trừ số lớn", "Ở lớp 1, số bị trừ luôn lớn hơn hoặc bằng số trừ.")],
             [("Phép trừ liên quan gì đến phép cộng?", "Biết 3 + 4 = 7 thì có 7 − 3 = 4 và 7 − 4 = 3."),
              ("Một số trừ đi 0 bằng bao nhiêu?", "Bằng chính số đó. Một số trừ đi chính nó thì bằng 0.")],
             [("Trừ theo hình", [(m_tru_hinh(10), 20)]),
              ("Tính", [(sub(0, 10), 20)]),
              ("Số còn thiếu", [(missing_sub(10), 20)]),
              ("Trừ đi 0 và so sánh", [(named(m_tru_het, "tru_het"), 4), (compare_expr(10, "-"), 16)]),
              ("Bài toán", [(word_sub(2, 10), 20)])])


def m_hai_dau(hi):
    def mk():
        a, b = ri(1, hi), ri(1, hi)
        o1, o2 = ch("+-"), ch("+-")
        r1 = a + b if o1 == "+" else a - b
        if r1 < 0 or r1 > hi:
            return None
        c = ri(1, hi)
        r = r1 + c if o2 == "+" else r1 - c
        if r < 0 or r > hi:
            return None
        ex = "%d %s %d %s %d" % (a, "+" if o1 == "+" else "−", b, "+" if o2 == "+" else "−", c)
        wrong2 = (a + b if o1 == "-" else a - b)
        wr2 = wrong2 + c if o2 == "+" else wrong2 - c
        return mcq("Tính: %s = ?" % ex, num(r), [num(wr2) if 0 <= wr2 else None, num(r + 1), num(r - 1) if r else None, num(r1)],
                   "Tính từ trái sang phải: %d %s %d = %d, rồi %d %s %d = %d." % (a, "+" if o1 == "+" else "−", b, r1, r1, "+" if o2 == "+" else "−", c, r))
    return named(mk, "hai_dau")


def m_bang(hi):
    def mk():
        a = ri(1, hi - 1)
        b = hi - a if ri(0, 1) else ri(1, hi - a)
        s = a + b
        fams = ["%d + %d = %d" % (a, b, s), "%d + %d = %d" % (b, a, s), "%d − %d = %d" % (s, a, b), "%d − %d = %d" % (s, b, a)]
        wrong = ["%d − %d = %d" % (a, b, a - b) if a > b else "%d − %d = %d" % (b, a + 1, b - a - 1),
                 "%d + %d = %d" % (a, b, s + 1), "%d − %d = %d" % (s, a, b + 1)]
        right = ch(fams[1:])
        return mcq("Từ %d + %d = %d, em viết được phép tính nào đúng?" % (a, b, s), right, [w for w in wrong if "−-" not in w and " -" not in w.replace("− ", "")],
                   "Ba số %d, %d, %d cho các phép tính: %s." % (a, b, s, "; ".join(fams)))
    return named(mk, "bang")


def u8():
    return U("luyen-tap-cong-tru-trong-pham-vi-10", "S",
             "Thực hiện phép cộng, phép trừ trong phạm vi 10; tính trong trường hợp có hai dấu phép tính; nhận biết quan hệ giữa phép cộng và phép trừ; giải bài toán thực tế.",
             "Cộng, trừ trong phạm vi 10: luyện tập chung", "Cộng, trừ trong phạm vi 10",
             "Phiếu bài tập Toán lớp 1: luyện tập cộng trừ trong phạm vi 10, phép tính có hai dấu, chọn phép tính đúng. 100 câu có đáp án.",
             "Thêm vào thì cộng, bớt đi thì trừ", "Phép tính có hai dấu: tính lần lượt từ trái sang phải.",
             ["Đọc kỹ đề: «thêm», «tất cả» thường là cộng; «bớt», «còn lại» thường là trừ.",
              "Phép tính có hai dấu: tính từ trái sang phải.",
              "Ba số 3, 4, 7 cho bốn phép tính: 3 + 4 = 7, 4 + 3 = 7, 7 − 3 = 4, 7 − 4 = 3."],
             [("6 − 2 + 3 = ?", ["6 − 2 = 4.", "4 + 3 = 7."], "7."),
              ("Có 9 cái kẹo, ăn 4 cái. Còn mấy cái?", ["Ăn đi là bớt: 9 − 4 = 5."], "5 cái kẹo.")],
             [("Tính 6 − 2 + 3 bằng cách làm 2 + 3 trước", "Phải tính từ trái sang phải: 6 − 2 = 4, 4 + 3 = 7."),
              ("Thấy chữ «tất cả» là cộng ngay", "Đọc hết đề: «có tất cả 9, cho đi 4» vẫn là phép trừ.")],
             [("Làm sao chọn cộng hay trừ?", "Hỏi «có tất cả», «thêm» là gộp lại thì cộng; hỏi «còn lại», «bớt» thì trừ."),
              ("Vì sao phải tính từ trái sang phải?", "Khi chỉ có dấu cộng và trừ, làm theo thứ tự từ trái sang phải mới ra kết quả đúng.")],
             [("Cộng và trừ", [(add(0, 9, 10), 10), (sub(0, 10), 10)]),
              ("Phép tính có hai dấu", [(m_hai_dau(10), 20)]),
              ("Phép cộng và phép trừ cùng nhóm", [(m_bang(10), 14), (missing_sub(10), 6)]),
              ("So sánh", [(compare_expr(10), 20)]),
              ("Chọn phép tính đúng", [(which_op(10), 20)])])


# ------------------------------------------------------------ 9. Hình khối, vị trí
KHOI = {"cube": "khối lập phương", "box": "khối hộp chữ nhật"}


def box_svg(kind, color):
    """khối lập phương (cube) / khối hộp chữ nhật (box)"""
    col = {"red": "#f4a3a3", "blue": "#a8c8f0", "yellow": "#f6dc7a", "green": "#a9dbb4"}[color]
    w, h, d = (70, 70, 34) if kind == "cube" else (120, 56, 34)
    x, y = 20, 20 + d * 0.6
    s = ("<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='%s' stroke-width='2'/>"
         "<polygon points='%d,%d %d,%d %d,%d %d,%d' fill='%s' fill-opacity='0.7' stroke='%s' stroke-width='2'/>"
         "<polygon points='%d,%d %d,%d %d,%d %d,%d' fill='%s' fill-opacity='0.5' stroke='%s' stroke-width='2'/>"
         % (x, y, w, h, col, INK,
            x, y, x + d * 0.8, y - d * 0.6, x + w + d * 0.8, y - d * 0.6, x + w, y, col, INK,
            x + w, y, x + w + d * 0.8, y - d * 0.6, x + w + d * 0.8, y + h - d * 0.6, x + w, y + h, col, INK))
    return svg_wrap(int(x + w + d * 0.8 + 16), int(y + h + 14), s, KHOI[kind])


def m_khoi():
    k = ch(list(KHOI))
    c = ch(list(MAU))
    f = pic(box_svg(k, c), "%s màu %s" % (KHOI[k], MAU[c]))
    return mcq("Hình màu %s này là khối gì?%s" % (MAU[c], f), cap(KHOI[k]),
               [cap(x) for x in KHOI.values() if x != KHOI[k]] + ["Hình vuông", "Hình chữ nhật"],
               "Khối lập phương có mọi mặt là hình vuông bằng nhau; khối hộp chữ nhật có các mặt là hình chữ nhật." if k == "box" else
               "Khối lập phương có 6 mặt là hình vuông bằng nhau.")


VATKHOI = [("hộp phấn", "box"), ("viên xúc xắc", "cube"), ("hộp sữa", "box"), ("khối rubik", "cube"), ("bao diêm", "box"),
           ("tủ lạnh", "box"), ("viên đường vuông", "cube"), ("quyển sách dày", "box"), ("hộp bánh hình vuông có các mặt bằng nhau", "cube"),
           ("viên gạch xây nhà", "box"), ("cái tủ quần áo", "box"), ("hộp quà có 6 mặt vuông bằng nhau", "cube"), ("thùng giấy đựng đồ", "box"),
           ("hộp bút", "box"), ("khối gỗ vuông đồ chơi", "cube"), ("bể cá", "box")]


def m_vat_khoi():
    t, k = ch(VATKHOI)
    return mcq("%s có dạng khối gì?" % cap(t), cap(KHOI[k]), [cap(x) for x in KHOI.values() if x != KHOI[k]] + ["Hình tròn", "Hình tam giác"],
               "%s có dạng %s." % (cap(t), KHOI[k]))


VITRI_T = {"above": "ở trên bàn", "below": "ở dưới gầm bàn", "beside": "ở bên phải cái bàn", "beside-left": "ở bên trái cái bàn"}
VITRI_B = {"front": "ở phía trước cái hộp", "behind": "ở phía sau cái hộp", "beside": "ở bên phải cái hộp", "above": "ở trên cái hộp"}


def m_vitri():
    k = ch(KINDS)
    if ri(0, 1):
        r = ch(list(VITRI_T))
        f = pic(P.table_scene_svg(k, r), "cái bàn và %s" % v(k))
        return mcq("%s ở đâu?%s" % (cap(v(k)), f), cap(VITRI_T[r]), [cap(x) for x in VITRI_T.values() if x != VITRI_T[r]],
                   "Nhìn hình: %s %s." % (v(k), VITRI_T[r]))
    r = ch(list(VITRI_B))
    f = pic(P.box_scene_svg(k, r), "cái hộp và %s" % v(k))
    return mcq("%s ở đâu?%s" % (cap(v(k)), f), cap(VITRI_B[r]), [cap(x) for x in VITRI_B.values() if x != VITRI_B[r]],
               "Nhìn hình: %s %s." % (v(k), VITRI_B[r]))


def m_hang_vitri():
    ks = R_sample(KINDS, 4)
    i = ri(0, 3)
    f = pic(P.kinds_row_svg(ks), "một hàng: " + ", ".join(v(k) for k in ks))
    if i < 3 and ri(0, 1):
        return mcq("Đồ vật nào ở ngay bên phải %s?%s" % (v(ks[i]), f), cap(v(ks[i + 1])), [cap(v(k)) for k in ks if k != ks[i + 1]],
                   "Từ %s đi sang phải một chỗ là %s." % (v(ks[i]), v(ks[i + 1])))
    if i > 0:
        return mcq("Đồ vật nào ở ngay bên trái %s?%s" % (v(ks[i]), f), cap(v(ks[i - 1])), [cap(v(k)) for k in ks if k != ks[i - 1]],
                   "Từ %s đi sang trái một chỗ là %s." % (v(ks[i]), v(ks[i - 1])))
    return mcq("Đồ vật nào đứng đầu tiên bên trái?%s" % f, cap(v(ks[0])), [cap(v(k)) for k in ks[1:]],
               "Đồ vật đầu tiên bên trái là %s." % v(ks[0]))


def m_ke():
    ks = R_sample(KINDS, 3)
    f = pic(P.shelf_svg(ks), "giá sách ba ngăn: " + ", ".join(v(k) for k in ks))
    i = ri(0, 2)
    pos = ["ngăn trên cùng", "ngăn giữa", "ngăn dưới cùng"][i]
    other = ch([x for x in KINDS if x not in ks])
    return mcq("Trên giá, đồ vật nào ở %s?%s" % (pos, f), cap(v(ks[i])), [cap(v(k)) for k in ks if k != ks[i]] + [cap(v(other))],
               "Nhìn hình: %s ở %s." % (v(ks[i]), pos))


def u9():
    return U("khoi-lap-phuong-khoi-hop-chu-nhat-va-vi-tri", "H",
             "Nhận dạng khối lập phương, khối hộp chữ nhật; nhận biết vị trí trên – dưới, trước – sau, trái – phải.",
             "Khối lập phương, khối hộp chữ nhật và vị trí", "Hình khối và vị trí",
             "Phiếu bài tập Toán lớp 1: khối lập phương, khối hộp chữ nhật, vị trí trên dưới, trước sau, trái phải. 100 câu có hình và đáp án.",
             "Khối lập phương: mọi mặt vuông bằng nhau", "Nói vị trí: trên – dưới, trước – sau, trái – phải.",
             ["Khối lập phương có 6 mặt, mặt nào cũng là hình vuông bằng nhau, như viên xúc xắc.",
              "Khối hộp chữ nhật có các mặt là hình chữ nhật, như hộp sữa, hộp phấn.",
              "Tay em cầm bút là tay phải. Đồ vật ở phía tay phải là ở bên phải."],
             [("Viên xúc xắc có dạng khối gì?", ["Các mặt đều là hình vuông bằng nhau."], "Khối lập phương."),
              ("Quả bóng ở trên bàn hay dưới bàn?", ["Nhìn hình: quả bóng nằm trên mặt bàn."], "Ở trên bàn.")],
             [("Gọi khối lập phương là hình vuông", "Hình vuông là hình phẳng; khối lập phương là khối, có 6 mặt vuông."),
              ("Nhầm bên trái với bên phải", "Nhớ tay phải là tay cầm bút, rồi nhìn đồ vật nằm phía tay nào.")],
             [("Khối và hình khác nhau thế nào?", "Hình (vuông, tròn…) vẽ được trên giấy. Khối (lập phương, hộp chữ nhật) cầm được, có các mặt."),
              ("Làm sao để bé nhớ trái, phải?", "Cho bé giơ tay cầm bút lên và nói «đây là tay phải», rồi chơi trò chỉ đồ vật bên trái, bên phải.")],
             [("Nhận dạng khối", [(named(m_khoi, "khoi"), 8), (named(m_vat_khoi, "vat_khoi"), 12)]),
              ("Trên, dưới, trước, sau", [(named(m_vitri, "vitri"), 20)]),
              ("Trái, phải", [(named(m_hang_vitri, "hang_vitri"), 20)]),
              ("Trên giá sách", [(named(m_ke, "ke"), 16), (named(m_vat_khoi, "vat_khoi"), 2), (named(m_vitri, "vitri"), 2)]),
              ("Vị trí quanh em", [(named(m_vitri, "vitri"), 10), (named(m_hang_vitri, "hang_vitri"), 10)])])


# ------------------------------------------------------------ 10-11. Các số đến 100
def m_que(lo, hi):
    def mk():
        n = ri(lo, hi)
        t, o = divmod(n, 10)
        f = pic(P.rods_svg(t, o), "%d thanh chục và %d khối lẻ" % (t, o))
        return mcq("Hình có bao nhiêu khối lập phương? (mỗi thanh có 10 khối)%s" % f, num(n),
                   [num(o * 10 + t) if o and o != t else None] + ns(n, 0, 100, (1, -1, 10, -10)),
                   "%d chục và %d đơn vị là %d." % (t, o, n))
    return named(mk, "que")


def m_chuc_dv(lo, hi):
    def mk():
        n = ri(lo, hi)
        t, o = divmod(n, 10)
        k = ri(0, 1)
        if k == 0:
            return mcq("Số gồm %d chục và %d đơn vị là số nào?" % (t, o), num(n), [num(o * 10 + t) if o else num(t), num(t + o), num(n + 10)],
                       "%d chục là %d, thêm %d đơn vị là %d." % (t, 10 * t, o, n))
        if k == 1:
            return mcq("Số %d gồm mấy chục và mấy đơn vị?" % n, "%d chục và %d đơn vị" % (t, o),
                       ["%d chục và %d đơn vị" % (o, t) if o != t else "%d chục và %d đơn vị" % (t + 1, o), "%d chục và %d đơn vị" % (t, o + 1) if o < 9 else "%d chục và %d đơn vị" % (t - 1, o),
                        "%d chục và 0 đơn vị" % n if o else "%d chục và %d đơn vị" % (t - 1, 10)],
                       "Chữ số %d ở hàng chục, chữ số %d ở hàng đơn vị." % (t, o))
    return named(mk, "chuc_dv")


def m_hang(lo, hi):
    def mk():
        n = ri(lo, hi)
        t, o = divmod(n, 10)
        if t == o or o == 0:
            return None
        if ri(0, 1):
            return mcq("Trong số %d, chữ số %d có giá trị là bao nhiêu?" % (n, t), num(10 * t), [num(t), num(t + o), num(o)],
                       "Chữ số %d ở hàng chục nên có giá trị %d." % (t, 10 * t))
        return mcq("Trong số %d, chữ số %d có giá trị là bao nhiêu?" % (n, o), num(o), [num(10 * o), num(t), num(n)],
                   "Chữ số %d ở hàng đơn vị nên có giá trị %d." % (o, o))
    return named(mk, "hang")


def m_tron_chuc():
    t = ri(1, 9)
    n = 10 * t
    if ri(0, 1):
        return mcq("%d chục bằng bao nhiêu?" % t, num(n), [num(t), num(n + 1), num(n + 10), num(n - 10) if t > 1 else "100"],
                   "%d chục là %d." % (t, n))
    return mcq("Số «%s» viết là số nào?" % doc(n), num(n), [num(t), num(n + t), num(n + 10) if t < 9 else "100", num(n - 10) if t > 1 else "1"],
               "«%s» là %d chục, viết %d." % (cap(doc(n)), t, n))


def m_bang100():
    """bảng các số từ 1 đến 100 の一部"""
    r = ri(0, 8)
    c0 = ri(0, 5)
    cells = [[r * 10 + c0 + j + 1 + i * 10 for j in range(5)] for i in range(2)]
    hide = (ri(0, 1), ri(0, 4))
    x = cells[hide[0]][hide[1]]
    s = []
    for i in range(2):
        for j in range(5):
            X, Y = 6 + j * 52, 6 + i * 40
            s.append("<rect x='%d' y='%d' width='52' height='40' fill='%s' stroke='%s' stroke-width='1.2'/>" % (X, Y, FILL if (i, j) == hide else "#ffffff", GREEN))
            s.append(text(X + 26, Y + 27, "?" if (i, j) == hide else num(cells[i][j]), 17, col=RED if (i, j) == hide else INK))
    f = pic(svg_wrap(272, 92, "".join(s), "bảng số"), "một phần của bảng các số từ 1 đến 100")
    return mcq("Số nào thay cho dấu ? trong bảng?%s" % f, num(x), ns(x, 1, 100, (1, -1, 10, -10)),
               "Mỗi ô sang phải thêm 1, mỗi ô xuống dưới thêm 10. Số cần tìm là %d." % x)


def m_tia100():
    lo = 10 * ri(0, 9)
    hi = lo + 10
    x = ri(lo + 1, hi - 1)
    f = tia_so(lo, hi, 1, [(x, "?")], [lo, hi])
    return mcq("Số nào ở vị trí dấu ? trên tia số?%s" % f, num(x), ns(x, lo, hi + 2, (1, -1, 2, 10)),
               "Từ %d đếm thêm %d vạch: %d." % (lo, x - lo, x))


def u10():
    return U("cac-so-co-hai-chu-so", "S",
             "Đếm, đọc, viết các số trong phạm vi 100; nhận biết chục và đơn vị, giá trị của chữ số theo hàng; bảng các số từ 1 đến 100.",
             "Các số có hai chữ số: chục và đơn vị", "Các số đến 100",
             "Phiếu bài tập Toán lớp 1: các số có hai chữ số, chục và đơn vị, đọc viết số, bảng số đến 100. 100 câu có hình và đáp án.",
             "Chữ số bên trái là chục, bên phải là đơn vị", "47 gồm 4 chục và 7 đơn vị, đọc là bốn mươi bảy.",
             ["10 đơn vị gộp lại thành 1 chục.",
              "Số 47: chữ số 4 ở hàng chục (40), chữ số 7 ở hàng đơn vị (7).",
              "Đọc: 21 là hai mươi mốt, 25 là hai mươi lăm, 24 là hai mươi tư (hoặc hai mươi bốn)."],
             [("Số gồm 6 chục và 3 đơn vị là số nào?", ["6 chục là 60.", "60 thêm 3 là 63."], "63."),
              ("Số 85 đọc là gì?", ["8 chục là tám mươi, 5 đơn vị đọc là lăm."], "Tám mươi lăm.")],
             [("Viết 6 chục 3 đơn vị thành 36", "Chữ số chục viết trước: 63."),
              ("Đọc 15 là mười năm", "Đọc là mười lăm. 25 đọc là hai mươi lăm.")],
             [("Khi nào đọc «mốt», «lăm»?", "Chữ số 1 ở hàng đơn vị (từ 21 trở đi) đọc là mốt; chữ số 5 ở hàng đơn vị đọc là lăm."),
              ("Số 100 có mấy chữ số?", "Số 100 có ba chữ số, là 10 chục.")],
             [("Đếm theo chục", [(m_que(11, 99), 14), (named(m_tron_chuc, "tron_chuc"), 6)]),
              ("Chục và đơn vị", [(m_chuc_dv(11, 99), 20)]),
              ("Đọc và viết số", [(m_doc(11, 99), 20)]),
              ("Giá trị của chữ số", [(m_hang(11, 99), 20)]),
              ("Bảng số và tia số", [(named(m_bang100, "bang100"), 12), (named(m_tia100, "tia100"), 8)])])


def m_sosanh2(lo, hi):
    def mk():
        a, b = ri(lo, hi), ri(lo, hi)
        if a == b:
            return None
        if a // 10 == b // 10 and ri(0, 1) == 0:
            pass
        sg = "&gt;" if a > b else "&lt;"
        right = "%d %s %d" % (a, sg, b)
        e = ("Hàng chục: %d %s %d nên %s." % (a // 10, sg, b // 10, right) if a // 10 != b // 10
             else "Hàng chục bằng nhau, so sánh hàng đơn vị: %d %s %d nên %s." % (a % 10, sg, b % 10, right))
        return mcq("Chọn dấu đúng: %d … %d" % (a, b), right, ["%d %s %d" % (a, "&lt;" if sg == "&gt;" else "&gt;", b), "%d = %d" % (a, b), "%d %s %d" % (b, sg, a)], e)
    return named(mk, "sosanh2")


def m_ai_nhieu():
    A, B = two_names()
    a, b = ri(11, 99), ri(11, 99)
    if a == b:
        return None
    t = ch(["viên bi", "cái nhãn vở", "con tem", "quả táo", "tờ giấy màu"])
    hon = ri(0, 1)
    right = (A if a > b else B) if hon else (A if a < b else B)
    return mcq("%s có %d %s, %s có %d %s. Bạn nào có %s %s hơn?" % (A, a, t, B, b, t, "nhiều" if hon else "ít", t), right,
               [A if right == B else B, "Hai bạn bằng nhau", "Không biết được"],
               "%d %s %d nên %s có %s %s hơn." % (a, "&gt;" if a > b else "&lt;", b, right, "nhiều" if hon else "ít", t))


def u11():
    return U("so-sanh-so-co-hai-chu-so", "S",
             "So sánh các số có hai chữ số; sắp xếp các số theo thứ tự; tìm số lớn nhất, bé nhất trong một nhóm số.",
             "So sánh số có hai chữ số", "So sánh số có hai chữ số",
             "Phiếu bài tập Toán lớp 1: so sánh số có hai chữ số, dấu lớn hơn bé hơn, số lớn nhất, sắp xếp số. 100 câu có đáp án.",
             "So sánh hàng chục trước, rồi đến hàng đơn vị", "52 > 48 vì 5 chục > 4 chục.",
             ["Số nào có hàng chục lớn hơn thì lớn hơn: 52 &gt; 48.",
              "Hàng chục bằng nhau thì so sánh hàng đơn vị: 36 &lt; 39.",
              "Hai số giống hệt nhau thì bằng nhau."],
             [("So sánh 71 và 69.", ["Hàng chục: 7 &gt; 6."], "71 &gt; 69."),
              ("So sánh 45 và 43.", ["Hàng chục bằng nhau (4).", "Hàng đơn vị: 5 &gt; 3."], "45 &gt; 43.")],
             [("Thấy 48 có chữ số 8 lớn nên cho 48 &gt; 52", "Phải so sánh hàng chục trước: 4 &lt; 5 nên 48 &lt; 52."),
              ("Viết ngược dấu", "Đầu nhọn chỉ vào số bé.")],
             [("Vì sao so sánh hàng chục trước?", "Một chục có giá trị 10, lớn hơn bất kỳ chữ số hàng đơn vị nào."),
              ("Sắp xếp nhiều số thế nào?", "Tìm số bé nhất trước, rồi số bé tiếp theo, cho đến số lớn nhất.")],
             [("Dấu &gt;, &lt;, =", [(m_sosanh2(10, 99), 20)]),
              ("Số lớn nhất, bé nhất", [(m_lon_nhat(10, 99), 20)]),
              ("Sắp xếp các số", [(m_xep(10, 99), 20)]),
              ("Số lớn hơn, bé hơn", [(m_lon_hon_k(10, 99), 10), (compare_expr(99, "+", nocarry=True), 10)]),
              ("Bài toán", [(named(m_ai_nhieu, "ai_nhieu"), 20)])])


# ------------------------------------------------------------ 12. Độ dài, xăng-ti-mét
def thuoc(length, start=0, label="bút chì"):
    """thước kẻ cm と鉛筆"""
    u = 30
    n = max(length + start + 1, 8)
    s = []
    x0, y = 16, 64
    s.append("<rect x='%d' y='%d' width='%d' height='34' fill='#fdf3c4' stroke='%s' stroke-width='1.5'/>" % (x0 - 8, y, n * u + 16, INK))
    for i in range(n + 1):
        s.append(line(x0 + i * u, y, x0 + i * u, y + 14, INK, 1.6))
        s.append(text(x0 + i * u, y + 30, str(i), 12, weight=600))
        if i < n:
            s.append(line(x0 + i * u + u / 2, y, x0 + i * u + u / 2, y + 8, INK, 1))
    xs = x0 + start * u
    body = length * u - 20
    s.append("<rect x='%d' y='24' width='%d' height='22' fill='#7fb3e0' stroke='%s' stroke-width='1.5'/>" % (xs, body, INK))
    s.append("<polygon points='%d,24 %d,35 %d,46' fill='#f5deb3' stroke='%s' stroke-width='1.5'/>" % (xs + body, xs + body + 20, xs + body, INK))
    s.append(line(xs, 46, xs, y, RED, 1, "stroke-dasharray='3 3'"))
    s.append(line(xs + length * u, 35, xs + length * u, y, RED, 1, "stroke-dasharray='3 3'"))
    s.append(text(x0 + n * u + 4, y + 30, "cm", 12, anchor="start", weight=600))
    return pic(svg_wrap(x0 + n * u + 32, y + 42, "".join(s), "thước"), "%s đặt trên thước kẻ" % label, lg=True)


def m_do(lo, hi):
    def mk():
        L = ri(lo, hi)
        st = ri(0, 3) if ri(0, 2) == 0 else 0
        e = ("Đầu bút ở vạch %d, cuối bút ở vạch %d: %d − %d = %d cm." % (st, st + L, st + L, st, L) if st
             else "Đầu bút ở vạch 0, cuối bút ở vạch %d nên bút dài %d cm." % (L, L))
        return mcq("Bút chì dài bao nhiêu xăng-ti-mét?%s" % thuoc(L, st), "%d cm" % L,
                   ["%d cm" % x for x in ((st + L) if st else L + 1, L - 1, L + 2, st) if x > 0 and x != L],
                   e)
    return named(mk, "do")


def m_dai_ngan():
    ls = R_sample(range(2, 9), 4)
    long_ = ri(0, 1)
    t = max(ls) if long_ else min(ls)
    ans = "ABCD"[ls.index(t)]
    f = pic(P.pencils_svg(ls, None, 34), "bốn bút chì A, B, C, D")
    return mcq("Bút chì nào %s nhất?%s" % ("dài" if long_ else "ngắn", f), "Bút chì " + ans, ["Bút chì " + x for x in "ABCD" if x != ans],
               "Các bút đặt thẳng đầu bên trái. Bút %s có đầu bên phải %s nhất." % (ans, "xa" if long_ else "gần"))


def m_cm_tinh(hi):
    def mk():
        a, b = ri(1, hi), ri(1, hi)
        if ri(0, 1):
            if a + b > 99:
                return None
            return mcq("Tính: %d cm + %d cm = ?" % (a, b), "%d cm" % (a + b), ["%d" % (a + b), "%d cm" % (a + b + 1), "%d cm" % abs(a - b)],
                       "Cộng các số rồi viết đơn vị cm: %d cm." % (a + b))
        if a < b:
            a, b = b, a
        if a == b:
            return None
        return mcq("Tính: %d cm − %d cm = ?" % (a, b), "%d cm" % (a - b), ["%d" % (a - b), "%d cm" % (a - b + 1), "%d cm" % (a + b)],
                   "Trừ các số rồi viết đơn vị cm: %d cm." % (a - b))
    return named(mk, "cm_tinh")


def m_cm_bai():
    A, B = two_names()
    a, b = ri(5, 30), ri(2, 20)
    t = ch(["sợi dây", "cái thước", "băng giấy", "cây bút chì", "chiếc đũa"])
    if ri(0, 1):
        if a + b > 99:
            return None
        return mcq("%s có %s dài %d cm. %s nối thêm %d cm. Hỏi %s mới dài bao nhiêu xăng-ti-mét?" % (A, t, a, A, b, t),
                   "%d cm" % (a + b), ["%d cm" % abs(a - b), "%d cm" % (a + b + 1), "%d cm" % a], "%d + %d = %d (cm)." % (a, b, a + b))
    if a <= b:
        return None
    return mcq("%s có %s dài %d cm. %s cắt đi %d cm. Hỏi %s còn lại dài bao nhiêu xăng-ti-mét?" % (A, t, a, A, b, t),
               "%d cm" % (a - b), ["%d cm" % (a + b), "%d cm" % (a - b + 1), "%d cm" % b], "%d − %d = %d (cm)." % (a, b, a - b))


def u12():
    return U("do-do-dai-xang-ti-met", "H",
             "So sánh độ dài: dài hơn, ngắn hơn, cao hơn, thấp hơn; đo độ dài bằng thước kẻ với đơn vị xăng-ti-mét; cộng, trừ số đo độ dài.",
             "Độ dài và đo độ dài: xăng-ti-mét", "Đo độ dài, xăng-ti-mét",
             "Phiếu bài tập Toán lớp 1: dài hơn ngắn hơn, đo độ dài bằng thước, xăng-ti-mét, cộng trừ số đo cm. 100 câu có hình và đáp án.",
             "Đặt đầu vật ở vạch 0 rồi đọc vạch cuối", "Xăng-ti-mét viết tắt là cm. 5 cm + 3 cm = 8 cm.",
             ["So sánh độ dài: đặt các vật thẳng hàng ở một đầu, vật nào thò ra xa hơn là dài hơn.",
              "Đo bằng thước: đặt một đầu vật ở vạch 0, đọc số ở đầu kia.",
              "Khi cộng, trừ số đo, nhớ viết đơn vị cm sau kết quả."],
             [("Bút chì từ vạch 0 đến vạch 7. Bút dài bao nhiêu?", ["Đầu bút ở vạch 0.", "Cuối bút ở vạch 7."], "7 cm."),
              ("12 cm + 5 cm = ?", ["12 + 5 = 17."], "17 cm.")],
             [("Đặt vật ở vạch 1 rồi đọc số cuối", "Nếu không bắt đầu ở vạch 0, phải lấy số cuối trừ số đầu."),
              ("Quên viết cm", "Kết quả số đo luôn có đơn vị: 17 cm.")],
             [("Vì sao phải đo từ vạch 0?", "Vạch 0 là điểm bắt đầu. Đọc số ở đầu kia là biết ngay độ dài."),
              ("Có thể đo bằng gang tay không?", "Được, nhưng gang tay mỗi người dài khác nhau. Thước có đơn vị cm thì ai đo cũng giống nhau.")],
             [("Dài hơn, ngắn hơn", [(named(m_dai_ngan, "dai_ngan"), 20)]),
              ("Đo bằng thước", [(m_do(2, 9), 20)]),
              ("Cộng, trừ số đo", [(m_cm_tinh(40), 20)]),
              ("Đo và tính", [(m_do(2, 9), 6), (m_cm_tinh(40), 8), (named(m_dai_ngan, "dai_ngan"), 6)]),
              ("Bài toán", [(named(m_cm_bai, "cm_bai"), 20)])])


# ------------------------------------------------------------ 13. Cộng, trừ trong phạm vi 100 (không nhớ)
def m_cot(op):
    def mk():
        if op == "+":
            a, b = ri(10, 89), ri(1, 89)
            if a + b > 99 or (a % 10 + b % 10) >= 10:
                return None
            r = a + b
        else:
            a, b = ri(11, 99), ri(1, 98)
            if b >= a or a % 10 < b % 10:
                return None
            r = a - b
        f = __import__("vn_common").dat_tinh([str(a), str(b)], op)
        sym = "+" if op == "+" else "−"
        w = [num(r + 10), num(r - 10) if r >= 10 else None, num(r + 1), num(r - 1) if r else None]
        if b < 10:
            # 一桁の数を十の位にそろえる間違い
            w.insert(0, num(a + 10 * b) if op == "+" else num(a - 10 * b) if a - 10 * b >= 0 else None)
        return mcq("Đặt tính rồi tính: %d %s %d%s" % (a, sym, b, f), num(r), w,
                   "Viết các chữ số thẳng cột. Tính từ phải sang trái: đơn vị rồi đến chục. Kết quả %d." % r)
    return named(mk, "cot")


def m_tron_chuc_tinh():
    a, b = 10 * ri(1, 9), 10 * ri(1, 9)
    if ri(0, 1):
        if a + b > 100:
            return None
        return mcq("Tính: %d + %d = ?" % (a, b), num(a + b), [num(a // 10 + b // 10), num(a + b + 10), num(a + b - 10)],
                   "%d chục + %d chục = %d chục = %d." % (a // 10, b // 10, (a + b) // 10, a + b))
    if a <= b:
        return None
    return mcq("Tính: %d − %d = ?" % (a, b), num(a - b), [num(a // 10 - b // 10), num(a - b + 10), num(a + b) if a + b <= 100 else num(a - b - 10) if a - b > 10 else "100"],
               "%d chục − %d chục = %d chục = %d." % (a // 10, b // 10, (a - b) // 10, a - b))


def u13():
    return U("phep-cong-phep-tru-khong-nho-trong-pham-vi-100", "S",
             "Thực hiện phép cộng, phép trừ (không nhớ) các số trong phạm vi 100; đặt tính rồi tính; giải bài toán có lời văn.",
             "Phép cộng, phép trừ (không nhớ) trong phạm vi 100", "Cộng, trừ trong phạm vi 100",
             "Phiếu bài tập Toán lớp 1: cộng trừ không nhớ trong phạm vi 100, đặt tính, cộng trừ số tròn chục, bài toán. 100 câu có đáp án.",
             "Viết thẳng cột, tính từ phải sang trái", "Đơn vị cộng đơn vị, chục cộng chục: 34 + 25 = 59.",
             ["Đặt tính: chữ số hàng đơn vị thẳng cột với hàng đơn vị, chục thẳng với chục.",
              "Tính từ phải sang trái: hàng đơn vị trước, rồi hàng chục.",
              "Số tròn chục: 30 + 40 là 3 chục + 4 chục = 7 chục = 70."],
             [("34 + 25 = ?", ["Đơn vị: 4 + 5 = 9.", "Chục: 3 + 2 = 5."], "59."),
              ("68 − 5 = ?", ["Đơn vị: 8 − 5 = 3.", "Chục: hạ 6."], "63.")],
             [("Đặt 5 thẳng cột với chữ số 6 trong 68 − 5", "Số 5 là đơn vị, phải đặt thẳng cột với chữ số 8."),
              ("Tính hàng chục trước", "Tính hàng đơn vị trước, rồi đến hàng chục.")],
             [("«Không nhớ» nghĩa là gì?", "Khi cộng hàng đơn vị, kết quả nhỏ hơn 10; khi trừ, chữ số trên đủ lớn để trừ. Không phải nhớ sang hàng chục."),
              ("Làm sao kiểm tra kết quả phép trừ?", "Lấy hiệu cộng với số trừ, nếu bằng số bị trừ là đúng.")],
             [("Số tròn chục", [(named(m_tron_chuc_tinh, "tron_chuc_tinh"), 20)]),
              ("Phép cộng", [(m_cot("+"), 10), (add(10, 89, 99, False, 11), 10)]),
              ("Phép trừ", [(m_cot("-"), 10), (sub(11, 99, False), 10)]),
              ("Tìm số và so sánh", [(missing_add(99, 20), 10), (compare_expr(99, nocarry=True), 10)]),
              ("Bài toán", [(word_add(10, 60, 99), 10), (word_sub(20, 99), 10)])])


# ------------------------------------------------------------ 14. Thời gian, giờ và lịch
THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]


def m_gio():
    h = ri(1, 12)
    return mcq("Đồng hồ chỉ mấy giờ?%s" % dong_ho(h, 0), "%d giờ" % h,
               ["%d giờ" % x for x in ((h % 12) + 1, (h - 2) % 12 + 1, 12 if h != 12 else 6, h + 6 if h <= 6 else h - 6) if x != h],
               "Kim dài chỉ số 12, kim ngắn chỉ số %d: %d giờ đúng." % (h, h))


def m_hoat_dong():
    rows = [("Em thức dậy buổi sáng lúc mấy giờ là hợp lí?", "6 giờ sáng", ["6 giờ tối", "12 giờ đêm", "3 giờ chiều"]),
            ("Em ăn cơm trưa lúc mấy giờ là hợp lí?", "11 giờ trưa", ["11 giờ đêm", "4 giờ sáng", "8 giờ tối"]),
            ("Em đi ngủ buổi tối lúc mấy giờ là hợp lí?", "9 giờ tối", ["9 giờ sáng", "2 giờ chiều", "6 giờ sáng"]),
            ("Buổi học buổi sáng thường bắt đầu lúc mấy giờ?", "7 giờ sáng", ["7 giờ tối", "12 giờ đêm", "5 giờ chiều"]),
            ("Em ăn cơm tối với gia đình lúc mấy giờ là hợp lí?", "7 giờ tối", ["7 giờ sáng", "2 giờ sáng", "10 giờ sáng"])]
    q, a, w = ch(rows)
    return mcq(q, a, w, "%s là giờ hợp lí cho việc này." % a)


def tl(i):
    t = THU[i % 7]
    return t if t.startswith("Chủ") else "t" + t[1:]


def m_thu():
    i = ri(0, 6)
    k = ri(0, 2)
    if k == 0:
        return mcq("Hôm nay là %s. Ngày mai là thứ mấy?" % tl(i), THU[(i + 1) % 7], [THU[(i + d) % 7] for d in (-1, 2, 0)],
                   "Sau %s là %s." % (tl(i), tl(i + 1)))
    if k == 1:
        return mcq("Hôm nay là %s. Hôm qua là thứ mấy?" % tl(i), THU[(i - 1) % 7], [THU[(i + d) % 7] for d in (1, -2, 0)],
                   "Trước %s là %s." % (tl(i), tl(i - 1)))
    d = ri(2, 3)
    return mcq("Hôm nay là %s. %d ngày nữa là thứ mấy?" % (tl(i), d), THU[(i + d) % 7], [THU[(i + x) % 7] for x in (d - 1, d + 1, d + 2)],
               "Đếm tiếp %d ngày từ %s: %s." % (d, tl(i), tl(i + d)))


def m_tuan():
    rows = [("Một tuần lễ có mấy ngày?", "7 ngày", ["5 ngày", "6 ngày", "10 ngày"], "Một tuần có 7 ngày: từ thứ Hai đến Chủ nhật."),
            ("Ngày đầu tiên của tuần (theo lịch ở trường) là ngày nào?", "Thứ Hai", ["Chủ nhật", "Thứ Bảy", "Thứ Ba"], "Tuần học bắt đầu từ thứ Hai."),
            ("Ngày cuối cùng của tuần là ngày nào?", "Chủ nhật", ["Thứ Bảy", "Thứ Hai", "Thứ Sáu"], "Tuần kết thúc vào Chủ nhật."),
            ("Em thường được nghỉ học vào những ngày nào?", "Thứ Bảy và Chủ nhật", ["Thứ Hai và thứ Ba", "Thứ Tư và thứ Năm", "Thứ Sáu và thứ Hai"], "Cuối tuần là thứ Bảy và Chủ nhật."),
            ("Một ngày có mấy giờ?", "24 giờ", ["12 giờ", "7 giờ", "60 giờ"], "Một ngày có 24 giờ."),
            ("Kim nào chỉ giờ trên đồng hồ?", "Kim ngắn", ["Kim dài", "Kim đỏ dài", "Không có kim nào"], "Kim ngắn chỉ giờ, kim dài chỉ phút.")]
    q, a, w, e = ch(rows)
    return mcq(q, a, w, e)


def m_gio_bai():
    A = name()
    h = ri(6, 9)
    d = ri(1, 11 - h)
    act = ch(["bắt đầu làm bài tập", "bắt đầu tưới cây", "bắt đầu đọc truyện", "bắt đầu đi chơi công viên"])
    return mcq("%s %s lúc %d giờ sáng. %s làm trong %d giờ. Hỏi %s xong lúc mấy giờ?" % (A, act, h, A, d, A),
               "%d giờ" % (h + d), ["%d giờ" % x for x in (h + d + 1, h + d - 1, h, d) if x != h + d and x > 0],
               "%d giờ thêm %d giờ là %d giờ." % (h, d, h + d))


def m_lich():
    i = ri(0, 5)
    d = ri(1, 22)
    j = ri(i + 1, 6)
    if ri(0, 1):
        return mcq("Trên tờ lịch, %s là ngày %d. Hỏi %s cùng tuần là ngày mấy?" % (tl(i), d, tl(j)),
                   "Ngày %d" % (d + j - i), ["Ngày %d" % x for x in (d + j - i + 1, d + j - i - 1, d + 7) if x != d + j - i],
                   "Từ %s đến %s là %d ngày: %d + %d = %d." % (tl(i), tl(j), j - i, d, j - i, d + j - i))
    return mcq("Trên tờ lịch, %s là ngày %d. Hỏi %s tuần sau là ngày mấy?" % (tl(i), d, tl(i)),
               "Ngày %d" % (d + 7), ["Ngày %d" % x for x in (d + 1, d + 6, d + 8)],
               "Một tuần có 7 ngày: %d + 7 = %d." % (d, d + 7))


def u14():
    return U("xem-gio-dung-va-cac-ngay-trong-tuan", "H",
             "Đọc giờ đúng trên đồng hồ; nhận biết các ngày trong tuần lễ; xác định thứ, ngày khi biết hôm nay là thứ mấy.",
             "Xem giờ đúng và các ngày trong tuần", "Giờ đúng, các ngày trong tuần",
             "Phiếu bài tập Toán lớp 1: xem giờ đúng trên đồng hồ, các ngày trong tuần, hôm qua, ngày mai là thứ mấy. 100 câu có đáp án.",
             "Kim dài chỉ 12: kim ngắn chỉ giờ", "Một tuần có 7 ngày: thứ Hai đến Chủ nhật.",
             ["Giờ đúng: kim dài chỉ số 12. Kim ngắn chỉ số nào thì là bấy nhiêu giờ.",
              "Một tuần có 7 ngày: thứ Hai, thứ Ba, thứ Tư, thứ Năm, thứ Sáu, thứ Bảy, Chủ nhật.",
              "Ngày mai là ngày ngay sau hôm nay, hôm qua là ngày ngay trước hôm nay."],
             [("Kim ngắn chỉ số 3, kim dài chỉ số 12. Mấy giờ?", ["Kim dài ở số 12: giờ đúng.", "Kim ngắn ở số 3."], "3 giờ."),
              ("Hôm nay là thứ Năm. Ngày mai là thứ mấy?", ["Sau thứ Năm là thứ Sáu."], "Thứ Sáu.")],
             [("Đọc giờ theo kim dài", "Kim ngắn chỉ giờ. Kim dài chỉ số 12 nghĩa là giờ đúng."),
              ("Sau thứ Bảy là thứ Tám", "Sau thứ Bảy là Chủ nhật, rồi lại đến thứ Hai.")],
             [("Vì sao gọi là «Chủ nhật» mà không phải «thứ Tám»?", "Theo cách gọi của người Việt, ngày cuối tuần là Chủ nhật, sau đó tuần mới bắt đầu bằng thứ Hai."),
              ("Bé chưa phân biệt được kim giờ và kim phút thì sao?", "Cho bé xem đồng hồ thật: kim ngắn và béo chỉ giờ, kim dài chỉ phút.")],
             [("Xem giờ đúng", [(named(m_gio, "gio"), 12), (named(m_hoat_dong, "hoat_dong"), 5), (named(m_tuan, "tuan"), 3)]),
              ("Ngày mai, hôm qua", [(named(m_thu, "thu"), 20)]),
              ("Xem lịch", [(named(m_lich, "lich"), 20)]),
              ("Tuần lễ", [(named(m_thu, "thu"), 7), (named(m_tuan, "tuan"), 3), (named(m_lich, "lich"), 10)]),
              ("Bài toán", [(named(m_gio_bai, "gio_bai"), 20)])])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14]
