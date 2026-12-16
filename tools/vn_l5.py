# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 5（SGK Toán 5 Kết nối tri thức với cuộc sống の順）。
phân số thập phân・hỗn số、số thập phân と四則、ha・km²、三角形・台形・円、比と縮尺、和比・差比、百分率、体積、
時間の計算、速さ、円グラフ。小数はコンマ（2,5）。
"""
import math
from decimal import Decimal as Dm
from fractions import Fraction as Fr
from vn_common import (ri, ch, name, two_names, num, cap, pic,
                       mcq as _mcq, svg_wrap, text, line, INK, GREEN, RED, FILL, BLUE, NB, dong)
from vn_p import named
from vn_l1 import U, R_sample
from vn_l2 import _bank_h
from vn_l4 import fr, fq


def mcq(q, c, cands, e):
    """誤答が 3 つそろわないときは None（作り直し）"""
    seen, w = {c}, []
    for x in cands:
        if x not in seen:
            seen.add(x)
            w.append(x)
    if len(w) < 3:
        return None
    return _mcq(q, c, w, e)


def sd(x):
    """Decimal / int / str → '12,5'（1000 以上はスペース区切り）"""
    d = Dm(str(x)).normalize()
    if d == d.to_integral():
        return num(int(d))
    s = format(d, "f")
    neg = s.startswith("-")
    ip, fp = s.lstrip("-").split(".")
    return ("−" if neg else "") + num(int(ip)) + "," + fp


def rd(places):
    """ngẫu nhiên: số thập phân có `places` chữ số sau dấu phẩy"""
    return Dm(ri(1, 10 ** (places + 2))) / Dm(10 ** places)


# ------------------------------------------------------------ 1. Phân số thập phân, hỗn số
def m_ptp():
    k = ri(0, 2)
    if k == 0:
        b = ch([2, 4, 5, 20, 25, 50])
        a = ri(1, b - 1)
        m = {2: 10, 4: 100, 5: 10, 20: 100, 25: 100, 50: 100}[b]
        if Fr(a, b).denominator != b:
            return None
        return mcq("Viết %s thành phân số thập phân." % fr(a, b), fr(a * m // b, m), [fr(a, m), fr(a * m // b + 1, m), fr(a * 10, b * 10)],
                   "Nhân cả tử và mẫu với %d: %s." % (m // b, fr(a * m // b, m)))
    if k == 1:
        a = ri(1, 999)
        m = ch([10, 100, 1000])
        if a % 10 == 0 or a >= m * 10:
            return None
        return mcq("Viết %s dưới dạng số thập phân." % fr(a, m), sd(Dm(a) / m), [sd(Dm(a) / (m * 10)), sd(Dm(a) / (m // 10)) if m > 10 else sd(Dm(a) * 10 / m + 1), sd(Dm(a) / m + 1)],
                   "%s = %s (mẫu số có %d chữ số 0 thì phần thập phân có %d chữ số)." % (fr(a, m), sd(Dm(a) / m), len(str(m)) - 1, len(str(m)) - 1))
    w, b = ri(1, 9), ri(2, 9)
    a = ri(1, b - 1)
    if math.gcd(a, b) > 1:
        return None
    return mcq("Chuyển hỗn số %d%s thành phân số." % (w, fr(a, b)), fr(w * b + a, b), [fr(w * a + b, b), fr(w + a, b), fr(w * b + a, w * b)],
               "Lấy phần nguyên nhân mẫu số rồi cộng tử số: %d × %d + %d = %d. Được %s." % (w, b, a, w * b + a, fr(w * b + a, b)))


def m_hon_so():
    b = ri(2, 9)
    n = ri(b + 1, 9 * b)
    if n % b == 0 or math.gcd(n, b) > 1:
        return None
    w, a = divmod(n, b)
    right = "%d%s" % (w, fr(a, b))
    return mcq("Viết phân số %s thành hỗn số." % fr(n, b), right, ["%d%s" % (a, fr(w, b)) if w < b else "%d%s" % (w + 1, fr(a, b)), "%d%s" % (w - 1 if w > 1 else w + 1, fr(a, b)), "%d%s" % (w, fr(b - a, b)) if b - a != a else "%d%s" % (w, fr(a, b + 1))],
               "%d : %d = %d (dư %d) nên %s = %s." % (n, b, w, a, fr(n, b), right))


def u1():
    return U("phan-so-thap-phan-hon-so", "S",
             "Ôn tập và bổ sung về phân số; nhận biết phân số thập phân; hỗn số và chuyển đổi giữa hỗn số và phân số.",
             "Phân số thập phân. Hỗn số", "Phân số thập phân, hỗn số",
             "Phiếu bài tập Toán lớp 5: phân số thập phân, viết phân số thành phân số thập phân, hỗn số, chuyển hỗn số thành phân số. 100 câu có đáp án.",
             "Phân số thập phân có mẫu 10, 100, 1000…", "Hỗn số 2 3/4 = (2 × 4 + 3)/4 = 11/4.",
             ["Phân số có mẫu số là 10, 100, 1000… gọi là phân số thập phân.",
              "Hỗn số gồm phần nguyên và phần phân số (phân số bé hơn 1).",
              "Hỗn số → phân số: tử số = phần nguyên × mẫu số + tử số; mẫu số giữ nguyên."],
             [("Viết 3/5 thành phân số thập phân.", ["Nhân cả tử và mẫu với 2."], "6/10."),
              ("Chuyển 2 3/4 thành phân số.", ["2 × 4 + 3 = 11."], "11/4.")],
             [("2 3/4 = 5/4 (cộng 2 + 3)", "Phải lấy 2 × 4 + 3 = 11: 11/4."),
              ("Cho 3/5 là phân số thập phân", "Mẫu số 5 không phải 10, 100, 1000; phải đổi thành 6/10.")],
             [("Phân số nào cũng viết được thành phân số thập phân không?", "Không. Ví dụ 1/3 không viết được thành phân số thập phân."),
              ("Hỗn số đọc thế nào?", "2 3/4 đọc là «hai và ba phần tư».")],
             [("Phân số thập phân", [(named(m_ptp, "ptp"), 20)]),
              ("Hỗn số", [(named(m_hon_so, "hon_so"), 20)]),
              ("Luyện tập", [(named(m_ptp, "ptp"), 10), (named(m_hon_so, "hon_so"), 10)]),
              ("Luyện tập (tiếp)", [(named(m_ptp, "ptp"), 20)]),
              ("Luyện tập chung", [(named(m_hon_so, "hon_so"), 10), (named(m_ptp, "ptp"), 10)])])


# ------------------------------------------------------------ 2-3. Số thập phân
HANG_TP = {1: "hàng phần mười", 2: "hàng phần trăm", 3: "hàng phần nghìn"}


def m_stp_hang():
    x = rd(3) + ri(1, 99)
    s = format(x.normalize(), "f")
    ip, fp = s.split(".") if "." in s else (s, "")
    if len(fp) < 2:
        return None
    i = ri(1, len(fp))
    d = fp[i - 1]
    if d == "0" or (ip + fp).count(d) > 1:
        return None
    return mcq("Trong số %s, chữ số %s thuộc hàng nào?" % (sd(x), d), cap(HANG_TP[i]), [cap(v) for k, v in HANG_TP.items() if k != i] + ["Hàng đơn vị"],
               "Sau dấu phẩy: hàng phần mười, hàng phần trăm, hàng phần nghìn. Chữ số %s ở %s." % (d, HANG_TP[i]))


def m_stp_doc():
    w = ri(0, 99)
    p = ri(1, 3)
    f = ri(1, 10 ** p - 1)
    if f % 10 == 0:
        return None
    x = Dm(w) + Dm(f) / 10 ** p
    fs = str(f).rjust(p, "0")
    from vn_common import doc
    words = "%s phẩy %s" % (doc(w), " ".join(doc(int(c)) for c in fs) if fs.startswith("0") else doc(int(fs)))
    if ri(0, 1):
        return mcq("Số «%s» viết là số nào?" % words, sd(x), [sd(Dm(w) + Dm(f) / 10 ** (p + 1)), sd(Dm(w) + Dm(f) / 10 ** (p - 1)) if p > 1 else sd(Dm(w * 10 + f)), sd(Dm(w + 1) + Dm(f) / 10 ** p)],
                   "Phần nguyên %d, phần thập phân %s: %s." % (w, fs, sd(x)))
    return mcq("Số %s đọc là gì?" % sd(x), cap(words), [cap("%s phẩy %s" % (doc(w + 1), doc(int(fs)))), cap("%s %s" % (doc(w), doc(int(fs)))), cap("%s phẩy %s" % (doc(int(fs)), doc(w))) if int(fs) != w else cap("%s phẩy %s" % (doc(w), doc(int(fs) + 1)))],
               "Đọc phần nguyên, đọc «phẩy», rồi đọc phần thập phân.")


def m_stp_ss():
    x = rd(ri(1, 3)) + ri(0, 20)
    y = x + ch([Dm("0.1"), Dm("-0.1"), Dm("0.01"), Dm("-0.01"), Dm("0.09"), Dm("-0.9"), Dm(0)])
    if y < 0:
        return None
    if ri(0, 2) == 0:
        y = Dm(format(x.normalize(), "f") + "0")
    sg = "&gt;" if x > y else "&lt;" if x < y else "="
    right = "%s %s %s" % (sd(x), sg, sd(y) if sg != "=" else format(y, "f").replace(".", ","))
    ys = sd(y) if sg != "=" else format(y, "f").replace(".", ",")
    return mcq("So sánh: %s … %s" % (sd(x), ys), "%s %s %s" % (sd(x), sg, ys), ["%s %s %s" % (sd(x), s_, ys) for s_ in ("&gt;", "&lt;", "=") if s_ != sg] + ["Không so sánh được"],
               "So sánh phần nguyên, rồi lần lượt hàng phần mười, phần trăm… Viết thêm chữ số 0 vào cuối phần thập phân thì giá trị không đổi.")


def m_lam_tron_tp():
    x = rd(3) + ri(0, 50)
    p = ch([0, 1, 2])
    names = {0: "số tự nhiên gần nhất", 1: "hàng phần mười", 2: "hàng phần trăm"}
    q = x.quantize(Dm(1) / 10 ** p, rounding="ROUND_HALF_UP")
    down = x.quantize(Dm(1) / 10 ** p, rounding="ROUND_DOWN")
    up = down + Dm(1) / 10 ** p
    if x == down:
        return None
    st = Dm(1) / 10 ** p
    k_ = lambda y: sd(y) if p == 0 else format(y.quantize(st), "f").replace(".", ",")
    w = [k_(up if q == down else down), k_(q + st * 2), k_(q - st) if q - st > 0 else k_(q + st * 3)]
    if p < 2:
        w.append(sd(x.quantize(st / 10, rounding="ROUND_HALF_UP")))
    return mcq("Làm tròn số %s đến %s." % (sd(x), names[p]), k_(q), w,
               "Xét chữ số ngay sau hàng cần làm tròn: từ 5 trở lên thì làm tròn lên. Kết quả %s." % k_(q))


def u2():
    return U("so-thap-phan", "S",
             "Nhận biết số thập phân; đọc, viết số thập phân; hàng của số thập phân; số thập phân bằng nhau.",
             "Số thập phân: đọc, viết, các hàng", "Số thập phân",
             "Phiếu bài tập Toán lớp 5: khái niệm số thập phân, đọc viết số thập phân, hàng phần mười, phần trăm, phần nghìn. 100 câu có đáp án.",
             "Trước dấu phẩy: phần nguyên; sau: phần thập phân", "0,1 = 1/10; 0,01 = 1/100; 0,001 = 1/1000.",
             ["Số thập phân gồm phần nguyên và phần thập phân, ngăn cách bởi dấu phẩy.",
              "Sau dấu phẩy là hàng phần mười, phần trăm, phần nghìn.",
              "Viết thêm (hoặc bỏ đi) chữ số 0 ở tận cùng bên phải phần thập phân, giá trị không đổi: 2,5 = 2,50."],
             [("Đọc số 12,05.", ["Phần nguyên 12, phần thập phân 05."], "Mười hai phẩy không năm."),
              ("Trong 3,746, chữ số 4 thuộc hàng nào?", ["7 phần mười, 4 phần trăm, 6 phần nghìn."], "Hàng phần trăm.")],
             [("Viết «hai phẩy không năm» thành 2,5", "Phải là 2,05."),
              ("Cho 0,5 &lt; 0,45 vì 5 &lt; 45", "So sánh từng hàng: 5 phần mười &gt; 4 phần mười nên 0,5 &gt; 0,45.")],
             [("Vì sao Việt Nam dùng dấu phẩy?", "Ở Việt Nam, dấu phẩy ngăn cách phần nguyên và phần thập phân: 2,5 (hai phẩy năm)."),
              ("Số thập phân dùng ở đâu?", "Cân nặng 2,5 kg, chiều cao 1,35 m, giá 12,5 nghìn đồng…")],
             [("Đọc, viết số thập phân", [(named(m_stp_doc, "stp_doc"), 20)]),
              ("Các hàng", [(named(m_stp_hang, "stp_hang"), 20)]),
              ("Phân số thập phân và số thập phân", [(named(m_ptp, "ptp"), 20)]),
              ("Luyện tập", [(named(m_stp_doc, "stp_doc"), 10), (named(m_stp_hang, "stp_hang"), 10)]),
              ("Luyện tập chung", [(named(m_stp_doc, "stp_doc"), 10), (named(m_ptp, "ptp"), 10)])])


def u3():
    return U("so-sanh-lam-tron-so-thap-phan", "S",
             "So sánh, sắp xếp các số thập phân; làm tròn số thập phân đến số tự nhiên, hàng phần mười, hàng phần trăm.",
             "So sánh và làm tròn số thập phân", "So sánh, làm tròn số thập phân",
             "Phiếu bài tập Toán lớp 5: so sánh số thập phân, sắp xếp, làm tròn số thập phân đến số tự nhiên, phần mười, phần trăm. 100 câu có đáp án.",
             "So sánh phần nguyên trước, rồi từng hàng thập phân", "Làm tròn: chữ số sau hàng cần làm tròn ≥ 5 thì làm tròn lên.",
             ["Số nào có phần nguyên lớn hơn thì lớn hơn.",
              "Phần nguyên bằng nhau: so sánh lần lượt hàng phần mười, phần trăm, phần nghìn.",
              "Làm tròn đến hàng phần mười: xét chữ số hàng phần trăm."],
             [("So sánh 8,45 và 8,5.", ["Phần nguyên bằng nhau.", "Phần mười: 4 &lt; 5."], "8,45 &lt; 8,5."),
              ("Làm tròn 3,476 đến hàng phần trăm.", ["Chữ số phần nghìn là 6 ≥ 5."], "3,48.")],
             [("Cho 8,45 &gt; 8,5 vì 45 &gt; 5", "So sánh từng hàng: 4 phần mười &lt; 5 phần mười."),
              ("Làm tròn rồi giữ thêm chữ số", "Bỏ các chữ số sau hàng làm tròn.")],
             [("2,5 và 2,50 có bằng nhau không?", "Bằng nhau, vì thêm chữ số 0 ở cuối phần thập phân không làm đổi giá trị."),
              ("Làm tròn số thập phân để làm gì?", "Để ước lượng, ví dụ 12,48 kg khoảng 12,5 kg.")],
             [("So sánh số thập phân", [(named(m_stp_ss, "stp_ss"), 20)]),
              ("Làm tròn số thập phân", [(named(m_lam_tron_tp, "lam_tron_tp"), 20)]),
              ("Sắp xếp", [(named(m_xep_tp, "xep_tp"), 20)]),
              ("Luyện tập", [(named(m_stp_ss, "stp_ss"), 10), (named(m_lam_tron_tp, "lam_tron_tp"), 10)]),
              ("Luyện tập chung", [(named(m_xep_tp, "xep_tp"), 10), (named(m_lam_tron_tp, "lam_tron_tp"), 10)])])


def m_xep_tp():
    base = ri(0, 9)
    xs = list({base + rd(ri(1, 3)) % 2 for _ in range(6)})
    xs = [x.normalize() for x in xs]
    if len(set(xs)) < 4:
        return None
    xs = sorted(R_sample(xs, 4))
    import vn_common as C
    sh = xs[:]
    C.R.shuffle(sh)
    up = ri(0, 1)
    r = xs if up else xs[::-1]
    J = lambda ys: "; ".join(sd(y) for y in ys)
    return mcq("Xếp các số %s theo thứ tự %s." % (J(sh), "từ bé đến lớn" if up else "từ lớn đến bé"), J(r), [J(r[::-1]), J([r[1], r[0], r[2], r[3]]), J([r[0], r[2], r[1], r[3]])],
               "So sánh từng cặp: %s." % J(r))


# ------------------------------------------------------------ 4. Viết số đo dưới dạng số thập phân; ha, km²
def m_doi_tp():
    rows = [("m", "cm", 100, "dài"), ("m", "dm", 10, "dài"), ("km", "m", 1000, "dài"), ("kg", "g", 1000, "nặng"), ("tấn", "kg", 1000, "nặng"),
            ("tạ", "kg", 100, "nặng"), ("l", "ml", 1000, "lít")]
    big, small, f, _ = ch(rows)
    a, b = ri(1, 30), ri(1, f - 1)
    if b % 10 == 0 and f > 10:
        return None
    x = Dm(a) + Dm(b) / f
    return mcq("Viết số đo dưới dạng số thập phân: %d %s %d %s = ? %s" % (a, big, b, small, big), "%s %s" % (sd(x), big),
               ["%s %s" % (sd(Dm(a) + Dm(b) / (f * 10)), big), "%s %s" % (sd(Dm(a) + Dm(b) / (f // 10)) if f > 10 else sd(Dm(a * 10 + b)), big), "%d,%d %s" % (a, b, big) if len(str(b)) != len(str(f)) - 1 else "%s %s" % (sd(x + 1), big)],
               "1 %s = %s %s nên %d %s = %s %s. Vậy %d %s %d %s = %s %s." % (small, sd(Dm(1) / f), big, b, small, sd(Dm(b) / f), big, a, big, b, small, sd(x), big))


def m_ha():
    k = ri(0, 3)
    x = ri(1, 9)
    rows = [("%d ha = ? m²" % x, "%s m²" % num(x * 10000), ["%s m²" % num(x * 1000), "%s m²" % num(x * 100), "%s m²" % num(x * 100000)], "1 ha = 10 000 m²."),
            ("%d km² = ? ha" % x, "%s ha" % num(x * 100), ["%s ha" % num(x * 10), "%s ha" % num(x * 1000), "%s ha" % num(x * 10000)], "1 km² = 100 ha."),
            ("%d km² = ? m²" % x, "%s m²" % num(x * 1000000), ["%s m²" % num(x * 100000), "%s m²" % num(x * 10000), "%s m²" % num(x * 1000)], "1 km² = 1 000 000 m²."),
            ("%s m² = ? ha" % num(x * 10000), "%d ha" % x, ["%d ha" % (x * 10), "%d ha" % (x * 100), "%s ha" % sd(Dm(x) / 10)], "10 000 m² = 1 ha.")]
    q, a, w, e = rows[k]
    return mcq("Đổi: " + q, a, w, e)


def u4():
    return U("viet-so-do-duoi-dang-so-thap-phan-hec-ta", "H",
             "Viết số đo độ dài, khối lượng, dung tích dưới dạng số thập phân; nhận biết héc-ta, ki-lô-mét vuông và quan hệ với mét vuông.",
             "Viết số đo dưới dạng số thập phân. Héc-ta", "Số đo dạng số thập phân, héc-ta",
             "Phiếu bài tập Toán lớp 5: viết số đo độ dài, khối lượng dưới dạng số thập phân, héc-ta, ki-lô-mét vuông, đổi đơn vị diện tích. 100 câu có đáp án.",
             "Đổi đơn vị bé ra đơn vị lớn bằng phân số thập phân", "1 ha = 10 000 m²; 1 km² = 100 ha.",
             ["Viết đơn vị bé thành phân số (thập phân) của đơn vị lớn: 25 cm = 25/100 m = 0,25 m.",
              "3 m 25 cm = 3,25 m; 2 kg 50 g = 2,05 kg.",
              "1 ha = 10 000 m²; 1 km² = 100 ha = 1 000 000 m²."],
             [("5 m 7 cm = ? m", ["7 cm = 7/100 m = 0,07 m."], "5,07 m."),
              ("3 ha = ? m²", ["1 ha = 10 000 m²."], "30 000 m².")],
             [("5 m 7 cm = 5,7 m", "7 cm là 7 phần trăm mét: 5,07 m."),
              ("1 ha = 1000 m²", "1 ha = 10 000 m² (hình vuông cạnh 100 m).")],
             [("Héc-ta dùng để đo gì?", "Đo diện tích ruộng, vườn, rừng."),
              ("Làm sao không nhầm số chữ số 0?", "Nhớ: hai đơn vị độ dài liền nhau gấp 10 lần; đơn vị diện tích liền nhau gấp 100 lần.")],
             [("Số đo độ dài", [(named(m_doi_tp, "doi_tp"), 20)]),
              ("Số đo khối lượng, dung tích", [(named(m_doi_tp, "doi_tp"), 20)]),
              ("Héc-ta, ki-lô-mét vuông", [(named(m_ha, "ha"), 20)]),
              ("Luyện tập", [(named(m_doi_tp, "doi_tp"), 10), (named(m_ha, "ha"), 10)]),
              ("Luyện tập chung", [(named(m_doi_tp, "doi_tp"), 14), (named(m_ha, "ha"), 6)])])


# ------------------------------------------------------------ 5-7. Phép tính với số thập phân
def tp_op(op, p1=2, p2=2):
    def mk():
        a, b = rd(ri(1, p1)) + ri(0, 90), rd(ri(1, p2)) + ri(0, 50)
        if op == "+":
            r = a + b
            w = [r + Dm("0.1"), r - Dm("0.01") if r > Dm("0.01") else r + Dm("0.01"), a + b * 10, r + 1]
        elif op == "-":
            if a <= b:
                a, b = b, a
            if a == b:
                return None
            r = a - b
            w = [r + Dm("0.1"), r + Dm("0.01"), a + b, r + 1 if r < 1 else r - 1]
        elif op == "×":
            b = Dm(ri(2, 99)) / ch([1, 10, 100]) if ri(0, 1) else Dm(ri(2, 9))
            a = rd(ri(1, 2)) + ri(0, 20)
            r = a * b
            w = [r * 10, r / 10, a + b, r + 1]
        else:
            b = ch([Dm(ri(2, 9)), Dm(ri(2, 9)) / 10, Dm(ri(11, 25)) / 10])
            q = rd(ri(1, 2)) + ri(0, 30)
            a = q * b
            r = q
            w = [q * 10, q / 10, a * b if a * b < 10000 else q + 1, q + 1]
        if r <= 0:
            return None
        sym = {"+": "+", "-": "−", "×": "×", ":": ":"}[op]
        return mcq("Tính: %s %s %s" % (sd(a), sym, sd(b)), sd(r), [sd(x) for x in w if x > 0 and x != r],
                   {"+": "Đặt thẳng các dấu phẩy, cộng như số tự nhiên, đặt dấu phẩy thẳng cột.",
                    "-": "Đặt thẳng các dấu phẩy, trừ như số tự nhiên, đặt dấu phẩy thẳng cột.",
                    "×": "Nhân như số tự nhiên, rồi tách ở tích số chữ số phần thập phân bằng tổng số chữ số phần thập phân của hai thừa số.",
                    ":": "Nếu số chia là số thập phân, dời dấu phẩy ở cả số bị chia và số chia sang phải cùng số chữ số rồi chia."}[op] + " Kết quả %s." % sd(r))
    return named(mk, "tp" + op)


def m_nhan10_tp():
    a = rd(ri(1, 3)) + ri(0, 99)
    k = ch([10, 100, 1000])
    if ri(0, 1):
        return mcq("Tính nhẩm: %s × %s" % (sd(a), num(k)), sd(a * k), [sd(a * k / 10), sd(a * k * 10), sd(a + k)],
                   "Nhân với %s: dời dấu phẩy sang phải %d chữ số." % (num(k), len(str(k)) - 1))
    return mcq("Tính nhẩm: %s : %s" % (sd(a), num(k)), sd(a / k), [sd(a / k * 10), sd(a / k / 10), sd(a * k)],
               "Chia cho %s: dời dấu phẩy sang trái %d chữ số." % (num(k), len(str(k)) - 1))


def m_tp_bai(op):
    def mk():
        A = name()
        if op == "+":
            a, b = rd(1) + ri(1, 30), rd(1) + ri(1, 30)
            t = ch(["Buổi sáng cửa hàng bán được {a} kg đường, buổi chiều bán được {b} kg. Hỏi cả ngày bán được bao nhiêu ki-lô-gam đường?",
                    "Đoạn đường thứ nhất dài {a} km, đoạn thứ hai dài {b} km. Hỏi cả hai đoạn dài bao nhiêu ki-lô-mét?"])
            u_ = "kg" if "kg" in t else "km"
            return mcq(t.format(a=sd(a), b=sd(b)), "%s %s" % (sd(a + b), u_), ["%s %s" % (sd(x), u_) for x in (abs(a - b), a + b + 1, a + b - Dm("0.1"))],
                       "%s + %s = %s (%s)." % (sd(a), sd(b), sd(a + b), u_))
        if op == "-":
            a, b = rd(2) + ri(20, 60), rd(1) + ri(1, 19)
            t = ch(["Một can có {a} l dầu, đã dùng {b} l. Hỏi can còn lại bao nhiêu lít dầu?",
                    "Thùng hàng nặng {a} kg, lấy ra {b} kg. Hỏi thùng hàng còn lại bao nhiêu ki-lô-gam?"])
            u_ = "l" if " l " in t else "kg"
            return mcq(t.format(a=sd(a), b=sd(b)), "%s %s" % (sd(a - b), u_), ["%s %s" % (sd(x), u_) for x in (a + b, a - b + 1, a - b - Dm("0.1"))],
                       "%s − %s = %s (%s)." % (sd(a), sd(b), sd(a - b), u_))
        if op == "×":
            p = rd(1) + ri(5, 40)
            n = ri(2, 9)
            return mcq("Mỗi mét vải giá %s nghìn đồng. Hỏi mua %d m vải hết bao nhiêu nghìn đồng?" % (sd(p), n), "%s nghìn đồng" % sd(p * n),
                       ["%s nghìn đồng" % sd(x) for x in (p + n, p * n * 10, p * (n + 1))], "%s × %d = %s (nghìn đồng)." % (sd(p), n, sd(p * n)))
        q = rd(1) + ri(1, 20)
        n = ri(2, 9)
        return mcq("Có %s l nước mắm rót đều vào %d chai. Hỏi mỗi chai có bao nhiêu lít?" % (sd(q * n), n), "%s l" % sd(q),
                   ["%s l" % sd(x) for x in (q * 10, q + 1, q * n - n)], "%s : %d = %s (l)." % (sd(q * n), n, sd(q)))
    return named(mk, "tpb" + op)


def u5():
    return U("cong-tru-so-thap-phan", "S",
             "Cộng, trừ các số thập phân; tính chất của phép cộng; tính nhẩm; giải bài toán.",
             "Phép cộng, phép trừ số thập phân", "Cộng, trừ số thập phân",
             "Phiếu bài tập Toán lớp 5: cộng, trừ số thập phân, đặt tính thẳng dấu phẩy, tính thuận tiện, bài toán. 100 câu có đáp án.",
             "Đặt các dấu phẩy thẳng cột", "Thiếu chữ số ở phần thập phân thì coi như viết thêm chữ số 0.",
             ["Đặt tính sao cho các dấu phẩy thẳng cột (hàng thẳng hàng).",
              "Cộng, trừ như số tự nhiên.",
              "Viết dấu phẩy ở kết quả thẳng cột với các dấu phẩy."],
             [("15,6 + 2,47 = ?", ["15,60 + 2,47.", "Cộng như số tự nhiên: 1560 + 247 = 1807."], "18,07."),
              ("8 − 2,35 = ?", ["8,00 − 2,35."], "5,65.")],
             [("Đặt thẳng chữ số cuối: 15,6 + 2,47 = 4,03", "Phải thẳng dấu phẩy, không thẳng chữ số cuối."),
              ("8 − 2,35 = 6,35", "Viết 8 = 8,00 rồi trừ: 5,65.")],
             [("Tính chất giao hoán, kết hợp có đúng với số thập phân không?", "Đúng, giống với số tự nhiên."),
              ("Cộng số tự nhiên với số thập phân thế nào?", "Viết số tự nhiên với dấu phẩy và các chữ số 0: 5 = 5,0.")],
             [("Phép cộng", [(tp_op("+"), 20)]),
              ("Phép trừ", [(tp_op("-"), 20)]),
              ("Luyện tập", [(tp_op("+", 3, 1), 10), (tp_op("-", 1, 3), 10)]),
              ("Bài toán cộng", [(m_tp_bai("+"), 20)]),
              ("Bài toán trừ", [(m_tp_bai("-"), 20)])])


def u6():
    return U("nhan-so-thap-phan", "S",
             "Nhân số thập phân với số tự nhiên, với số thập phân; nhân nhẩm với 10, 100, 1000…; giải bài toán.",
             "Phép nhân số thập phân", "Nhân số thập phân",
             "Phiếu bài tập Toán lớp 5: nhân số thập phân với số tự nhiên, với số thập phân, nhân nhẩm với 10, 100, 1000, bài toán. 100 câu có đáp án.",
             "Nhân như số tự nhiên rồi đếm chữ số thập phân", "Nhân với 10, 100, 1000: dời dấu phẩy sang phải 1, 2, 3 chữ số.",
             ["Nhân như nhân số tự nhiên.",
              "Đếm tổng số chữ số ở phần thập phân của hai thừa số.",
              "Dùng dấu phẩy tách ở tích ra bấy nhiêu chữ số kể từ phải sang trái."],
             [("2,35 × 4 = ?", ["235 × 4 = 940.", "Tách 2 chữ số: 9,40."], "9,4."),
              ("1,2 × 0,5 = ?", ["12 × 5 = 60.", "Tách 2 chữ số: 0,60."], "0,6.")],
             [("Chỉ đếm chữ số thập phân của một thừa số", "Đếm tổng cả hai thừa số."),
              ("2,35 × 10 = 2,350", "Nhân với 10 thì dời dấu phẩy sang phải: 23,5.")],
             [("Nhân với 0,1; 0,01 thế nào?", "Dời dấu phẩy sang trái 1, 2 chữ số: 23,5 × 0,1 = 2,35."),
              ("Tích có thể nhỏ hơn thừa số không?", "Có, khi nhân với số bé hơn 1: 8 × 0,5 = 4.")],
             [("Nhân với số tự nhiên", [(tp_op("×"), 20)]),
              ("Nhân, chia nhẩm với 10, 100, 1000", [(named(m_nhan10_tp, "nhan10_tp"), 20)]),
              ("Nhân với số thập phân", [(tp_op("×"), 20)]),
              ("Luyện tập", [(tp_op("×"), 10), (named(m_nhan10_tp, "nhan10_tp"), 10)]),
              ("Bài toán", [(m_tp_bai("×"), 20)])])


def u7():
    return U("chia-so-thap-phan", "S",
             "Chia số thập phân cho số tự nhiên, chia số tự nhiên cho số thập phân, chia số thập phân cho số thập phân; chia nhẩm cho 10, 100, 1000; giải bài toán.",
             "Phép chia số thập phân", "Chia số thập phân",
             "Phiếu bài tập Toán lớp 5: chia số thập phân cho số tự nhiên, cho số thập phân, chia nhẩm cho 10, 100, 1000, bài toán. 100 câu có đáp án.",
             "Dời dấu phẩy để số chia thành số tự nhiên", "Dời dấu phẩy ở số bị chia sang phải bấy nhiêu chữ số.",
             ["Chia số thập phân cho số tự nhiên: chia như số tự nhiên, khi hạ chữ số đầu tiên của phần thập phân thì đánh dấu phẩy ở thương.",
              "Số chia có n chữ số thập phân: dời dấu phẩy ở cả số bị chia và số chia sang phải n chữ số rồi chia.",
              "Chia cho 10, 100, 1000: dời dấu phẩy sang trái 1, 2, 3 chữ số."],
             [("8,4 : 4 = ?", ["84 : 4 = 21, có 1 chữ số thập phân."], "2,1."),
              ("6,25 : 2,5 = ?", ["Dời dấu phẩy: 62,5 : 25.", "62,5 : 25 = 2,5."], "2,5.")],
             [("Quên dời dấu phẩy ở số bị chia", "Dời ở số chia bao nhiêu chữ số thì số bị chia cũng dời bấy nhiêu."),
              ("Quên đánh dấu phẩy ở thương", "Hạ chữ số phần thập phân đầu tiên thì đánh dấu phẩy ở thương.")],
             [("Chia hết mà vẫn còn dư thì sao?", "Viết thêm chữ số 0 vào bên phải số dư và chia tiếp."),
              ("Thương có thể lớn hơn số bị chia không?", "Có, khi chia cho số bé hơn 1: 2 : 0,5 = 4.")],
             [("Chia cho số tự nhiên", [(tp_op(":"), 20)]),
              ("Chia nhẩm cho 10, 100, 1000", [(named(m_nhan10_tp, "nhan10_tp"), 20)]),
              ("Chia cho số thập phân", [(tp_op(":"), 20)]),
              ("Luyện tập", [(tp_op(":"), 10), (tp_op("×"), 10)]),
              ("Bài toán", [(m_tp_bai(":"), 20)])])


# ------------------------------------------------------------ 8-10. Tam giác, hình thang, hình tròn
def tri_svg(a, h, unit="cm"):
    sc = min(200 / a, 160 / h, 14)
    W, H = a * sc, h * sc
    off = ri(0, int(W))
    pts = [(20, 20 + H), (20 + W, 20 + H), (20 + off, 20)]
    s = ["<polygon points='%s' fill='%s' stroke='%s' stroke-width='2'/>" % (" ".join("%.0f,%.0f" % p for p in pts), FILL, GREEN),
         line(20 + off, 20, 20 + off, 20 + H, RED, 1.6, "stroke-dasharray='5 4'"),
         text(20 + W / 2, 20 + H + 18, "%s %s" % (sd(a), unit), 13, col=INK), text(26 + off, 20 + H / 2, "%s %s" % (sd(h), unit), 13, anchor="start", col=RED)]
    return pic(svg_wrap(int(W) + 90, int(H) + 44, "".join(s), "hình tam giác"), "hình tam giác có đáy %s và chiều cao %s" % (sd(a), sd(h)))


def m_dt_tg():
    a, h = ri(3, 20), ri(2, 15)
    if (a * h) % 2 and ri(0, 1):
        return None
    S = Fr(a * h, 2)
    f = tri_svg(a, h) if ri(0, 1) else ""
    return mcq("Tính diện tích hình tam giác có độ dài đáy %d cm và chiều cao %d cm.%s" % (a, h, f), "%s cm²" % sd(Dm(a * h) / 2),
               ["%s cm²" % num(a * h), "%s cm²" % sd(Dm(a + h) / 2 * 2), "%s cm" % sd(Dm(a * h) / 2)], "S = đáy × chiều cao : 2 = %d × %d : 2 = %s (cm²)." % (a, h, sd(Dm(a * h) / 2)))


def m_dt_thang():
    a, b, h = ri(4, 25), ri(2, 20), ri(2, 15)
    if a <= b:
        return None
    S = Dm((a + b) * h) / 2
    return mcq("Tính diện tích hình thang có hai đáy %d m và %d m, chiều cao %d m." % (a, b, h), "%s m²" % sd(S),
               ["%s m²" % num((a + b) * h), "%s m²" % sd(Dm(a * b * h) / 2), "%s m²" % num(a + b + h)], "S = (đáy lớn + đáy bé) × chiều cao : 2 = (%d + %d) × %d : 2 = %s (m²)." % (a, b, h, sd(S)))


def m_tron():
    r = ch([ri(1, 20), Dm(ri(5, 99)) / 10])
    k = ri(0, 2)
    pi = Dm("3.14")
    if k == 0:
        C = 2 * Dm(r) * pi
        return mcq("Tính chu vi hình tròn có bán kính %s cm." % sd(r), "%s cm" % sd(C), ["%s cm" % sd(x) for x in (Dm(r) * pi, Dm(r) * Dm(r) * pi, C + 1)],
                   "C = r × 2 × 3,14 = %s × 2 × 3,14 = %s (cm)." % (sd(r), sd(C)))
    if k == 1:
        d = 2 * Dm(r)
        C = d * pi
        return mcq("Tính chu vi hình tròn có đường kính %s cm." % sd(d), "%s cm" % sd(C), ["%s cm" % sd(x) for x in (C * 2, d * d * pi, C + 1)],
                   "C = d × 3,14 = %s × 3,14 = %s (cm)." % (sd(d), sd(C)))
    S = Dm(r) * Dm(r) * pi
    return mcq("Tính diện tích hình tròn có bán kính %s cm." % sd(r), "%s cm²" % sd(S), ["%s cm²" % sd(x) for x in (Dm(r) * 2 * pi, S * 2, Dm(r) * pi)],
               "S = r × r × 3,14 = %s × %s × 3,14 = %s (cm²)." % (sd(r), sd(r), sd(S)))


def _ok(d):
    """小数 2 桁までで割り切れる数だけ"""
    return d == d.quantize(Dm("0.01"))


def _c(xs, u):
    return ["%s %s" % (sd(x), u) for x in xs if _ok(Dm(x)) and Dm(x) > 0]


def m_tg_h():
    """Biết diện tích và đáy → tìm chiều cao (hoặc đáy)."""
    a, h = ri(3, 24), ri(2, 18)
    S = Dm(a * h) / 2
    if ri(0, 1):
        return mcq("Hình tam giác có diện tích %s cm² và độ dài đáy %d cm. Chiều cao của hình tam giác là bao nhiêu?" % (sd(S), a),
                   "%d cm" % h, _c([S / a, S * 2, S - a if S > a else S + a, h * 2], "cm"),
                   "Chiều cao = diện tích × 2 : đáy = %s × 2 : %d = %d (cm)." % (sd(S), a, h))
    return mcq("Hình tam giác có diện tích %s cm² và chiều cao %d cm. Độ dài đáy là bao nhiêu?" % (sd(S), h),
               "%d cm" % a, _c([S / h, S * 2, S + h, a * 2], "cm"),
               "Đáy = diện tích × 2 : chiều cao = %s × 2 : %d = %d (cm)." % (sd(S), h, a))


_PYTH = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20), (7, 24, 25), (15, 20, 25), (10, 24, 26), (20, 21, 29)]


def m_tg_vuong():
    """Tam giác vuông: chọn đúng hai cạnh góc vuông."""
    a, b, c = ch(_PYTH)
    k = ri(1, 3)
    a, b, c = a * k, b * k, c * k
    if c > 60:
        return None
    S = Dm(a * b) / 2
    return mcq("Tam giác vuông ABC (góc A vuông) có AB = %d cm, AC = %d cm, BC = %d cm. Diện tích tam giác ABC là bao nhiêu?" % (a, b, c),
               "%s cm²" % sd(S), ["%s cm²" % sd(Dm(a * c) / 2), "%s cm²" % num(a * b), "%s cm²" % sd(Dm(b * c) / 2), "%s cm²" % num(a + b + c)],
               "Hai cạnh góc vuông AB và AC là đáy và chiều cao: %d × %d : 2 = %s (cm²). BC là cạnh huyền, không dùng." % (a, b, sd(S)))


_TG_CTX = [("Một mảnh đất", "m"), ("Một lá cờ", "dm"), ("Một tấm biển báo", "dm"), ("Một mảnh vườn", "m"), ("Một miếng bìa", "cm"), ("Một cánh buồm", "dm")]


def m_tg_loi():
    """Bài toán có lời: chiều cao bằng một phần đáy."""
    ctx, u = ch(_TG_CTX)
    p, q = ch([(1, 2), (2, 3), (3, 4), (3, 5), (4, 5), (1, 3)])
    a = q * ri(2, 9 if u == "m" else 6)
    h = a * p // q
    S = Dm(a * h) / 2
    return mcq("%s hình tam giác có đáy %d %s, chiều cao bằng %s đáy. Tính diện tích %s đó." % (ctx, a, u, fr(p, q), ctx.split(" ", 1)[1]),
               "%s %s²" % (sd(S), u), ["%s %s²" % (num(a * h), u), "%s %s²" % (sd(Dm(a * a) / 2), u), "%s %s²" % (sd(Dm(a + h) * 2), u)],
               "Chiều cao: %d × %s = %d (%s). Diện tích: %d × %d : 2 = %s (%s²)." % (a, fr(p, q), h, u, a, h, sd(S), u))


def m_tg_dv():
    """Đáy và chiều cao khác đơn vị."""
    a_dm, h_cm = ri(2, 9), ri(11, 45)
    S = Dm(a_dm * 10 * h_cm) / 2
    return mcq("Hình tam giác có đáy %d dm và chiều cao %d cm. Diện tích là bao nhiêu xăng-ti-mét vuông?" % (a_dm, h_cm),
               "%s cm²" % sd(S), ["%s cm²" % sd(Dm(a_dm * h_cm) / 2), "%s cm²" % num(a_dm * 10 * h_cm), "%s cm²" % sd(Dm(a_dm + h_cm) * 10)],
               "Đổi %d dm = %d cm. Diện tích: %d × %d : 2 = %s (cm²)." % (a_dm, a_dm * 10, a_dm * 10, h_cm, sd(S)))


def m_tg_ss():
    """Tam giác nào có diện tích lớn nhất?"""
    xs = set()
    while len(xs) < 4:
        xs.add((ri(3, 15), ri(3, 15)))
    xs = sorted(xs)
    S = [x[0] * x[1] for x in xs]
    if len(set(S)) < 4:
        return None
    i = S.index(max(S))
    opt = ["đáy %d cm, cao %d cm" % x for x in xs]
    j = [x[0] + x[1] for x in xs].index(max(x[0] + x[1] for x in xs))
    return mcq("Trong bốn hình tam giác sau, hình nào có diện tích lớn nhất? (1) %s; (2) %s; (3) %s; (4) %s." % tuple(opt), opt[i], [o for k, o in enumerate(opt) if k != i],
               "Diện tích lần lượt: %s. Lớn nhất: %s." % ("; ".join("%s cm²" % sd(Dm(s) / 2) for s in S), opt[i]))


def m_thang_h():
    """Biết diện tích và hai đáy → chiều cao; biết diện tích, chiều cao, một đáy → đáy kia."""
    a, b, h = ri(6, 30), ri(2, 20), ri(2, 16)
    if a <= b:
        return None
    S = Dm((a + b) * h) / 2
    if ri(0, 1):
        return mcq("Hình thang có diện tích %s m², hai đáy %d m và %d m. Chiều cao của hình thang là bao nhiêu?" % (sd(S), a, b),
                   "%d m" % h, _c([S / (a + b), S * 2 / a, S * 2 / b, S * 2 / (a - b), h * 2], "m")[:3],
                   "Chiều cao = diện tích × 2 : (tổng hai đáy) = %s × 2 : %d = %d (m)." % (sd(S), a + b, h))
    return mcq("Hình thang có diện tích %s m², chiều cao %d m và đáy lớn %d m. Đáy bé dài bao nhiêu?" % (sd(S), h, a),
               "%d m" % b, _c([a + b, S / h - a, S * 2 / h, a - b], "m")[:3],
               "Tổng hai đáy = %s × 2 : %d = %d (m). Đáy bé = %d − %d = %d (m)." % (sd(S), h, a + b, a + b, a, b))


def m_thang_loi():
    """Thửa ruộng hình thang: tính thu hoạch."""
    b = ri(3, 12) * 5
    a = b + ri(2, 8) * 5
    h = ri(2, 10) * 5
    S = (a + b) * h // 2
    if (a + b) * h % 2:
        return None
    kg = ch([50, 60, 64, 70, 75, 80])
    tot = S * kg // 100
    if S * kg % 100:
        return None
    return mcq("Một thửa ruộng hình thang có đáy lớn %d m, đáy bé %d m, chiều cao %d m. Cứ 100 m² thu được %d kg thóc. "
               "Cả thửa ruộng thu được bao nhiêu ki-lô-gam thóc?" % (a, b, h, kg),
               "%s kg" % num(tot), ["%s kg" % num(S * kg), "%s kg" % num(tot * 2), "%s kg" % sd(Dm(S) * kg / 1000)],
               "Diện tích: (%d + %d) × %d : 2 = %s (m²). Thóc: %s : 100 × %d = %s (kg)." % (a, b, h, num(S), num(S), kg, num(tot)))


def m_thang_tb():
    """Đáy bé bằng một phần đáy lớn, chiều cao bằng trung bình cộng hai đáy…"""
    q, p = ch([(3, 2), (4, 3), (5, 3), (5, 4), (2, 1)])
    a = q * ri(2, 8)
    b = a * p // q
    h = (a + b) // 2 if (a + b) % 2 == 0 else None
    if h is None:
        return None
    S = Dm((a + b) * h) / 2
    return mcq("Hình thang có đáy lớn %d cm, đáy bé bằng %s đáy lớn, chiều cao bằng trung bình cộng của hai đáy. Tính diện tích hình thang." % (a, fr(p, q)),
               "%s cm²" % sd(S), ["%s cm²" % num((a + b) * h), "%s cm²" % sd(Dm(a * b) / 2), "%s cm²" % sd(Dm(a + b) * a / 2)],
               "Đáy bé: %d × %s = %d (cm). Chiều cao: (%d + %d) : 2 = %d (cm). Diện tích: (%d + %d) × %d : 2 = %s (cm²)." % (
                   a, fr(p, q), b, a, b, h, a, b, h, sd(S)))


def m_thang_tp():
    """Hai đáy là số thập phân."""
    a, b = Dm(ri(30, 120)) / 10, Dm(ri(10, 90)) / 10
    h = ri(2, 12)
    if a <= b:
        return None
    S = (a + b) * h / 2
    return mcq("Tính diện tích hình thang có đáy lớn %s dm, đáy bé %s dm, chiều cao %d dm." % (sd(a), sd(b), h), "%s dm²" % sd(S),
               ["%s dm²" % sd((a + b) * h), "%s dm²" % sd(a * b * h / 2), "%s dm²" % sd(a + b + h)],
               "S = (%s + %s) × %d : 2 = %s (dm²)." % (sd(a), sd(b), h, sd(S)))


HH5 = [("Hình tam giác có ba góc nhọn gọi là gì?", "Tam giác nhọn", ["Tam giác tù", "Tam giác vuông", "Tam giác đều có góc vuông"], "Ba góc đều nhọn: tam giác nhọn."),
       ("Hình tam giác có một góc vuông gọi là gì?", "Tam giác vuông", ["Tam giác nhọn", "Tam giác tù", "Tam giác bẹt"], "Có một góc vuông: tam giác vuông."),
       ("Hình tam giác có một góc tù gọi là gì?", "Tam giác tù", ["Tam giác nhọn", "Tam giác vuông", "Tam giác đều"], "Có một góc tù: tam giác tù."),
       ("Hình thang có mấy cặp cạnh đối diện song song?", "Một cặp", ["Hai cặp", "Không có cặp nào", "Ba cặp"], "Hình thang có một cặp cạnh đối diện song song (hai đáy)."),
       ("Hình thang có một cạnh bên vuông góc với hai đáy gọi là gì?", "Hình thang vuông", ["Hình chữ nhật", "Hình bình hành", "Hình thoi"], "Đó là hình thang vuông."),
       ("Đường kính của hình tròn dài gấp mấy lần bán kính?", "2 lần", ["3 lần", "3,14 lần", "4 lần"], "d = 2 × r."),
       ("Số 3,14 dùng khi tính gì của hình tròn?", "Chu vi và diện tích", ["Chỉ bán kính", "Chỉ đường kính", "Số cạnh"], "C = d × 3,14; S = r × r × 3,14."),
       ("Chiều cao của hình tam giác là gì?", "Đoạn thẳng từ một đỉnh vuông góc với cạnh đối diện", ["Cạnh dài nhất", "Đoạn nối hai đỉnh", "Đường kính"], "Chiều cao vuông góc với đáy."),
       ("Muốn tính diện tích hình tam giác, ta làm thế nào?", "Lấy đáy nhân chiều cao rồi chia 2", ["Lấy đáy nhân chiều cao", "Cộng ba cạnh", "Lấy đáy cộng chiều cao"], "S = a × h : 2."),
       ("Hình tròn có bao nhiêu bán kính?", "Vô số, đều bằng nhau", ["Chỉ 1", "Chỉ 2", "4 bán kính"], "Mọi bán kính của một hình tròn đều bằng nhau.")]


def u8():
    return U("hinh-tam-giac-dien-tich-hinh-tam-giac", "H",
             "Nhận biết hình tam giác (nhọn, vuông, tù), đáy và chiều cao; tính diện tích hình tam giác.",
             "Hình tam giác. Diện tích hình tam giác", "Diện tích hình tam giác",
             "Phiếu bài tập Toán lớp 5: hình tam giác, đáy và chiều cao, tam giác nhọn, vuông, tù, diện tích hình tam giác. 100 câu có hình và đáp án.",
             "S tam giác = đáy × chiều cao : 2", "Đáy và chiều cao phải cùng đơn vị đo.",
             ["Chiều cao là đoạn thẳng kẻ từ một đỉnh vuông góc với cạnh đối diện (đáy).",
              "Diện tích hình tam giác bằng độ dài đáy nhân chiều cao rồi chia 2.",
              "Tam giác vuông: hai cạnh góc vuông là đáy và chiều cao."],
             [("Đáy 8 cm, cao 5 cm.", ["8 × 5 = 40.", "40 : 2 = 20."], "20 cm²."),
              ("Tam giác vuông có hai cạnh góc vuông 6 cm và 4 cm.", ["6 × 4 : 2 = 12."], "12 cm².")],
             [("Quên chia 2", "Diện tích tam giác bằng một nửa hình chữ nhật cùng đáy, cùng chiều cao."),
              ("Lấy cạnh bên làm chiều cao", "Chiều cao phải vuông góc với đáy.")],
             [("Vì sao phải chia 2?", "Ghép hai tam giác giống nhau được hình bình hành có diện tích đáy × chiều cao."),
              ("Tam giác tù có chiều cao ở đâu?", "Chiều cao có thể nằm ngoài tam giác, kẻ đến phần kéo dài của đáy.")],
             [("Diện tích hình tam giác", [(named(m_dt_tg, "dt_tg"), 14), (named(m_tg_ss, "tg_ss"), 6)]),
              ("Các loại tam giác", [(named(_bank_h(HH5[:3] + HH5[7:9]), "hh5"), 5), (named(m_tg_vuong, "tg_vuong"), 8), (named(m_dt_tg, "dt_tg"), 7)]),
              ("Tìm đáy và chiều cao", [(named(m_tg_h, "tg_h"), 14), (named(m_dt_tg, "dt_tg"), 6)]),
              ("Đổi đơn vị", [(named(m_tg_dv, "tg_dv"), 12), (named(m_dt_tg, "dt_tg"), 8)]),
              ("Giải toán có lời văn", [(named(m_tg_loi, "tg_loi"), 10), (named(m_tg_h, "tg_h"), 4), (named(m_tg_vuong, "tg_vuong"), 3), (named(m_tg_ss, "tg_ss"), 3)])])


def u9():
    return U("hinh-thang-dien-tich-hinh-thang", "H",
             "Nhận biết hình thang, đáy lớn, đáy bé, chiều cao, hình thang vuông; tính diện tích hình thang.",
             "Hình thang. Diện tích hình thang", "Diện tích hình thang",
             "Phiếu bài tập Toán lớp 5: hình thang, hình thang vuông, đáy lớn, đáy bé, chiều cao, diện tích hình thang. 100 câu có đáp án.",
             "S thang = (đáy lớn + đáy bé) × cao : 2", "Hình thang có một cặp cạnh đối diện song song.",
             ["Hình thang có hai đáy song song; chiều cao là khoảng cách giữa hai đáy.",
              "Diện tích = (đáy lớn + đáy bé) × chiều cao : 2.",
              "Các số đo phải cùng đơn vị."],
             [("Đáy 12 m và 8 m, cao 5 m.", ["(12 + 8) × 5 = 100.", "100 : 2 = 50."], "50 m²."),
              ("Hình thang vuông đáy 6 cm, 4 cm, cao 3 cm.", ["(6 + 4) × 3 : 2 = 15."], "15 cm².")],
             [("Quên chia 2", "Diện tích hình thang = tổng hai đáy × chiều cao : 2."),
              ("Nhân đáy lớn với đáy bé", "Phải cộng hai đáy rồi nhân chiều cao.")],
             [("Hình chữ nhật có phải hình thang không?", "Có, vì có hai cạnh đối diện song song (thường có hai cặp)."),
              ("Mảnh ruộng hình thang thường gặp ở đâu?", "Ruộng bậc thang, mái nhà, mặt cắt bờ đê…")],
             [("Diện tích hình thang", [(named(m_dt_thang, "dt_thang"), 14), (named(m_thang_tp, "thang_tp"), 6)]),
              ("Hình thang", [(named(_bank_h(HH5[3:5]), "hh5b"), 2), (named(m_dt_thang, "dt_thang"), 10), (named(m_thang_tp, "thang_tp"), 8)]),
              ("Tìm chiều cao và đáy", [(named(m_thang_h, "thang_h"), 14), (named(m_dt_thang, "dt_thang"), 6)]),
              ("Tam giác và hình thang", [(named(m_dt_tg, "dt_tg"), 6), (named(m_thang_tb, "thang_tb"), 8), (named(m_tg_h, "tg_h"), 6)]),
              ("Giải toán có lời văn", [(named(m_thang_loi, "thang_loi"), 10), (named(m_thang_tb, "thang_tb"), 4), (named(m_thang_h, "thang_h"), 6)])])


def u10():
    return U("duong-tron-chu-vi-dien-tich-hinh-tron", "H",
             "Nhận biết đường tròn, hình tròn, tâm, bán kính, đường kính; tính chu vi và diện tích hình tròn.",
             "Chu vi và diện tích hình tròn", "Chu vi, diện tích hình tròn",
             "Phiếu bài tập Toán lớp 5: hình tròn, bán kính, đường kính, chu vi hình tròn, diện tích hình tròn với 3,14. 100 câu có đáp án.",
             "C = d × 3,14; S = r × r × 3,14", "Đường kính dài gấp 2 lần bán kính.",
             ["Chu vi hình tròn = đường kính × 3,14 = bán kính × 2 × 3,14.",
              "Diện tích hình tròn = bán kính × bán kính × 3,14.",
              "Đọc kỹ đề cho bán kính hay đường kính."],
             [("r = 5 cm. Chu vi?", ["5 × 2 × 3,14 = 31,4."], "31,4 cm."),
              ("r = 5 cm. Diện tích?", ["5 × 5 × 3,14 = 78,5."], "78,5 cm².")],
             [("Tính diện tích bằng d × d × 3,14", "Diện tích dùng bán kính: r × r × 3,14."),
              ("Cho đường kính nhưng tính chu vi bằng d × 2 × 3,14", "Với đường kính chỉ cần d × 3,14.")],
             [("Số 3,14 là gì?", "Là giá trị gần đúng của số pi: chu vi chia đường kính luôn được khoảng 3,14."),
              ("Bánh xe lăn một vòng đi được bao xa?", "Đúng bằng chu vi của bánh xe.")],
             [("Chu vi hình tròn", [(named(m_tron, "tron"), 20)]),
              ("Diện tích hình tròn", [(named(m_tron, "tron"), 20)]),
              ("Hình tròn", [(named(_bank_h(HH5[5:7] + HH5[9:]), "hh5c"), 3), (named(m_tron, "tron"), 17)]),
              ("Luyện tập", [(named(m_tron, "tron"), 20)]),
              ("Luyện tập chung", [(named(m_tron, "tron"), 20)])])


# ------------------------------------------------------------ 11-12. Tỉ số, tỉ lệ bản đồ; tổng – tỉ, hiệu – tỉ
def m_ti_so():
    a, b = ri(1, 30), ri(1, 30)
    if a == b:
        return None
    t = ch(["bạn nam", "quả cam", "con gà", "cây bút"])
    t2 = {"bạn nam": "bạn nữ", "quả cam": "quả quýt", "con gà": "con vịt", "cây bút": "quyển vở"}[t]
    g = math.gcd(a, b)
    return mcq("Có %d %s và %d %s. Tỉ số của số %s và số %s là bao nhiêu?" % (a, t, b, t2, t.split()[-1], t2.split()[-1]), "%d : %d" % (a // g, b // g) if g > 1 else "%d : %d" % (a, b),
               ["%d : %d" % (b // g, a // g), "%d : %d" % (a // g, (a + b) // g), "%d : %d" % (a + b, b)], "Tỉ số %d : %d%s." % (a, b, " = %d : %d" % (a // g, b // g) if g > 1 else ""))


def m_ban_do():
    sc = ch([1000, 2000, 5000, 10000, 100000, 500000, 1000000])
    d = ri(1, 15)
    real = d * sc
    if real >= 100000:
        ans = "%s km" % sd(Dm(real) / 100000)
        w = ["%s km" % sd(Dm(real) / 10000), "%s m" % num(real // 100), "%s km" % sd(Dm(real) / 1000000)]
    else:
        ans = "%s m" % sd(Dm(real) / 100)
        w = ["%s m" % sd(Dm(real) / 10), "%s m" % sd(Dm(real) / 1000), "%s cm" % num(real // 10)]
    return mcq("Trên bản đồ tỉ lệ 1 : %s, quãng đường đo được %d cm. Hỏi độ dài thật là bao nhiêu?" % (num(sc), d), ans, w,
               "Độ dài thật: %d × %s = %s cm = %s." % (d, num(sc), num(real), ans))


def m_tong_ti():
    m, n = ri(1, 7), ri(1, 7)
    if m == n:
        return None
    unit = ri(2, 30)
    s = (m + n) * unit
    A, B = two_names()
    k = ri(0, 1)
    if k == 0:
        return mcq("Tổng hai số là %s. Số thứ nhất bằng %s số thứ hai. Tìm số thứ nhất." % (num(s), fr(m, n)), num(m * unit),
                   [num(n * unit), num(s * m // (m + n) + 1), num(s // m if s % m == 0 else m * unit + unit)],
                   "Tổng số phần: %d + %d = %d. Giá trị 1 phần: %s : %d = %d. Số thứ nhất: %d × %d = %s." % (m, n, m + n, num(s), m + n, unit, unit, m, num(m * unit)))
    if m <= n:
        m, n = n, m
    d = (m - n) * unit
    return mcq("Hiệu hai số là %s. Tỉ số của hai số là %s. Tìm số bé." % (num(d), fr(n, m)), num(n * unit),
               [num(m * unit), num(d * n), num(n * unit + unit)],
               "Hiệu số phần: %d − %d = %d. Giá trị 1 phần: %s : %d = %d. Số bé: %d × %d = %s." % (m, n, m - n, num(d), m - n, unit, unit, n, num(n * unit)))


def m_tong_ti_bai():
    A, B = two_names()
    m, n = ri(1, 5), ri(2, 6)
    if m >= n:
        return None
    unit = ri(3, 20)
    rows = [("{A} và {B} có tất cả {s} viên bi. Số bi của {A} bằng {f} số bi của {B}. Hỏi {A} có bao nhiêu viên bi?", "viên bi", "sum"),
            ("Mảnh vườn hình chữ nhật có chu vi {p} m, chiều rộng bằng {f} chiều dài. Tính chiều rộng.", "m", "rect"),
            ("Mẹ hơn con {d} tuổi. Tuổi con bằng {f} tuổi mẹ. Hỏi con bao nhiêu tuổi?", "tuổi", "diff")]
    t, u_, kind = ch(rows)
    if kind == "sum":
        q = t.format(A=A, B=B, s=(m + n) * unit, f=fr(m, n))
        ans = m * unit
        e = "Tổng số phần %d; 1 phần = %d : %d = %d; %s: %d × %d = %d." % (m + n, (m + n) * unit, m + n, unit, A, m, unit, ans)
    elif kind == "rect":
        q = t.format(p=2 * (m + n) * unit, f=fr(m, n))
        ans = m * unit
        e = "Nửa chu vi: %d m. Tổng số phần %d; chiều rộng: %d : %d × %d = %d (m)." % ((m + n) * unit, m + n, (m + n) * unit, m + n, m, ans)
    else:
        if not (20 <= (n - m) * unit <= 35 and n * unit <= 60):
            return None
        q = t.format(d=(n - m) * unit, f=fr(m, n))
        ans = m * unit
        e = "Hiệu số phần %d; 1 phần = %d : %d = %d; tuổi con: %d × %d = %d." % (n - m, (n - m) * unit, n - m, unit, m, unit, ans)
    return mcq(q, "%d %s" % (ans, u_), ["%d %s" % (x, u_) for x in (n * unit, ans + unit, (m + n) * unit) if x != ans], e)


def u11():
    return U("ti-so-ti-le-ban-do", "S",
             "Nhận biết tỉ số, tỉ số của hai số; tỉ lệ bản đồ và ứng dụng tính độ dài thật.",
             "Tỉ số. Tỉ lệ bản đồ", "Tỉ số, tỉ lệ bản đồ",
             "Phiếu bài tập Toán lớp 5: tỉ số của hai số, rút gọn tỉ số, tỉ lệ bản đồ, tính độ dài thật từ bản đồ. 100 câu có đáp án.",
             "Tỉ số của a và b là a : b (hay a/b)", "Bản đồ 1 : 1000: 1 cm trên bản đồ là 1000 cm ngoài thực tế.",
             ["Tỉ số của a và b viết là a : b hoặc a/b (b khác 0).",
              "Tỉ lệ bản đồ 1 : n: độ dài thật = độ dài trên bản đồ × n.",
              "Đổi đơn vị kết quả cho dễ hiểu: cm → m → km."],
             [("Có 12 nam, 15 nữ. Tỉ số nam và nữ?", ["12 : 15 = 4 : 5."], "4 : 5."),
              ("Bản đồ 1 : 100 000, đo được 3 cm.", ["3 × 100 000 = 300 000 cm = 3 km."], "3 km.")],
             [("Viết tỉ số nữ và nam khi đề hỏi nam và nữ", "Giữ đúng thứ tự: số được nhắc trước viết trước."),
              ("Quên đổi đơn vị cm sang km", "100 000 cm = 1 km.")],
             [("Tỉ số khác phân số thế nào?", "Tỉ số so sánh hai đại lượng; viết dưới dạng phân số nhưng đọc là «tỉ số»."),
              ("Tỉ lệ 1 : 1 000 000 có nghĩa gì?", "1 cm trên bản đồ ứng với 10 km ngoài thực tế.")],
             [("Tỉ số", [(named(m_ti_so, "ti_so"), 20)]),
              ("Tỉ lệ bản đồ", [(named(m_ban_do, "ban_do"), 20)]),
              ("Luyện tập", [(named(m_ti_so, "ti_so"), 10), (named(m_ban_do, "ban_do"), 10)]),
              ("Tổng và tỉ số", [(named(m_tong_ti, "tong_ti"), 20)]),
              ("Luyện tập chung", [(named(m_ban_do, "ban_do"), 10), (named(m_tong_ti, "tong_ti"), 10)])])


def u12():
    return U("tim-hai-so-biet-tong-hieu-va-ti-so", "S",
             "Giải bài toán tìm hai số khi biết tổng và tỉ số, hiệu và tỉ số của hai số đó.",
             "Tìm hai số khi biết tổng (hiệu) và tỉ số", "Tổng – tỉ, hiệu – tỉ",
             "Phiếu bài tập Toán lớp 5: tìm hai số khi biết tổng và tỉ số, hiệu và tỉ số, sơ đồ đoạn thẳng, bài toán. 100 câu có lời giải và đáp án.",
             "Tìm giá trị một phần rồi nhân số phần", "Tổng – tỉ: chia tổng cho tổng số phần; hiệu – tỉ: chia hiệu cho hiệu số phần.",
             ["Vẽ sơ đồ: mỗi số gồm một số phần bằng nhau theo tỉ số.",
              "Tổng – tỉ: giá trị 1 phần = tổng : tổng số phần.",
              "Hiệu – tỉ: giá trị 1 phần = hiệu : hiệu số phần. Rồi nhân với số phần của mỗi số."],
             [("Tổng 60, tỉ số 2/3.", ["Tổng số phần: 5.", "1 phần: 12.", "Hai số: 24 và 36."], "24 và 36."),
              ("Hiệu 24, tỉ số 3/5.", ["Hiệu số phần: 2.", "1 phần: 12.", "Số bé 36, số lớn 60."], "36 và 60.")],
             [("Chia tổng cho tỉ số", "Phải chia cho tổng số phần."),
              ("Bài chu vi: dùng cả chu vi làm tổng", "Tổng chiều dài và chiều rộng là nửa chu vi.")],
             [("Vì sao nên vẽ sơ đồ?", "Sơ đồ giúp thấy rõ mỗi số có bao nhiêu phần."),
              ("Kiểm tra đáp số thế nào?", "Thử lại tổng (hoặc hiệu) và tỉ số của hai số vừa tìm.")],
             [("Tổng và tỉ số", [(named(m_tong_ti, "tong_ti"), 20)]),
              ("Hiệu và tỉ số", [(named(m_tong_ti, "tong_ti"), 20)]),
              ("Luyện tập", [(named(m_tong_ti, "tong_ti"), 20)]),
              ("Bài toán", [(named(m_tong_ti_bai, "tong_ti_bai"), 20)]),
              ("Bài toán (tiếp)", [(named(m_tong_ti_bai, "tong_ti_bai"), 20)])])


# ------------------------------------------------------------ 13. Tỉ số phần trăm
def m_pt():
    k = ri(0, 3)
    if k == 0:
        a, b = ri(1, 50), ch([2, 4, 5, 10, 20, 25, 50])
        if a >= b * 4 or (Dm(a) / b * 100) != (Dm(a) / b * 100).to_integral():
            return None
        p = int(Dm(a) / b * 100)
        return mcq("Tìm tỉ số phần trăm của %d và %d." % (a, b), "%d%%" % p, ["%d%%" % x for x in (p // 10 if p >= 10 else p + 10, p + 10, a)] if a != p else ["%d%%" % x for x in (p + 5, p * 2, p + 10)],
                   "%d : %d = %s = %d%%." % (a, b, sd(Dm(a) / b), p))
    if k == 1:
        p = ch([5, 10, 15, 20, 25, 30, 40, 50, 60, 75])
        n = ri(2, 40) * 20
        return mcq("Tìm %d%% của %s." % (p, num(n)), num(n * p // 100), [num(n * p // 10), num(n - n * p // 100), num(n // p) if n % p == 0 else num(n * p // 100 + 1)],
                   "%s × %d : 100 = %s." % (num(n), p, num(n * p // 100)))
    if k == 2:
        p = ch([10, 20, 25, 40, 50])
        x = ri(2, 40) * 10
        v = x * p // 100
        return mcq("Tìm một số, biết %d%% của số đó là %s." % (p, num(v)), num(x), [num(v * p), num(v * 100 // (100 - p)) if 100 % (100 - p) == 0 else num(x + 10), num(x * 2)],
                   "Số đó: %s × 100 : %d = %s." % (num(v), p, num(x)))
    d = Dm(ri(1, 99)) / 100
    return mcq("Viết %s dưới dạng tỉ số phần trăm." % sd(d), "%d%%" % int(d * 100), ["%s%%" % sd(d * 10), "%s%%" % sd(d), "%d%%" % (int(d * 100) * 10) if d * 1000 < 1000 else "%d%%" % (int(d * 100) + 1)],
               "%s = %d/100 = %d%%." % (sd(d), int(d * 100), int(d * 100)))


def m_pt_bai():
    rows = [("Lớp có {n} học sinh, trong đó có {a} học sinh nữ. Hỏi số học sinh nữ chiếm bao nhiêu phần trăm số học sinh cả lớp?", "pct"),
            ("Một cửa hàng giảm giá {p}% cho chiếc áo giá {g} đồng. Hỏi giá chiếc áo sau khi giảm là bao nhiêu?", "disc"),
            ("Một người gửi tiết kiệm {g} đồng, lãi suất {p}% một năm. Hỏi sau một năm tiền lãi là bao nhiêu?", "lai")]
    t, kind = ch(rows)
    if kind == "pct":
        n = ch([20, 25, 40, 50])
        a = ri(1, n - 1)
        p = Dm(a) * 100 / n
        if p != p.to_integral() or not 20 <= n:
            return None
        return mcq(t.format(n=n, a=a), "%d%%" % int(p), ["%d%%" % x for x in (a, int(p) + 10, 100 - int(p)) if x != int(p)], "%d : %d = %s = %d%%." % (a, n, sd(Dm(a) / n), int(p)))
    if kind == "disc":
        p = ch([10, 15, 20, 25, 30, 50])
        g = ri(10, 50) * 10000
        new = g - g * p // 100
        return mcq(t.format(p=p, g=num(g)), dong(new), [dong(g * p // 100), dong(g - p * 1000), dong(new + 10000)], "Tiền giảm: %s × %d%% = %s. Giá mới: %s − %s = %s." % (num(g), p, dong(g * p // 100), num(g), num(g * p // 100), dong(new)))
    p = ch([5, 6, 7, 8])
    g = ri(1, 20) * 1000000
    return mcq(t.format(p=p, g=num(g)), dong(g * p // 100), [dong(g + g * p // 100), dong(g * p // 10), dong(g * p // 1000)], "%s × %d : 100 = %s." % (num(g), p, dong(g * p // 100)))


def u13():
    return U("ti-so-phan-tram", "S",
             "Nhận biết tỉ số phần trăm; tìm tỉ số phần trăm của hai số; tìm giá trị phần trăm của một số; tìm một số khi biết giá trị phần trăm; giải bài toán.",
             "Tỉ số phần trăm", "Tỉ số phần trăm",
             "Phiếu bài tập Toán lớp 5: tỉ số phần trăm, tìm tỉ số phần trăm của hai số, tìm phần trăm của một số, giảm giá, tiền lãi. 100 câu có đáp án.",
             "Tỉ số phần trăm của a và b: a : b × 100%", "Tìm p% của n: n × p : 100.",
             ["Tỉ số phần trăm của a và b: chia a cho b rồi nhân với 100, viết thêm kí hiệu %.",
              "Tìm p% của một số: lấy số đó nhân p rồi chia 100.",
              "Biết p% của một số là m: số đó = m × 100 : p."],
             [("Tỉ số phần trăm của 9 và 25.", ["9 : 25 = 0,36.", "0,36 = 36%."], "36%."),
              ("Tìm 15% của 400.", ["400 × 15 : 100 = 60."], "60.")],
             [("Viết 0,36 = 0,36%", "0,36 = 36/100 = 36%."),
              ("Tìm 15% của 400 bằng 400 : 15", "Phải nhân: 400 × 15 : 100 = 60.")],
             [("Giảm giá 20% nghĩa là gì?", "Giá giảm đi 20 phần trong 100 phần của giá cũ."),
              ("Lãi suất 6% một năm nghĩa là gì?", "Gửi 100 đồng thì sau một năm được thêm 6 đồng tiền lãi.")],
             [("Tỉ số phần trăm", [(named(m_pt, "pt"), 20)]),
              ("Phần trăm của một số", [(named(m_pt, "pt"), 20)]),
              ("Luyện tập", [(named(m_pt, "pt"), 20)]),
              ("Bài toán", [(named(m_pt_bai, "pt_bai"), 20)]),
              ("Bài toán (tiếp)", [(named(m_pt_bai, "pt_bai"), 20)])])


# ------------------------------------------------------------ 14-15. Thể tích
def m_tt_doi():
    rows = [("dm³", "cm³", 1000), ("m³", "dm³", 1000), ("m³", "cm³", 1000000)]
    a, b, f = ch(rows)
    x = ri(1, 9)
    if ri(0, 2):
        return mcq("Đổi: %d %s = ? %s" % (x, a, b), "%s %s" % (num(x * f), b), ["%s %s" % (num(x * f // 10), b), "%s %s" % (num(x * f // 100), b), "%s %s" % (num(x * f * 10), b)],
                   "1 %s = %s %s." % (a, num(f), b))
    return mcq("Đổi: %s %s = ? %s" % (num(x * f), b, a), "%d %s" % (x, a), ["%d %s" % (x * 10, a), "%s %s" % (sd(Dm(x) / 10), a), "%d %s" % (x * 100, a)], "%s %s = 1 %s." % (num(f), b, a))


def m_the_tich():
    a, b, c = ri(2, 15), ri(2, 12), ri(2, 10)
    k = ri(0, 3)
    if k == 0:
        return mcq("Tính thể tích hình hộp chữ nhật có chiều dài %d cm, chiều rộng %d cm, chiều cao %d cm." % (a, b, c), "%s cm³" % num(a * b * c),
                   ["%s cm³" % num(a * b), "%s cm³" % num(2 * (a + b) * c), "%s cm²" % num(a * b * c)], "V = a × b × c = %d × %d × %d = %s (cm³)." % (a, b, c, num(a * b * c)))
    if k == 1:
        return mcq("Tính thể tích hình lập phương có cạnh %d dm." % a, "%s dm³" % num(a ** 3), ["%s dm³" % num(a * a), "%s dm³" % num(6 * a * a), "%s dm³" % num(a * 3)],
                   "V = cạnh × cạnh × cạnh = %d × %d × %d = %s (dm³)." % (a, a, a, num(a ** 3)))
    if k == 2:
        if a <= b:
            return None
        return mcq("Tính diện tích xung quanh hình hộp chữ nhật có chiều dài %d cm, chiều rộng %d cm, chiều cao %d cm." % (a, b, c), "%s cm²" % num(2 * (a + b) * c),
                   ["%s cm²" % num((a + b) * c), "%s cm²" % num(a * b * c), "%s cm²" % num(2 * (a + b) * c + 2 * a * b)], "Sxq = chu vi đáy × cao = (%d + %d) × 2 × %d = %s (cm²)." % (a, b, c, num(2 * (a + b) * c)))
    return mcq("Tính diện tích toàn phần hình lập phương có cạnh %d cm." % a, "%s cm²" % num(6 * a * a), ["%s cm²" % num(4 * a * a), "%s cm²" % num(a ** 3), "%s cm²" % num(a * a)],
               "Stp = cạnh × cạnh × 6 = %d × %d × 6 = %s (cm²)." % (a, a, num(6 * a * a)))


def m_tt_bai():
    a, b, c = ri(5, 20), ri(4, 15), ri(3, 12)
    if a <= b:
        return None
    rows = [("Một bể nước hình hộp chữ nhật dài {a} dm, rộng {b} dm, cao {c} dm. Hỏi bể chứa được nhiều nhất bao nhiêu lít nước?", "l"),
            ("Một thùng gỗ hình hộp chữ nhật dài {a} dm, rộng {b} dm, cao {c} dm. Tính thể tích thùng.", "dm³")]
    t, u_ = ch(rows)
    return mcq(t.format(a=a, b=b, c=c), "%s %s" % (num(a * b * c), u_), ["%s %s" % (num(x), u_) for x in (a * b, 2 * (a + b) * c, a * b * c * 10)],
               "V = %d × %d × %d = %s (dm³)%s." % (a, b, c, num(a * b * c), "; 1 dm³ = 1 l" if u_ == "l" else ""))


def u14():
    return U("the-tich-don-vi-do-the-tich", "H",
             "Làm quen với thể tích; xăng-ti-mét khối, đề-xi-mét khối, mét khối và quan hệ giữa các đơn vị.",
             "Thể tích. Xăng-ti-mét khối, đề-xi-mét khối, mét khối", "Thể tích, cm³, dm³, m³",
             "Phiếu bài tập Toán lớp 5: thể tích, xăng-ti-mét khối, đề-xi-mét khối, mét khối, đổi đơn vị đo thể tích. 100 câu có đáp án.",
             "Hai đơn vị thể tích liền nhau gấp 1000 lần", "1 dm³ = 1000 cm³; 1 m³ = 1000 dm³; 1 dm³ = 1 l.",
             ["Thể tích cho biết vật chiếm bao nhiêu chỗ trong không gian.",
              "1 cm³ là thể tích hình lập phương cạnh 1 cm. 1 dm³ = 1000 cm³. 1 m³ = 1000 dm³.",
              "1 dm³ nước = 1 lít."],
             [("3 m³ = ? dm³", ["1 m³ = 1000 dm³."], "3000 dm³."),
              ("5000 cm³ = ? dm³", ["1000 cm³ = 1 dm³."], "5 dm³.")],
             [("1 dm³ = 100 cm³", "1 dm³ = 10 × 10 × 10 = 1000 cm³."),
              ("Nhầm cm³ với cm²", "Thể tích dùng đơn vị khối (³), diện tích dùng đơn vị vuông (²).")],
             [("Vì sao gấp 1000 lần?", "Vì thể tích có ba chiều: 10 × 10 × 10 = 1000."),
              ("1 m³ nước là bao nhiêu lít?", "1000 lít, bằng một bể nhỏ cạnh 1 m.")],
             [("Đổi đơn vị thể tích", [(named(m_tt_doi, "tt_doi"), 20)]),
              ("Luyện tập", [(named(m_tt_doi, "tt_doi"), 20)]),
              ("Thể tích hình hộp", [(named(m_the_tich, "the_tich"), 20)]),
              ("Bài toán", [(named(m_tt_bai, "tt_bai"), 20)]),
              ("Luyện tập chung", [(named(m_tt_doi, "tt_doi"), 10), (named(m_the_tich, "the_tich"), 10)])])


def u15():
    return U("dien-tich-the-tich-hinh-hop-chu-nhat-hinh-lap-phuong", "H",
             "Tính diện tích xung quanh, diện tích toàn phần, thể tích của hình hộp chữ nhật và hình lập phương; giải bài toán thực tế.",
             "Diện tích, thể tích hình hộp chữ nhật, hình lập phương", "Hình hộp chữ nhật, hình lập phương",
             "Phiếu bài tập Toán lớp 5: diện tích xung quanh, toàn phần, thể tích hình hộp chữ nhật, hình lập phương, bài toán bể nước. 100 câu có đáp án.",
             "V hộp = dài × rộng × cao", "Sxq = chu vi đáy × chiều cao; Stp = Sxq + 2 × S đáy.",
             ["Thể tích hình hộp chữ nhật = dài × rộng × cao (cùng đơn vị).",
              "Thể tích hình lập phương = cạnh × cạnh × cạnh.",
              "Diện tích xung quanh = chu vi đáy × chiều cao; diện tích toàn phần = Sxq + 2 đáy."],
             [("Hộp 5 cm × 4 cm × 3 cm.", ["V = 5 × 4 × 3 = 60."], "60 cm³."),
              ("Lập phương cạnh 3 dm.", ["Stp = 3 × 3 × 6 = 54 dm².", "V = 27 dm³."], "54 dm²; 27 dm³.")],
             [("Thể tích viết đơn vị cm²", "Thể tích dùng cm³."),
              ("Sxq hình hộp = dài × cao", "Phải lấy chu vi đáy (dài + rộng) × 2 rồi nhân chiều cao.")],
             [("Bể không có nắp tính diện tích kính thế nào?", "Sxq + 1 đáy (không cộng nắp)."),
              ("Muốn biết bể chứa bao nhiêu lít?", "Tính thể tích theo dm³, vì 1 dm³ = 1 l.")],
             [("Thể tích", [(named(m_the_tich, "the_tich"), 20)]),
              ("Diện tích xung quanh, toàn phần", [(named(m_the_tich, "the_tich"), 20)]),
              ("Luyện tập", [(named(m_the_tich, "the_tich"), 20)]),
              ("Bài toán", [(named(m_tt_bai, "tt_bai"), 20)]),
              ("Luyện tập chung", [(named(m_the_tich, "the_tich"), 14), (named(m_tt_bai, "tt_bai"), 6)])])


# ------------------------------------------------------------ 16-17. Số đo thời gian, vận tốc
def m_tg_op():
    k = ri(0, 3)
    h1, m1, h2, m2 = ri(1, 9), ri(5, 55), ri(1, 9), ri(5, 55)
    if k == 0:
        H, M = h1 + h2 + (m1 + m2) // 60, (m1 + m2) % 60
        return mcq("Tính: %d giờ %d phút + %d giờ %d phút" % (h1, m1, h2, m2), "%d giờ %d phút" % (H, M),
                   ["%d giờ %d phút" % (h1 + h2, m1 + m2), "%d giờ %d phút" % (H + 1, M), "%d giờ %d phút" % (H, (M + 10) % 60)] if m1 + m2 >= 60 else ["%d giờ %d phút" % (H + 1, M), "%d giờ %d phút" % (H, M + 1), "%d giờ %d phút" % (H - 1 if H > 1 else H + 2, M)],
                   "Cộng giờ với giờ, phút với phút; 60 phút = 1 giờ. Kết quả %d giờ %d phút." % (H, M))
    if k == 1:
        t1, t2 = h1 * 60 + m1, h2 * 60 + m2
        if t1 <= t2:
            t1, t2 = t2, t1
        d = t1 - t2
        a, b = divmod(t1, 60), divmod(t2, 60)
        return mcq("Tính: %d giờ %d phút − %d giờ %d phút" % (a + b), "%d giờ %d phút" % divmod(d, 60),
                   ["%d giờ %d phút" % (a[0] - b[0], abs(a[1] - b[1])), "%d giờ %d phút" % (d // 60 + 1, d % 60), "%d giờ %d phút" % (d // 60, (d % 60 + 10) % 60)],
                   "Nếu số phút ở trên bé hơn, đổi 1 giờ = 60 phút rồi trừ. Kết quả %d giờ %d phút." % divmod(d, 60)) if divmod(d, 60) != (a[0] - b[0], abs(a[1] - b[1])) else None
    if k == 2:
        n = ri(2, 5)
        t = h1 * 60 + m1
        return mcq("Tính: %d giờ %d phút × %d" % (h1, m1, n), "%d giờ %d phút" % divmod(t * n, 60), ["%d giờ %d phút" % (h1 * n, m1 * n), "%d giờ %d phút" % (h1 * n, m1), "%d giờ %d phút" % ((t * n) // 60 + 1, (t * n) % 60)],
                   "%d phút × %d = %d phút = %d giờ %d phút." % (t, n, t * n, (t * n) // 60, (t * n) % 60)) if m1 * n >= 60 else None
    x = Dm(ri(1, 9)) + ch([Dm("0.5"), Dm("0.25"), Dm("0.75"), Dm("0.1"), Dm("0.2")])
    return mcq("%s giờ = ? phút" % sd(x), "%s phút" % sd(x * 60), ["%s phút" % sd(x * 100), "%s phút" % sd(x * 10), "%s phút" % sd(x * 60 + 10)],
               "%s × 60 = %s (phút)." % (sd(x), sd(x * 60)))


def m_van_toc():
    v = ri(4, 60)
    t = ch([Dm(1), Dm(2), Dm(3), Dm("1.5"), Dm("2.5"), Dm("0.5")])
    s = Dm(v) * t
    k = ri(0, 2)
    veh = "người đi xe đạp" if v <= 15 else "xe máy" if v <= 45 else "ô tô"
    if v < 8:
        veh = "người đi bộ"
    if k == 0:
        return mcq("Một %s đi quãng đường %s km hết %s giờ. Tính vận tốc." % (veh, sd(s), sd(t)), "%d km/giờ" % v,
                   ["%s km/giờ" % sd(s * t), "%s km/giờ" % sd(s + t), "%d km/giờ" % (v + 5)], "v = s : t = %s : %s = %d (km/giờ)." % (sd(s), sd(t), v))
    if k == 1:
        return mcq("Một %s đi với vận tốc %d km/giờ trong %s giờ. Tính quãng đường." % (veh, v, sd(t)), "%s km" % sd(s),
                   ["%s km" % sd(Dm(v) / t), "%s km" % sd(Dm(v) + t), "%s km" % sd(s + v)], "s = v × t = %d × %s = %s (km)." % (v, sd(t), sd(s)))
    return mcq("Một %s đi quãng đường %s km với vận tốc %d km/giờ. Tính thời gian." % (veh, sd(s), v), "%s giờ" % sd(t),
               ["%s giờ" % sd(t * 2), "%s giờ" % sd(t + 1), "%s giờ" % sd(t / 2)], "t = s : v = %s : %d = %s (giờ)." % (sd(s), v, sd(t)))


def u16():
    return U("so-do-thoi-gian-cong-tru-nhan-chia", "H",
             "Cộng, trừ, nhân, chia số đo thời gian; đổi đơn vị đo thời gian; giải bài toán.",
             "Cộng, trừ, nhân, chia số đo thời gian", "Tính với số đo thời gian",
             "Phiếu bài tập Toán lớp 5: cộng trừ số đo thời gian, nhân chia số đo thời gian, đổi giờ ra phút, bài toán. 100 câu có đáp án.",
             "60 phút = 1 giờ; 60 giây = 1 phút", "Tính riêng từng loại đơn vị rồi đổi khi được 60 trở lên.",
             ["Cộng, trừ: đặt các số đo cùng đơn vị thẳng cột, tính từng loại đơn vị.",
              "Phút được 60 trở lên thì đổi thành giờ. Trừ không được thì đổi 1 giờ = 60 phút.",
              "1,5 giờ = 1 giờ 30 phút = 90 phút."],
             [("2 giờ 45 phút + 1 giờ 30 phút", ["3 giờ 75 phút.", "75 phút = 1 giờ 15 phút."], "4 giờ 15 phút."),
              ("3 giờ 10 phút − 1 giờ 40 phút", ["Đổi 3 giờ 10 phút = 2 giờ 70 phút."], "1 giờ 30 phút.")],
             [("Để kết quả 3 giờ 75 phút", "Đổi 60 phút thành 1 giờ."),
              ("1,5 giờ = 1 giờ 5 phút", "0,5 giờ = 30 phút: 1,5 giờ = 1 giờ 30 phút.")],
             [("Vì sao không tính thời gian như số thập phân thông thường?", "Vì 1 giờ có 60 phút, không phải 100 phút."),
              ("Có cách kiểm tra nhanh không?", "Đổi hết ra phút rồi tính, sau đó đổi lại.")],
             [("Cộng, trừ số đo thời gian", [(named(m_tg_op, "tg_op"), 20)]),
              ("Nhân, chia, đổi đơn vị", [(named(m_tg_op, "tg_op"), 20)]),
              ("Luyện tập", [(named(m_tg_op, "tg_op"), 20)]),
              ("Vận tốc, quãng đường, thời gian", [(named(m_van_toc, "van_toc"), 20)]),
              ("Luyện tập chung", [(named(m_tg_op, "tg_op"), 10), (named(m_van_toc, "van_toc"), 10)])])


def u17():
    return U("van-toc-quang-duong-thoi-gian", "H",
             "Nhận biết vận tốc; tính vận tốc, quãng đường, thời gian của chuyển động đều; giải bài toán.",
             "Vận tốc, quãng đường, thời gian", "Vận tốc, quãng đường, thời gian",
             "Phiếu bài tập Toán lớp 5: vận tốc, quãng đường, thời gian, chuyển động đều, km/giờ, bài toán chuyển động. 100 câu có đáp án.",
             "s = v × t; v = s : t; t = s : v", "Đơn vị phải khớp: km, giờ thì vận tốc là km/giờ.",
             ["Vận tốc = quãng đường : thời gian.",
              "Quãng đường = vận tốc × thời gian.",
              "Thời gian = quãng đường : vận tốc."],
             [("Đi 120 km trong 3 giờ.", ["v = 120 : 3 = 40."], "40 km/giờ."),
              ("v = 45 km/giờ, t = 2,5 giờ.", ["s = 45 × 2,5 = 112,5."], "112,5 km.")],
             [("Tính vận tốc bằng quãng đường × thời gian", "Vận tốc = quãng đường : thời gian."),
              ("Dùng phút với km/giờ", "Đổi thời gian ra giờ trước: 30 phút = 0,5 giờ.")],
             [("Vận tốc 40 km/giờ nghĩa là gì?", "Mỗi giờ đi được 40 km."),
              ("Người đi bộ có vận tốc khoảng bao nhiêu?", "Khoảng 4 đến 5 km/giờ.")],
             [("Tính vận tốc", [(named(m_van_toc, "van_toc"), 20)]),
              ("Tính quãng đường", [(named(m_van_toc, "van_toc"), 20)]),
              ("Tính thời gian", [(named(m_van_toc, "van_toc"), 20)]),
              ("Luyện tập", [(named(m_van_toc, "van_toc"), 20)]),
              ("Luyện tập chung", [(named(m_van_toc, "van_toc"), 20)])])


# ------------------------------------------------------------ 18. Biểu đồ hình quạt tròn
def quat(parts):
    """parts: [(tên, %)]"""
    cols = ["#9cc79a", "#8fb0d6", "#f2c94c", "#e0a3b5", "#d69a7e"]
    cx, cy, r = 110, 110, 95
    s, a0 = [], -90
    for i, (n, p) in enumerate(parts):
        a1 = a0 + p * 3.6
        large = 1 if p > 50 else 0
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        s.append("<path d='M%d %d L%.1f %.1f A%d %d 0 %d 1 %.1f %.1f Z' fill='%s' stroke='#fff' stroke-width='2'/>" % (cx, cy, x0, y0, r, r, large, x1, y1, cols[i]))
        am = math.radians((a0 + a1) / 2)
        s.append(text(cx + r * 0.62 * math.cos(am), cy + r * 0.62 * math.sin(am) + 5, "%d%%" % p, 13))
        a0 = a1
    for i, (n, p) in enumerate(parts):
        y = 30 + i * 26
        s.append("<rect x='230' y='%d' width='16' height='16' fill='%s'/>" % (y - 12, cols[i]))
        s.append(text(252, y + 1, n, 13, anchor="start", weight=600))
    return pic(svg_wrap(360, 220, "".join(s), "biểu đồ hình quạt tròn"), "biểu đồ hình quạt tròn", lg=True)


def m_quat():
    names = R_sample(["Bóng đá", "Cầu lông", "Bơi", "Cờ vua", "Múa"], 4)
    ps = [ri(2, 8) * 5 for _ in range(3)]
    last = 100 - sum(ps)
    if last <= 0 or len(set(ps + [last])) < 4:
        return None
    ps.append(last)
    n = ch([20, 40, 60, 80, 100, 200])
    f = quat(list(zip(names, ps)))
    k = ri(0, 2)
    pre = "Biểu đồ cho biết tỉ lệ học sinh thích các môn thể thao (%d học sinh).%s" % (n, f)
    if k == 0:
        i = ri(0, 3)
        return mcq(pre + " Bao nhiêu phần trăm học sinh thích %s?" % names[i].lower(), "%d%%" % ps[i], ["%d%%" % x for x in ps if x != ps[i]], "Đọc trên phần của %s: %d%%." % (names[i].lower(), ps[i]))
    if k == 1:
        i = ri(0, 3)
        if (n * ps[i]) % 100:
            return None
        return mcq(pre + " Có bao nhiêu học sinh thích %s?" % names[i].lower(), "%d học sinh" % (n * ps[i] // 100), ["%d học sinh" % x for x in (ps[i], n - n * ps[i] // 100, n * ps[i] // 10) if x != n * ps[i] // 100],
                   "%d × %d%% = %d (học sinh)." % (n, ps[i], n * ps[i] // 100))
    t = max(ps)
    return mcq(pre + " Môn nào được nhiều học sinh thích nhất?", names[ps.index(t)], [x for x in names if x != names[ps.index(t)]], "Phần lớn nhất là %d%%." % t)


def m_ti_so_xh():
    n = ri(10, 50)
    k = ri(1, n - 1)
    g = math.gcd(k, n)
    return mcq("Tung đồng xu %d lần, có %d lần xuất hiện mặt sấp. Tỉ số của số lần xuất hiện mặt sấp và tổng số lần tung là bao nhiêu?" % (n, k), fr(k // g, n // g) if g > 1 else fr(k, n),
               [fr(n - k, n), fr(k, n - k), fr(n, k)], "Tỉ số: %s%s." % (fr(k, n), " = %s" % fr(k // g, n // g) if g > 1 else ""))


def u18():
    return U("bieu-do-hinh-quat-tron-ti-so-xuat-hien", "T",
             "Đọc, mô tả biểu đồ hình quạt tròn; tính tỉ số mô tả số lần lặp lại của một khả năng xảy ra.",
             "Biểu đồ hình quạt tròn. Tỉ số số lần xuất hiện", "Biểu đồ hình quạt tròn",
             "Phiếu bài tập Toán lớp 5: đọc biểu đồ hình quạt tròn, tỉ số phần trăm trên biểu đồ, tỉ số số lần xuất hiện của sự kiện. 100 câu có đáp án.",
             "Cả hình tròn là 100%", "Số học sinh của một phần = tổng số × tỉ số phần trăm của phần đó.",
             ["Biểu đồ hình quạt tròn: cả hình tròn là 100%, mỗi phần ứng với một tỉ số phần trăm.",
              "Muốn biết số lượng của một phần: lấy tổng số nhân với tỉ số phần trăm.",
              "Tỉ số số lần xuất hiện = số lần xảy ra : tổng số lần thử."],
             [("40 học sinh, 25% thích bơi.", ["40 × 25 : 100 = 10."], "10 học sinh."),
              ("Tung 20 lần, 9 lần sấp.", ["Tỉ số 9/20."], "9/20.")],
             [("Cộng các phần mà không được 100%", "Các phần của biểu đồ hình quạt luôn cộng lại bằng 100%."),
              ("Lấy % làm số học sinh", "Phải nhân tổng số với tỉ số phần trăm.")],
             [("Biểu đồ hình quạt dùng khi nào?", "Khi muốn thấy mỗi phần chiếm bao nhiêu phần của tổng."),
              ("Tung đồng xu nhiều lần thì tỉ số sấp gần bao nhiêu?", "Thường gần 1/2 khi tung rất nhiều lần.")],
             [("Đọc biểu đồ hình quạt", [(named(m_quat, "quat"), 20)]),
              ("Tính từ biểu đồ", [(named(m_quat, "quat"), 20)]),
              ("Tỉ số số lần xuất hiện", [(named(m_ti_so_xh, "ti_so_xh"), 20)]),
              ("Luyện tập", [(named(m_quat, "quat"), 20)]),
              ("Luyện tập chung", [(named(m_quat, "quat"), 10), (named(m_ti_so_xh, "ti_so_xh"), 10)])])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14, u15, u16, u17, u18]
