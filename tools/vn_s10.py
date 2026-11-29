# -*- coding: utf-8 -*-
"""Việt Nam / lớp 10: Vật lí 10, Hóa học 10, Sinh học 10（SGK Kết nối tri thức với cuộc sống）"""
import math
from vn_sci import H, nq, num


def c_sai(R):
    k = R.choice(["tb", "abs", "rel"])
    xs = R.choice([(2.41, 2.43, 2.45), (1.20, 1.24, 1.22), (5.12, 5.08, 5.10), (3.35, 3.31, 3.33), (0.98, 1.02, 1.00), (7.46, 7.50, 7.48), (4.25, 4.31, 4.28), (6.02, 5.96, 6.05), (2.88, 2.84, 2.83), (9.81, 9.75, 9.78)])
    m = sum(xs) / 3
    d = sum(abs(x - m) for x in xs) / 3
    if k == "tb":
        return nq("Đo thời gian rơi ba lần được %s s. Giá trị trung bình là bao nhiêu?" % "; ".join(num(x) for x in xs), round(m, 2), [round(m + 0.02, 2), round(m - 0.03, 2), round(sum(xs), 2)], "s",
                  "t̄ = (%s) : 3 = %s s." % (" + ".join(num(x) for x in xs), num(round(m, 2))))
    if k == "abs":
        return nq("Đo thời gian ba lần được %s s. Sai số tuyệt đối trung bình là bao nhiêu?" % "; ".join(num(x) for x in xs), round(d, 3), [round(d * 3, 4), round(d * 2, 4), round(d / 2, 4)], "s",
                  "Δt = (|Δt₁| + |Δt₂| + |Δt₃|) : 3 ≈ %s s." % num(round(d, 4)))
    L, dL = R.choice([(50, 0.5), (20, 0.1), (100, 2), (25, 0.25), (80, 0.4), (40, 0.8), (60, 0.3), (120, 1.2), (15, 0.3), (200, 1)])
    return nq("Đo chiều dài được %d cm với sai số tuyệt đối %s cm. Sai số tỉ đối là bao nhiêu phần trăm?" % (L, num(dL)), dL / L * 100, [L / dL, dL * L, dL / L], "%",
              "δ = %s : %d × 100%% = %s%%." % (num(dL), L, num(dL / L * 100)))


def c_dh(R):
    k = R.choice(["v", "a", "s", "roi", "vt"])
    if k == "v":
        d, t = R.choice([(120, 2), (300, 5), (45, 1.5), (90, 3), (200, 4), (36, 0.5)])
        return nq("Một ô tô đi được độ dịch chuyển %d km theo một hướng trong %s giờ. Tính vận tốc trung bình." % (d, num(t)), d / t, [d * t, t / d * 100, d + t], "km/h", "v = d : t = %d : %s = %s km/h." % (d, num(t), num(d / t)))
    if k == "a":
        v0, v, t = R.choice([(0, 20, 10), (5, 15, 4), (10, 30, 5), (0, 12, 3), (20, 0, 4), (2, 10, 2)])
        a = (v - v0) / t
        return nq("Vận tốc của xe tăng từ %d m/s lên %d m/s trong %d s. Tính gia tốc." % (v0, v, t) if v > v0 else
                  "Xe đang chạy %d m/s thì hãm phanh, dừng lại sau %d s. Tính độ lớn gia tốc." % (v0, t), abs(a), [abs(v - v0) * t, (v + v0) / t, abs(a) * 2], "m/s²",
                  "a = (v − v₀) : t = (%d − %d) : %d = %s m/s²." % (v, v0, t, num(a)))
    if k == "s":
        v0, a, t = R.choice([(0, 2, 5), (4, 1, 6), (10, 2, 3), (0, 3, 4), (5, 0.5, 10), (2, 4, 2)])
        s = v0 * t + 0.5 * a * t * t
        return nq("Một vật chuyển động nhanh dần đều với v₀ = %d m/s, a = %s m/s². Tính quãng đường đi được sau %d s." % (v0, num(a), t), s, [v0 * t + a * t * t, v0 + a * t, 0.5 * a * t], "m",
                  "s = v₀t + ½at² = %d × %d + ½ × %s × %d² = %s m." % (v0, t, num(a), t, num(s)))
    if k == "roi":
        t = R.choice([1, 2, 3, 1.5, 2.5, 4])
        return nq("Thả rơi tự do một vật, sau %s s vật rơi được bao nhiêu mét? (lấy g = 10 m/s²)" % num(t), 5 * t * t, [10 * t, 10 * t * t, 5 * t], "m", "h = ½gt² = ½ × 10 × %s² = %s m." % (num(t), num(5 * t * t)))
    t = R.choice([1, 2, 3, 1.5, 2.5, 4])
    return nq("Vật rơi tự do từ trạng thái nghỉ. Vận tốc sau %s s là bao nhiêu? (g = 10 m/s²)" % num(t), 10 * t, [5 * t * t, 10 * t * t, 5 * t], "m/s", "v = gt = 10 × %s = %s m/s." % (num(t), num(10 * t)))


def c_nt(R):
    k = R.choice(["F", "a", "P", "ms", "hl"])
    if k == "F":
        m, a = R.choice([(2, 3), (1500, 2), (50, 0.4), (10, 1.5), (800, 0.5), (0.5, 4)])
        return nq("Vật khối lượng %s kg chuyển động với gia tốc %s m/s². Tính hợp lực tác dụng lên vật." % (num(m), num(a)), m * a, [m / a, a / m, m + a], "N", "F = ma = %s × %s = %s N." % (num(m), num(a), num(m * a)))
    if k == "a":
        F, m = R.choice([(20, 4), (600, 1200), (15, 5), (100, 25), (9, 0.3), (240, 80)])
        return nq("Hợp lực %d N tác dụng lên vật khối lượng %s kg. Gia tốc của vật bằng bao nhiêu?" % (F, num(m)), F / m, [F * m, m / F, F - m if F > m else m - F], "m/s²", "a = F : m = %d : %s = %s m/s²." % (F, num(m), num(F / m)))
    if k == "P":
        m = R.choice([2, 5, 0.5, 60, 1.2, 45])
        return nq("Tính trọng lượng của vật khối lượng %s kg (g = 9,8 m/s²)." % num(m), 9.8 * m, [m, 98 * m, m / 9.8], "N", "P = mg = %s × 9,8 = %s N." % (num(m), num(9.8 * m)))
    if k == "ms":
        mu, m = R.choice([(0.2, 10), (0.3, 5), (0.1, 50), (0.4, 2), (0.25, 20), (0.5, 8)])
        return nq("Vật %s kg trượt trên sàn nằm ngang, hệ số ma sát trượt %s. Tính lực ma sát trượt (g = 10 m/s²)." % (num(m), num(mu)), mu * m * 10, [mu * m, m * 10, mu * 10], "N",
                  "F = μN = μmg = %s × %s × 10 = %s N." % (num(mu), num(m), num(mu * m * 10)))
    a, b = R.choice([(3, 4), (6, 8), (5, 12), (9, 12), (8, 15), (12, 16)])
    return nq("Hai lực %d N và %d N vuông góc với nhau cùng tác dụng vào một điểm. Hợp lực có độ lớn bao nhiêu?" % (a, b), math.hypot(a, b), [a + b, abs(b - a), a * b], "N",
              "F = √(%d² + %d²) = %s N." % (a, b, num(math.hypot(a, b))))


def c_nl(R):
    k = R.choice(["A", "P", "H", "Wd", "Wt"])
    if k == "A":
        F, s, al = R.choice([(100, 10, 60), (50, 4, 0), (200, 5, 60), (80, 3, 0), (40, 20, 60), (150, 2, 0)])
        A = F * s * math.cos(math.radians(al))
        return nq("Lực %d N kéo vật dịch chuyển %d m, lực hợp với hướng dịch chuyển góc %d°. Tính công của lực." % (F, s, al), A, [F * s if al else F * s / 2, F / s, F * s * 2], "J",
                  "A = Fs cos α = %d × %d × cos %d° = %s J." % (F, s, al, num(A)))
    if k == "P":
        A, t = R.choice([(6000, 20), (1800, 6), (12000, 60), (500, 2), (3600, 12), (9000, 15)])
        return nq("Một cần cẩu thực hiện công %s J trong %d s. Tính công suất." % (num(A), t), A / t, [A * t, t / A, A - t], "W", "P = A : t = %s W." % num(A / t))
    if k == "H":
        ci, tp = R.choice([(800, 1000), (300, 500), (45, 60), (1200, 2000), (180, 200), (70, 100)])
        return nq("Động cơ nhận năng lượng %s J, sinh công có ích %s J. Tính hiệu suất." % (num(tp), num(ci)), ci / tp * 100, [tp / ci * 100, (tp - ci) / tp * 100, ci / tp], "%",
                  "H = %s : %s × 100%% = %s%%." % (num(ci), num(tp), num(ci / tp * 100)))
    if k == "Wd":
        m, v = R.choice([(1000, 20), (60, 5), (0.2, 30), (2, 10), (1500, 10), (0.5, 8)])
        return nq("Tính động năng của vật %s kg chuyển động với tốc độ %d m/s." % (num(m), v), 0.5 * m * v * v, [m * v * v, 0.5 * m * v, m * v], "J", "W_đ = ½mv² = %s J." % num(0.5 * m * v * v))
    m, h = R.choice([(2, 5), (50, 3), (0.5, 20), (10, 1.5), (80, 10), (1.2, 2)])
    return nq("Tính thế năng trọng trường của vật %s kg ở độ cao %s m (g = 10 m/s², mốc mặt đất)." % (num(m), num(h)), m * 10 * h, [m * h, m * 10 / h, 0.5 * m * h], "J", "W_t = mgh = %s J." % num(m * 10 * h))


def c_p(R):
    k = R.choice(["p", "dmm", "va", "dp"])
    if k == "p":
        m, v = R.choice([(0.5, 4), (1000, 15), (2, 3), (60, 5), (0.1, 300), (1500, 20)])
        return nq("Tính động lượng của vật %s kg chuyển động với tốc độ %d m/s." % (num(m), v), m * v, [m / v, 0.5 * m * v * v, m + v], "kg.m/s", "p = mv = %s × %d = %s kg.m/s." % (num(m), v, num(m * v)))
    if k == "dmm":
        m1, v1, m2 = R.choice([(2, 6, 1), (3, 4, 1), (1, 10, 4), (5, 2, 5), (4, 9, 2), (2, 5, 3)])
        v = m1 * v1 / (m1 + m2)
        return nq("Vật %d kg chuyển động %d m/s va chạm mềm với vật %d kg đang đứng yên. Sau va chạm hai vật dính vào nhau. Tính vận tốc chung." % (m1, v1, m2), v,
                  [v1, m1 * v1 / m2, m1 * v1], "m/s", "m₁v₁ = (m₁ + m₂)v ⇒ v = %d × %d : %d = %s m/s." % (m1, v1, m1 + m2, num(v)))
    if k == "va":
        F, t = R.choice([(200, 0.05), (50, 0.2), (1000, 0.01), (30, 0.5), (500, 0.02), (80, 0.25)])
        return nq("Lực %d N tác dụng lên quả bóng trong %s s. Tính độ biến thiên động lượng của quả bóng." % (F, num(t)), F * t, [F / t, t / F, F + t], "kg.m/s",
                  "Δp = FΔt = %d × %s = %s kg.m/s." % (F, num(t), num(F * t)))
    M, m, v = R.choice([(4, 0.02, 400), (5, 0.01, 500), (2, 0.01, 300), (10, 0.05, 600), (3, 0.015, 400), (8, 0.02, 800)])
    V = m * v / M
    return nq("Súng %d kg bắn viên đạn %s kg với vận tốc %d m/s. Tính tốc độ giật lùi của súng." % (M, num(m), v), V, [v, m * v, M * v], "m/s", "MV = mv ⇒ V = %s × %d : %d = %s m/s." % (num(m), v, M, num(V)))


def c_tron(R):
    k = R.choice(["w", "aht", "Fht", "k"])
    if k == "w":
        T = R.choice([2, 4, 0.5, 1, 0.2, 10])
        return nq("Một vật chuyển động tròn đều với chu kì %s s. Tốc độ góc bằng bao nhiêu rad/s?" % num(T), 2 * math.pi / T, [T / (2 * math.pi), 2 * math.pi * T, 1 / T], "rad/s",
                  "ω = 2π : T = 2π : %s ≈ %s rad/s." % (num(T), num(2 * math.pi / T)))
    if k == "aht":
        v, r = R.choice([(10, 50), (20, 100), (4, 2), (30, 150), (6, 3), (15, 45)])
        return nq("Xe chạy với tốc độ %d m/s trên đường tròn bán kính %d m. Tính gia tốc hướng tâm." % (v, r), v * v / r, [v / r, v * r, v * v * r], "m/s²", "a = v² : r = %d² : %d = %s m/s²." % (v, r, num(v * v / r)))
    if k == "Fht":
        m, v, r = R.choice([(1000, 10, 50), (2, 4, 2), (0.5, 6, 1.5), (60, 5, 10), (1200, 20, 100), (0.2, 3, 0.5)])
        return nq("Vật %s kg chuyển động tròn đều với tốc độ %d m/s, bán kính %s m. Tính lực hướng tâm." % (num(m), v, num(r)), m * v * v / r, [m * v / r, m * v * v * r, v * v / r], "N",
                  "F = mv² : r = %s N." % num(m * v * v / r))
    kk, dl = R.choice([(100, 0.05), (200, 0.02), (50, 0.1), (400, 0.03), (80, 0.25), (250, 0.04)])
    return nq("Lò xo có độ cứng %d N/m bị dãn %s m. Tính lực đàn hồi." % (kk, num(dl)), kk * dl, [kk / dl, dl / kk, kk + dl], "N", "F = kΔl = %d × %s = %s N." % (kk, num(dl), num(kk * dl)))


def c_dH(R):
    k = R.choice(["Q", "dH", "lk"])
    if k == "Q":
        n, f, q = R.choice([(2, "CH₄", 890), (0.5, "CH₄", 890), (3, "H₂", 286), (0.25, "C₂H₅OH", 1367), (1.5, "C (than chì)", 393.5), (4, "H₂", 286)])
        return nq("Đốt cháy hoàn toàn 1 mol %s tỏa ra %s kJ. Đốt cháy %s mol tỏa ra bao nhiêu kJ?" % (f, num(q), num(n)), n * q, [q / n, q, n + q], "kJ", "Q = %s × %s = %s kJ." % (num(n), num(q), num(n * q)))
    if k == "dH":
        a, b = R.choice([(-393.5, -285.8), (-110.5, -393.5), (-241.8, -285.8), (-46, -92), (-635, -1207), (-74.8, -393.5)])
        return nq("Cho Δ_fH°(chất đầu) = %s kJ/mol và Δ_fH°(sản phẩm) = %s kJ/mol (phản ứng 1 : 1, các đơn chất có Δ_fH° = 0). Tính Δ_rH°." % (num(a), num(b)), round(b - a, 1),
                  [round(a - b, 1), round(a + b, 1), round(b, 1)], "kJ", "Δ_rH° = Σ sản phẩm − Σ chất đầu = %s − (%s) = %s kJ." % (num(b), num(a), num(round(b - a, 1))))
    e1, e2, e3 = R.choice([(436, 243, 432), (436, 158, 565), (436, 193, 366), (946, 436, 391)])
    if e1 == 946:
        d = e1 + 3 * e2 - 6 * e3
        return nq("N₂ + 3H₂ → 2NH₃. Biết E(N≡N) = 946, E(H–H) = 436, E(N–H) = 391 kJ/mol. Tính Δ_rH° (kJ).", d, [-d, e1 + e2 - e3, 6 * e3 - e1], "kJ",
                  "Δ_rH° = 946 + 3 × 436 − 6 × 391 = %d kJ." % d) if d > 0 else nq("N₂ + 3H₂ → 2NH₃. Biết E(N≡N) = 946, E(H–H) = 436, E(N–H) = 391 kJ/mol. Độ lớn nhiệt tỏa ra (kJ) là bao nhiêu?",
                  -d, [e1 + 3 * e2, 6 * e3, -d * 2], "kJ", "Δ_rH° = 946 + 3 × 436 − 6 × 391 = %d kJ, tỏa ra %d kJ." % (d, -d))
    X = {243: "Cl₂", 158: "F₂", 193: "Br₂"}[e2]
    Y = {243: "HCl", 158: "HF", 193: "HBr"}[e2]
    d = e1 + e2 - 2 * e3
    return nq("H₂ + %s → 2%s. Biết E(H–H) = %d, E của %s = %d, E của %s = %d kJ/mol. Phản ứng tỏa ra bao nhiêu kJ?" % (X, Y, e1, X, e2, Y, e3), -d, [e1 + e2, 2 * e3, -d / 2], "kJ",
              "Δ_rH° = %d + %d − 2 × %d = %d kJ, tỏa ra %d kJ." % (e1, e2, e3, d, -d))


def c_v(R):
    k = R.choice(["v", "Q10"])
    if k == "v":
        c1, c2, t = R.choice([(0.5, 0.3, 20), (1.0, 0.6, 40), (0.8, 0.2, 30), (0.24, 0.12, 60), (2.0, 1.5, 25), (0.9, 0.6, 15)])
        return nq("Nồng độ chất A giảm từ %s M xuống %s M trong %d s. Tính tốc độ trung bình của phản ứng theo A." % (num(c1), num(c2), t), (c1 - c2) / t, [(c1 - c2) * t, c1 / t, t / (c1 - c2)], "M/s",
                  "v = (%s − %s) : %d = %s M/s." % (num(c1), num(c2), t, num((c1 - c2) / t)))
    g, dT = R.choice([(2, 20), (3, 20), (2, 30), (2, 10), (3, 10), (4, 20)])
    return nq("Hệ số nhiệt độ Van't Hoff γ = %d. Khi tăng nhiệt độ thêm %d °C, tốc độ phản ứng tăng bao nhiêu lần?" % (g, dT), g ** (dT // 10), [g * dT // 10, g * dT, g + dT // 10], "lần",
              "v₂ : v₁ = γ^(ΔT/10) = %d^%d = %d lần." % (g, dT // 10, g ** (dT // 10)))


def c_nst(R):
    k = R.choice(["np", "gp", "tb"])
    loai = R.choice([("người", 46), ("ruồi giấm", 8), ("lúa", 24), ("ngô", 20), ("đậu Hà Lan", 14), ("cà chua", 24)])
    if k == "np":
        x = R.choice([1, 2, 3, 4, 5])
        return nq("Một tế bào %s (2n = %d) nguyên phân liên tiếp %d lần. Tạo ra bao nhiêu tế bào con?" % (loai[0], loai[1], x), 2 ** x, [2 * x, 2 ** x * loai[1], x + 2], "tế bào",
                  "Số tế bào con = 2^%d = %d." % (x, 2 ** x))
    if k == "gp":
        return nq("Tế bào %s có 2n = %d. Mỗi giao tử bình thường có bao nhiêu nhiễm sắc thể?" % (loai[0], loai[1]), loai[1] // 2, [loai[1], loai[1] * 2, loai[1] // 2 + 1], "nhiễm sắc thể",
                  "Giao tử có bộ n = %d : 2 = %d." % (loai[1], loai[1] // 2))
    n = R.choice([2, 3, 4, 5, 10])
    return nq("Có %d tế bào sinh tinh %s giảm phân bình thường. Số tinh trùng tạo ra là bao nhiêu?" % (n, loai[0]), 4 * n, [2 * n, n, 8 * n], "tinh trùng", "Mỗi tế bào sinh tinh tạo 4 tinh trùng: 4 × %d = %d." % (n, 4 * n))


def UNITS(g):
    return [
        # ---------------- Vật lí 10
        H("P", "mo-dau-va-sai-so-phep-do", "Mở đầu môn Vật lí, an toàn và sai số phép đo", "Sai số phép đo",
          "Nêu được đối tượng nghiên cứu của vật lí; vai trò của vật lí với khoa học, kĩ thuật, đời sống; quy tắc an toàn trong phòng thí nghiệm; phân biệt sai số hệ thống và sai số ngẫu nhiên; tính sai số tuyệt đối, sai số tỉ đối; đơn vị SI.",
          "đối tượng vật lí, đơn vị SI, sai số tuyệt đối, sai số tỉ đối",
          "Kết quả đo viết dạng A = Ā ± ΔA", "Sai số tỉ đối δA = ΔA : Ā × 100% cho biết mức độ chính xác của phép đo.",
          ["Vật lí nghiên cứu các dạng vận động của vật chất và năng lượng.",
           "Bảy đơn vị cơ bản SI: m, kg, s, A, K, mol, cd.",
           "Sai số hệ thống do dụng cụ; sai số ngẫu nhiên do điều kiện đo, người đo. Đo nhiều lần lấy trung bình."],
          [("Đo chiều dài được 25,0 ± 0,1 cm. Sai số tỉ đối là bao nhiêu?", ["0,1 : 25 × 100%."], "0,4%."),
           ("Đơn vị SI của cường độ dòng điện?", ["Một trong bảy đơn vị cơ bản."], "Ampe (A).")],
          [("Nhầm sai số tuyệt đối và tỉ đối", "Tuyệt đối có đơn vị; tỉ đối tính bằng %."), ("Nghĩ đo nhiều lần loại được sai số hệ thống", "Sai số hệ thống phải hiệu chỉnh dụng cụ.")],
          [("N là đơn vị cơ bản hay dẫn xuất?", "Niutơn là đơn vị dẫn xuất: 1 N = 1 kg.m/s²."),
           ("Vì sao không cắm phích điện khi tay ướt?", "Nước dẫn điện, dễ bị điện giật.")],
          [("Đơn vị SI",
            [("chiều dài", "mét (m)"), ("khối lượng", "kilôgam (kg)"), ("thời gian", "giây (s)"), ("cường độ dòng điện", "ampe (A)"), ("nhiệt độ", "kelvin (K)"), ("lượng chất", "mol"), ("cường độ sáng", "candela (cd)")],
            "Đơn vị cơ bản SI của ‘{k}’ là gì?", "{v} là đơn vị của đại lượng nào?"),
           ("Loại sai số", {"sai số hệ thống": ["thước bị mòn đầu", "cân chưa chỉnh về số 0", "đồng hồ chạy chậm", "nhiệt kế vạch chia lệch", "dụng cụ có độ chia nhỏ nhất lớn"],
                            "sai số ngẫu nhiên": ["bấm đồng hồ sớm muộn khác nhau", "gió thổi khi đo", "đặt mắt lệch khi đọc vạch mỗi lần một khác", "rung động của bàn thí nghiệm", "tay run khi đo"]}),
           ("Lĩnh vực ứng dụng",
            [("cơ học", "nghiên cứu chuyển động và lực"), ("nhiệt học", "nghiên cứu nhiệt và nhiệt độ"), ("điện từ học", "nghiên cứu điện và từ"), ("quang học", "nghiên cứu ánh sáng"),
             ("vật lí hạt nhân", "nghiên cứu hạt nhân nguyên tử"), ("thiên văn học", "nghiên cứu các thiên thể")],
            "‘{k}’ là gì?", "Lĩnh vực nào {v}?")],
          ["Mét là đơn vị cơ bản SI.", "Niutơn là đơn vị dẫn xuất.", "Sai số tỉ đối tính bằng phần trăm.", "Cân chưa chỉnh về 0 gây sai số hệ thống.",
           "Đo nhiều lần giúp giảm sai số ngẫu nhiên.", "Kelvin là đơn vị SI của nhiệt độ."],
          [("Niutơn là đơn vị cơ bản SI.", "Niutơn là đơn vị dẫn xuất."), ("Sai số tuyệt đối không có đơn vị.", "Sai số tuyệt đối có đơn vị của đại lượng đo."),
           ("Đo nhiều lần loại được sai số hệ thống.", "Phải hiệu chỉnh dụng cụ."), ("Đơn vị SI của nhiệt độ là độ C.", "Đơn vị SI là kelvin."),
           ("Gam là đơn vị cơ bản SI của khối lượng.", "Đơn vị cơ bản là kilôgam."), ("Gió thổi khi đo gây sai số hệ thống.", "Đó là sai số ngẫu nhiên.")],
          "sai số và đơn vị", "working-scientifically", calc=c_sai),
        H("P", "dong-hoc", "Độ dịch chuyển, vận tốc, gia tốc và rơi tự do", "Động học",
          "Phân biệt quãng đường và độ dịch chuyển, tốc độ và vận tốc; đồ thị độ dịch chuyển – thời gian, vận tốc – thời gian; gia tốc; chuyển động thẳng biến đổi đều (v = v₀ + at, s = v₀t + ½at²); rơi tự do; chuyển động ném.",
          "độ dịch chuyển, vận tốc, gia tốc, chuyển động biến đổi đều, rơi tự do, chuyển động ném",
          "a = (v − v₀) : t", "Rơi tự do: v = gt, h = ½gt². Chuyển động ném ngang gồm chuyển động đều theo phương ngang và rơi tự do theo phương thẳng đứng.",
          ["Độ dịch chuyển là vectơ nối vị trí đầu và cuối; quãng đường là độ dài đường đi.",
           "Chuyển động nhanh dần đều: a cùng dấu v; chậm dần đều: a ngược dấu v.",
           "v² − v₀² = 2as. Mọi vật rơi tự do cùng gia tốc g ≈ 9,8 m/s² (bỏ qua lực cản)."],
          [("Đi 3 km về phía đông rồi 4 km về phía bắc. Độ dịch chuyển bao nhiêu?", ["√(3² + 4²)."], "5 km, hướng đông bắc."),
           ("Xe từ 0 lên 20 m/s trong 5 s. Gia tốc?", ["a = 20 : 5."], "4 m/s².")],
          [("Coi quãng đường là độ dịch chuyển", "Đi một vòng về chỗ cũ: độ dịch chuyển bằng 0."), ("Nghĩ vật nặng rơi nhanh hơn trong chân không", "Trong chân không mọi vật rơi như nhau.")],
          [("Diện tích dưới đồ thị v – t cho biết gì?", "Độ dịch chuyển của vật."),
           ("Ném xiên góc bao nhiêu thì đi xa nhất (cùng độ cao)?", "Góc 45°.")],
          [("Đại lượng",
            [("quãng đường", "độ dài đường đi, đại lượng vô hướng"), ("độ dịch chuyển", "vectơ nối vị trí đầu và vị trí cuối"), ("tốc độ trung bình", "quãng đường chia thời gian"),
             ("vận tốc trung bình", "độ dịch chuyển chia thời gian"), ("gia tốc", "độ biến thiên vận tốc trong một đơn vị thời gian"), ("gia tốc rơi tự do", "khoảng 9,8 m/s² gần mặt đất")],
            "‘{k}’ là gì?", None),
           ("Đồ thị",
            [("đồ thị d – t là đường thẳng xiên", "chuyển động thẳng đều"), ("đồ thị d – t nằm ngang", "vật đứng yên"), ("đồ thị v – t là đường thẳng đi lên", "nhanh dần đều"),
             ("đồ thị v – t là đường thẳng đi xuống", "chậm dần đều"), ("đồ thị v – t nằm ngang", "chuyển động thẳng đều"), ("diện tích dưới đồ thị v – t", "độ dịch chuyển")],
            "‘{k}’ cho biết điều gì?", None),
           ("Công thức",
            [("vận tốc trong chuyển động biến đổi đều", "v = v₀ + at"), ("độ dịch chuyển trong chuyển động biến đổi đều", "d = v₀t + ½at²"), ("liên hệ v, a, d", "v² − v₀² = 2ad"),
             ("vận tốc rơi tự do", "v = gt"), ("quãng đường rơi tự do", "h = ½gt²"), ("tầm xa ném ngang", "L = v₀√(2h/g)")],
            "Công thức tính ‘{k}’ là gì?", None)],
          ["Độ dịch chuyển là đại lượng vectơ.", "a = (v − v₀) : t.", "Đồ thị v – t nằm ngang cho chuyển động thẳng đều.", "Trong chân không mọi vật rơi như nhau.",
           "Rơi tự do: h = ½gt².", "Diện tích dưới đồ thị v – t là độ dịch chuyển."],
          [("Quãng đường luôn bằng độ dịch chuyển.", "Chỉ bằng khi đi thẳng một chiều."), ("Vật nặng rơi nhanh hơn trong chân không.", "Mọi vật rơi như nhau."),
           ("Đồ thị v – t đi lên là chậm dần đều.", "Đó là nhanh dần đều."), ("Gia tốc rơi tự do khoảng 98 m/s².", "Khoảng 9,8 m/s²."),
           ("Tốc độ là đại lượng vectơ.", "Tốc độ là đại lượng vô hướng."), ("h = gt².", "h = ½gt².")],
          "động học", "forces-and-motion", calc=c_dh),
        H("P", "dong-luc-hoc-va-ba-dinh-luat-newton", "Ba định luật Newton, trọng lực, ma sát và lực cản", "Định luật Newton",
          "Phát biểu được ba định luật Newton; tổng hợp và phân tích lực; trọng lực, lực ma sát, lực cản, lực căng; khối lượng riêng và áp suất chất lỏng; lực đẩy Archimedes; moment lực và điều kiện cân bằng.",
          "định luật Newton, quán tính, trọng lực, lực ma sát, lực căng, moment lực",
          "F = ma", "Lực và phản lực cùng độ lớn, ngược chiều, đặt vào hai vật khác nhau.",
          ["Định luật I: không có lực (hoặc hợp lực bằng 0) thì vật đứng yên hoặc chuyển động thẳng đều (quán tính).",
           "Định luật II: a = F : m. Định luật III: lực và phản lực.",
           "Lực ma sát trượt F = μN; vật cân bằng khi hợp lực và tổng moment bằng 0."],
          [("Xe buýt phanh gấp, hành khách ngả về phía trước. Vì sao?", ["Quán tính."], "Do quán tính, người có xu hướng giữ vận tốc cũ."),
           ("Lực 10 N tác dụng lên vật 2 kg. Gia tốc?", ["a = F : m."], "5 m/s².")],
          [("Nghĩ lực và phản lực triệt tiêu nhau", "Chúng đặt vào hai vật khác nhau nên không triệt tiêu."), ("Nghĩ cần lực để duy trì chuyển động đều", "Không cần lực nếu không có cản trở.")],
          [("Vì sao phải thắt dây an toàn?", "Khi xe dừng đột ngột, dây giữ người không bị lao về phía trước do quán tính."),
           ("Trọng lượng và khối lượng khác nhau thế nào?", "Khối lượng là lượng chất (kg); trọng lượng là lực hút của Trái Đất (N), P = mg.")],
          [("Định luật",
            [("định luật I Newton", "vật giữ nguyên trạng thái khi hợp lực bằng 0"), ("định luật II Newton", "gia tốc tỉ lệ thuận với lực, tỉ lệ nghịch với khối lượng"),
             ("định luật III Newton", "lực và phản lực cùng độ lớn, ngược chiều"), ("quán tính", "xu hướng bảo toàn vận tốc của vật"), ("khối lượng", "số đo mức quán tính của vật")],
            "‘{k}’ nói gì?", None, ["vật luôn chuyển động tròn", "lực tỉ lệ nghịch với gia tốc"]),
           ("Hiện tượng",
            [("hành khách ngả về trước khi xe phanh", "quán tính"), ("súng giật lùi khi bắn", "định luật III Newton"), ("đẩy xe nặng thì xe tăng tốc chậm hơn xe nhẹ", "định luật II Newton"),
             ("tên lửa phụt khí xuống để bay lên", "định luật III Newton"), ("giũ áo cho sạch bụi", "quán tính"), ("chèo thuyền đẩy nước ra sau", "định luật III Newton"),
             ("rũ bóng nước ra khỏi ô", "quán tính"), ("cùng lực, xe tải đầy hàng tăng tốc chậm hơn", "định luật II Newton")],
            "‘{k}’ được giải thích bằng điều gì?", None),
           ("Lực",
            [("trọng lực", "lực hút của Trái Đất, P = mg"), ("lực ma sát trượt", "F = μN, ngược chiều chuyển động"), ("lực căng dây", "dọc theo dây, hướng vào giữa dây"),
             ("lực đẩy Archimedes", "F = ρgV, hướng lên"), ("lực cản của không khí", "tăng khi tốc độ tăng"), ("phản lực của mặt sàn", "vuông góc với mặt sàn")],
            "‘{k}’ có đặc điểm gì?", None)],
          ["F = ma.", "Lực và phản lực đặt vào hai vật khác nhau.", "Khối lượng là số đo mức quán tính.", "Súng giật lùi do định luật III Newton.",
           "Lực ma sát trượt bằng μN.", "Trọng lực P = mg."],
          [("Lực và phản lực triệt tiêu nhau.", "Chúng đặt vào hai vật khác nhau."), ("Cần lực để duy trì chuyển động thẳng đều.", "Không cần nếu hợp lực bằng 0."),
           ("Gia tốc tỉ lệ thuận với khối lượng.", "Gia tốc tỉ lệ nghịch với khối lượng."), ("Khối lượng đo bằng niutơn.", "Khối lượng đo bằng kg."),
           ("Hành khách ngả về trước do lực đẩy của ghế.", "Do quán tính."), ("Lực ma sát trượt cùng chiều chuyển động.", "Ngược chiều chuyển động.")],
          "động lực học", "forces-and-motion", calc=c_nt),
        H("P", "nang-luong-cong-va-cong-suat", "Năng lượng, công, công suất, cơ năng và hiệu suất", "Công và năng lượng",
          "Nêu được công A = Fs cos α; công suất P = A/t; động năng, thế năng; định luật bảo toàn cơ năng; hiệu suất H = A_ích/A_toàn phần.",
          "công, công suất, động năng, thế năng, bảo toàn cơ năng, hiệu suất",
          "A = F.s.cos α", "Cơ năng bảo toàn khi chỉ có trọng lực; hiệu suất luôn nhỏ hơn 100%.",
          ["Công dương khi lực cùng hướng dịch chuyển (α < 90°), âm khi lực cản (α > 90°), bằng 0 khi vuông góc.",
           "W_đ = ½mv²; W_t = mgh; W = W_đ + W_t.",
           "H = năng lượng có ích : năng lượng toàn phần × 100%."],
          [("Lực vuông góc với hướng dịch chuyển thực hiện công bao nhiêu?", ["cos 90° = 0."], "Bằng 0."),
           ("Thả vật từ 5 m (g = 10). Tốc độ khi chạm đất?", ["mgh = ½mv²."], "10 m/s.")],
          [("Quên cos α", "A = Fs cos α, không phải luôn bằng Fs."), ("Nghĩ hiệu suất có thể vượt 100%", "Luôn có hao phí nên H < 100%.")],
          [("1 kWh bằng bao nhiêu jun?", "3,6 × 10⁶ J."),
           ("Vì sao xe đạp lên dốc phải đạp mạnh?", "Cần thực hiện công để tăng thế năng.")],
          [("Công dương, âm hay bằng 0",
            [("lực kéo cùng hướng dịch chuyển", "công dương"), ("lực ma sát khi vật trượt", "công âm"), ("trọng lực khi vật chuyển động ngang", "công bằng 0"),
             ("trọng lực khi vật rơi xuống", "công dương"), ("trọng lực khi ném vật lên", "công âm"), ("lực hướng tâm trong chuyển động tròn đều", "công bằng 0"),
             ("lực hãm phanh của xe", "công âm"), ("lực nâng vật lên cao đều", "công dương")],
            "‘{k}’ thực hiện công thế nào?", None, ["công vô cùng lớn"]),
           ("Năng lượng và công thức",
            [("động năng", "W_đ = ½mv²"), ("thế năng trọng trường", "W_t = mgh"), ("cơ năng", "W = W_đ + W_t"), ("công", "A = Fs cos α"), ("công suất", "P = A : t"), ("hiệu suất", "H = A_ích : A_toàn phần")],
            "Công thức của ‘{k}’ là gì?", None),
           ("Hiệu suất",
            [("động cơ xăng", "khoảng 25–30%"), ("động cơ điện", "khoảng 80–95%"), ("bóng đèn sợi đốt", "dưới 10% thành ánh sáng"), ("đèn LED", "khoảng 30–50% thành ánh sáng"),
             ("pin mặt trời thông thường", "khoảng 15–22%"), ("máy biến áp", "trên 95%")],
            "Hiệu suất của ‘{k}’ vào khoảng bao nhiêu?", None)],
          ["Lực vuông góc với hướng dịch chuyển không thực hiện công.", "Công suất P = A : t.", "Cơ năng bảo toàn khi chỉ có trọng lực.", "Hiệu suất luôn nhỏ hơn 100%.",
           "Lực ma sát thực hiện công âm.", "Động cơ điện có hiệu suất cao hơn động cơ xăng."],
          [("Lực vuông góc với dịch chuyển thực hiện công lớn nhất.", "Công bằng 0."), ("Hiệu suất có thể vượt 100%.", "Luôn nhỏ hơn 100%."),
           ("Công suất bằng công nhân thời gian.", "P = A : t."), ("Lực ma sát thực hiện công dương.", "Công âm."),
           ("Bóng đèn sợi đốt có hiệu suất trên 90%.", "Dưới 10%."), ("Cơ năng luôn bảo toàn kể cả khi có ma sát.", "Ma sát làm cơ năng giảm.")],
          "công và năng lượng", "energy", calc=c_nl),
        H("P", "dong-luong-va-va-cham", "Động lượng, định luật bảo toàn động lượng và va chạm", "Động lượng",
          "Nêu được động lượng p = mv; định luật bảo toàn động lượng trong hệ kín; va chạm đàn hồi, va chạm mềm; liên hệ lực và tốc độ thay đổi động lượng (F = Δp/Δt); chuyển động bằng phản lực.",
          "động lượng, bảo toàn động lượng, va chạm mềm, va chạm đàn hồi, xung lượng",
          "p = mv", "Trong hệ kín, tổng động lượng được bảo toàn. F = Δp : Δt.",
          ["Động lượng là vectơ cùng hướng vận tốc, đơn vị kg.m/s.",
           "Va chạm mềm: sau va chạm hai vật dính vào nhau, động năng không bảo toàn.",
           "Tăng thời gian va chạm làm giảm lực: túi khí, đệm nhảy, gập gối khi tiếp đất."],
          [("Vì sao túi khí giúp giảm chấn thương?", ["Δp như nhau, tăng Δt."], "Kéo dài thời gian va chạm nên lực tác dụng nhỏ hơn."),
           ("Tên lửa chuyển động nhờ đâu?", ["Khí phụt ra sau."], "Chuyển động bằng phản lực, bảo toàn động lượng.")],
          [("Quên động lượng là vectơ", "Hai vật ngược chiều thì trừ động lượng."), ("Nghĩ va chạm mềm bảo toàn động năng", "Chỉ bảo toàn động lượng.")],
          [("Xung lượng của lực là gì?", "FΔt, bằng độ biến thiên động lượng."),
           ("Vì sao nhảy xuống cát đỡ đau hơn xuống nền xi măng?", "Cát kéo dài thời gian dừng lại nên lực nhỏ hơn.")],
          [("Khái niệm",
            [("động lượng", "tích khối lượng và vận tốc"), ("hệ kín", "hệ không chịu ngoại lực hoặc ngoại lực cân bằng"), ("va chạm mềm", "sau va chạm hai vật dính vào nhau"),
             ("va chạm đàn hồi", "động năng tổng được bảo toàn"), ("xung lượng của lực", "tích lực và thời gian tác dụng"), ("chuyển động bằng phản lực", "một phần tách ra làm phần còn lại chuyển động ngược chiều")],
            "‘{k}’ là gì?", None),
           ("Ứng dụng",
            [("túi khí ô tô", "kéo dài thời gian va chạm, giảm lực"), ("đệm nhảy cao", "kéo dài thời gian dừng, giảm lực"), ("súng giật lùi", "bảo toàn động lượng"),
             ("tên lửa bay", "chuyển động bằng phản lực"), ("thủ môn lùi tay khi bắt bóng", "kéo dài thời gian, giảm lực"), ("mũ bảo hiểm có lớp xốp", "kéo dài thời gian va chạm")],
            "‘{k}’ dựa trên điều gì?", None),
           ("Va chạm", {"va chạm mềm": ["viên đạn găm vào bao cát", "hai toa tàu móc dính vào nhau", "xe tải đâm và dính vào xe con", "cục đất sét ném dính vào tường", "người nhảy lên xe goòng đang chạy"],
                        "gần đúng va chạm đàn hồi": ["hai bi a chạm nhau", "bi ve va nhau", "quả bóng nảy lên gần như cũ", "các quả nặng trong con lắc Newton", "phân tử khí va vào thành bình"]})],
          ["Động lượng là đại lượng vectơ.", "Trong hệ kín, động lượng được bảo toàn.", "Túi khí kéo dài thời gian va chạm.", "Va chạm mềm không bảo toàn động năng.",
           "F = Δp : Δt.", "Tên lửa chuyển động bằng phản lực."],
          [("Động lượng là đại lượng vô hướng.", "Động lượng là vectơ."), ("Va chạm mềm bảo toàn động năng.", "Chỉ bảo toàn động lượng."),
           ("Túi khí làm tăng lực va chạm.", "Túi khí giảm lực."), ("Đơn vị động lượng là N/m.", "Đơn vị là kg.m/s."),
           ("Tên lửa cần không khí để đẩy.", "Tên lửa bay được trong chân không nhờ phản lực."), ("Hệ có ngoại lực lớn vẫn bảo toàn động lượng.", "Chỉ hệ kín mới bảo toàn.")],
          "động lượng", "forces-and-motion", calc=c_p),
        H("P", "chuyen-dong-tron-va-bien-dang", "Chuyển động tròn đều và biến dạng của vật rắn", "Chuyển động tròn",
          "Nêu được radian, tốc độ góc, chu kì, tần số; gia tốc hướng tâm a = v²/r = ω²r; lực hướng tâm; biến dạng kéo, nén; định luật Hooke F = kΔl.",
          "radian, tốc độ góc, gia tốc hướng tâm, lực hướng tâm, định luật Hooke",
          "a_ht = v² : r", "Trong giới hạn đàn hồi, lực đàn hồi tỉ lệ thuận với độ biến dạng: F = kΔl.",
          ["ω = 2π : T = 2πf; v = ωr.",
           "Lực hướng tâm F = mv² : r luôn hướng vào tâm quỹ đạo.",
           "Vượt giới hạn đàn hồi, vật không trở lại hình dạng ban đầu."],
          [("Kim giây có chu kì bao nhiêu?", ["Quay một vòng hết 60 s."], "60 s."),
           ("Lò xo k = 100 N/m dãn 2 cm. Lực đàn hồi?", ["100 × 0,02."], "2 N.")],
          [("Quên đổi cm sang m", "Δl phải tính bằng mét."), ("Nghĩ lực hướng tâm là một loại lực mới", "Lực hướng tâm là hợp lực của các lực có sẵn (trọng lực, ma sát, lực căng…).")],
          [("Vì sao đường đua ở khúc cua được làm nghiêng?", "Để phản lực có thành phần hướng vào tâm, giúp xe vào cua an toàn."),
           ("Vệ tinh quay quanh Trái Đất nhờ lực nào?", "Lực hấp dẫn đóng vai trò lực hướng tâm.")],
          [("Đại lượng",
            [("chu kì", "thời gian vật đi hết một vòng"), ("tần số", "số vòng đi được trong một giây"), ("tốc độ góc", "góc quét được trong một đơn vị thời gian"),
             ("gia tốc hướng tâm", "a = v² : r, hướng vào tâm"), ("lực hướng tâm", "hợp lực hướng vào tâm, F = mv² : r"), ("radian", "góc chắn cung có độ dài bằng bán kính")],
            "‘{k}’ là gì?", None),
           ("Lực hướng tâm do đâu",
            [("Mặt Trăng quay quanh Trái Đất", "lực hấp dẫn"), ("xe vào khúc cua trên đường bằng", "lực ma sát nghỉ"), ("vật buộc dây quay tròn", "lực căng dây"),
             ("electron quay quanh hạt nhân (mẫu Bohr)", "lực hút tĩnh điện"), ("vệ tinh địa tĩnh", "lực hấp dẫn"), ("quần áo trong lồng máy giặt quay", "phản lực của thành lồng")],
            "Khi ‘{k}’, lực nào đóng vai trò lực hướng tâm?", None),
           ("Biến dạng",
            [("kéo dãn lò xo", "biến dạng kéo"), ("nén cột nhà", "biến dạng nén"), ("dây cáp cầu treo", "biến dạng kéo"), ("chân bàn chịu sức nặng", "biến dạng nén"),
             ("lò xo trở lại như cũ sau khi thôi kéo", "biến dạng đàn hồi"), ("kéo quá mức, lò xo dãn mãi", "vượt giới hạn đàn hồi")],
            "‘{k}’ là loại biến dạng gì?", None, ["biến dạng xoắn hóa học"])],
          ["Gia tốc hướng tâm bằng v² chia r.", "Lực hướng tâm luôn hướng vào tâm.", "ω = 2π : T.", "Trong giới hạn đàn hồi F = kΔl.",
           "Lực hấp dẫn đóng vai trò lực hướng tâm cho vệ tinh.", "Vượt giới hạn đàn hồi vật không trở lại như cũ."],
          [("Lực hướng tâm hướng ra xa tâm.", "Lực hướng tâm hướng vào tâm."), ("a = v : r.", "a = v² : r."), ("Tần số là thời gian đi một vòng.", "Đó là chu kì."),
           ("F = k : Δl.", "F = kΔl."), ("Lực hướng tâm là một loại lực riêng.", "Là hợp lực của các lực có sẵn."), ("Chuyển động tròn đều không có gia tốc.", "Có gia tốc hướng tâm.")],
          "chuyển động tròn và biến dạng", "forces-and-motion", calc=c_tron),
        # ---------------- Hóa học 10
        H("H", "cau-tao-nguyen-tu", "Cấu tạo nguyên tử, nguyên tố hóa học và cấu hình electron", "Cấu tạo nguyên tử",
          "Trình bày được thành phần nguyên tử (proton, neutron, electron); số khối A = Z + N; đồng vị, nguyên tử khối trung bình; orbital nguyên tử, lớp, phân lớp; viết cấu hình electron (Z = 1–20).",
          "số khối, đồng vị, nguyên tử khối trung bình, orbital, cấu hình electron",
          "A = Z + N", "Cấu hình electron điền theo thứ tự 1s 2s 2p 3s 3p 4s; phân lớp s tối đa 2, p tối đa 6 electron.",
          ["Đồng vị là các nguyên tử có cùng số proton, khác số neutron.",
           "Nguyên tử khối trung bình = Σ(số khối × phần trăm) : 100.",
           "Lớp ngoài cùng 1–3 electron: thường là kim loại; 5–7: phi kim; 8: khí hiếm."],
          [("Na có Z = 11. Viết cấu hình electron.", ["Điền 1s 2s 2p 3s."], "1s²2s²2p⁶3s¹."),
           ("Chlorine có ³⁵Cl (75%) và ³⁷Cl (25%). Nguyên tử khối trung bình?", ["(35 × 75 + 37 × 25) : 100."], "35,5.")],
          [("Nhầm số khối với nguyên tử khối trung bình", "Số khối là số nguyên của một đồng vị."), ("Điền 3d trước 4s", "Mức năng lượng 4s thấp hơn 3d.")],
          [("Vì sao nguyên tử trung hòa điện?", "Số proton bằng số electron."),
           ("Orbital nguyên tử là gì?", "Khu vực không gian quanh hạt nhân nơi xác suất tìm thấy electron lớn nhất.")],
          [("Cấu hình electron",
            [("H (Z = 1)", "1s¹"), ("C (Z = 6)", "1s²2s²2p²"), ("N (Z = 7)", "1s²2s²2p³"), ("O (Z = 8)", "1s²2s²2p⁴"), ("Ne (Z = 10)", "1s²2s²2p⁶"),
             ("Na (Z = 11)", "1s²2s²2p⁶3s¹"), ("Mg (Z = 12)", "1s²2s²2p⁶3s²"), ("Cl (Z = 17)", "1s²2s²2p⁶3s²3p⁵"), ("K (Z = 19)", "1s²2s²2p⁶3s²3p⁶4s¹")],
            "Cấu hình electron của ‘{k}’ là gì?", None),
           ("Số hạt",
            [("²³Na (Z = 11)", "11 proton, 12 neutron"), ("¹⁶O (Z = 8)", "8 proton, 8 neutron"), ("³⁵Cl (Z = 17)", "17 proton, 18 neutron"), ("¹²C (Z = 6)", "6 proton, 6 neutron"),
             ("⁴⁰Ca (Z = 20)", "20 proton, 20 neutron"), ("²⁷Al (Z = 13)", "13 proton, 14 neutron"), ("¹⁴N (Z = 7)", "7 proton, 7 neutron"), ("³⁹K (Z = 19)", "19 proton, 20 neutron")],
            "Nguyên tử ‘{k}’ có bao nhiêu proton và neutron?", None),
           ("Khái niệm",
            [("số khối", "tổng số proton và neutron"), ("số hiệu nguyên tử", "số proton trong hạt nhân"), ("đồng vị", "nguyên tử cùng số proton, khác số neutron"),
             ("phân lớp s", "chứa tối đa 2 electron"), ("phân lớp p", "chứa tối đa 6 electron"), ("electron hóa trị", "electron lớp ngoài cùng quyết định tính chất hóa học")],
            "‘{k}’ là gì?", None)],
          ["A = Z + N.", "Đồng vị có cùng số proton.", "Phân lớp p chứa tối đa 6 electron.", "Cấu hình của Na là 1s²2s²2p⁶3s¹.",
           "Nguyên tử trung hòa điện.", "Electron lớp ngoài cùng quyết định tính chất hóa học."],
          [("Đồng vị có cùng số neutron, khác số proton.", "Cùng số proton, khác số neutron."), ("Phân lớp s chứa tối đa 6 electron.", "Phân lớp s chứa tối đa 2 electron."),
           ("A = Z − N.", "A = Z + N."), ("Electron nằm trong hạt nhân.", "Electron ở vỏ nguyên tử."),
           ("Nguyên tử có 7 electron lớp ngoài cùng là kim loại.", "Thường là phi kim."), ("Phân lớp 3d được điền trước 4s.", "4s điền trước 3d.")],
          "cấu tạo nguyên tử", "matter"),
        H("H", "bang-tuan-hoan-va-dinh-luat-tuan-hoan", "Bảng tuần hoàn và định luật tuần hoàn", "Định luật tuần hoàn",
          "Mô tả được cấu tạo bảng tuần hoàn (ô, chu kì, nhóm A, nhóm B, khối s, p, d, f); xu hướng biến đổi bán kính nguyên tử, độ âm điện, tính kim loại, tính phi kim theo chu kì và nhóm; định luật tuần hoàn.",
          "chu kì, nhóm A, bán kính nguyên tử, độ âm điện, tính kim loại, tính phi kim",
          "Trong chu kì, trái sang phải: kim loại giảm, phi kim tăng", "Trong nhóm A, từ trên xuống bán kính tăng, tính kim loại tăng, độ âm điện giảm.",
          ["Số thứ tự chu kì = số lớp electron; số thứ tự nhóm A = số electron lớp ngoài cùng.",
           "Trong chu kì, bán kính giảm, độ âm điện tăng từ trái sang phải.",
           "Fluorine có độ âm điện lớn nhất; caesium (Cs) là kim loại mạnh nhất (bền)."],
          [("So sánh tính kim loại của Na và Mg.", ["Cùng chu kì 3, Na đứng trước."], "Na mạnh hơn Mg."),
           ("Nguyên tố có cấu hình [Ne]3s²3p⁵ ở đâu?", ["3 lớp, 7 electron ngoài cùng."], "Chu kì 3, nhóm VIIA (chlorine).")],
          [("Nghĩ bán kính tăng từ trái sang phải trong chu kì", "Bán kính giảm vì điện tích hạt nhân tăng."), ("Nhầm số nhóm với số lớp", "Số lớp → chu kì; electron ngoài cùng → nhóm A.")],
          [("Định luật tuần hoàn phát biểu thế nào?", "Tính chất các nguyên tố biến đổi tuần hoàn theo chiều tăng điện tích hạt nhân."),
           ("Oxide cao nhất của nhóm VIA có công thức gì?", "RO₃, ví dụ SO₃.")],
          [("Xu hướng", {"đại lượng tăng dần": ["bán kính nguyên tử trong nhóm A, từ trên xuống", "độ âm điện trong chu kì, từ trái sang phải", "tính kim loại trong nhóm A, từ trên xuống",
                                  "tính phi kim trong chu kì, từ trái sang phải", "điện tích hạt nhân trong chu kì, từ trái sang phải", "số lớp electron trong nhóm A, từ trên xuống"],
                         "đại lượng giảm dần": ["bán kính nguyên tử trong chu kì, từ trái sang phải", "độ âm điện trong nhóm A, từ trên xuống", "tính kim loại trong chu kì, từ trái sang phải",
                                      "tính phi kim trong nhóm A, từ trên xuống", "tính base của hydroxide trong chu kì, từ trái sang phải", "tính oxi hóa của halogen từ F₂ đến I₂"]},),
           ("So sánh",
            [("tính kim loại của Na và Mg", "Na mạnh hơn"), ("tính kim loại của K và Na", "K mạnh hơn"), ("tính phi kim của Cl và S", "Cl mạnh hơn"), ("tính phi kim của F và Cl", "F mạnh hơn"),
             ("độ âm điện của O và N", "O lớn hơn"), ("bán kính của Na và Cl", "Na lớn hơn"), ("bán kính của K và Na", "K lớn hơn"), ("độ âm điện của F và O", "F lớn hơn")],
            "So sánh ‘{k}’.", None, ["bằng nhau"]),
           ("Khối nguyên tố", {"khối s": ["H", "Na", "K", "Mg", "Ca", "Li"], "khối p": ["C", "N", "O", "Cl", "Al", "S"], "khối d": ["Fe", "Cu", "Zn", "Cr", "Mn", "Ni"]})],
          ["Trong chu kì, bán kính nguyên tử giảm từ trái sang phải.", "Fluorine có độ âm điện lớn nhất.", "Trong nhóm A, tính kim loại tăng từ trên xuống.", "Số lớp electron bằng số thứ tự chu kì.",
           "K có tính kim loại mạnh hơn Na.", "Fe thuộc khối d."],
          [("Trong chu kì, bán kính tăng từ trái sang phải.", "Bán kính giảm."), ("Oxygen có độ âm điện lớn nhất.", "Fluorine lớn nhất."),
           ("Trong nhóm A, độ âm điện tăng từ trên xuống.", "Độ âm điện giảm từ trên xuống."), ("Na có tính kim loại yếu hơn Mg.", "Na mạnh hơn Mg."),
           ("Số electron lớp ngoài cùng bằng số chu kì.", "Bằng số thứ tự nhóm A."), ("Cl thuộc khối s.", "Cl thuộc khối p.")],
          "định luật tuần hoàn", "matter"),
        H("H", "lien-ket-hoa-hoc", "Liên kết ion, liên kết cộng hóa trị và liên kết hydrogen", "Liên kết hóa học",
          "Trình bày được quy tắc octet; liên kết ion; liên kết cộng hóa trị (không phân cực, phân cực) theo hiệu độ âm điện; liên kết σ, π; liên kết hydrogen và tương tác van der Waals; ảnh hưởng đến tính chất vật lí.",
          "quy tắc octet, liên kết ion, cộng hóa trị phân cực, liên kết σ và π, liên kết hydrogen",
          "Nguyên tử liên kết để đạt 8 electron lớp ngoài cùng", "Hiệu độ âm điện ≥ 1,7: liên kết ion; 0,4 đến dưới 1,7: cộng hóa trị phân cực; dưới 0,4: không phân cực.",
          ["Liên kết ion: lực hút tĩnh điện giữa ion trái dấu (NaCl).",
           "Liên kết đơn gồm 1 liên kết σ; liên kết đôi gồm 1 σ và 1 π; liên kết ba gồm 1 σ và 2 π.",
           "Liên kết hydrogen giữa H (gắn với F, O, N) và nguyên tử F, O, N khác làm nước có nhiệt độ sôi cao."],
          [("Phân tử N₂ có những liên kết nào?", ["N≡N là liên kết ba."], "1 liên kết σ và 2 liên kết π."),
           ("Vì sao nước sôi ở 100 °C, cao hơn H₂S?", ["Nước có liên kết hydrogen."], "Do liên kết hydrogen giữa các phân tử nước.")],
          [("Gọi liên kết hydrogen là liên kết cộng hóa trị", "Liên kết hydrogen là tương tác yếu giữa các phân tử."), ("Nghĩ liên kết đôi có 2 liên kết σ", "Liên kết đôi gồm 1 σ và 1 π.")],
          [("Vì sao NaCl rắn có nhiệt độ nóng chảy cao?", "Lực hút giữa các ion trong mạng tinh thể rất mạnh."),
           ("Phân tử CO₂ có phân cực không?", "Liên kết C=O phân cực nhưng phân tử thẳng nên không phân cực.")],
          [("Loại liên kết",
            [("NaCl", "liên kết ion"), ("MgO", "liên kết ion"), ("KF", "liên kết ion"), ("H₂", "cộng hóa trị không phân cực"), ("Cl₂", "cộng hóa trị không phân cực"), ("N₂", "cộng hóa trị không phân cực"),
             ("HCl", "cộng hóa trị phân cực"), ("H₂O", "cộng hóa trị phân cực"), ("NH₃", "cộng hóa trị phân cực")],
            "Trong ‘{k}’ có loại liên kết nào?", None, ["liên kết kim loại"]),
           ("Số liên kết σ và π",
            [("H₂", "1 σ, 0 π"), ("O₂", "1 σ, 1 π"), ("N₂", "1 σ, 2 π"), ("CO₂", "2 σ, 2 π"), ("C₂H₄", "5 σ, 1 π"), ("C₂H₂", "3 σ, 2 π"), ("CH₄", "4 σ, 0 π"), ("HCN", "2 σ, 2 π")],
            "Phân tử ‘{k}’ có bao nhiêu liên kết σ và π?", None),
           ("Liên kết hydrogen", {"chất có liên kết hydrogen giữa các phân tử": ["H₂O", "NH₃", "HF", "C₂H₅OH", "CH₃COOH", "CH₃OH"],
                                  "chất không có liên kết hydrogen giữa các phân tử": ["CH₄", "H₂S", "CO₂", "N₂", "CCl₄", "HCl"]})],
          ["NaCl có liên kết ion.", "N₂ có một liên kết ba.", "Nước có liên kết hydrogen giữa các phân tử.", "Liên kết đôi gồm 1 σ và 1 π.",
           "HCl có liên kết cộng hóa trị phân cực.", "CO₂ là phân tử không phân cực."],
          [("Liên kết đôi gồm 2 liên kết σ.", "Gồm 1 σ và 1 π."), ("CH₄ có liên kết hydrogen giữa các phân tử.", "CH₄ không có."),
           ("NaCl có liên kết cộng hóa trị.", "NaCl có liên kết ion."), ("H₂ có liên kết phân cực.", "H₂ không phân cực."),
           ("Liên kết hydrogen mạnh hơn liên kết ion.", "Liên kết hydrogen yếu hơn nhiều."), ("CO₂ là phân tử phân cực mạnh.", "CO₂ không phân cực.")],
          "liên kết hóa học", "matter"),
        H("H", "phan-ung-oxi-hoa-khu", "Số oxi hóa và phản ứng oxi hóa – khử", "Phản ứng oxi hóa – khử",
          "Xác định được số oxi hóa; khái niệm chất oxi hóa, chất khử, quá trình oxi hóa, quá trình khử; cân bằng phản ứng oxi hóa – khử bằng phương pháp thăng bằng electron; ý nghĩa trong đời sống.",
          "số oxi hóa, chất oxi hóa, chất khử, cân bằng electron",
          "Chất khử nhường electron, chất oxi hóa nhận electron", "Số oxi hóa của chất khử tăng, của chất oxi hóa giảm.",
          ["Số oxi hóa: đơn chất bằng 0; H thường +1; O thường −2; tổng trong hợp chất bằng 0.",
           "Fe + CuSO₄ → FeSO₄ + Cu: Fe là chất khử (0 → +2), Cu²⁺ là chất oxi hóa (+2 → 0).",
           "Cân bằng: tổng electron nhường bằng tổng electron nhận."],
          [("Số oxi hóa của S trong H₂SO₄?", ["2(+1) + x + 4(−2) = 0."], "+6."),
           ("Trong 2Mg + O₂ → 2MgO, chất nào là chất khử?", ["Mg: 0 → +2."], "Mg.")],
          [("Nhầm chất khử với quá trình khử", "Chất khử bị oxi hóa (nhường electron)."), ("Quên số oxi hóa của đơn chất bằng 0", "Fe, O₂, Cl₂ có số oxi hóa 0.")],
          [("Pin, ắc quy liên quan gì đến oxi hóa – khử?", "Năng lượng điện sinh ra từ phản ứng oxi hóa – khử."),
           ("Sự gỉ sắt có phải phản ứng oxi hóa – khử không?", "Có: sắt nhường electron, oxygen nhận electron.")],
          [("Số oxi hóa",
            [("S trong H₂SO₄", "+6"), ("N trong NH₃", "−3"), ("N trong HNO₃", "+5"), ("Mn trong KMnO₄", "+7"), ("Cl trong HCl", "−1"), ("Cl trong Cl₂", "0"), ("Fe trong Fe₂O₃", "+3"),
             ("C trong CO₂", "+4"), ("S trong H₂S", "−2"), ("Cr trong K₂Cr₂O₇", "+6")],
            "Số oxi hóa của ‘{k}’ là bao nhiêu?", None),
           ("Chất oxi hóa, chất khử",
            [("Fe trong Fe + CuSO₄", "chất khử"), ("Cu²⁺ trong Fe + CuSO₄", "chất oxi hóa"), ("Mg trong 2Mg + O₂", "chất khử"), ("O₂ trong 2Mg + O₂", "chất oxi hóa"),
             ("H₂ trong CuO + H₂", "chất khử"), ("CuO trong CuO + H₂", "chất oxi hóa"), ("Cl₂ trong 2Na + Cl₂", "chất oxi hóa"), ("Zn trong Zn + 2HCl", "chất khử")],
            "Trong phản ứng, ‘{k}’ đóng vai trò gì?", None, ["chất xúc tác", "dung môi"]),
           ("Khái niệm",
            [("chất khử", "chất nhường electron"), ("chất oxi hóa", "chất nhận electron"), ("quá trình oxi hóa", "quá trình nhường electron"), ("quá trình khử", "quá trình nhận electron"),
             ("phản ứng oxi hóa – khử", "phản ứng có sự thay đổi số oxi hóa"), ("số oxi hóa của đơn chất", "bằng 0")],
            "‘{k}’ là gì?", "Khái niệm nào là {v}?")],
          ["Chất khử nhường electron.", "Số oxi hóa của S trong H₂SO₄ là +6.", "Số oxi hóa của đơn chất bằng 0.", "Gỉ sắt là phản ứng oxi hóa – khử.",
           "Trong Fe + CuSO₄, Fe là chất khử.", "Tổng electron nhường bằng tổng electron nhận."],
          [("Chất khử nhận electron.", "Chất khử nhường electron."), ("Số oxi hóa của Cl₂ là −1.", "Số oxi hóa của đơn chất là 0."),
           ("Quá trình khử là nhường electron.", "Quá trình khử là nhận electron."), ("Số oxi hóa của N trong NH₃ là +3.", "Là −3."),
           ("Chất oxi hóa có số oxi hóa tăng.", "Số oxi hóa của chất oxi hóa giảm."), ("Phản ứng trung hòa là phản ứng oxi hóa – khử.", "Không có thay đổi số oxi hóa.")],
          "phản ứng oxi hóa – khử", "matter"),
        H("H", "nang-luong-hoa-hoc", "Năng lượng hóa học: enthalpy và biến thiên enthalpy", "Năng lượng hóa học",
          "Nêu được phản ứng tỏa nhiệt, thu nhiệt; biến thiên enthalpy chuẩn Δ_rH°; enthalpy tạo thành chuẩn Δ_fH°; tính Δ_rH° theo enthalpy tạo thành và theo năng lượng liên kết; biểu diễn bằng sơ đồ.",
          "tỏa nhiệt, thu nhiệt, Δ_rH°, enthalpy tạo thành, năng lượng liên kết",
          "Δ_rH° âm là tỏa nhiệt, dương là thu nhiệt", "Δ_rH° = Σ Δ_fH°(sản phẩm) − Σ Δ_fH°(chất đầu) = Σ E(chất đầu) − Σ E(sản phẩm).",
          ["Điều kiện chuẩn: 1 bar, 25 °C (298 K).",
           "Enthalpy tạo thành chuẩn của đơn chất bền bằng 0.",
           "Phản ứng đốt cháy nhiên liệu tỏa nhiệt; phản ứng nhiệt phân thường thu nhiệt."],
          [("Đốt 1 mol CH₄ có Δ_rH° = −890 kJ. Phản ứng tỏa hay thu nhiệt?", ["Δ_rH° âm."], "Tỏa nhiệt 890 kJ."),
           ("Δ_fH° của O₂(g) bằng bao nhiêu?", ["Đơn chất bền."], "0 kJ/mol.")],
          [("Nhầm dấu Δ_rH°", "Tỏa nhiệt thì Δ_rH° âm."), ("Đảo thứ tự khi tính theo năng lượng liên kết", "Năng lượng liên kết: chất đầu trừ sản phẩm.")],
          [("Vì sao túi chườm lạnh tức thì lạnh đi?", "Muối NH₄NO₃ tan trong nước thu nhiệt."),
           ("Đơn vị của Δ_rH° là gì?", "kJ (cho phương trình) hoặc kJ/mol.")],
          [("Tỏa hay thu nhiệt", {"phản ứng tỏa nhiệt (Δ_rH° < 0)": ["đốt cháy methane", "đốt cháy than", "phản ứng trung hòa acid – base", "vôi sống tác dụng với nước", "hô hấp tế bào", "nhiệt nhôm"],
                                  "phản ứng thu nhiệt (Δ_rH° > 0)": ["nhiệt phân CaCO₃", "quang hợp", "nhiệt phân KMnO₄", "hòa tan NH₄NO₃ vào nước", "điện phân nước", "nung NaHCO₃"]}),
           ("Khái niệm",
            [("biến thiên enthalpy chuẩn", "nhiệt tỏa ra hay thu vào của phản ứng ở điều kiện chuẩn"), ("enthalpy tạo thành chuẩn", "nhiệt kèm theo khi tạo 1 mol chất từ đơn chất bền"),
             ("điều kiện chuẩn", "áp suất 1 bar, thường lấy 25 °C"), ("năng lượng liên kết", "năng lượng cần để phá vỡ 1 mol liên kết ở thể khí"),
             ("phản ứng tỏa nhiệt", "giải phóng năng lượng ra môi trường"), ("phản ứng thu nhiệt", "nhận năng lượng từ môi trường")],
            "‘{k}’ là gì?", None),
           ("Công thức",
            [("Δ_rH° theo enthalpy tạo thành", "Σ Δ_fH°(sản phẩm) − Σ Δ_fH°(chất đầu)"), ("Δ_rH° theo năng lượng liên kết", "Σ E(chất đầu) − Σ E(sản phẩm)"),
             ("Δ_fH° của đơn chất bền", "bằng 0"), ("dấu Δ_rH° của phản ứng tỏa nhiệt", "âm"), ("dấu Δ_rH° của phản ứng thu nhiệt", "dương")],
            "‘{k}’ là gì?", None, ["luôn bằng 100 kJ"])],
          ["Phản ứng tỏa nhiệt có Δ_rH° âm.", "Δ_fH° của đơn chất bền bằng 0.", "Nhiệt phân CaCO₃ là phản ứng thu nhiệt.", "Điều kiện chuẩn là 1 bar và 25 °C.",
           "Đốt cháy nhiên liệu là phản ứng tỏa nhiệt.", "Hòa tan NH₄NO₃ vào nước thu nhiệt."],
          [("Phản ứng tỏa nhiệt có Δ_rH° dương.", "Có Δ_rH° âm."), ("Δ_fH° của O₂ là −286 kJ/mol.", "Bằng 0."), ("Quang hợp là phản ứng tỏa nhiệt.", "Quang hợp thu năng lượng."),
           ("Điều kiện chuẩn là 0 °C và 10 bar.", "Là 1 bar, 25 °C."), ("Tính theo năng lượng liên kết: sản phẩm trừ chất đầu.", "Chất đầu trừ sản phẩm."),
           ("Đốt than là phản ứng thu nhiệt.", "Đốt than tỏa nhiệt.")],
          "năng lượng hóa học", "energy", calc=c_dH),
        H("H", "toc-do-phan-ung-hoa-hoc", "Tốc độ phản ứng hóa học và các yếu tố ảnh hưởng", "Tốc độ phản ứng hóa học",
          "Nêu được khái niệm tốc độ phản ứng, tốc độ trung bình; định luật tác dụng khối lượng; hệ số nhiệt độ Van't Hoff; các yếu tố ảnh hưởng (nồng độ, áp suất, nhiệt độ, diện tích bề mặt, chất xúc tác); năng lượng hoạt hóa.",
          "tốc độ trung bình, hệ số Van't Hoff, năng lượng hoạt hóa, chất xúc tác",
          "v = −ΔC(chất đầu) : Δt", "Tăng nhiệt độ 10 °C, tốc độ tăng γ lần (γ từ 2 đến 4). Chất xúc tác làm giảm năng lượng hoạt hóa.",
          ["Tốc độ phản ứng là đại lượng đặc trưng cho sự biến thiên nồng độ theo thời gian.",
           "Định luật tác dụng khối lượng: v = k·C_A^a·C_B^b (với phản ứng đơn giản).",
           "Chất xúc tác tạo con đường phản ứng có năng lượng hoạt hóa thấp hơn, không bị tiêu hao."],
          [("γ = 2, tăng nhiệt độ 30 °C, tốc độ tăng bao nhiêu lần?", ["2³."], "8 lần."),
           ("Vì sao than tổ ong có nhiều lỗ?", ["Tăng diện tích tiếp xúc với không khí."], "Để than cháy tốt hơn.")],
          [("Lấy nồng độ sản phẩm với dấu trừ", "Theo sản phẩm thì v = +ΔC : Δt."), ("Nghĩ chất xúc tác làm thay đổi Δ_rH°", "Chất xúc tác không làm thay đổi Δ_rH°.")],
          [("Năng lượng hoạt hóa là gì?", "Năng lượng tối thiểu để các phân tử va chạm tạo phản ứng."),
           ("Vì sao thức ăn nấu bằng nồi áp suất nhanh chín?", "Nhiệt độ sôi cao hơn nên phản ứng nhanh hơn.")],
          [("Yếu tố",
            [("tăng nồng độ chất phản ứng", "tốc độ tăng"), ("tăng áp suất chất khí phản ứng", "tốc độ tăng"), ("tăng nhiệt độ", "tốc độ tăng"), ("tán nhỏ chất rắn", "tốc độ tăng"),
             ("thêm chất xúc tác", "tốc độ tăng, chất xúc tác không bị tiêu hao"), ("giảm nhiệt độ", "tốc độ giảm"), ("pha loãng dung dịch", "tốc độ giảm"), ("thêm chất ức chế", "tốc độ giảm")],
            "Khi ‘{k}’ thì tốc độ phản ứng thế nào?", None, ["tốc độ không đổi"]),
           ("Ứng dụng",
            [("ủ men làm bánh mì", "chất xúc tác enzyme"), ("làm lạnh để bảo quản thực phẩm", "giảm nhiệt độ"), ("nghiền nhỏ quặng trước khi nung", "tăng diện tích bề mặt"),
             ("dùng oxygen tinh khiết để hàn", "tăng nồng độ"), ("bộ chuyển đổi xúc tác trong ống xả ô tô", "chất xúc tác"), ("nén khí trong tổng hợp NH₃", "tăng áp suất")],
            "‘{k}’ dựa vào yếu tố nào?", None),
           ("Khái niệm",
            [("tốc độ trung bình", "biến thiên nồng độ chia khoảng thời gian"), ("hệ số Van't Hoff", "số lần tăng tốc độ khi tăng 10 °C"), ("năng lượng hoạt hóa", "năng lượng tối thiểu để phản ứng xảy ra"),
             ("chất xúc tác", "làm tăng tốc độ phản ứng mà không bị tiêu hao"), ("hằng số tốc độ k", "phụ thuộc nhiệt độ và bản chất phản ứng"), ("định luật tác dụng khối lượng", "tốc độ tỉ lệ với tích nồng độ chất phản ứng")],
            "‘{k}’ là gì?", None)],
          ["Tăng nhiệt độ làm tăng tốc độ phản ứng.", "Chất xúc tác làm giảm năng lượng hoạt hóa.", "Chất xúc tác không bị tiêu hao.", "Tán nhỏ chất rắn làm tăng tốc độ phản ứng.",
           "γ = 2 thì tăng 10 °C tốc độ tăng gấp đôi.", "Chất xúc tác không làm thay đổi Δ_rH°."],
          [("Chất xúc tác bị tiêu hao sau phản ứng.", "Không bị tiêu hao."), ("Giảm nhiệt độ làm tăng tốc độ.", "Làm giảm tốc độ."),
           ("Chất xúc tác làm tăng năng lượng hoạt hóa.", "Làm giảm năng lượng hoạt hóa."), ("Pha loãng làm phản ứng nhanh hơn.", "Làm phản ứng chậm hơn."),
           ("Chất xúc tác làm thay đổi Δ_rH°.", "Không thay đổi Δ_rH°."), ("Diện tích bề mặt không ảnh hưởng tốc độ.", "Diện tích lớn hơn thì nhanh hơn.")],
          "tốc độ phản ứng", "matter", calc=c_v),
        H("H", "nguyen-to-nhom-halogen", "Nguyên tố nhóm VIIA (halogen) và hydrogen halide", "Halogen",
          "Nêu được trạng thái tự nhiên, tính chất vật lí, hóa học của các halogen (F₂, Cl₂, Br₂, I₂); xu hướng biến đổi tính oxi hóa; hydrogen halide và muối halide; tính acid của HX; nhận biết ion halide bằng AgNO₃; ứng dụng.",
          "fluorine, chlorine, bromine, iodine, hydrogen halide, AgNO₃",
          "Tính oxi hóa giảm dần từ F₂ đến I₂", "Halogen mạnh đẩy halogen yếu ra khỏi dung dịch muối: Cl₂ + 2NaBr → 2NaCl + Br₂.",
          ["Lớp ngoài cùng có 7 electron, dễ nhận 1 electron. F chỉ có số oxi hóa −1.",
           "Tính acid tăng dần: HF < HCl < HBr < HI; HF là acid yếu, ăn mòn thủy tinh.",
           "Nhận biết: AgCl kết tủa trắng, AgBr vàng nhạt, AgI vàng đậm; AgF tan."],
          [("Nhỏ AgNO₃ vào dung dịch NaCl có hiện tượng gì?", ["Tạo AgCl."], "Kết tủa trắng."),
           ("Iodine làm hồ tinh bột chuyển màu gì?", ["Phản ứng đặc trưng của I₂."], "Xanh tím.")],
          [("Nghĩ HF là acid mạnh nhất", "HF là acid yếu; HI mạnh nhất."), ("Nghĩ I₂ đẩy được Cl₂ khỏi muối", "Halogen yếu hơn không đẩy được halogen mạnh hơn.")],
          [("Vì sao muối ăn được bổ sung iodine?", "Phòng bệnh bướu cổ do thiếu iodine."),
           ("Nước Javel dùng để làm gì?", "Tẩy trắng và khử trùng (chứa NaClO).")],
          [("Tính chất",
            [("F₂", "khí màu lục nhạt, tính oxi hóa mạnh nhất"), ("Cl₂", "khí màu vàng lục, độc"), ("Br₂", "chất lỏng màu nâu đỏ"), ("I₂", "chất rắn màu tím đen, thăng hoa"),
             ("HF", "acid yếu, ăn mòn thủy tinh"), ("HCl", "acid mạnh, có trong dịch vị dạ dày")],
            "‘{k}’ có đặc điểm gì?", "Chất nào {v}?"),
           ("Nhận biết ion halide",
            [("Cl⁻ với AgNO₃", "kết tủa trắng AgCl"), ("Br⁻ với AgNO₃", "kết tủa vàng nhạt AgBr"), ("I⁻ với AgNO₃", "kết tủa vàng AgI"), ("F⁻ với AgNO₃", "không có kết tủa"),
             ("I₂ với hồ tinh bột", "màu xanh tím"), ("Cl₂ với giấy quỳ ẩm", "quỳ hóa đỏ rồi mất màu")],
            "‘{k}’ có hiện tượng gì?", None),
           ("Ứng dụng",
            [("chlorine", "khử trùng nước sinh hoạt"), ("nước Javel", "tẩy trắng, sát khuẩn"), ("muối iodine", "phòng bệnh bướu cổ"), ("cồn iodine", "sát trùng vết thương"),
             ("HF", "khắc chữ lên thủy tinh"), ("NaF trong kem đánh răng", "chống sâu răng"), ("AgBr", "dùng trong phim ảnh")],
            "‘{k}’ dùng để làm gì?", "Chất nào dùng để {v}?")],
          ["Tính oxi hóa giảm dần từ F₂ đến I₂.", "AgCl là kết tủa trắng.", "HF ăn mòn thủy tinh.", "Cl₂ đẩy được Br₂ ra khỏi NaBr.",
           "Br₂ là chất lỏng màu nâu đỏ ở nhiệt độ thường.", "HI là acid mạnh hơn HCl."],
          [("HF là acid mạnh nhất.", "HF là acid yếu."), ("I₂ đẩy được Cl₂ khỏi NaCl.", "I₂ yếu hơn, không đẩy được."), ("AgF là kết tủa trắng.", "AgF tan."),
           ("Br₂ là chất khí màu vàng.", "Br₂ là chất lỏng nâu đỏ."), ("Tính oxi hóa tăng từ F₂ đến I₂.", "Tính oxi hóa giảm."), ("Chlorine là khí không độc.", "Chlorine độc.")],
          "halogen", "matter"),
        # ---------------- Sinh học 10
        H("B", "thanh-phan-hoa-hoc-cua-te-bao", "Thành phần hóa học của tế bào", "Thành phần hóa học",
          "Nêu được các nguyên tố hóa học (đa lượng, vi lượng) và vai trò của nước; cấu tạo, chức năng của carbohydrate, lipid, protein, nucleic acid (DNA, RNA).",
          "nguyên tố đa lượng, vi lượng, nước, carbohydrate, lipid, protein, nucleic acid",
          "Bốn đại phân tử: carbohydrate, lipid, protein, nucleic acid", "Carbon là nguyên tố tạo khung cho các phân tử hữu cơ; nước chiếm khoảng 70% khối lượng tế bào.",
          ["Nguyên tố đa lượng: C, H, O, N, P, S, K, Ca, Mg; vi lượng: Fe, Zn, Cu, I, Mo…",
           "Nước là dung môi phân cực, có nhiệt dung riêng cao, tham gia phản ứng.",
           "Protein cấu tạo từ amino acid; nucleic acid cấu tạo từ nucleotide (DNA: A, T, G, C; RNA: A, U, G, C)."],
          [("Đơn phân của tinh bột là gì?", ["Tinh bột là polysaccharide."], "Glucose."),
           ("RNA khác DNA ở base nào?", ["RNA có U thay T."], "RNA có uracil (U) thay thymine (T).")],
          [("Nghĩ vi lượng không quan trọng", "Thiếu nguyên tố vi lượng (như iodine, sắt) vẫn gây bệnh."), ("Nhầm cellulose là chất dự trữ", "Cellulose cấu tạo thành tế bào thực vật.")],
          [("Vì sao cần ăn đa dạng thức ăn?", "Để cung cấp đủ các nhóm chất và nguyên tố cho tế bào."),
           ("Enzyme thuộc loại phân tử nào?", "Đa số enzyme là protein.")],
          [("Đại phân tử và đơn phân",
            [("tinh bột", "glucose"), ("cellulose", "glucose"), ("glycogen", "glucose"), ("protein", "amino acid"), ("DNA", "nucleotide (A, T, G, C)"), ("RNA", "nucleotide (A, U, G, C)"),
             ("triglyceride (mỡ)", "glycerol và acid béo")],
            "Đơn phân của ‘{k}’ là gì?", None, ["muối khoáng"]),
           ("Chức năng",
            [("tinh bột", "dự trữ năng lượng ở thực vật"), ("glycogen", "dự trữ năng lượng ở động vật"), ("cellulose", "cấu tạo thành tế bào thực vật"), ("phospholipid", "cấu tạo màng tế bào"),
             ("enzyme", "xúc tác các phản ứng"), ("DNA", "lưu trữ thông tin di truyền"), ("hemoglobin", "vận chuyển oxygen"), ("kháng thể", "bảo vệ cơ thể")],
            "‘{k}’ có chức năng gì?", "Chất nào {v}?"),
           ("Đa lượng hay vi lượng", {"nguyên tố đa lượng": ["C", "H", "O", "N", "P", "Ca"], "nguyên tố vi lượng": ["Fe", "Zn", "Cu", "I", "Mo", "Mn"]})],
          ["Đơn phân của protein là amino acid.", "RNA có uracil thay thymine.", "Glycogen dự trữ năng lượng ở động vật.", "Iodine là nguyên tố vi lượng.",
           "Phospholipid cấu tạo màng tế bào.", "Nước là dung môi phân cực."],
          [("Đơn phân của tinh bột là amino acid.", "Là glucose."), ("DNA có uracil.", "DNA có thymine."), ("Cellulose dự trữ năng lượng ở động vật.", "Glycogen mới là dự trữ ở động vật."),
           ("Sắt là nguyên tố đa lượng.", "Sắt là nguyên tố vi lượng."), ("Vi lượng không cần cho cơ thể.", "Vi lượng vẫn rất cần."), ("Nước là dung môi không phân cực.", "Nước là dung môi phân cực.")],
          "thành phần hóa học của tế bào", "living-things-and-ecosystems"),
        H("B", "cau-truc-te-bao", "Cấu trúc tế bào nhân sơ và nhân thực", "Cấu trúc tế bào",
          "Nêu được học thuyết tế bào; cấu tạo tế bào nhân sơ; cấu trúc và chức năng các bào quan của tế bào nhân thực (nhân, ribosome, lưới nội chất, bộ máy Golgi, ti thể, lục lạp, lysosome, không bào, màng sinh chất); so sánh tế bào động vật và thực vật.",
          "học thuyết tế bào, nhân sơ, nhân thực, ti thể, lục lạp, lưới nội chất, Golgi",
          "Tế bào nhân thực có nhân và các bào quan có màng", "Ti thể tạo năng lượng ATP; lục lạp quang hợp; ribosome tổng hợp protein.",
          ["Học thuyết tế bào: mọi sinh vật được cấu tạo từ tế bào; tế bào là đơn vị cơ bản; tế bào sinh ra từ tế bào có trước.",
           "Tế bào nhân sơ: không có màng nhân, chỉ có ribosome, kích thước nhỏ.",
           "Tế bào thực vật có thành cellulose, lục lạp, không bào lớn; tế bào động vật có trung thể, lysosome."],
          [("Bào quan nào có ở cả tế bào nhân sơ và nhân thực?", ["Tổng hợp protein."], "Ribosome."),
           ("Tế bào cơ tim có nhiều bào quan nào?", ["Cần nhiều năng lượng."], "Ti thể.")],
          [("Nghĩ vi khuẩn có ti thể", "Vi khuẩn không có bào quan có màng."), ("Gán lục lạp cho tế bào động vật", "Chỉ tế bào thực vật, tảo có lục lạp.")],
          [("Vì sao tế bào có kích thước nhỏ?", "Tỉ lệ diện tích bề mặt / thể tích lớn giúp trao đổi chất hiệu quả."),
           ("Lysosome có chức năng gì?", "Chứa enzyme phân hủy các chất, bào quan già.")],
          [("Bào quan",
            [("nhân", "chứa DNA, điều khiển hoạt động tế bào"), ("ribosome", "tổng hợp protein"), ("ti thể", "hô hấp tế bào tạo ATP"), ("lục lạp", "quang hợp"),
             ("lưới nội chất hạt", "tổng hợp protein tiết ra ngoài"), ("lưới nội chất trơn", "tổng hợp lipid, khử độc"), ("bộ máy Golgi", "chế biến, đóng gói, vận chuyển sản phẩm"),
             ("lysosome", "phân hủy chất và bào quan già"), ("màng sinh chất", "trao đổi chất có chọn lọc")],
            "‘{k}’ có chức năng gì?", "Bào quan nào {v}?"),
           ("Có ở loại tế bào nào", {"có ở tế bào thực vật, không có ở tế bào động vật": ["thành cellulose", "lục lạp", "không bào trung tâm lớn", "lục lạp chứa diệp lục", "lục lạp có màng kép", "thể vùi tinh bột trong lạp"],
                                     "có ở tế bào động vật, không có ở tế bào thực vật bậc cao": ["trung thể", "lysosome điển hình", "glycogen dự trữ", "chất nền ngoại bào collagen", "trung tử", "lông và roi kiểu 9 + 2 ở tinh trùng"]}),
           ("Nhân sơ hay nhân thực", {"tế bào nhân sơ": ["vi khuẩn E. coli", "vi khuẩn lam", "trực khuẩn lao", "xạ khuẩn", "vi khuẩn lactic"],
                                      "tế bào nhân thực": ["nấm men", "tế bào gan", "tế bào lá", "trùng giày", "tảo lục"]})],
          ["Ribosome có ở cả tế bào nhân sơ và nhân thực.", "Ti thể tạo ATP.", "Lục lạp có ở tế bào thực vật.", "Vi khuẩn không có màng nhân.",
           "Bộ máy Golgi đóng gói sản phẩm.", "Tế bào sinh ra từ tế bào có trước."],
          [("Vi khuẩn có ti thể.", "Vi khuẩn không có ti thể."), ("Tế bào động vật có thành cellulose.", "Chỉ tế bào thực vật có."),
           ("Ribosome tổng hợp lipid.", "Ribosome tổng hợp protein."), ("Lục lạp tạo ATP từ hô hấp.", "Ti thể hô hấp tạo ATP."),
           ("Tế bào nhân sơ có nhân hoàn chỉnh.", "Không có màng nhân."), ("Lysosome quang hợp.", "Lysosome phân hủy chất.")],
          "cấu trúc tế bào", "living-things-and-ecosystems"),
        H("B", "trao-doi-chat-qua-mang", "Trao đổi chất qua màng sinh chất", "Vận chuyển qua màng",
          "Trình bày được cấu trúc màng theo mô hình khảm động; vận chuyển thụ động (khuếch tán, thẩm thấu), vận chuyển chủ động, nhập bào, xuất bào; môi trường ưu trương, nhược trương, đẳng trương.",
          "mô hình khảm động, khuếch tán, thẩm thấu, vận chuyển chủ động, nhập bào, xuất bào",
          "Thụ động không tốn ATP, theo chiều nồng độ", "Chủ động tốn ATP, ngược chiều nồng độ, cần protein vận chuyển (bơm).",
          ["Nước đi từ nơi nồng độ chất tan thấp sang nơi nồng độ chất tan cao (thẩm thấu).",
           "Trong môi trường ưu trương, tế bào mất nước (co nguyên sinh); nhược trương, tế bào hút nước.",
           "Nhập bào (thực bào, ẩm bào) và xuất bào dùng biến dạng màng, tốn năng lượng."],
          [("Ngâm rau vào nước muối đặc, rau thế nào?", ["Môi trường ưu trương."], "Rau mất nước, héo."),
           ("Bơm Na⁺–K⁺ là kiểu vận chuyển gì?", ["Ngược chiều nồng độ, tốn ATP."], "Vận chuyển chủ động.")],
          [("Nghĩ nước đi về nơi ít chất tan", "Nước đi về nơi có nồng độ chất tan cao hơn."), ("Nghĩ khuếch tán tốn ATP", "Khuếch tán là thụ động.")],
          [("Vì sao truyền dịch phải dùng dung dịch đẳng trương?", "Để hồng cầu không bị vỡ hay co lại."),
           ("Bạch cầu ăn vi khuẩn bằng cách nào?", "Thực bào (một dạng nhập bào).")],
          [("Kiểu vận chuyển",
            [("O₂ đi qua màng", "khuếch tán đơn giản"), ("nước qua kênh aquaporin", "thẩm thấu"), ("glucose qua protein mang (thuận chiều)", "khuếch tán tăng cường"),
             ("bơm Na⁺–K⁺", "vận chuyển chủ động"), ("bạch cầu nuốt vi khuẩn", "thực bào"), ("tế bào tiết hormone ra ngoài", "xuất bào"), ("tế bào lông hút lấy ion khoáng ngược nồng độ", "vận chuyển chủ động")],
            "‘{k}’ là kiểu vận chuyển nào?", None),
           ("Môi trường",
            [("tế bào hồng cầu trong nước cất", "hút nước, có thể vỡ"), ("tế bào hồng cầu trong nước muối đặc", "mất nước, nhăn lại"), ("tế bào thực vật trong nước muối đặc", "co nguyên sinh"),
             ("tế bào trong dung dịch đẳng trương", "không thay đổi thể tích"), ("rau héo ngâm nước sạch", "hút nước, tươi trở lại"), ("ướp muối cá", "vi khuẩn mất nước, khó phát triển")],
            "‘{k}’ thì sao?", None),
           ("Thụ động hay chủ động", {"vận chuyển thụ động (không tốn ATP)": ["khuếch tán O₂", "khuếch tán CO₂", "thẩm thấu nước", "glucose qua kênh theo chiều nồng độ", "ethanol qua màng"],
                                      "vận chuyển tốn năng lượng": ["bơm Na⁺–K⁺", "thực bào", "ẩm bào", "xuất bào", "hấp thụ ion khoáng ngược chiều nồng độ"]})],
          ["Thẩm thấu là sự di chuyển của nước qua màng.", "Vận chuyển chủ động tốn ATP.", "Khuếch tán không tốn ATP.", "Trong môi trường ưu trương tế bào mất nước.",
           "Bạch cầu ăn vi khuẩn bằng thực bào.", "Màng sinh chất có cấu trúc khảm động."],
          [("Khuếch tán tốn ATP.", "Khuếch tán là thụ động."), ("Nước đi từ nơi nhiều chất tan sang nơi ít chất tan.", "Ngược lại."),
           ("Hồng cầu trong nước cất bị nhăn lại.", "Hút nước, có thể vỡ."), ("Vận chuyển chủ động theo chiều nồng độ.", "Ngược chiều nồng độ."),
           ("Xuất bào không tốn năng lượng.", "Xuất bào tốn năng lượng."), ("Màng sinh chất là cấu trúc cứng không đổi.", "Màng có tính động.")],
          "trao đổi chất qua màng", "living-things-and-ecosystems"),
        H("B", "chuyen-hoa-nang-luong-va-enzyme", "Chuyển hóa năng lượng, enzyme, quang hợp và hô hấp tế bào", "Enzyme và chuyển hóa",
          "Nêu được năng lượng và ATP; enzyme: cấu trúc, cơ chế, các yếu tố ảnh hưởng (nhiệt độ, pH, nồng độ cơ chất, chất ức chế); quang hợp (pha sáng, pha tối); hô hấp tế bào (đường phân, chu trình Krebs, chuỗi chuyền electron); lên men.",
          "ATP, enzyme, trung tâm hoạt động, pha sáng, chu trình Calvin, hô hấp hiếu khí, lên men",
          "ATP là đồng tiền năng lượng của tế bào", "Enzyme hoạt động tốt nhất ở nhiệt độ và pH tối ưu; nhiệt độ quá cao làm enzyme biến tính.",
          ["Enzyme liên kết với cơ chất tại trung tâm hoạt động, làm giảm năng lượng hoạt hóa.",
           "Quang hợp: pha sáng ở màng thylakoid tạo ATP, NADPH, O₂; pha tối (chu trình Calvin) ở chất nền tạo đường.",
           "Hô hấp hiếu khí: đường phân (tế bào chất) → Krebs (chất nền ti thể) → chuỗi chuyền electron (màng trong ti thể), tạo nhiều ATP."],
          [("Enzyme amylase hoạt động ở đâu?", ["Phân giải tinh bột."], "Ở khoang miệng và ruột non."),
           ("Oxygen trong quang hợp sinh ra từ đâu?", ["Pha sáng quang phân li nước."], "Từ nước.")],
          [("Nghĩ O₂ của quang hợp đến từ CO₂", "O₂ sinh ra từ quang phân li nước."), ("Nghĩ tăng nhiệt độ luôn làm enzyme mạnh hơn", "Quá nhiệt độ tối ưu, enzyme bị biến tính.")],
          [("Vì sao cơ mỏi khi vận động mạnh?", "Thiếu oxygen, tế bào cơ lên men tạo lactic acid."),
           ("Muối dưa dựa vào quá trình nào?", "Lên men lactic nhờ vi khuẩn lactic.")],
          [("Yếu tố ảnh hưởng enzyme",
            [("nhiệt độ quá cao", "enzyme bị biến tính, mất hoạt tính"), ("nhiệt độ thấp", "hoạt tính enzyme giảm"), ("pH tối ưu của pepsin", "khoảng 2, môi trường acid"),
             ("tăng nồng độ cơ chất", "tốc độ tăng đến mức bão hòa"), ("chất ức chế cạnh tranh", "chiếm trung tâm hoạt động của enzyme"), ("pH tối ưu của amylase nước bọt", "khoảng 7, trung tính")],
            "‘{k}’ thì sao?", None),
           ("Quang hợp và hô hấp",
            [("pha sáng", "diễn ra ở màng thylakoid, tạo ATP, NADPH và O₂"), ("chu trình Calvin", "diễn ra ở chất nền lục lạp, cố định CO₂ tạo đường"), ("đường phân", "diễn ra ở tế bào chất, glucose thành pyruvate"),
             ("chu trình Krebs", "diễn ra ở chất nền ti thể"), ("chuỗi chuyền electron", "diễn ra ở màng trong ti thể, tạo nhiều ATP nhất"), ("lên men", "phân giải không cần oxygen, tạo ít ATP")],
            "‘{k}’ có đặc điểm gì?", None),
           ("Lên men",
            [("muối dưa cải", "lên men lactic"), ("làm sữa chua", "lên men lactic"), ("ủ rượu nếp", "lên men ethanol"), ("làm bánh mì", "lên men ethanol tạo CO₂"),
             ("cơ bắp khi thiếu oxygen", "lên men lactic"), ("làm bia", "lên men ethanol")],
            "‘{k}’ dựa vào kiểu lên men nào?", None, ["lên men acetic tạo nước", "quang hợp"])],
          ["ATP là đồng tiền năng lượng của tế bào.", "O₂ của quang hợp sinh ra từ nước.", "Nhiệt độ quá cao làm enzyme biến tính.", "Chu trình Calvin diễn ra ở chất nền lục lạp.",
           "Chuỗi chuyền electron tạo nhiều ATP nhất.", "Làm sữa chua dựa vào lên men lactic."],
          [("O₂ của quang hợp sinh ra từ CO₂.", "O₂ sinh ra từ nước."), ("Enzyme hoạt động tốt hơn ở mọi nhiệt độ cao.", "Quá cao thì bị biến tính."),
           ("Đường phân diễn ra trong ti thể.", "Đường phân ở tế bào chất."), ("Lên men tạo nhiều ATP hơn hô hấp hiếu khí.", "Lên men tạo ít ATP."),
           ("Pepsin hoạt động tốt ở pH 7.", "Pepsin hoạt động tốt ở pH khoảng 2."), ("Pha sáng diễn ra ở chất nền lục lạp.", "Pha sáng ở màng thylakoid.")],
          "enzyme và chuyển hóa năng lượng", "living-things-and-ecosystems"),
        H("B", "chu-ki-te-bao-nguyen-phan-va-giam-phan", "Chu kì tế bào, nguyên phân và giảm phân", "Phân bào",
          "Nêu được chu kì tế bào (kì trung gian và phân bào); diễn biến các kì của nguyên phân và giảm phân; ý nghĩa; kiểm soát chu kì tế bào và bệnh ung thư.",
          "chu kì tế bào, kì trung gian, nguyên phân, giảm phân, ung thư",
          "Nguyên phân: 1 tế bào 2n → 2 tế bào 2n", "Giảm phân: 1 tế bào 2n → 4 tế bào n; có trao đổi chéo và phân li độc lập tạo biến dị.",
          ["Kì trung gian: DNA nhân đôi (pha S), tế bào lớn lên.",
           "Nguyên phân gồm kì đầu, kì giữa, kì sau, kì cuối; ở kì giữa NST xếp một hàng trên mặt phẳng xích đạo.",
           "Ung thư do tế bào phân chia mất kiểm soát; phòng bằng lối sống lành mạnh, tránh tác nhân gây đột biến."],
          [("Ruồi giấm 2n = 8. Mỗi tế bào con sau nguyên phân có bao nhiêu NST?", ["Nguyên phân giữ nguyên bộ NST."], "8 NST."),
           ("Một tế bào nguyên phân 3 lần tạo bao nhiêu tế bào con?", ["2³."], "8 tế bào.")],
          [("Nghĩ DNA nhân đôi trong kì giữa", "DNA nhân đôi ở pha S của kì trung gian."), ("Nghĩ giảm phân tạo 2 tế bào", "Giảm phân tạo 4 tế bào con.")],
          [("Trao đổi chéo xảy ra khi nào?", "Kì đầu của giảm phân I, giữa các chromatid của cặp NST tương đồng."),
           ("Ý nghĩa của nguyên phân?", "Giúp cơ thể lớn lên, tái sinh mô và sinh sản vô tính.")],
          [("Diễn biến",
            [("pha S kì trung gian", "DNA nhân đôi"), ("kì đầu nguyên phân", "NST co xoắn, màng nhân biến mất"), ("kì giữa nguyên phân", "NST xếp một hàng trên mặt phẳng xích đạo"),
             ("kì sau nguyên phân", "chromatid chị em tách nhau về hai cực"), ("kì cuối nguyên phân", "hình thành hai nhân mới"), ("kì đầu giảm phân I", "cặp NST tương đồng tiếp hợp, có trao đổi chéo"),
             ("kì giữa giảm phân I", "cặp NST tương đồng xếp hai hàng"), ("kì sau giảm phân I", "cặp NST tương đồng phân li về hai cực")],
            "Ở ‘{k}’ xảy ra điều gì?", None),
           ("So sánh",
            [("nguyên phân", "tạo 2 tế bào con giống hệt tế bào mẹ"), ("giảm phân", "tạo 4 tế bào con có bộ NST giảm một nửa"), ("tế bào sinh dưỡng", "phân chia bằng nguyên phân"),
             ("tế bào sinh dục chín", "phân chia bằng giảm phân"), ("trao đổi chéo", "tạo tổ hợp gene mới"), ("ung thư", "tế bào phân chia mất kiểm soát")],
            "‘{k}’ có đặc điểm gì?", None),
           ("Số lượng",
            [("ruồi giấm 2n = 8, tế bào con nguyên phân", "8 NST"), ("ruồi giấm 2n = 8, giao tử", "4 NST"), ("người 2n = 46, giao tử", "23 NST"), ("người 2n = 46, tế bào da", "46 NST"),
             ("lúa 2n = 24, giao tử", "12 NST"), ("ngô 2n = 20, tế bào lá", "20 NST"), ("đậu Hà Lan 2n = 14, giao tử", "7 NST")],
            "Số NST ở ‘{k}’ là bao nhiêu?", None)],
          ["Nguyên phân tạo 2 tế bào con giống mẹ.", "Giảm phân tạo 4 tế bào con.", "DNA nhân đôi ở pha S.", "Ở kì giữa nguyên phân NST xếp một hàng.",
           "Trao đổi chéo xảy ra ở kì đầu giảm phân I.", "Ung thư do tế bào phân chia mất kiểm soát."],
          [("DNA nhân đôi ở kì giữa.", "DNA nhân đôi ở pha S."), ("Giảm phân tạo 2 tế bào con.", "Tạo 4 tế bào con."), ("Giao tử người có 46 NST.", "Có 23 NST."),
           ("Nguyên phân làm giảm bộ NST một nửa.", "Nguyên phân giữ nguyên bộ NST."), ("Trao đổi chéo xảy ra trong nguyên phân bình thường.", "Xảy ra ở giảm phân I."),
           ("Ung thư do tế bào ngừng phân chia.", "Do phân chia mất kiểm soát.")],
          "phân bào", "living-things-and-ecosystems", calc=c_nst),
        H("B", "cong-nghe-te-bao-va-vi-sinh-vat", "Công nghệ tế bào, vi sinh vật và virus", "Vi sinh vật và virus",
          "Nêu được tính toàn năng của tế bào và công nghệ tế bào (nuôi cấy mô, tế bào gốc); đặc điểm, sinh trưởng, sinh sản của vi sinh vật; ứng dụng vi sinh vật; cấu tạo virus, quá trình nhân lên, bệnh do virus và phòng chống.",
          "tính toàn năng, nuôi cấy mô, tế bào gốc, vi sinh vật, virus, vaccine",
          "Virus nhân lên qua năm giai đoạn trong tế bào chủ", "Hấp phụ → xâm nhập → tổng hợp → lắp ráp → phóng thích. Vaccine giúp cơ thể tạo miễn dịch chủ động.",
          ["Tế bào thực vật có tính toàn năng: từ một tế bào có thể nuôi thành cây hoàn chỉnh.",
           "Vi sinh vật sinh trưởng theo các pha: tiềm phát, lũy thừa, cân bằng, suy vong (nuôi cấy không liên tục).",
           "Virus gồm lõi nucleic acid và vỏ capsid; HIV tấn công tế bào lympho T."],
          [("Vi khuẩn E. coli phân đôi 20 phút một lần. Sau 1 giờ, 1 tế bào thành bao nhiêu?", ["3 lần phân đôi."], "8 tế bào."),
           ("HIV lây qua những đường nào?", ["Máu, quan hệ tình dục, mẹ sang con."], "Đường máu, tình dục không an toàn, từ mẹ sang con.")],
          [("Nghĩ virus sống độc lập", "Virus chỉ nhân lên trong tế bào chủ."), ("Dùng kháng sinh trị virus", "Kháng sinh không diệt virus.")],
          [("Tế bào gốc là gì?", "Tế bào chưa biệt hóa, có khả năng phân chia và biệt hóa thành nhiều loại tế bào."),
           ("Vì sao phải tiêm vaccine nhắc lại?", "Để duy trì lượng kháng thể và trí nhớ miễn dịch.")],
          [("Giai đoạn nhân lên của virus",
            [("hấp phụ", "virus bám vào thụ thể trên bề mặt tế bào chủ"), ("xâm nhập", "nucleic acid của virus đi vào tế bào chủ"), ("tổng hợp", "tế bào chủ tạo nucleic acid và protein virus"),
             ("lắp ráp", "các thành phần ghép thành virus mới"), ("phóng thích", "virus mới thoát ra khỏi tế bào")],
            "Giai đoạn ‘{k}’ là gì?", "Giai đoạn nào: {v}?", ["virus tự quang hợp tạo chất hữu cơ"]),
           ("Ứng dụng vi sinh vật",
            [("làm sữa chua", "vi khuẩn lactic"), ("làm bánh mì", "nấm men"), ("làm nước mắm", "vi khuẩn phân giải protein"), ("sản xuất thuốc kháng sinh penicillin", "nấm Penicillium"),
             ("xử lí rác thải hữu cơ", "vi sinh vật phân giải"), ("sản xuất insulin", "vi khuẩn được chuyển gene"), ("làm giấm", "vi khuẩn acetic")],
            "‘{k}’ nhờ vi sinh vật nào?", None),
           ("Bệnh do virus", {"bệnh do virus": ["cúm", "sởi", "HIV/AIDS", "viêm gan B", "COVID-19", "dại"], "bệnh không do virus": ["lao", "tả", "sốt rét", "nấm da", "uốn ván", "giun sán"]})],
          ["Virus chỉ nhân lên trong tế bào chủ.", "Tế bào thực vật có tính toàn năng.", "Kháng sinh không diệt virus.", "Vaccine giúp cơ thể tạo miễn dịch.",
           "Nấm Penicillium sản xuất penicillin.", "HIV tấn công tế bào lympho T."],
          [("Virus sống và nhân lên độc lập.", "Virus cần tế bào chủ."), ("Kháng sinh chữa được cúm.", "Kháng sinh không diệt virus."),
           ("Lao do virus gây ra.", "Lao do vi khuẩn."), ("Tế bào gốc đã biệt hóa hoàn toàn.", "Tế bào gốc chưa biệt hóa."),
           ("HIV lây qua bắt tay.", "HIV không lây qua bắt tay."), ("Làm sữa chua nhờ nấm men.", "Nhờ vi khuẩn lactic.")],
          "vi sinh vật và virus", "living-things-and-ecosystems"),
    ]
