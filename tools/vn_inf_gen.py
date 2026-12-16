# -*- coding: utf-8 -*-
"""Việt Nam / Tin học: các hàm tạo câu hỏi (tiếng Việt). fn(R) -> item hoặc None
Khối lệnh (lớp 3–5) viết trong ngoặc vuông; Python (lớp 6–10) được chạy thật để lấy đáp án."""
import math
from sci_common import item
from fr_inf_gen import code, run, lst, b, blank_form as _blank
from vn_common import num

OUT = "Chương trình này in ra gì?"


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


def mil(n):
    return num(int(n))


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def _f(x, d):
    if isinstance(x, int) or float(x).is_integer():
        return ("−" if x < 0 else "") + mil(abs(int(round(x))))
    s = ("%." + str(d) + "f") % x
    return s.rstrip("0").rstrip(".").replace(".", ",")


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    a = _f(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        if (w < 0 and not neg) or w == 0:
            continue
        s = _f(w, d)
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in ("%", "°", "") else " ") + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


def pyout(lines, wrongs, e, q=OUT):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(lines, wrongs, e, q=OUT):
    try:
        a = int(run(lines))
    except Exception:
        return None
    bf = _blank(lines, a, "vn")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ khối lệnh (lớp 3–5)
DIR = ["hướng bắc", "hướng đông", "hướng nam", "hướng tây"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["tiến", "tiến", "rẽ phải", "rẽ trái"])
        cmds.append(c)
        if c == "tiến":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "rẽ phải":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "Rô-bốt đứng ở ô (0, 0), quay mặt về <b>hướng bắc</b>. Lệnh “tiến” đi 1 ô, “rẽ phải” và “rẽ trái” quay tại chỗ 90°. Các lệnh lần lượt là: %s. " % " → ".join(cmds)
    if R.random() < 0.5:
        P = lambda u, v: ("(%d, %d)" % (u, v)).replace("-", "−")
        a = P(x, y)
        return sq(q + "Cuối cùng rô-bốt đứng ở ô nào?", a, [P(y, x), P(x + 1, y), P(x, y - 1), P(-x, y)],
                  "Thực hiện lần lượt từng lệnh và luôn nhớ rô-bốt đang quay mặt về hướng nào.")
    return sq(q + "Cuối cùng rô-bốt quay mặt về hướng nào?", DIR[d], [z for z in DIR if z != DIR[d]], "Rẽ phải là quay theo chiều kim đồng hồ một hướng, rẽ trái là quay ngược chiều kim đồng hồ.")


def block_loop(R):
    k = R.randrange(4)
    n, m = R.randint(2, 5), R.randint(2, 4)
    if k == 0:
        L = ["[đặt điểm thành 0]", "[lặp lại %d lần]" % n, "  [thay đổi điểm một lượng %d]" % m, "[nói điểm]"]
        return nq(code(L) + "Cuối cùng nhân vật nói điểm bằng bao nhiêu?", n * m, [n + m, m, n * m + m, n * (m + 1)], "", "Cộng %d vào điểm %d lần: %d × %d = %d." % (m, n, n, m, n * m))
    if k == 1:
        L = ["[lặp lại %d lần]" % n, "  [lặp lại %d lần]" % m, "    [vỗ tay]"]
        return nq(code(L) + "Nhân vật vỗ tay tất cả bao nhiêu lần?", n * m, [n + m, n, m, n * m + 1], "lần", "Vòng trong %d lần, vòng ngoài %d lần: %d × %d = %d lần." % (m, n, n, m, n * m))
    if k == 2:
        s = R.choice([3, 4, 5, 6, 8])
        L = ["[lặp lại %d lần]" % s, "  [di chuyển 50 bước]", "  [xoay phải %d độ]" % (360 // s)]
        names = {3: "tam giác đều", 4: "hình vuông", 5: "ngũ giác đều", 6: "lục giác đều", 8: "bát giác đều"}
        return sq(code(L) + "Khi chạy đoạn khối lệnh này, nhân vật vẽ được hình gì?", names[s], [v for kk, v in names.items() if kk != s],
                  "Đi %d đoạn bằng nhau, mỗi lần xoay %d độ nên được hình có %d cạnh: %s." % (s, 360 // s, s, names[s]))
    a = R.randint(1, 4)
    L = ["[đặt x thành %d]" % a, "[lặp lại cho đến khi x > 10]", "  [thay đổi x một lượng %d]" % m]
    xx, c = a, 0
    while not xx > 10:
        xx += m
        c += 1
    return nq(code(L) + "Khối lệnh bên trong vòng lặp chạy bao nhiêu lần?", c, [c + 1, c - 1 if c > 1 else c + 2, 10 // m, 10], "lần",
              "x bắt đầu từ %d, mỗi lần tăng %d, đến %d thì dừng: %d lần." % (a, m, xx, c))


def block_if(R):
    k = R.randrange(3)
    if k == 0:
        t = R.randint(20, 40)
        lim = R.choice([28, 30, 32])
        L = ["[đặt nhiệt độ thành giá trị cảm biến]", "[nếu nhiệt độ > %d thì]" % lim, "  [bật quạt]", "[nếu không thì]", "  [tắt quạt]"]
        a = "bật quạt" if t > lim else "tắt quạt"
        return sq(code(L) + "Khi cảm biến đo được <b>%d</b> độ, khối lệnh nào được thực hiện?" % t, a,
                  ["tắt quạt" if a == "bật quạt" else "bật quạt", "cả hai khối lệnh", "không khối lệnh nào"],
                  "%d %s %d nên điều kiện %s." % (t, "lớn hơn" if t > lim else "không lớn hơn", lim, "đúng" if t > lim else "sai"))
    if k == 1:
        n = R.randint(1, 30)
        L = ["[nếu (số chia 2 dư) = 0 thì]", "  [nói “chẵn”]", "[nếu không thì]", "  [nói “lẻ”]"]
        a = "chẵn" if n % 2 == 0 else "lẻ"
        return sq(code(L) + "Khi số bằng <b>%d</b>, nhân vật nói gì?" % n, a, ["lẻ" if a == "chẵn" else "chẵn", "không nói gì", "chẵn và lẻ"],
                  "%d chia 2 dư %d." % (n, n % 2))
    v = R.randint(0, 100)
    L = ["[nếu ánh sáng < 30 thì]", "  [bật đèn sáng]", "[nếu không thì, nếu ánh sáng < 70 thì]", "  [bật đèn mờ]", "[nếu không thì]", "  [tắt đèn]"]
    a = "bật đèn sáng" if v < 30 else ("bật đèn mờ" if v < 70 else "tắt đèn")
    return sq(code(L) + "Khi cảm biến ánh sáng đo được <b>%d</b>, khối lệnh nào được thực hiện?" % v, a, [x for x in ["bật đèn sáng", "bật đèn mờ", "tắt đèn", "không khối lệnh nào"] if x != a],
              "Kiểm tra điều kiện từ trên xuống, chỉ thực hiện khối lệnh của điều kiện đúng đầu tiên.")


TASKS = [(["đun sôi nước", "mở nắp cốc mì", "rót nước sôi vào", "chờ 3 phút"], "pha mì ăn liền"),
         (["lấy kem đánh răng ra bàn chải", "chải răng", "súc miệng", "rửa sạch bàn chải"], "đánh răng"),
         (["cho đất vào chậu", "gieo hạt", "phủ đất", "tưới nước"], "trồng cây"),
         (["bật máy tính", "đăng nhập", "mở phần mềm", "lưu tệp"], "làm việc trên máy tính"),
         (["lấy hai lát bánh mì", "phết bơ lên bánh", "úp hai lát lại", "cắt đôi"], "làm bánh mì kẹp"),
         (["quan sát đèn giao thông", "chờ đèn xanh cho người đi bộ", "nhìn trái và nhìn phải", "đi qua vạch kẻ đường"], "sang đường"),
         (["vo gạo", "cho gạo và nước vào nồi cơm điện", "bấm nút nấu", "chờ cơm chín"], "nấu cơm"),
         (["chọn ảnh", "chỉnh sửa ảnh", "viết chú thích", "đăng lên trang web của lớp"], "đăng ảnh lên trang web của lớp")]


def seq_order(R):
    st, name = R.choice(TASKS)
    if R.random() < 0.5:
        i = R.randint(0, 3)
        return sq("Trong các bước %s, bước thứ <b>%d</b> là gì?" % (name, i + 1), st[i], [s for s in st if s != st[i]], "Thứ tự: %s." % " → ".join(st))
    p = st[:]
    while p == st:
        R.shuffle(p)
    return sq("Thứ tự nào đúng cho các bước %s?" % name, " → ".join(st), [" → ".join(p), " → ".join(st[::-1]), " → ".join(st[1:] + st[:1])], "Thứ tự: %s." % " → ".join(st))


def block_debug(R):
    n = R.randint(3, 6)
    k = R.randrange(3)
    if k == 0:
        if n == 4:
            return None
        L = ["[lặp lại %d lần]" % n, "  [di chuyển 50 bước]", "  [xoay phải 90 độ]"]
        return sq(code(L) + "Bạn muốn vẽ hình vuông nhưng hình vẽ chưa đúng. Cần sửa thế nào?", "đổi số lần lặp thành 4", ["đổi thành xoay trái 90 độ", "đổi thành di chuyển 100 bước", "xóa khối xoay phải"],
                  "Hình vuông có 4 cạnh nên phải lặp lại 4 lần.")
    if k == 1:
        L = ["[đặt điểm thành 0]", "[lặp lại %d lần]" % n, "  [đặt điểm thành 0]", "  [thay đổi điểm một lượng 1]", "[nói điểm]"]
        return sq(code(L) + "Bạn muốn nhân vật nói điểm bằng %d nhưng nhân vật lại nói 1. Lỗi ở đâu?" % n, "khối đặt điểm thành 0 nằm trong vòng lặp",
                  ["khối lặp lại %d lần" % n, "khối nói điểm", "khối đặt điểm trước vòng lặp"], "Mỗi vòng lặp điểm bị đặt lại về 0 nên luôn chỉ còn 1.")
    L = ["[nếu ánh sáng < 30 thì]", "  [tắt đèn]", "[nếu không thì]", "  [bật đèn]"]
    return sq(code(L) + "Bạn muốn đèn bật khi trời tối (ánh sáng yếu) nhưng đèn lại làm ngược lại. Cần sửa thế nào?", "đổi chỗ khối bật đèn và tắt đèn",
              ["đổi 30 thành 300", "xóa khối nếu không thì", "thêm khối lặp lại 2 lần"], "Khi ánh sáng yếu (trời tối) phải bật đèn nên cần đổi chỗ hai khối.")


def flow(R):
    a = R.randint(1, 40)
    lim = R.choice([10, 15, 18, 20])
    if R.random() < 0.5:
        q = "Sơ đồ khối: Bắt đầu → nhập tuổi → nếu tuổi ≥ %d thì in “người lớn”, ngược lại in “trẻ em” → Kết thúc. Nếu nhập tuổi <b>%d</b> thì in ra gì?" % (lim, a)
        ans = "người lớn" if a >= lim else "trẻ em"
        return sq(q, ans, ["trẻ em" if ans == "người lớn" else "người lớn", "cả hai", "không in gì"], "%d %s %d." % (a, "≥" if a >= lim else "&lt;", lim))
    n = R.randint(2, 6)
    s = sum(range(1, n + 1))
    q = "Sơ đồ khối: Bắt đầu → tổng = 0, i = 1 → nếu i ≤ %d thì tổng = tổng + i, i = i + 1 rồi quay lại kiểm tra; ngược lại in tổng → Kết thúc. Kết quả in ra là bao nhiêu?" % n
    return nq(q, s, [s - n, s + n + 1, n, n * n], "", "1 + 2 + … + %d = %d." % (n, s))


# ------------------------------------------------------------ biểu diễn dữ liệu
def bases(R):
    k = R.randrange(4)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Số nhị phân <b>%s</b>₂ có giá trị bao nhiêu trong hệ thập phân?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Cộng giá trị các hàng có chữ số 1: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Số thập phân <b>%d</b> viết trong hệ nhị phân là gì?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Chia liên tiếp cho 2 rồi đọc số dư từ dưới lên: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Số hexa <b>%s</b>₁₆ có giá trị bao nhiêu trong hệ thập phân?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Dùng <b>%d bit</b> thì biểu diễn được số nguyên dương lớn nhất là bao nhiêu?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Có 2^%d = %s dãy bit khác nhau, biểu diễn từ 0 đến %s." % (w, mil(2 ** w), mil(2 ** w - 1)))


def bin_add(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Tính trong hệ nhị phân: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, viết nhị phân là %s (chú ý phép nhớ)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("Trong bảng mã ASCII, chữ “A” có mã 65. Chữ “%s” có mã bao nhiêu?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Mã các chữ cái liên tiếp nhau: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("Trong bảng mã ASCII, chữ “a” có mã 97. Chữ “%s” có mã bao nhiêu?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["cat", "Python", "hello", "HaNoi", "AI", "CODE", "data", "robot", "ok", "Tin2026"])
    n = len(w)
    return nq("Xâu <b>%s</b> lưu bằng mã ASCII (mỗi kí tự 1 byte) chiếm bao nhiêu bit?" % w, n * 8, [n, n * 4, n * 16, n * 8 + 8], "bit",
              "%d kí tự × 8 bit = %d bit." % (n, n * 8))


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Một bức ảnh kích thước <b>%s × %s</b> điểm ảnh có tất cả bao nhiêu điểm ảnh?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Ảnh màu RGB kích thước <b>%s × %s</b> điểm ảnh (mỗi điểm ảnh 3 byte), khi không nén có dung lượng khoảng bao nhiêu MB (1 MB = 10⁶ byte)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s byte." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Nếu mỗi điểm ảnh dùng <b>%d bit</b> để lưu màu thì hiển thị được nhiều nhất bao nhiêu màu?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Số màu là 2^%d = %s." % (bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("KB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("<b>%d %s</b> bằng bao nhiêu byte (tính 1 KB = 1000 byte)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s byte." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("<b>%d byte</b> bằng bao nhiêu bit?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bit: %d × 8 = %d." % (n, n * 8))
    g = R.choice([16, 32, 64, 128, 256, 500])
    f = R.choice([2, 4, 5, 8])
    return nq("USB dung lượng <b>%d GB</b> lưu được nhiều nhất bao nhiêu tệp, mỗi tệp %d MB (1 GB = 1000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
              "%d GB = %s MB; %s : %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))


def rle(R):
    s = "".join(R.choice("WB") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Một hàng điểm ảnh trắng (W) và đen (B) là <b>%s</b>. Nén bằng RLE (viết số lượng trước, rồi đến màu) được kết quả nào?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Đếm mỗi màu lặp liền nhau bao nhiêu lần: %s." % enc)
    return sq("Mã RLE <b>%s</b> biểu diễn hàng điểm ảnh nào?" % enc, s, [s[::-1] if s[::-1] != s else s + "W", s[1:] + s[0] if s[1:] + s[0] != s else s + "B", "".join("B" if c == "W" else "W" for c in s)],
              "Số đứng trước mỗi màu cho biết màu đó lặp lại bao nhiêu lần.")


# ------------------------------------------------------------ logic
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "Xét từng phép so sánh: and đúng khi cả hai đều đúng, or đúng khi có ít nhất một vế đúng, not đổi đúng thành sai và ngược lại.")


GATE = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y}


def gate(R):
    g = R.choice(sorted(GATE))
    x, y = R.randint(0, 1), R.randint(0, 1)
    v = GATE[g](x, y)
    return sq("Cổng <b>%s</b> có đầu vào A = %d, B = %d. Đầu ra bằng bao nhiêu?" % (g, x, y), str(v), [str(1 - v), "2", "không xác định"], "Theo bảng chân trị của %s, đầu vào (%d, %d) cho đầu ra %d." % (g, x, y, v))


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Thực hiện các lệnh gán lần lượt từ trên xuống.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// cho phần nguyên của phép chia, % cho số dư.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n lần lượt bằng %d → %d → %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** là lũy thừa, kết quả của / luôn là số thực (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'xin chào'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Hà Nội'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "Trong Python, %s có kiểu dữ liệu %s." % (v, t), q="Biến x có kiểu dữ liệu gì?")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) cho các số từ %d đến %d (không gồm số cuối): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "Chia nguyên %d cho %d nhiều lần đến khi bằng 0 và đếm số lần." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Hai vòng lặp lồng nhau: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Đếm các phần tử lớn hơn %d." % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('âm')", "elif n < 10:", "  print('nhỏ')", "elif n < 20:", "  print('vừa')", "else:", "  print('lớn')"],
                 ["âm", "nhỏ", "vừa", "lớn"], "Python kiểm tra các điều kiện theo thứ tự và chỉ thực hiện khối của điều kiện đúng đầu tiên.")


def grade_if(R):
    x = R.choice([3.5, 4.5, 5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 4, 5.5, 2.5, 6.4, 7.9, 8.1, 4.9, 5.1])
    return pyout(["diem = %s" % x, "if diem >= 8:", "  print('Tốt')", "elif diem >= 6.5:", "  print('Khá')", "elif diem >= 5:", "  print('Đạt')", "else:", "  print('Chưa đạt')"],
                 ["Tốt", "Khá", "Đạt", "Chưa đạt"], "So sánh điểm (%s) lần lượt với 8, 6.5 và 5." % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Chỉ số bắt đầu từ 0: t[%d] là phần tử thứ %d." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] là phần tử cuối, t[0] là phần tử đầu.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append thêm 1 phần tử vào cuối nên độ dài tăng 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "Chỉ lấy các số chẵn rồi nhân mỗi số với 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "t[%d:%d] không gồm chỉ số %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "Thuật toán tìm giá trị lớn nhất: m giữ giá trị lớn nhất tìm được đến lúc đó.")


NAMES = ["An", "Bình", "Chi", "Dũng", "Hà", "Khoa", "Lan", "Minh"]


def registro(R):
    k = R.randrange(4)
    nn = R.sample(NAMES, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Dùng khóa (key) để lấy giá trị tương ứng.")
    if k == 1:
        return pyout([D, "d['Tuấn'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "Thêm một khóa mới nên từ điển có 4 cặp.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "Vòng lặp đi qua mọi khóa, d[c] là giá trị của khóa đó.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Tuấn"])], ["True", "False", "None", "KeyError"], "in kiểm tra khóa có trong từ điển hay không.")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d, sau đó f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def tong(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(tong(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def dien_tich(a, b):", "  return a * b", "print(dien_tich(%d, %d) + dien_tich(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2],
                     "Dùng cùng một hàm tính diện tích hai hình chữ nhật: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d và g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["computer", "algorithm", "python", "keyboard", "variable", "program", "internet", "vietnam"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len cho số kí tự của xâu.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "s[1:4] gồm các chỉ số 1, 2 và 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Đếm số lần “%s” xuất hiện: %d lần." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "s[::-1] đảo ngược xâu.")


def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('Tổng', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('Tổng', s"}[bad]
        why = {1: "dòng for thiếu dấu hai chấm (:) ở cuối", 2: "lệnh trong vòng lặp phải thụt lề", 3: "thiếu dấu ngoặc đóng"}[bad]
    elif k == 1:
        L2 = ["tuoi = input('Tuổi: ')", "nam = 2026 - tuoi", "print(nam)"]
        bad, why = 1, "input trả về xâu, cần đổi bằng int(tuoi) trước khi tính"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "danh sách chỉ có các chỉ số 0, 1, 2; không có t[3]"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('bằng nhau')"]
        bad, why = 1, "phép so sánh phải dùng ==, không dùng ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 không thụt lề nên nằm ngoài vòng lặp, vòng lặp không bao giờ dừng"
    opts = ["dòng %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("không có lỗi")
    a = "dòng %d" % (bad + 1)
    return sq(code(L2) + "Chương trình này có một lỗi. Lỗi ở dòng nào?", a, [o for o in opts if o != a], "Lỗi ở dòng %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ thuật toán
def insertion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("Sắp xếp %s bằng thuật toán sắp xếp chèn. Sau khi chèn các phần tử có chỉ số 1 đến %d, danh sách là gì?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Sau %d bước, %d phần tử đầu đã được sắp xếp." % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Sắp xếp %s bằng thuật toán sắp xếp chọn. Sau %d vòng, danh sách là gì?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "Mỗi vòng tìm giá trị nhỏ nhất trong phần chưa sắp xếp rồi đổi chỗ với phần tử đầu của phần đó.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Sắp xếp tăng dần %s bằng thuật toán sắp xếp nổi bọt. Sau vòng thứ nhất, danh sách là gì?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "So sánh hai phần tử cạnh nhau, nếu sai thứ tự thì đổi chỗ; hết vòng đầu, giá trị lớn nhất nằm ở cuối.")
    return nq("Sắp xếp tăng dần %s bằng thuật toán sắp xếp nổi bọt. Vòng thứ nhất có bao nhiêu lần đổi chỗ?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "lần", "Đếm các cặp cạnh nhau phải đổi chỗ: %d lần." % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("Tìm kiếm tuần tự số <b>%d</b> trong %s (bắt đầu từ phần tử đầu). Cần so sánh bao nhiêu lần thì tìm thấy?" % (x, lst(xs)), i + 1, [i, 8, i + 2, 8 - i], "lần", "So sánh lần lượt: %d ở vị trí thứ %d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("Tìm kiếm nhị phân trong danh sách đã sắp xếp có <b>%s</b> phần tử cần so sánh nhiều nhất bao nhiêu lần?" % mil(n), c, [n // 2, n, c * 2, c + 3], "lần",
                  "Mỗi lần so sánh, phạm vi tìm kiếm giảm một nửa: khoảng log₂(n) + 1 = %d lần." % c)
    t = sorted(R.sample(range(1, 99), 9))
    x = R.choice(t)
    g, d, s = 0, len(t) - 1, []
    while g <= d:
        m = (g + d) // 2
        s.append(t[m])
        if t[m] == x:
            break
        if t[m] < x:
            g = m + 1
        else:
            d = m - 1
    return nq("Tìm kiếm nhị phân số <b>%d</b> trong %s (phần tử giữa = (trái + phải) // 2). Số %d được so sánh với bao nhiêu giá trị?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "giá trị", "Các giá trị được so sánh lần lượt: %s." % "; ".join(map(str, s)))


# ------------------------------------------------------------ mạng
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if R.random() < 0.5:
        h = 2 ** (32 - m) - 2
        return nq("Mạng <b>/%d</b> có thể cấp địa chỉ cho nhiều nhất bao nhiêu thiết bị?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "thiết bị",
                  "Phần máy có %d bit: 2^%d − 2 = %s (không tính địa chỉ mạng và địa chỉ quảng bá)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Hai thiết bị <b>%s</b> và <b>%s</b> đều dùng mặt nạ /%d. Chúng có cùng một mạng không?" % (addr, o, m), "có" if same else "không", ["không" if same else "có", "chỉ khi có bộ định tuyến", "không xác định được"],
              "So sánh %d byte đầu của hai địa chỉ (phần mặt nạ bao phủ)." % (m // 8))


def speed(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("Gửi tệp <b>%d MB</b> qua đường truyền tốc độ <b>%d Mbps</b> mất bao nhiêu giây?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "giây",
              "%d MB = %s Mb; %s : %d = %d giây." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def packet(R):
    if R.random() < 0.5:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("Chia tệp <b>%s byte</b> thành các gói tin, mỗi gói chứa tối đa <b>%s byte</b> dữ liệu. Cần bao nhiêu gói tin?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "gói", "%s : %s rồi làm tròn lên: %d gói." % (mil(f), mil(p), n))
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Một thông điệp được chia thành <b>%d gói tin</b>, trên đường truyền bị mất %d gói. Cần gửi lại bao nhiêu gói?" % (n, p), p, [n, n - p, p + 1, 1 if p != 1 else 2], "gói",
              "Chỉ gửi lại các gói bị mất: %d gói." % p)


# ------------------------------------------------------------ dữ liệu và bảng tính
def sheet(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "Công thức <b>=SUM(A1:A4)</b> cho kết quả bao nhiêu?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Tổng các ô từ A1 đến A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Công thức <b>=MAX(B1:B4)</b> cho kết quả bao nhiêu?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "Giá trị lớn nhất từ B1 đến B4 là %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Công thức <b>=A%d*B%d</b> cho kết quả bao nhiêu?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Công thức <b>=COUNTIF(A1:A4,\"&gt;%d\")</b> cho kết quả bao nhiêu?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Đếm các ô có giá trị lớn hơn %d." % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "Công thức <b>=AVERAGE(B1:B4)</b> cho kết quả bao nhiêu?", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) : 4 = %d." % (" + ".join(map(str, B_)), s // 4))
    return sq("Ô C1 có công thức <b>=A1+B$1</b>. Sao chép sang ô C3, công thức trở thành gì?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "Địa chỉ tương đối A1 đổi thành A3; B$1 có dấu $ nên giữ nguyên hàng 1.")


def sheet_if(R):
    v = R.choice([3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10])
    lim = R.choice([5, 6.5, 8])
    vs = ("%s" % v).replace(".", ",")
    ls = ("%s" % lim).replace(".", ",")
    a = "Đạt" if v >= lim else "Chưa đạt"
    return sq("Ô A2 chứa điểm <b>%s</b>. Công thức <b>=IF(A2&gt;=%s,\"Đạt\",\"Chưa đạt\")</b> cho kết quả gì?" % (vs, ls), a, ["Chưa đạt" if a == "Đạt" else "Đạt", "TRUE", "#VALUE!"],
              "%s %s %s nên kết quả là “%s”." % (vs, "≥" if v >= lim else "&lt;", ls, a))


def stats(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Sau khi sắp xếp, phần tử ở giữa là trung vị: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "Khoảng biến thiên = lớn nhất − nhỏ nhất: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum cộng tất cả giá trị, // lấy phần nguyên của trung bình: %d // %d." % (tot, len(xs)))


def chart(R):
    names = ["xoài", "sầu riêng", "măng cụt", "chôm chôm", "nhãn", "cam"]
    ks = R.sample(names, 4)
    vs = R.sample(range(3, 25), 4)
    tab = "<table class='sn-table'><tr><th>Quả yêu thích</th><th>Số học sinh</th></tr>" + "".join("<tr><td>%s</td><td>%d</td></tr>" % (a, c) for a, c in zip(ks, vs)) + "</table>"
    k = R.randrange(3)
    if k == 0:
        i = vs.index(max(vs))
        return sq(tab + "Loại quả nào được nhiều học sinh yêu thích nhất?", ks[i], [x for x in ks if x != ks[i]], "%s có %d học sinh, nhiều nhất." % (ks[i][0].upper() + ks[i][1:], vs[i]))
    if k == 1:
        return nq(tab + "Có tất cả bao nhiêu học sinh tham gia khảo sát?", sum(vs), [sum(vs) - vs[0], max(vs) * 4, sum(vs) + 1, len(vs)], "học sinh", "%s = %d." % (" + ".join(map(str, vs)), sum(vs)))
    i, j = R.sample(range(4), 2)
    if vs[i] == vs[j]:
        return None
    hi, lo = (i, j) if vs[i] > vs[j] else (j, i)
    return nq(tab + "Số học sinh thích %s nhiều hơn số học sinh thích %s bao nhiêu?" % (ks[hi], ks[lo]), vs[hi] - vs[lo],
              [vs[i] + vs[j], vs[hi], vs[hi] - vs[lo] + 1, vs[lo]], "học sinh", "%d − %d = %d." % (vs[hi], vs[lo], vs[hi] - vs[lo]))


# ------------------------------------------------------------ an toàn
def caesar(R):
    w = R.choice(["SECRET", "PYTHON", "ROUTER", "BINARY", "HANOI", "SCHOOL", "KEY", "CODE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("Mã hóa <b>%s</b> bằng mật mã Caesar với khóa %d (dịch về sau, bảng 26 chữ cái tiếng Anh) được bản mã nào?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Mỗi chữ cái dịch về sau %d vị trí." % k)
    return sq("Bản mã <b>%s</b> được mã hóa bằng mật mã Caesar với khóa %d (bảng 26 chữ cái tiếng Anh). Bản rõ là gì?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Mỗi chữ cái dịch ngược lại %d vị trí." % k)


def password(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Mã PIN gồm <b>%d chữ số</b> (mỗi chữ số từ 0 đến 9) có tất cả bao nhiêu khả năng?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "Mỗi vị trí có 10 khả năng: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Mật khẩu gồm <b>%d chữ cái thường</b> tiếng Anh (26 chữ cái) có tất cả bao nhiêu khả năng?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), 26 * 26 * n + 1], "",
                  "Mỗi vị trí có 26 khả năng: 26^%d = %s." % (n, mil(26 ** n)))
    if k == 2:
        m, nm = R.choice([(10, "chữ số"), (26, "chữ cái thường"), (36, "chữ cái thường và chữ số"), (62, "chữ hoa, chữ thường và chữ số")])
        return nq("Mỗi kí tự của mật khẩu được chọn trong %s (%d khả năng). Nếu mật khẩu <b>dài thêm 1 kí tự</b> thì số mật khẩu có thể tăng lên bao nhiêu lần?" % (nm, m), m, [2, m + 1, m * 2, m - 1], "lần",
                  "Vị trí thêm vào có %d khả năng nên số mật khẩu tăng %d lần." % (m, m))
    n = R.randint(3, 6)
    r = R.choice([10, 100, 1000])
    if 10 ** n <= r:
        return None
    t = 10 ** n // r
    return nq("Một chương trình <b>thử được %s mã mỗi giây</b>. Thử hết mọi mã PIN %d chữ số, trường hợp xấu nhất mất bao nhiêu giây?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "giây",
              "Có 10^%d = %s mã; %s : %s = %s giây." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))


# ------------------------------------------------------------ cảm biến, AI, mô phỏng
def sensor(R):
    if R.random() < 0.5:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["khoang_cach = %d" % v, "if khoang_cach < %d:" % lim, "  print('dừng')", "else:", "  print('tiến')"], ["dừng", "tiến", "rẽ", "Error"],
                     "Cảm biến đo được %d cm, ngưỡng là %d cm." % (v, lim))
    light = R.randint(0, 100)
    return pyout(["anh_sang = %d" % light, "if anh_sang < 30:", "  print('bật đèn')", "elif anh_sang < 70:", "  print('đèn mờ')", "else:", "  print('tắt đèn')"],
                 ["bật đèn", "đèn mờ", "tắt đèn", "Error"], "Chương trình so sánh độ sáng (%d) với 30 và 70." % light)


def accuracy(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    tab = ("<table class='sn-table'><tr><th></th><th>Dự đoán: thư rác</th><th>Dự đoán: không phải thư rác</th></tr><tr><th>Thư rác thật</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>Không phải thư rác</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if R.random() < 0.5:
        return nq(tab + "Mô hình AI phân loại %d thư điện tử. Có bao nhiêu thư được phân loại đúng?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "thư", "Đúng = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Độ chính xác (accuracy) của mô hình này là bao nhiêu (làm tròn đến số nguyên)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Độ chính xác = số dự đoán đúng : tổng số = %d : %d ≈ %d%%." % (tp + tn, tot, p))


def knn(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["mèo", "chó"]))
        if (p[0], p[1]) not in [(q[0], q[1]) for q in pts]:
            pts.append(p)
    x, y = R.randint(1, 8), R.randint(1, 8)
    k = R.choice([1, 3])
    d = sorted(pts, key=lambda p: ((p[0] - x) ** 2 + (p[1] - y) ** 2, p[0], p[1]))
    dd = [(p[0] - x) ** 2 + (p[1] - y) ** 2 for p in d]
    if dd[k - 1] == dd[k]:
        return None
    vote = [p[2] for p in d[:k]]
    a = max(sorted(set(vote)), key=vote.count)
    txt = "; ".join("(%d, %d) %s" % p for p in pts)
    return sq("Dữ liệu huấn luyện: %s. Dùng thuật toán k láng giềng gần nhất với <b>k = %d</b> (khoảng cách đường thẳng), điểm (%d, %d) được xếp vào nhóm nào?" % (txt, k, x, y),
              a, ["mèo" if a == "chó" else "chó", "hòa", "không thuộc nhóm nào"], "Các điểm gần nhất: %s." % "; ".join("(%d, %d) %s" % p for p in d[:k]))


def simulate(R):
    if R.random() < 0.5:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["so_luong = %d" % p, "for nam in range(%d):" % n, "  so_luong = so_luong * %d" % r, "print(so_luong)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "Số lượng tăng gấp %d mỗi năm trong %d năm: %d × %d^%d." % (r, n, p, r, n))
    s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
    return pynum(["nuoc = %d" % s, "ngay = 0", "while nuoc > %d:" % (s - d * n), "  nuoc = nuoc - %d" % d, "  ngay = ngay + 1", "print(ngay)"], [n + 1, n - 1, s // d, d],
                 "Nước trong hồ giảm %d mỗi ngày đến khi còn %d: tất cả %d ngày." % (d, s - d * n, n))


# ------------------------------------------------------------ HTML (lớp 10)
TAGS = [("<h1>", "tiêu đề lớn nhất"), ("<p>", "đoạn văn"), ("<a>", "liên kết"), ("<img>", "hình ảnh"), ("<ul>", "danh sách không thứ tự"),
        ("<ol>", "danh sách có thứ tự"), ("<li>", "một mục trong danh sách"), ("<table>", "bảng"), ("<tr>", "một hàng của bảng"), ("<td>", "một ô của bảng"),
        ("<b>", "chữ đậm"), ("<br>", "xuống dòng"), ("<title>", "tiêu đề trên thanh trình duyệt"), ("<form>", "biểu mẫu nhập liệu")]


def html(R):
    t, v = R.choice(TAGS)
    tt = t.replace("<", "&lt;").replace(">", "&gt;")
    if R.random() < 0.5:
        return sq("Trong HTML, thẻ <b>%s</b> dùng để tạo gì?" % tt, v, [w for _, w in R.sample(TAGS, 5) if w != v], "Thẻ %s tạo %s." % (tt, v))
    w = [x.replace("<", "&lt;").replace(">", "&gt;") for x, y in R.sample(TAGS, 5) if y != v]
    return sq("Muốn tạo <b>%s</b> trong trang web, ta dùng thẻ nào?" % v, tt, w, "Thẻ %s tạo %s." % (tt, v))
