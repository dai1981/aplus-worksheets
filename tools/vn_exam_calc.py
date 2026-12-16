# -*- coding: utf-8 -*-
"""Bài tập tính toán cho kì thi tốt nghiệp THPT (Vật lí, Hóa học, Sinh học), số liệu ngẫu nhiên.
Mỗi hàm f(R, lv) trả về một câu trắc nghiệm (vn_sci.nq / vn_sci.it). Giá trị sai là các lỗi thường gặp."""
import math
from vn_sci import nq, it, num as N


def r1(R, a, b, step=1):
    return R.randrange(a, b + 1, step)


def pick(R, xs):
    return R.choice(xs)


# ============================================================ VẬT LÍ
def p_kinematics(R, lv):
    k = pick(R, ["v", "s", "v2", "fall", "ngang"])
    if k == "v":
        v0, a, t = r1(R, 0, 20), r1(R, 1, 6), r1(R, 2, 15)
        return nq("Một xe chuyển động nhanh dần đều với vận tốc ban đầu %d m/s, gia tốc %d m/s². Vận tốc của xe sau %d s là" % (v0, a, t),
                  v0 + a * t, [a * t, v0 * t + a, v0 + a * t * t], "m/s", "v = v₀ + at = %d + %d × %d = %d m/s." % (v0, a, t, v0 + a * t))
    if k == "s":
        v0, a, t = r1(R, 0, 15), r1(R, 1, 5), r1(R, 2, 12)
        s = v0 * t + a * t * t / 2
        return nq("Một vật chuyển động thẳng nhanh dần đều với v₀ = %d m/s, a = %d m/s². Quãng đường vật đi được trong %d s đầu là" % (v0, a, t),
                  s, [v0 * t + a * t * t, v0 + a * t, a * t * t / 2], "m", "s = v₀t + ½at² = %d × %d + ½ × %d × %d² = %s m." % (v0, t, a, t, N(s)))
    if k == "v2":
        v0, a = r1(R, 10, 30, 2), r1(R, 2, 8)
        s = v0 * v0 / (2 * a)
        return nq("Một ô tô đang chạy với vận tốc %d m/s thì hãm phanh, chuyển động chậm dần đều với gia tốc có độ lớn %d m/s². Quãng đường ô tô đi được đến khi dừng là" % (v0, a),
                  s, [v0 * v0 / a, v0 / a, v0 * v0 / 2], "m", "v² − v₀² = 2as ⇒ s = v₀² : 2a = %d² : %d = %s m." % (v0, 2 * a, N(s)))
    if k == "fall":
        h = r1(R, 5, 180, 5)
        t = math.sqrt(2 * h / 10)
        return nq("Thả rơi tự do một vật từ độ cao %d m (g = 10 m/s²). Thời gian rơi là" % h, t, [math.sqrt(h / 10), 2 * h / 10, h / 10], "s",
                  "h = ½gt² ⇒ t = √(2h : g) = √(%d : 10) ≈ %s s." % (2 * h, N(t)))
    v0, h = r1(R, 5, 30), r1(R, 5, 125, 5)
    L = v0 * math.sqrt(2 * h / 10)
    return nq("Một vật được ném ngang từ độ cao %d m với vận tốc %d m/s (g = 10 m/s², bỏ qua sức cản). Tầm xa của vật là" % (h, v0),
              L, [v0 * h / 10, v0 * math.sqrt(h / 10), v0 * 2 * h / 10], "m", "t = √(2h : g) = %s s; L = v₀t ≈ %s m." % (N(math.sqrt(2 * h / 10)), N(L)))


def p_newton(R, lv):
    k = pick(R, ["Fma", "ms", "keo", "hooke", "tron"])
    if k == "Fma":
        m, a = r1(R, 2, 60), r1(R, 1, 9) / 2
        return nq("Một vật khối lượng %d kg chuyển động với gia tốc %s m/s². Hợp lực tác dụng lên vật có độ lớn" % (m, N(a)), m * a, [m / a, m + a, m * a * 10], "N", "F = ma = %d × %s = %s N." % (m, N(a), N(m * a)))
    if k == "ms":
        m, mu = r1(R, 2, 50), r1(R, 1, 6) / 10
        return nq("Vật %d kg trượt trên mặt phẳng ngang, hệ số ma sát trượt %s (g = 10 m/s²). Lực ma sát trượt có độ lớn" % (m, N(mu)),
                  mu * m * 10, [mu * m, m * 10, m * 10 / mu], "N", "F = μmg = %s × %d × 10 = %s N." % (N(mu), m, N(mu * m * 10)))
    if k == "keo":
        m, mu, F = r1(R, 2, 20), r1(R, 1, 4) / 10, 0
        F = r1(R, int(mu * m * 10) + 5, int(mu * m * 10) + 60)
        a = (F - mu * m * 10) / m
        return nq("Kéo vật %d kg trên sàn ngang bằng lực %d N song song với sàn, hệ số ma sát %s (g = 10 m/s²). Gia tốc của vật là" % (m, F, N(mu)),
                  a, [F / m, (F + mu * m * 10) / m, F - mu * m * 10], "m/s²", "a = (F − μmg) : m = (%d − %s) : %d ≈ %s m/s²." % (F, N(mu * m * 10), m, N(a)))
    if k == "hooke":
        kk, dl = r1(R, 20, 400, 10), r1(R, 1, 15)
        return nq("Lò xo có độ cứng %d N/m bị dãn %d cm. Lực đàn hồi của lò xo có độ lớn" % (kk, dl), kk * dl / 100, [kk * dl, kk / dl, kk * dl / 10], "N",
                  "F = k|Δl| = %d × %s = %s N." % (kk, N(dl / 100), N(kk * dl / 100)))
    v, r = r1(R, 2, 30), r1(R, 1, 50)
    return nq("Một vật chuyển động tròn đều trên quỹ đạo bán kính %d m với tốc độ %d m/s. Gia tốc hướng tâm có độ lớn" % (r, v), v * v / r, [v / r, v * r, v * v * r], "m/s²",
              "a = v² : r = %d² : %d = %s m/s²." % (v, r, N(v * v / r)))


def p_energy(R, lv):
    k = pick(R, ["W", "P", "Wd", "Wt", "bt", "p", "va"])
    if k == "W":
        F, s, a = r1(R, 10, 200, 5), r1(R, 2, 50), pick(R, [0, 30, 45, 60])
        W = F * s * math.cos(math.radians(a))
        return nq("Lực %d N kéo vật dịch chuyển %d m, hướng của lực hợp với hướng dịch chuyển góc %d°. Công của lực là" % (F, s, a), W,
                  [F * s, F * s * math.sin(math.radians(a)) if a else F * s / 2, F / s], "J", "A = Fs·cosα = %d × %d × cos %d° ≈ %s J." % (F, s, a, N(W)))
    if k == "P":
        m, h, t = r1(R, 20, 500, 10), r1(R, 3, 30), r1(R, 5, 60)
        P = m * 10 * h / t
        return nq("Một cần cẩu nâng đều vật %d kg lên cao %d m trong %d s (g = 10 m/s²). Công suất của cần cẩu là" % (m, h, t), P, [m * h / t, m * 10 * h, m * 10 * h * t], "W",
                  "P = A : t = mgh : t = %d × 10 × %d : %d ≈ %s W." % (m, h, t, N(P)))
    if k == "Wd":
        m, v = r1(R, 1, 1500), r1(R, 2, 30)
        return nq("Vật khối lượng %d kg chuyển động với tốc độ %d m/s. Động năng của vật là" % (m, v), m * v * v / 2, [m * v * v, m * v / 2, m * v], "J", "Wđ = ½mv² = ½ × %d × %d² = %s J." % (m, v, N(m * v * v / 2)))
    if k == "Wt":
        m, h = r1(R, 1, 80), r1(R, 2, 60)
        return nq("Vật %d kg ở độ cao %d m so với mặt đất (chọn gốc thế năng tại mặt đất, g = 10 m/s²). Thế năng trọng trường của vật là" % (m, h), m * 10 * h, [m * h, m * 10 * h / 2, m * 9.8], "J",
                  "Wt = mgh = %d × 10 × %d = %d J." % (m, h, m * 10 * h))
    if k == "bt":
        h = r1(R, 2, 80)
        v = math.sqrt(20 * h)
        return nq("Thả một vật từ độ cao %d m, bỏ qua sức cản (g = 10 m/s²). Tốc độ của vật khi chạm đất là" % h, v, [20 * h, math.sqrt(10 * h), 10 * h], "m/s",
                  "Bảo toàn cơ năng: mgh = ½mv² ⇒ v = √(2gh) = √%d ≈ %s m/s." % (20 * h, N(v)))
    if k == "p":
        m, v = r1(R, 1, 1200), r1(R, 1, 40)
        return nq("Động lượng của vật khối lượng %d kg chuyển động với tốc độ %d m/s là" % (m, v), m * v, [m * v * v / 2, m / v, m * v * 10], "kg·m/s", "p = mv = %d × %d = %d kg·m/s." % (m, v, m * v))
    m1, m2, v1 = r1(R, 1, 20), r1(R, 1, 20), r1(R, 2, 20)
    v = m1 * v1 / (m1 + m2)
    return nq("Vật %d kg chuyển động với tốc độ %d m/s va chạm mềm với vật %d kg đang đứng yên. Tốc độ của hai vật ngay sau va chạm là" % (m1, v1, m2), v,
              [v1, m1 * v1 / m2, (m1 + m2) * v1 / m1], "m/s", "Bảo toàn động lượng: m₁v₁ = (m₁ + m₂)v ⇒ v = %d × %d : %d ≈ %s m/s." % (m1, v1, m1 + m2, N(v)))


def p_osc(R, lv):
    k = pick(R, ["Tlx", "Tcl", "vmax", "W", "lam", "dung"])
    if k == "Tlx":
        m, kk = r1(R, 100, 1000, 50), r1(R, 10, 200, 10)
        T = 2 * math.pi * math.sqrt(m / 1000 / kk)
        return nq("Con lắc lò xo gồm vật %d g và lò xo độ cứng %d N/m. Chu kì dao động của con lắc là" % (m, kk), T, [2 * math.pi * math.sqrt(kk / (m / 1000)), math.sqrt(m / 1000 / kk), 2 * math.pi * m / 1000 / kk], "s",
                  "T = 2π√(m : k) = 2π√(%s : %d) ≈ %s s." % (N(m / 1000), kk, N(T)))
    if k == "Tcl":
        l = r1(R, 20, 250, 10)
        T = 2 * math.pi * math.sqrt(l / 100 / 9.8)
        return nq("Con lắc đơn dài %d cm dao động nhỏ tại nơi có g = 9,8 m/s². Chu kì dao động là" % l, T, [2 * math.pi * math.sqrt(9.8 / (l / 100)), math.sqrt(l / 100 / 9.8), 2 * math.pi * l / 100 / 9.8], "s",
                  "T = 2π√(l : g) = 2π√(%s : 9,8) ≈ %s s." % (N(l / 100), N(T)))
    if k == "vmax":
        A, w = r1(R, 2, 20), r1(R, 2, 20)
        return nq("Vật dao động điều hòa với biên độ %d cm và tần số góc %d rad/s. Tốc độ cực đại của vật là" % (A, w), A * w, [A * w * w, A / w, A + w], "cm/s", "vmax = ωA = %d × %d = %d cm/s." % (w, A, A * w))
    if k == "W":
        kk, A = r1(R, 20, 200, 10), r1(R, 2, 15)
        W = kk * (A / 100) ** 2 / 2
        return nq("Con lắc lò xo có độ cứng %d N/m dao động với biên độ %d cm. Cơ năng của con lắc là" % (kk, A), W, [kk * (A / 100) ** 2, kk * A * A / 2, kk * A / 100 / 2], "J",
                  "W = ½kA² = ½ × %d × %s² = %s J." % (kk, N(A / 100), N(W)))
    if k == "lam":
        v, f = r1(R, 2, 400, 2), r1(R, 5, 100, 5)
        return nq("Một sóng truyền với tốc độ %d m/s, tần số %d Hz. Bước sóng của sóng là" % (v, f), v / f, [v * f, f / v, v / f / 2], "m", "λ = v : f = %d : %d = %s m." % (v, f, N(v / f)))
    n, L = r1(R, 2, 8), r1(R, 60, 240, 10)
    return nq("Trên một sợi dây dài %d cm, hai đầu cố định, có sóng dừng với %d bụng sóng. Bước sóng là" % (L, n), 2 * L / n, [L / n, L * n, 4 * L / n], "cm",
              "l = n·λ/2 ⇒ λ = 2l : n = %d : %d ≈ %s cm." % (2 * L, n, N(2 * L / n)))


def p_elec(R, lv):
    k = pick(R, ["coul", "E", "C", "ohm", "nt", "ss", "pw", "kwh"])
    if k == "coul":
        q1, q2, r = r1(R, 1, 9), r1(R, 1, 9), r1(R, 2, 30)
        F = 9e9 * q1 * 1e-6 * q2 * 1e-6 / (r / 100) ** 2
        return nq("Hai điện tích điểm q₁ = %d μC và q₂ = %d μC đặt cách nhau %d cm trong chân không (k = 9·10⁹ N·m²/C²). Lực tương tác giữa chúng có độ lớn" % (q1, q2, r), F,
                  [F * r / 100, F / 100, 9e9 * q1 * q2 * 1e-12 / (r / 100)], "N", "F = k|q₁q₂| : r² = 9·10⁹ × %d·10⁻⁶ × %d·10⁻⁶ : %s² ≈ %s N." % (q1, q2, N(r / 100), N(F)))
    if k == "E":
        q, r = r1(R, 1, 9), r1(R, 5, 50, 5)
        E = 9e9 * q * 1e-9 / (r / 100) ** 2
        return nq("Điện tích điểm q = %d nC đặt trong chân không. Cường độ điện trường tại điểm cách q một khoảng %d cm là" % (q, r), E, [E * r / 100, 9e9 * q * 1e-9 / (r / 100), E * 100], "V/m",
                  "E = k|q| : r² = 9·10⁹ × %d·10⁻⁹ : %s² = %s V/m." % (q, N(r / 100), N(E)))
    if k == "C":
        C, U = r1(R, 2, 100), r1(R, 5, 220, 5)
        return nq("Tụ điện có điện dung %d μF được nối vào hiệu điện thế %d V. Điện tích của tụ là" % (C, U), C * U * 1e-6, [C * U * 1e-3, C / U * 1e-6, C * U * U * 1e-6 / 2], "C",
                  "Q = CU = %d·10⁻⁶ × %d = %s C." % (C, U, N(C * U * 1e-6)))
    if k == "ohm":
        E, r, Rr = r1(R, 3, 24), r1(R, 1, 4), r1(R, 2, 30)
        I = E / (Rr + r)
        return nq("Nguồn điện có suất điện động %d V, điện trở trong %d Ω, mắc với điện trở ngoài %d Ω. Cường độ dòng điện trong mạch là" % (E, r, Rr), I, [E / Rr, E / r, E * (Rr + r)], "A",
                  "I = E : (R + r) = %d : %d ≈ %s A." % (E, Rr + r, N(I)))
    if k == "nt":
        a, b, U = r1(R, 2, 60), r1(R, 2, 60), r1(R, 6, 24)
        return nq("Hai điện trở %d Ω và %d Ω mắc nối tiếp vào hiệu điện thế %d V. Cường độ dòng điện qua mạch là" % (a, b, U), U / (a + b), [U / a + U / b, U * (a + b), U / (a * b / (a + b))], "A",
                  "R = %d + %d = %d Ω; I = U : R = %d : %d ≈ %s A." % (a, b, a + b, U, a + b, N(U / (a + b))))
    if k == "ss":
        a, b = r1(R, 2, 60), r1(R, 2, 60)
        Rt = a * b / (a + b)
        return nq("Hai điện trở %d Ω và %d Ω mắc song song. Điện trở tương đương của đoạn mạch là" % (a, b), Rt, [a + b, (a + b) / 2, a * b], "Ω", "R = R₁R₂ : (R₁ + R₂) = %d : %d ≈ %s Ω." % (a * b, a + b, N(Rt)))
    if k == "pw":
        U, Rr = pick(R, [6, 12, 24, 110, 220]), r1(R, 4, 500, 2)
        return nq("Một điện trở %d Ω được mắc vào hiệu điện thế %d V. Công suất tiêu thụ là" % (Rr, U), U * U / Rr, [U / Rr, U * Rr, U * U * Rr], "W", "P = U² : R = %d² : %d ≈ %s W." % (U, Rr, N(U * U / Rr)))
    P, h, d = r1(R, 50, 2000, 50), r1(R, 1, 10), r1(R, 10, 31)
    A = P / 1000 * h * d
    return nq("Một thiết bị công suất %d W dùng %d giờ mỗi ngày trong %d ngày. Điện năng tiêu thụ là" % (P, h, d), A, [P * h * d, P / 1000 * h, A * 1000 / 3600], "kWh",
              "A = Pt = %s kW × %d h = %s kWh." % (N(P / 1000), h * d, N(A)))


def p_heat(R, lv):
    k = pick(R, ["Q", "L", "lam", "boyle", "charles", "pT", "n"])
    if k == "Q":
        m, dt = r1(R, 1, 50) / 10, r1(R, 5, 80)
        c = pick(R, [(4200, "nước"), (880, "nhôm"), (380, "đồng"), (460, "sắt"), (2500, "rượu")])
        Q = m * c[0] * dt
        return nq("Cần cung cấp bao nhiêu nhiệt lượng để %s kg %s tăng thêm %d °C? (nhiệt dung riêng %d J/kg·K)" % (N(m), c[1], dt, c[0]), Q, [m * c[0], c[0] * dt, m * dt], "J",
                  "Q = mcΔt = %s × %d × %d = %s J." % (N(m), c[0], dt, N(Q)))
    if k == "L":
        m = r1(R, 1, 40) / 10
        return nq("Nhiệt lượng cần để làm nóng chảy hoàn toàn %s kg nước đá ở 0 °C (nhiệt nóng chảy riêng 3,4·10⁵ J/kg) là" % N(m), m * 3.4e5, [3.4e5 / m, m * 3.4e5 * 4200, m * 4200], "J",
                  "Q = λm = 3,4·10⁵ × %s = %s J." % (N(m), N(m * 3.4e5)))
    if k == "lam":
        m = r1(R, 1, 30) / 10
        return nq("Nhiệt lượng cần để %s kg nước ở 100 °C hóa hơi hoàn toàn (nhiệt hóa hơi riêng 2,3·10⁶ J/kg) là" % N(m), m * 2.3e6, [2.3e6 / m, m * 2.3e5, m * 4200 * 100], "J",
                  "Q = Lm = 2,3·10⁶ × %s = %s J." % (N(m), N(m * 2.3e6)))
    if k == "boyle":
        p1, V1, V2 = r1(R, 1, 5), r1(R, 2, 30), r1(R, 1, 29)
        if V2 == V1:
            return None
        return nq("Một lượng khí ở áp suất %d atm, thể tích %d lít được nén (hoặc dãn) đẳng nhiệt đến thể tích %d lít. Áp suất mới là" % (p1, V1, V2), p1 * V1 / V2,
                  [p1 * V2 / V1, p1 + V1 - V2, V1 / V2], "atm", "p₁V₁ = p₂V₂ ⇒ p₂ = %d × %d : %d ≈ %s atm." % (p1, V1, V2, N(p1 * V1 / V2)))
    if k == "charles":
        V1, t1, t2 = r1(R, 2, 20), r1(R, 0, 50), r1(R, 60, 227)
        V2 = V1 * (t2 + 273) / (t1 + 273)
        return nq("Một lượng khí có thể tích %d lít ở %d °C, được nung nóng đẳng áp đến %d °C. Thể tích của khí là" % (V1, t1, t2), V2, [V1 * t2 / t1 if t1 else V1 * t2, V1 * (t1 + 273) / (t2 + 273), V1 + t2 - t1], "lít",
                  "V₁ : T₁ = V₂ : T₂ ⇒ V₂ = %d × %d : %d ≈ %s lít (đổi °C sang K)." % (V1, t2 + 273, t1 + 273, N(V2)))
    if k == "pT":
        p1, t1, t2 = r1(R, 1, 6), r1(R, 0, 40), r1(R, 50, 300)
        p2 = p1 * (t2 + 273) / (t1 + 273)
        return nq("Khí trong bình kín có áp suất %d atm ở %d °C. Khi đun nóng đẳng tích đến %d °C, áp suất của khí là" % (p1, t1, t2), p2, [p1 * t2 / t1 if t1 else p1 * t2, p1 * (t1 + 273) / (t2 + 273), p1 + 1],
                  "atm", "p₁ : T₁ = p₂ : T₂ ⇒ p₂ = %d × %d : %d ≈ %s atm." % (p1, t2 + 273, t1 + 273, N(p2)))
    p, V, t = r1(R, 1, 5) * 1e5, r1(R, 2, 50), r1(R, 0, 100)
    n = p * V / 1000 / (8.31 * (t + 273))
    return nq("Một bình %d lít chứa khí ở áp suất %s Pa và nhiệt độ %d °C (R = 8,31 J/mol·K). Số mol khí trong bình là" % (V, N(p), t), n,
              [p * V / (8.31 * (t + 273)), p * V / 1000 / (8.31 * t) if t else n * 2, n * 22.4], "mol", "n = pV : RT = %s × %s : (8,31 × %d) ≈ %s mol." % (N(p), N(V / 1000), t + 273, N(n)))


def p_magnet(R, lv):
    return p_mag(R, lv, ["F", "phi", "e", "mba"])


def p_nuc(R, lv):
    return p_mag(R, lv, ["hn", "rx", "rx", "Wlk"])


def p_mag(R, lv, ks=("F", "phi", "e", "mba", "hn", "rx", "Wlk")):
    k = pick(R, list(ks))
    if k == "F":
        B, I, l, a = r1(R, 1, 20) / 100, r1(R, 1, 20), r1(R, 5, 100, 5), pick(R, [30, 60, 90])
        F = B * I * l / 100 * math.sin(math.radians(a))
        return nq("Đoạn dây dài %d cm mang dòng điện %d A đặt trong từ trường đều B = %s T, dây hợp với đường sức góc %d°. Lực từ tác dụng lên đoạn dây là" % (l, I, N(B), a), F,
                  [B * I * l * math.sin(math.radians(a)), B * I * l / 100, B * I * l / 100 * math.cos(math.radians(a)) or F * 2], "N", "F = BIl·sinα = %s × %d × %s × sin %d° ≈ %s N." % (N(B), I, N(l / 100), a, N(F)))
    if k == "phi":
        B, S, a = r1(R, 1, 50) / 100, r1(R, 10, 400, 10), pick(R, [0, 30, 60])
        Ph = B * S * 1e-4 * math.cos(math.radians(a))
        return nq("Khung dây phẳng diện tích %d cm² đặt trong từ trường đều B = %s T, pháp tuyến hợp với đường sức góc %d°. Từ thông qua khung là" % (S, N(B), a), Ph,
                  [B * S * math.cos(math.radians(a)), B * S * 1e-4 * math.sin(math.radians(a)) if a else Ph * 10, B * S * 1e-2], "Wb", "Φ = BS·cosα = %s × %d·10⁻⁴ × cos %d° ≈ %s Wb." % (N(B), S, a, N(Ph)))
    if k == "e":
        d, t = r1(R, 1, 50) / 100, r1(R, 1, 50) / 100
        return nq("Từ thông qua một khung dây giảm đều %s Wb trong %s s. Độ lớn suất điện động cảm ứng là" % (N(d), N(t)), d / t, [d * t, t / d, d / t / 2], "V", "|e| = ΔΦ : Δt = %s : %s = %s V." % (N(d), N(t), N(d / t)))
    if k == "mba":
        U1, N1, N2 = pick(R, [220, 110, 380, 240]), r1(R, 100, 2000, 50), r1(R, 50, 2000, 50)
        if N1 == N2:
            return None
        return nq("Máy biến áp lí tưởng có cuộn sơ cấp %d vòng, cuộn thứ cấp %d vòng. Đặt vào cuộn sơ cấp điện áp %d V thì điện áp ở cuộn thứ cấp là" % (N1, N2, U1), U1 * N2 / N1,
                  [U1 * N1 / N2, U1 * N2, U1 + N2 - N1 if U1 + N2 - N1 > 0 else U1 / 2], "V", "U₂ = U₁ · N₂ : N₁ = %d × %d : %d ≈ %s V." % (U1, N2, N1, N(U1 * N2 / N1)))
    if k == "hn":
        Z, A = pick(R, [(6, 12), (6, 14), (8, 16), (11, 23), (13, 27), (17, 35), (19, 39), (20, 40), (26, 56), (29, 63), (47, 107), (53, 131), (82, 206), (88, 226), (92, 235), (92, 238), (94, 239), (27, 60), (38, 90), (55, 137)])
        return nq("Hạt nhân có số khối %d và nguyên tử số %d chứa bao nhiêu neutron?" % (A, Z), A - Z, [A, Z, A + Z], "", "Số neutron = A − Z = %d − %d = %d." % (A, Z, A - Z))
    if k == "rx":
        T, n = r1(R, 2, 30), r1(R, 1, 5)
        m0 = r1(R, 16, 400, 16)
        return nq("Một chất phóng xạ có chu kì bán rã %d ngày. Ban đầu có %d g chất này. Sau %d ngày, khối lượng chất còn lại là" % (T, m0, n * T), m0 / 2 ** n, [m0 / (2 * n), m0 - m0 / 2 ** n, m0 / 2 ** (n + 1)], "g",
                  "m = m₀ · 2^(−t/T) = %d × 2^(−%d) = %s g." % (m0, n, N(m0 / 2 ** n)))
    dm, A = r1(R, 10, 250) / 1000, pick(R, [4, 12, 16, 56, 235, 238, 7, 27])
    W = dm * 931.5
    return nq("Độ hụt khối của một hạt nhân có số khối %d là %s u (1 u = 931,5 MeV/c²). Năng lượng liên kết của hạt nhân là" % (A, N(dm)), W, [W / A, dm * 931.5 * A, dm / 931.5], "MeV",
              "Wlk = Δm·c² = %s × 931,5 ≈ %s MeV." % (N(dm), N(W)))


# ============================================================ HÓA HỌC
EL = [("H", 1, 1), ("He", 2, 4), ("Li", 3, 7), ("Be", 4, 9), ("B", 5, 11), ("C", 6, 12), ("N", 7, 14), ("O", 8, 16), ("F", 9, 19), ("Ne", 10, 20),
      ("Na", 11, 23), ("Mg", 12, 24), ("Al", 13, 27), ("Si", 14, 28), ("P", 15, 31), ("S", 16, 32), ("Cl", 17, 35.5), ("Ar", 18, 40),
      ("K", 19, 39), ("Ca", 20, 40)]
CMP = [("H₂O", 18), ("CO₂", 44), ("NaCl", 58.5), ("CaCO₃", 100), ("H₂SO₄", 98), ("HCl", 36.5), ("NaOH", 40), ("NH₃", 17), ("CH₄", 16), ("C₂H₅OH", 46),
       ("CH₃COOH", 60), ("C₆H₁₂O₆", 180), ("Fe₂O₃", 160), ("CuSO₄", 160), ("KMnO₄", 158), ("MgO", 40), ("Al₂O₃", 102), ("SO₂", 64), ("O₂", 32), ("N₂", 28)]
VM = 24.79   # lít/mol ở điều kiện chuẩn (25 °C, 1 bar)


def config(Z):
    orb = [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6), ("4s", 2), ("3d", 10), ("4p", 6)]
    out, left = [], Z
    for o, c in orb:
        if left <= 0:
            break
        n = min(c, left)
        out.append((o, n))
        left -= n
    if Z == 24:
        out = out[:5] + [("4s", 1), ("3d", 5)]
    if Z == 29:
        out = out[:5] + [("4s", 1), ("3d", 10)]
    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    order = {"1s": 0, "2s": 1, "2p": 2, "3s": 3, "3p": 4, "3d": 5, "4s": 6, "4p": 7}
    return " ".join("%s%s" % (o, str(n).translate(sup)) for o, n in sorted(out, key=lambda x: order[x[0]]))


def period_group(Z):
    per = 1 if Z <= 2 else 2 if Z <= 10 else 3 if Z <= 18 else 4
    if Z <= 2:
        g = "IA" if Z == 1 else "VIIIA"
    else:
        start = {2: 3, 3: 11, 4: 19}[per]
        k = Z - start + 1
        if per == 4 and 3 <= k <= 12:
            g = ["IIIB", "IVB", "VB", "VIB", "VIIB", "VIIIB", "VIIIB", "VIIIB", "IB", "IIB"][k - 3]
        else:
            if per == 4 and k > 12:
                k -= 10
            g = ["IA", "IIA", "IIIA", "IVA", "VA", "VIA", "VIIA", "VIIIA"][k - 1]
    return per, g


def c_atom(R, lv):
    k = pick(R, ["cfg", "pos", "pne"])
    Z = r1(R, 3, 36)
    if k == "cfg":
        wr = set()
        for d in (-1, 1, 2, -2):
            if 1 <= Z + d <= 36:
                wr.add(config(Z + d))
        return it("Cấu hình electron của nguyên tử có Z = %d là" % Z, config(Z), sorted(wr)[:3], "Điền electron theo thứ tự mức năng lượng: 1s 2s 2p 3s 3p 4s 3d 4p.")
    if k == "pos":
        Z = min(Z, 35)
        p, g = period_group(Z)
        sh = lambda a, b: "chu kì %d, nhóm %s" % (a, b)
        p2, g2 = period_group(Z + 1)
        p3, g3 = period_group(Z - 1)
        return it("Nguyên tố có Z = %d nằm ở vị trí nào trong bảng tuần hoàn?" % Z, sh(p, g), [sh(p2, g2), sh(p3, g3), sh(p + 1 if p < 4 else p - 1, g)],
                  "Cấu hình %s: số lớp electron cho biết chu kì, electron hóa trị cho biết nhóm." % config(Z))
    sym, Z, A = pick(R, EL)
    A = int(A)
    return nq("Nguyên tử %s có Z = %d và số khối A = %d. Số neutron là" % (sym, Z, A), A - Z, [A, Z, A + Z], "", "N = A − Z = %d − %d = %d." % (A, Z, A - Z))


def c_mol(R, lv):
    k = pick(R, ["n", "m", "V", "N", "CM", "C%", "pH", "pHb"])
    f, M = pick(R, CMP)
    if k == "n":
        m = r1(R, 1, 50) * M / 10
        return nq("Số mol có trong %s g %s (M = %s g/mol) là" % (N(m), f, N(M)), m / M, [m * M, M / m, m / M * VM], "mol", "n = m : M = %s : %s = %s mol." % (N(m), N(M), N(m / M)))
    if k == "m":
        n = r1(R, 1, 40) / 10
        return nq("Khối lượng của %s mol %s (M = %s g/mol) là" % (N(n), f, N(M)), n * M, [M / n, n + M, n * M / 10], "g", "m = n · M = %s × %s = %s g." % (N(n), N(M), N(n * M)))
    if k == "V":
        n = r1(R, 1, 40) / 10
        g = pick(R, ["CO₂", "O₂", "N₂", "H₂", "CH₄", "NH₃", "SO₂"])
        return nq("Thể tích của %s mol khí %s ở điều kiện chuẩn (25 °C, 1 bar; 1 mol khí chiếm 24,79 lít) là" % (N(n), g), n * VM, [n * 22.4, VM / n, n * VM / 2], "lít",
                  "V = n × 24,79 = %s × 24,79 ≈ %s lít." % (N(n), N(n * VM)))
    if k == "N":
        n = r1(R, 1, 50) / 10
        return nq("Số phân tử có trong %s mol %s là (N_A = 6,022·10²³)" % (N(n), f), n * 6.022e23, [6.022e23 / n, n * 6.022e22, n * 6.022e24], "", "N = n · N_A = %s × 6,022·10²³ ≈ %s." % (N(n), N(n * 6.022e23)))
    if k == "CM":
        n, V = r1(R, 1, 20) / 10, r1(R, 1, 20) * 50
        return nq("Hòa tan %s mol %s vào nước được %d mL dung dịch. Nồng độ mol của dung dịch là" % (N(n), f, V), n / (V / 1000), [n / V, n * V / 1000, V / 1000 / n], "M",
                  "C_M = n : V = %s : %s = %s M." % (N(n), N(V / 1000), N(n / (V / 1000))))
    if k == "C%":
        ct, dd = r1(R, 5, 60), r1(R, 100, 500, 10)
        return nq("Hòa tan %d g %s vào nước được %d g dung dịch. Nồng độ phần trăm của dung dịch là" % (ct, f, dd), ct / dd * 100, [ct / (dd + ct) * 100, dd / ct, ct / dd], "%", "C%% = %d : %d × 100%% ≈ %s%%." % (ct, dd, N(ct / dd * 100)))
    if k == "pH":
        e = r1(R, 1, 6)
        c = pick(R, [1, 2, 5])
        if c != 1:
            return nq("pH của dung dịch HCl nồng độ %d·10⁻%d M (coi HCl phân li hoàn toàn) là" % (c, e), -math.log10(c * 10 ** -e), [e, 14 + math.log10(c * 10 ** -e), e + 1], "", "pH = −lg[H⁺] = −lg(%d·10⁻%d) ≈ %s." % (c, e, N(-math.log10(c * 10 ** -e))))
        return nq("pH của dung dịch HCl 10⁻%d M là" % e, e, [14 - e, e + 1, 10 ** -e], "", "pH = −lg[H⁺] = −lg 10⁻%d = %d." % (e, e))
    e = r1(R, 1, 5)
    return nq("pH của dung dịch NaOH 10⁻%d M là" % e, 14 - e, [e, 14 + e, 7 + e], "", "pOH = %d ⇒ pH = 14 − %d = %d." % (e, e, 14 - e))


REAC = [("Zn", 65, "HCl", 1), ("Mg", 24, "HCl", 1), ("Fe", 56, "HCl", 1), ("Al", 27, "HCl", 1.5)]


def c_stoich(R, lv):
    k = pick(R, ["kl", "caco3", "dot", "hs", "dp"])
    if k == "kl":
        X, M, _, r = pick(R, REAC)
        m = r1(R, 1, 30) * M / 10
        n = m / M * r
        return nq("Cho %s g %s tác dụng hết với dung dịch HCl dư. Thể tích khí H₂ thu được ở điều kiện chuẩn là" % (N(m), X), n * VM, [m / M * VM, n * 22.4, n * VM * 2], "lít",
                  "n(%s) = %s mol ⇒ n(H₂) = %s mol ⇒ V = %s × 24,79 ≈ %s lít." % (X, N(m / M), N(n), N(n), N(n * VM)))
    if k == "caco3":
        m = r1(R, 5, 100, 5)
        return nq("Nung %d g CaCO₃ đến khi phản ứng hoàn toàn: CaCO₃ → CaO + CO₂. Khối lượng CaO thu được là" % m, m * 56 / 100, [m * 44 / 100, m, m * 100 / 56], "g",
                  "n = %d : 100 = %s mol ⇒ m(CaO) = %s × 56 = %s g." % (m, N(m / 100), N(m / 100), N(m * 0.56)))
    if k == "dot":
        n = r1(R, 1, 6)
        x = r1(R, 1, 30) / 10
        nm = "C%sH%s" % (str(n).translate(SUB) if n > 1 else "", str(2 * n + 2).translate(SUB))
        return nq("Đốt cháy hoàn toàn %s mol alkane %s. Khối lượng CO₂ tạo thành là" % (N(x), nm), x * n * 44, [x * 44, x * (n + 1) * 44, x * n * 18], "g",
                  "Mỗi mol %s tạo %d mol CO₂ ⇒ m = %s × %d × 44 = %s g." % (nm, n, N(x), n, N(x * n * 44)))
    if k == "hs":
        lt, H = r1(R, 10, 200, 10), r1(R, 50, 95, 5)
        return nq("Theo lí thuyết thu được %d g sản phẩm, nhưng thực tế chỉ thu được với hiệu suất %d%%. Khối lượng sản phẩm thực tế là" % (lt, H), lt * H / 100, [lt * 100 / H, lt - H, lt * (100 - H) / 100], "g",
                  "m = %d × %d%% = %s g." % (lt, H, N(lt * H / 100)))
    I, t, ion = r1(R, 1, 10), r1(R, 10, 120, 10), pick(R, [("Cu", 64, 2), ("Ag", 108, 1), ("Zn", 65, 2), ("Ni", 59, 2)])
    m = ion[1] * I * t * 60 / (ion[2] * 96500)
    return nq("Điện phân dung dịch muối của %s với dòng điện %d A trong %d phút. Khối lượng %s bám vào catode là (F = 96 500 C/mol)" % (ion[0], I, t, ion[0]), m,
              [ion[1] * I * t / (ion[2] * 96500), m * ion[2] * 2 if ion[2] == 1 else m * 2, ion[1] * I * t * 60 / 96500 if ion[2] == 2 else m / 2], "g",
              "m = A·I·t : (nF) = %d × %d × %d : (%d × 96 500) ≈ %s g." % (ion[1], I, t * 60, ion[2], N(m)))


SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def c_rate(R, lv):
    k = pick(R, ["v", "Kc", "dH", "oxh"])
    if k == "v":
        c1, c2, t = r1(R, 20, 100) / 100, r1(R, 1, 19) / 100, r1(R, 10, 120, 10)
        return nq("Nồng độ chất phản ứng giảm từ %s M xuống %s M trong %d giây. Tốc độ trung bình của phản ứng là" % (N(c1), N(c2), t), (c1 - c2) / t, [(c1 + c2) / t, (c1 - c2) * t, c1 / t], "M/s",
                  "v = Δc : Δt = (%s − %s) : %d = %s M/s." % (N(c1), N(c2), t, N((c1 - c2) / t)))
    if k == "Kc":
        a, b, c = r1(R, 1, 9) / 10, r1(R, 1, 9) / 10, r1(R, 1, 9) / 10
        Kc = c / (a * b)
        return nq("Cho cân bằng A(g) + B(g) ⇌ C(g). Ở trạng thái cân bằng [A] = %s M, [B] = %s M, [C] = %s M. Hằng số cân bằng K_C là" % (N(a), N(b), N(c)), Kc,
                  [a * b / c, c / (a + b), c * a * b], "", "K_C = [C] : ([A][B]) = %s : (%s × %s) ≈ %s." % (N(c), N(a), N(b), N(Kc)))
    if k == "dH":
        f1, f2, f3 = r1(R, -400, -50), r1(R, -300, -40), r1(R, -800, -100)
        dH = f3 - (f1 + f2)
        sg = lambda x: ("−" if x < 0 else "+") + "%d kJ" % abs(x)
        w = [sg(-dH), sg(f1 + f2 + f3), sg(f3)]
        return it("Cho phản ứng X + Y → Z với enthalpy tạo thành chuẩn: X = %s kJ/mol, Y = %s kJ/mol, Z = %s kJ/mol. Biến thiên enthalpy chuẩn của phản ứng là" % (sg(f1)[:-3], sg(f2)[:-3], sg(f3)[:-3]),
                  sg(dH), w, "ΔᵣH = ΣΔfH(sản phẩm) − ΣΔfH(chất đầu) = %s − (%s) = %s%s." % (sg(f3), sg(f1 + f2), sg(dH), " (tỏa nhiệt)" if dH < 0 else " (thu nhiệt)"))
    C = [("H₂SO₄", "S", "+6"), ("SO₂", "S", "+4"), ("H₂S", "S", "−2"), ("KMnO₄", "Mn", "+7"), ("MnO₂", "Mn", "+4"), ("HNO₃", "N", "+5"), ("NH₃", "N", "−3"), ("NO₂", "N", "+4"),
         ("K₂Cr₂O₇", "Cr", "+6"), ("Fe₂O₃", "Fe", "+3"), ("FeO", "Fe", "+2"), ("HClO", "Cl", "+1"), ("KClO₃", "Cl", "+5"), ("H₂O₂", "O", "−1"), ("CO", "C", "+2"), ("CH₄", "C", "−4"),
         ("Na₂SO₃", "S", "+4"), ("N₂O", "N", "+1"), ("NO", "N", "+2"), ("Cl₂O₇", "Cl", "+7"), ("P₂O₅", "P", "+5"), ("H₃PO₄", "P", "+5"), ("CrO₃", "Cr", "+6"), ("Fe₃O₄", "Fe", "+8/3")]
    f, e, ox = pick(R, C)
    allv = ["+1", "+2", "+3", "+4", "+5", "+6", "+7", "−1", "−2", "−3", "−4"]
    w = [v for v in allv if v != ox]
    R.shuffle(w)
    return it("Số oxi hóa của %s trong %s là" % (e, f), ox, w[:3], "Tổng số oxi hóa trong phân tử bằng 0 (H là +1, O là −2, kim loại nhóm IA là +1): %s có số oxi hóa %s." % (e, ox))


# ============================================================ SINH HỌC
def b_dna(R, lv):
    k = pick(R, ["L", "A", "H", "aa", "nd", "comp"])
    Nn = r1(R, 30, 300) * 10
    if k == "L":
        return nq("Một gene có %s nucleotide. Chiều dài của gene là" % N(Nn), Nn / 2 * 3.4, [Nn * 3.4, Nn / 2, Nn / 3.4], "Å", "L = (N : 2) × 3,4 = %s Å." % N(Nn / 2 * 3.4))
    pA = r1(R, 10, 40)
    A = Nn * pA // 100
    G = Nn // 2 - A
    if k == "A":
        return nq("Một gene có %s nucleotide, trong đó adenine chiếm %d%%. Số nucleotide loại guanine là" % (N(Nn), pA), G, [A, Nn - A, Nn * pA // 50], "",
                  "A = T = %d; G = X = N : 2 − A = %d − %d = %d." % (A, Nn // 2, A, G))
    if k == "H":
        return nq("Một gene có %d adenine và %d guanine. Số liên kết hydrogen của gene là" % (A, G), 2 * A + 3 * G, [3 * A + 2 * G, 2 * (A + G), A + G], "", "H = 2A + 3G = 2 × %d + 3 × %d = %d." % (A, G, 2 * A + 3 * G))
    if k == "aa":
        Nn = r1(R, 20, 300) * 6
        return nq("Một gene có %s nucleotide. Chuỗi polypeptide hoàn chỉnh do gene này mã hóa (không tính amino acid mở đầu) có bao nhiêu amino acid?" % N(Nn), Nn // 6 - 2,
                  [Nn // 6, Nn // 3, Nn // 6 - 1], "", "Số bộ ba trên mRNA = N : 6 = %d; trừ bộ ba kết thúc và amino acid mở đầu: %d − 2 = %d." % (Nn // 6, Nn // 6, Nn // 6 - 2))
    if k == "nd":
        x = r1(R, 1, 6)
        return nq("Một phân tử DNA nhân đôi %d lần liên tiếp. Số phân tử DNA con tạo ra là" % x, 2 ** x, [2 * x, 2 ** x - 1, 2 ** (x + 1)], "", "Số DNA con = 2ˣ = 2^%d = %d." % (x, 2 ** x))
    s = "".join(R.choice("ATGX") for _ in range(9))
    comp = s.translate(str.maketrans("ATGX", "TAXG"))
    mr = comp.translate(str.maketrans("ATGX", "UACG")).replace("C", "X")
    tr = s.translate(str.maketrans("ATGX", "UACG"))
    w = {comp[::-1], s, s.translate(str.maketrans("ATGX", "UAXG"))}
    w.discard(comp)
    if len(w) < 3:
        return None
    return it("Một mạch của DNA có trình tự 5′-%s-3′. Trình tự mạch bổ sung (viết theo chiều 3′ → 5′) là" % s, comp, sorted(w), "Theo nguyên tắc bổ sung: A – T, G – X.")


SP = [("người", 46), ("ruồi giấm", 8), ("đậu Hà Lan", 14), ("lúa", 24), ("ngô", 20), ("cà chua", 24), ("tinh tinh", 48), ("gà", 78), ("mèo", 38), ("chó", 78)]


def b_cell(R, lv):
    k = pick(R, ["np", "nst", "gp", "giao", "np2", "mt", "np2", "mt"])
    sp, n2 = pick(R, SP)
    if k == "np":
        a, x = r1(R, 1, 10), r1(R, 1, 6)
        return nq("%d tế bào nguyên phân liên tiếp %d lần. Số tế bào con tạo ra là" % (a, x), a * 2 ** x, [a * 2 * x, 2 ** x, a * (2 ** x - 1)], "", "Số tế bào con = a · 2ˣ = %d × 2^%d = %d." % (a, x, a * 2 ** x))
    if k == "np2":
        a, x = r1(R, 1, 8), r1(R, 1, 5)
        return nq("Ở %s (2n = %d), %d tế bào nguyên phân liên tiếp %d lần. Tổng số nhiễm sắc thể trong các tế bào con là" % (sp, n2, a, x), a * 2 ** x * n2,
                  [a * 2 ** x * n2 // 2, a * 2 ** x, a * (2 ** x - 1) * n2], "", "Số tế bào con = %d × 2^%d = %d; mỗi tế bào có %d NST ⇒ %d." % (a, x, a * 2 ** x, n2, a * 2 ** x * n2))
    if k == "mt":
        a, x = r1(R, 1, 8), r1(R, 1, 5)
        return nq("Ở %s (2n = %d), %d tế bào nguyên phân liên tiếp %d lần. Số nhiễm sắc thể đơn môi trường cung cấp là" % (sp, n2, a, x), a * (2 ** x - 1) * n2,
                  [a * 2 ** x * n2, a * (2 ** x - 1), a * x * n2], "", "NST môi trường = a(2ˣ − 1) · 2n = %d × %d × %d = %d." % (a, 2 ** x - 1, n2, a * (2 ** x - 1) * n2))
    if k == "nst":
        return it("Ở %s (2n = %d), số nhiễm sắc thể trong mỗi tế bào con sau giảm phân là" % (sp, n2), "%d" % (n2 // 2), ["%d" % n2, "%d" % (n2 * 2), "%d" % (n2 // 4) if n2 % 4 == 0 else "%d" % (n2 + 2)],
                  "Giảm phân tạo tế bào con đơn bội n = %d." % (n2 // 2))
    if k == "gp":
        a = r1(R, 1, 20)
        return nq("Có %d tế bào sinh tinh giảm phân bình thường. Số tinh trùng tạo ra là" % a, 4 * a, [2 * a, a, 8 * a], "", "Mỗi tế bào sinh tinh tạo 4 tinh trùng ⇒ %d × 4 = %d." % (a, 4 * a))
    m = r1(R, 1, 6)
    return nq("Một cơ thể có %d cặp gene dị hợp nằm trên %d cặp nhiễm sắc thể khác nhau. Số loại giao tử tối đa là" % (m, m), 2 ** m, [2 * m, m * m, 4 ** m], "", "Số loại giao tử = 2ⁿ = 2^%d = %d." % (m, 2 ** m))


from fractions import Fraction as _F
_CROSS = {("Aa", "Aa"): {"AA": _F(1, 4), "Aa": _F(1, 2), "aa": _F(1, 4)}, ("Aa", "aa"): {"Aa": _F(1, 2), "aa": _F(1, 2)},
          ("AA", "Aa"): {"AA": _F(1, 2), "Aa": _F(1, 2)}, ("AA", "aa"): {"Aa": _F(1)}}


def _fs(x):
    return "%d/%d" % (x.numerator, x.denominator) if x.denominator != 1 else str(x.numerator)


def b_multi(R, lv):
    n = r1(R, 2, 4)
    L = "ABDE"[:n]
    p1, p2, tgt, val, parts = [], [], [], _F(1), []
    for i in range(n):
        c = R.choice(list(_CROSS))
        g = R.choice(sorted(_CROSS[c]))
        f = _CROSS[c][g]
        tr = lambda s: s.replace("A", L[i]).replace("a", L[i].lower())
        p1.append(tr(c[0])); p2.append(tr(c[1])); tgt.append(tr(g)); parts.append(f); val *= f
    if val == 1:
        return None
    w = {val * 2 if val * 2 < 1 else val / 4, val / 2, val * 3 / 2 if val * 3 / 2 < 1 else val / 8}
    w.discard(val)
    w = [_fs(x) for x in w if 0 < x < 1]
    while len(w) < 3:
        w.append(_fs(val * _F(3, 4) if val * _F(3, 4) not in [ _F(x) for x in w] else val / 8))
        w = list(dict.fromkeys(w))
        if len(w) < 3:
            w.append(_fs(val / 3))
    return it("Các gene phân li độc lập. Phép lai %s × %s cho đời con có kiểu gene %s với tỉ lệ" % ("".join(p1), "".join(p2), "".join(tgt)), _fs(val), w[:3],
              "Tách từng cặp gene rồi nhân tỉ lệ: %s = %s." % (" × ".join(_fs(x) for x in parts), _fs(val)))


def b_gen(R, lv, k=None):
    k = k or pick(R, ["mono", "di", "hw", "hw2", "nl"])
    if k == "mono":
        q = pick(R, [("Aa × Aa", "kiểu hình trội", "3/4", ["1/4", "1/2", "1"]), ("Aa × Aa", "kiểu gene dị hợp", "1/2", ["1/4", "3/4", "2/3"]),
                     ("Aa × aa", "kiểu hình lặn", "1/2", ["1/4", "3/4", "0"]), ("Aa × Aa", "kiểu hình lặn", "1/4", ["3/4", "1/2", "1/8"]),
                     ("AA × aa", "kiểu gene dị hợp", "1", ["1/2", "1/4", "3/4"]), ("Aa × AA", "kiểu gene đồng hợp trội", "1/2", ["1/4", "1", "3/4"])])
        return it("Cho phép lai %s (A trội hoàn toàn). Tỉ lệ %s ở đời con là" % (q[0], q[1]), q[2], q[3], "Lập bảng Punnett cho phép lai %s." % q[0])
    if k == "di":
        q = pick(R, [("AaBb × AaBb", "trội về cả hai tính trạng", "9/16", ["3/16", "1/16", "3/4"]), ("AaBb × AaBb", "lặn về cả hai tính trạng", "1/16", ["9/16", "1/4", "3/16"]),
                     ("AaBb × aabb", "lặn về cả hai tính trạng", "1/4", ["1/16", "1/2", "3/4"]), ("AaBb × AaBb", "trội A, lặn b", "3/16", ["9/16", "1/16", "1/4"]),
                     ("AaBb × aabb", "trội về cả hai tính trạng", "1/4", ["9/16", "1/2", "1/16"]), ("AaBb × AaBb", "kiểu gene AaBb", "1/4", ["1/16", "9/16", "1/2"])])
        return it("Hai gene phân li độc lập, trội hoàn toàn. Phép lai %s cho tỉ lệ cá thể %s là" % (q[0], q[1]), q[2], q[3], "Nhân tỉ lệ của từng cặp gene.")
    if k == "hw":
        qa = r1(R, 1, 99) / 100
        return nq("Một quần thể cân bằng Hardy – Weinberg có tần số allele a là %s. Tần số kiểu gene dị hợp Aa là" % N(qa), 2 * qa * (1 - qa), [qa * qa, (1 - qa) ** 2, qa * (1 - qa)], "",
                  "p = %s; 2pq = 2 × %s × %s = %s." % (N(1 - qa), N(1 - qa), N(qa), N(2 * qa * (1 - qa))))
    if k == "hw2":
        qa = r1(R, 1, 19) / 20
        return nq("Quần thể cân bằng di truyền có tỉ lệ cá thể kiểu hình lặn (aa) là %s. Tần số allele A là" % N(round(qa * qa, 4)), 1 - qa, [qa, 1 - qa * qa, qa * qa], "",
                  "q = √%s = %s ⇒ p = 1 − q = %s." % (N(round(qa * qa, 4)), N(qa), N(1 - qa)))
    e1, n = r1(R, 1, 9) * 10 ** r1(R, 4, 6), r1(R, 1, 3)
    return nq("Sinh vật sản xuất tích lũy %s kcal. Nếu hiệu suất sinh thái giữa các bậc là 10%%, năng lượng ở bậc dinh dưỡng thứ %d là" % (N(e1), n + 1), e1 / 10 ** n,
              [e1 / 10, e1 * 10 ** n, e1 / 10 ** (n + 1)], "kcal", "Qua mỗi bậc còn 10%%: %s × 0,1^%d = %s kcal." % (N(e1), n, N(e1 / 10 ** n)))


def b_eco(R, lv):
    k = pick(R, ["hw", "hw2", "nl", "md", "tt", "sl"])
    if k in ("hw", "hw2", "nl"):
        return b_gen(R, lv, k)
    if k == "md":
        n, S = r1(R, 50, 3000, 10), r1(R, 2, 60)
        return nq("Một quần thể có %s cá thể sống trên diện tích %d ha. Mật độ cá thể của quần thể là" % (N(n), S), n / S, [n * S, S / n, n / S / 10], "cá thể/ha",
                  "Mật độ = số cá thể : diện tích = %s : %d ≈ %s cá thể/ha." % (N(n), S, N(n / S)))
    if k == "tt":
        n0, b, d = r1(R, 100, 5000, 50), r1(R, 5, 30), r1(R, 1, 20)
        if b == d:
            return None
        n1 = n0 * (1 + (b - d) / 100)
        return nq("Quần thể có %s cá thể, tỉ lệ sinh %d%%/năm, tỉ lệ tử %d%%/năm (không có xuất, nhập cư). Số cá thể sau 1 năm là" % (N(n0), b, d), n1,
                  [n0 * (1 + (b + d) / 100), n0 * b / 100, n0 * (1 - (b - d) / 100)], "", "N₁ = N₀(1 + b − d) = %s × %s = %s." % (N(n0), N(1 + (b - d) / 100), N(n1)))
    m1, m2, r = r1(R, 20, 200, 5), r1(R, 20, 200, 5), r1(R, 2, 40)
    if r > m2:
        return None
    return nq("Đánh dấu %d cá thể rồi thả lại. Lần bắt sau được %d cá thể, trong đó %d con có đánh dấu. Ước tính số cá thể của quần thể là" % (m1, m2, r), m1 * m2 / r,
              [m1 * r / m2, m1 + m2 - r, m2 * r / m1], "", "N = (M × C) : R = %d × %d : %d ≈ %s." % (m1, m2, r, N(m1 * m2 / r)))


MAKERS = {"p_kinematics": p_kinematics, "p_newton": p_newton, "p_energy": p_energy, "p_osc": p_osc, "p_elec": p_elec, "p_heat": p_heat, "p_mag": p_mag,
          "c_atom": c_atom, "c_mol": c_mol, "c_stoich": c_stoich, "c_rate": c_rate, "b_dna": b_dna, "b_cell": b_cell, "b_gen": b_gen, "b_multi": b_multi, "b_eco": b_eco, "p_magnet": p_magnet, "p_nuc": p_nuc}


# ============================================================ TOÁN (bổ sung)
from math import comb, perm, factorial
SUPd = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def t_count(R, lv):
    k = pick(R, ["P", "A", "C", "pick", "hs", "so", "nt"])
    n = r1(R, 4, 12)
    kk = r1(R, 2, min(5, n - 1))
    if k == "P":
        n = r1(R, 3, 9)
        return nq("Có bao nhiêu cách xếp %d học sinh thành một hàng dọc?" % n, factorial(n), [n * n, factorial(n - 1), n * (n - 1)], "", "Số cách = %d! = %d." % (n, factorial(n)))
    if k == "A":
        return nq("Có bao nhiêu cách chọn %d học sinh từ %d học sinh để làm lớp trưởng, lớp phó, … (%d chức vụ khác nhau)?" % (kk, n, kk), perm(n, kk), [comb(n, kk), n ** kk, n * kk], "",
                  "Có thứ tự ⇒ chỉnh hợp: A = %d!/(%d − %d)! = %d." % (n, n, kk, perm(n, kk)))
    if k == "C":
        return nq("Có bao nhiêu cách chọn %d bạn từ một nhóm %d bạn để đi trực nhật?" % (kk, n), comb(n, kk), [perm(n, kk), n * kk, comb(n, kk - 1) if comb(n, kk - 1) != comb(n, kk) else n ** 2], "",
                  "Không thứ tự ⇒ tổ hợp: C = %d!/(%d!·%d!) = %d." % (n, kk, n - kk, comb(n, kk)))
    if k == "pick":
        a, b = r1(R, 3, 9), r1(R, 3, 9)
        x = r1(R, 1, 3)
        y = r1(R, 1, 3)
        v = comb(a, x) * comb(b, y)
        return nq("Một lớp có %d nam và %d nữ. Có bao nhiêu cách chọn %d nam và %d nữ?" % (a, b, x, y), v, [comb(a + b, x + y), comb(a, x) + comb(b, y), perm(a, x) * perm(b, y)], "",
                  "Quy tắc nhân: C(%d, %d) × C(%d, %d) = %d × %d = %d." % (a, x, b, y, comb(a, x), comb(b, y), v))
    if k == "hs":
        a, b, n = r1(R, 1, 3), r1(R, 1, 3), r1(R, 3, 7)
        kk = r1(R, 1, n - 1)
        c = comb(n, kk) * a ** (n - kk) * b ** kk
        return nq("Hệ số của x^%d trong khai triển (%sx + %d)^%d là" % (n - kk, "" if a == 1 else str(a), b, n), c, [comb(n, kk), c // b if b > 1 else c * 2, comb(n, kk) * a * b], "",
                  "Số hạng chứa x^%d: C(%d, %d)·(%dx)^%d·%d^%d ⇒ hệ số %d." % (n - kk, n, kk, a, n - kk, b, kk, c))
    if k == "so":
        d = r1(R, 3, 5)
        digs = r1(R, d + 1, 9)
        return nq("Từ các chữ số 1, 2, …, %d lập được bao nhiêu số tự nhiên có %d chữ số đôi một khác nhau?" % (digs, d), perm(digs, d), [digs ** d, comb(digs, d), perm(digs, d - 1)], "",
                  "Chỉnh hợp chập %d của %d: A = %d." % (d, digs, perm(digs, d)))
    n = r1(R, 3, 9)
    return nq("Khai triển nhị thức (a + b)^%d có bao nhiêu số hạng?" % n, n + 1, [n, n - 1, 2 * n], "", "Khai triển (a + b)ⁿ có n + 1 số hạng: %d + 1 = %d." % (n, n + 1))


def _pi(num, den):
    from fractions import Fraction
    f = Fraction(num, den)
    if f == 0:
        return "0"
    a, b = f.numerator, f.denominator
    s = ("π" if a == 1 else "−π" if a == -1 else "%dπ" % a)
    return s if b == 1 else "%s/%d" % (s, b)


SPEC = {0: ("0", "1", "0"), 30: ("1/2", "√3/2", "√3/3"), 45: ("√2/2", "√2/2", "1"), 60: ("√3/2", "1/2", "√3"), 90: ("1", "0", None)}


TRIP = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61)]


def _fr(a, b):
    from fractions import Fraction
    f = Fraction(a, b)
    s = "%d/%d" % (abs(f.numerator), f.denominator) if f.denominator != 1 else str(abs(f.numerator))
    return ("−" if f < 0 else "") + s


def t_pyth(R, lv):
    a, b, c = pick(R, TRIP)
    if R.random() < 0.5:
        a, b = b, a
    q = pick(R, [1, 2])          # góc phần tư thứ nhất hoặc thứ hai
    sa, ca = _fr(a, c), _fr(b if q == 1 else -b, c)
    if R.random() < 0.5:
        k2 = pick(R, ["sin", "tan"])
        if k2 == "sin":
            return it("Cho cos α = %s với %s. Giá trị của sin α là" % (ca, "0 < α < π/2" if q == 1 else "π/2 < α < π"), sa, [_fr(-a, c), _fr(b, a), _fr(c, a)],
                      "sin²α = 1 − cos²α = %s; sin α > 0 ⇒ sin α = %s." % (_fr(a * a, c * c), sa))
        t = _fr(a if q == 1 else -a, b)
        return it("Cho cos α = %s với %s. Giá trị của tan α là" % (ca, "0 < α < π/2" if q == 1 else "π/2 < α < π"), t, [_fr(-a if q == 1 else a, b), _fr(b, a), _fr(a, c)],
                  "sin α = %s ⇒ tan α = sin α : cos α = %s." % (sa, t))
    k = pick(R, ["cos", "tan", "sin2", "cos2"])
    where = "0 < α < π/2" if q == 1 else "π/2 < α < π"
    if k == "cos":
        return it("Cho sin α = %s với %s. Giá trị của cos α là" % (sa, where), ca, [_fr(-b if q == 1 else b, c), _fr(a, b), _fr(c, b)], "cos²α = 1 − sin²α = %s; dấu của cos α theo góc phần tư ⇒ cos α = %s." % (_fr(b * b, c * c), ca))
    if k == "tan":
        t = _fr(a if q == 1 else -a, b)
        return it("Cho sin α = %s với %s. Giá trị của tan α là" % (sa, where), t, [_fr(-a if q == 1 else a, b), _fr(b, a), _fr(a, c)], "cos α = %s ⇒ tan α = sin α : cos α = %s." % (ca, t))
    if k == "sin2":
        v = _fr(2 * a * (b if q == 1 else -b), c * c)
        return it("Cho sin α = %s với %s. Giá trị của sin 2α là" % (sa, where), v, [_fr(-2 * a * (b if q == 1 else -b), c * c), _fr(2 * a, c), _fr(a * b, c * c)], "sin 2α = 2 sin α cos α = %s." % v)
    v = _fr(b * b - a * a, c * c)
    return it("Cho sin α = %s. Giá trị của cos 2α là" % sa, v, [_fr(a * a - b * b, c * c), _fr(b * b - a * a, c), _fr(b * b, c * c)], "cos 2α = 1 − 2sin²α = %s." % v)


def t_trig(R, lv):
    k = pick(R, ["rad", "deg", "val", "T", "arc", "ky", "pt", "pt", "Tb", "tn"])
    if k == "pt":
        f = pick(R, ["sin", "cos"])
        v, ang = pick(R, [("1/2", (1, 6)), ("√2/2", (1, 4)), ("√3/2", (1, 3))]) if f == "sin" else pick(R, [("1/2", (1, 3)), ("√2/2", (1, 4)), ("√3/2", (1, 6))])
        m = r1(R, 1, 9)
        rhs = {"1/2": "%d" % m, "√2/2": ("√2" if m == 1 else "%d√2" % m), "√3/2": ("√3" if m == 1 else "%d√3" % m)}[v]
        a0 = _pi(*ang)
        if f == "sin":
            ans = "x = %s + k2π hoặc x = %s + k2π" % (a0, _pi(ang[1] - ang[0], ang[1]))
            wr = ["x = %s + k2π hoặc x = −%s + k2π" % (a0, a0), "x = %s + kπ" % a0, "x = %s + k2π hoặc x = %s + k2π" % (_pi(-ang[0], ang[1]), _pi(ang[1] + ang[0], ang[1]))]
        else:
            ans = "x = ±%s + k2π" % a0
            wr = ["x = %s + k2π hoặc x = %s + k2π" % (a0, _pi(ang[1] - ang[0], ang[1])), "x = ±%s + kπ" % a0, "x = %s + kπ" % a0]
        return it("Giải phương trình %d %s x − %s = 0 (k ∈ ℤ)." % (2 * m, f, rhs), ans, wr, "%s x = %s = %s %s ⇒ %s." % (f, v, f, a0, ans))
    if k == "tn":
        v, ang = pick(R, [("1", (1, 4)), ("√3", (1, 3)), ("√3/3", (1, 6)), ("−1", (-1, 4)), ("−√3", (-1, 3))])
        m = r1(R, 1, 9)
        a0 = _pi(*ang)
        ans = "x = %s + kπ" % a0
        return it("Giải phương trình tan x = %s (k ∈ ℤ)." % v if m == 1 else "Giải phương trình %d tan x = %s (k ∈ ℤ)." % (m, ("%d" % m if v == "1" else "−%d" % m if v == "−1" else v.replace("√", "%d√" % m) if not v.startswith("−") else "−%d√3" % m)),
                  ans, ["x = %s + k2π" % a0, "x = %s + kπ" % _pi(-ang[0], ang[1]), "x = %s + kπ/2" % a0], "tan x = %s = tan(%s) ⇒ %s." % (v, a0, ans))
    if k == "Tb":
        a = r1(R, 2, 8)
        b = pick(R, [(1, 3), (1, 4), (1, 6), (2, 3), (1, 2)])
        f = pick(R, ["sin", "cos", "tan"])
        T = _pi(2, a) if f != "tan" else _pi(1, a)
        wr = [x for x in dict.fromkeys([_pi(1, a) if f != "tan" else _pi(2, a), _pi(2 * a, 1), _pi(a, 1), _pi(1, 2 * a)]) if x != T][:3]
        return it("Chu kì tuần hoàn của hàm số y = %s(%dx + %s) là" % (f, a, _pi(*b)), T, wr, "Hằng số cộng thêm không làm đổi chu kì: T = %s." % T)
    if k == "rad":
        d = pick(R, [15, 18, 20, 30, 36, 40, 45, 60, 72, 75, 90, 105, 120, 135, 150, 210, 225, 240, 270, 300, 315, 330, 450, 540, 720])
        from math import gcd
        g = gcd(d, 180)
        return it("Đổi %d° sang radian" % d, _pi(d // g, 180 // g), [_pi(d // g, 360 // gcd(d, 360)) if _pi(d // g, 360 // gcd(d, 360)) != _pi(d // g, 180 // g) else _pi(d, 90),
                                                                 _pi(180 // g, d // g) if d // g else "π", "%d" % (d // 3)], "α (rad) = α° · π/180 = %s." % _pi(d // g, 180 // g))
    if k == "deg":
        a, b = r1(R, 1, 11), pick(R, [2, 3, 4, 5, 6, 9, 12])
        from math import gcd
        if gcd(a, b) != 1:
            return None
        d = 180 * a / b
        return nq("Đổi %s rad sang độ." % _pi(a, b), d, [d / 2, d * 2, 180 / a * b], "°", "α° = α · 180/π = %s°." % N(d))
    if k == "val":
        base = pick(R, [30, 45, 60])
        q = pick(R, [0, 1, 2, 3])
        ang = [base, 180 - base, 180 + base, 360 - base][q]
        f = pick(R, ["sin", "cos", "tan"])
        i_ = {"sin": 0, "cos": 1, "tan": 2}[f]
        v = SPEC[base][i_]
        sign = {"sin": [1, 1, -1, -1], "cos": [1, -1, -1, 1], "tan": [1, -1, 1, -1]}[f][q]
        ans = ("−" if sign < 0 else "") + v
        opp = ("" if sign < 0 else "−") + v
        other = SPEC[base][1 - i_ if i_ < 2 else 0]
        return it("Giá trị của %s %d° là" % (f, ang), ans, [opp, other, ("−" if sign > 0 else "") + other], "Góc %d° có góc tham chiếu %d°, xét dấu %s trong góc phần tư." % (ang, base, f))
    if k == "T":
        a = r1(R, 2, 8)
        f = pick(R, ["sin", "cos", "tan"])
        T = _pi(2, a) if f != "tan" else _pi(1, a)
        return it("Chu kì tuần hoàn của hàm số y = %s %dx là" % (f, a), T, [x for x in dict.fromkeys([_pi(1, a) if f != "tan" else _pi(2, a), _pi(2 * a, 1), _pi(a, 1), _pi(1, 2 * a)]) if x != T][:3],
                  "y = sin ax, cos ax có chu kì 2π/a; y = tan ax có chu kì π/a." )
    if k == "arc":
        r, d = r1(R, 2, 20), pick(R, [30, 45, 60, 90, 120, 150, 180])
        L = math.pi * r * d / 180
        return nq("Cung tròn có bán kính %d cm và số đo %d°. Độ dài cung là (lấy π ≈ 3,14)" % (r, d), 3.14 * r * d / 180, [r * d, 3.14 * r * d / 360, 3.14 * r * r * d / 360], "cm",
                  "l = r · α = %d × %d·π/180 ≈ %s cm." % (r, d, N(3.14 * r * d / 180)))
    kk = r1(R, 1, 5)
    f = pick(R, ["sin x = 0", "cos x = 0", "sin x = 1", "cos x = 1", "tan x = 0"])
    cnt = {"sin x = 0": 2 * kk + 1, "cos x = 0": 2 * kk, "sin x = 1": kk, "cos x = 1": kk + 1, "tan x = 0": 2 * kk + 1}[f]
    return nq("Phương trình %s có bao nhiêu nghiệm trên đoạn [0; %s]?" % (f, _pi(2 * kk, 1)), cnt, [cnt + 1, cnt - 1 if cnt > 1 else cnt + 2, 2 * cnt], "",
              "Liệt kê các nghiệm thuộc [0; %s] theo công thức nghiệm tổng quát: có %d nghiệm." % (_pi(2 * kk, 1), cnt))


def t_log(R, lv):
    k = pick(R, ["v", "eq", "leq", "sum", "lai", "pw"])
    a = pick(R, [2, 3, 5, 10])
    if k == "v":
        e = r1(R, -3, 6)
        x = a ** e if e >= 0 else "1/%d" % a ** (-e)
        return it("Giá trị của log_%d(%s) là" % (a, x), str(e).replace("-", "−"), [s.replace("-", "−") for s in dict.fromkeys([str(-e) if e else "1", str(e + 1), str(a * e) if a * e != e else str(e + 2)]) if s != str(e)][:3] + ["%d" % (e + 3)][:max(0, 3 - len([1 for s in dict.fromkeys([str(-e) if e else "1", str(e + 1), str(a * e) if a * e != e else str(e + 2)]) if s != str(e)]))],
                  "Vì %d^%d = %s nên log_%d(%s) = %d." % (a, e, x, a, x, e))
    if k == "eq":
        e = r1(R, 1, 7)
        return nq("Nghiệm của phương trình %d^x = %s là" % (a, N(a ** e)), e, [a ** e / a, e + 1, a * e], "", "%s = %d^%d ⇒ x = %d." % (N(a ** e), a, e, e))
    if k == "leq":
        e = r1(R, 1, 6)
        return nq("Nghiệm của phương trình log_%d(x) = %d là" % (a, e), a ** e, [a * e, e ** a, a ** (e - 1)], "", "x = %d^%d = %s." % (a, e, N(a ** e)))
    if k == "sum":
        p, q = r1(R, 1, 5), r1(R, 1, 5)
        return nq("Tính log_%d(%s) + log_%d(%s)." % (a, N(a ** p), a, N(a ** q)), p + q, [p * q, p + q + 1, abs(p - q) or p + q + 2], "", "Tổng = log_%d(%d^%d) = %d." % (a, a, p + q, p + q))
    if k == "lai":
        P, r, n = r1(R, 10, 500, 10), r1(R, 3, 9), r1(R, 2, 10)
        A = P * (1 + r / 100) ** n
        return nq("Gửi %d triệu đồng vào ngân hàng với lãi suất %d%%/năm theo hình thức lãi kép. Sau %d năm, số tiền cả gốc và lãi là (làm tròn)" % (P, r, n), round(A, 1),
                  [P * (1 + r * n / 100), P * r / 100 * n, P * (1 + r / 100) ** (n - 1)], "triệu đồng", "A = P(1 + r)ⁿ = %d × %s^%d ≈ %s triệu đồng." % (P, N(1 + r / 100), n, N(round(A, 1))))
    m, n = r1(R, 2, 6), r1(R, 2, 6)
    return it("Rút gọn biểu thức a^%d · a^%d (a > 0)." % (m, n), "a^%d" % (m + n), ["a^%d" % (m * n), "a^%d" % (m + n + 1), "2a^%d" % (m + n)],
              "a^m · a^n = a^(m + n) = a^%d." % (m + n))


def t_space(R, lv):
    k = pick(R, ["chop", "lt", "tru", "non", "cau", "cheo", "lp"])
    a, h = r1(R, 2, 15), r1(R, 3, 20)
    if k == "chop":
        return nq("Khối chóp có đáy là hình vuông cạnh %d cm và chiều cao %d cm. Thể tích khối chóp là" % (a, h), a * a * h / 3, [a * a * h, a * a * h / 2, a * h / 3], "cm³",
                  "V = (1/3)·B·h = (1/3) × %d × %d ≈ %s cm³." % (a * a, h, N(a * a * h / 3)))
    if k == "lt":
        b = r1(R, 2, 15)
        return nq("Khối lăng trụ đứng có đáy là tam giác vuông với hai cạnh góc vuông %d cm, %d cm và chiều cao %d cm. Thể tích khối lăng trụ là" % (a, b, h), a * b * h / 2,
                  [a * b * h, a * b * h / 6, (a + b) * h], "cm³", "V = B·h = (½ × %d × %d) × %d = %s cm³." % (a, b, h, N(a * b * h / 2)))
    if k == "tru":
        return it("Khối trụ có bán kính đáy %d cm và chiều cao %d cm có thể tích là" % (a, h), "%sπ cm³" % N(a * a * h), ["%sπ cm³" % N(2 * a * h), "%sπ cm³" % N(a * a * h / 3), "%sπ cm³" % N(a * h)],
                  "V = πr²h = π × %d² × %d = %sπ cm³." % (a, h, N(a * a * h)))
    if k == "non":
        if (a * a * h) % 3:
            return None
        return it("Khối nón có bán kính đáy %d cm và chiều cao %d cm có thể tích là" % (a, h), "%sπ cm³" % N(a * a * h // 3), ["%sπ cm³" % N(a * a * h), "%sπ cm³" % N(2 * a * h), "%sπ cm³" % N(a * h)],
                  "V = (1/3)πr²h = (1/3) × π × %d² × %d = %sπ cm³." % (a, h, N(a * a * h // 3)))
    if k == "cau":
        r = r1(R, 1, 12) * 3
        return it("Khối cầu bán kính %d cm có thể tích là" % r, "%sπ cm³" % N(4 * r ** 3 // 3), ["%sπ cm³" % N(4 * r * r), "%sπ cm³" % N(r ** 3), "%sπ cm³" % N(4 * r ** 3)],
                  "V = (4/3)πr³ = (4/3) × π × %d³ = %sπ cm³." % (r, N(4 * r ** 3 // 3)))
    if k == "cheo":
        return it("Hình lập phương cạnh %d cm có độ dài đường chéo là" % a, "%d√3 cm" % a, ["%d√2 cm" % a, "%d cm" % (3 * a), "%d√3 cm" % (2 * a)], "Đường chéo hình lập phương d = a√3 = %d√3 cm." % a)
    b, c = r1(R, 2, 15), r1(R, 2, 15)
    return nq("Hình hộp chữ nhật có ba kích thước %d cm, %d cm, %d cm. Thể tích là" % (a, b, c), a * b * c, [2 * (a * b + b * c + c * a), a + b + c, a * b * c / 3], "cm³", "V = abc = %d cm³." % (a * b * c))


MAKERS.update({"t_pyth": t_pyth, "t_count": t_count, "t_trig": t_trig, "t_log": t_log, "t_space": t_space})


# ============================================================ THỐNG KÊ (thêm dạng câu hỏi)
def _grouped(R):
    a, h = r1(R, 0, 40, 5), pick(R, [2, 5, 10])
    k = r1(R, 4, 6)
    f = [r1(R, 2, 15) for _ in range(k)]
    groups = [(a + i * h, a + (i + 1) * h) for i in range(k)]
    tab = "Nhóm: " + "; ".join("[%d; %d)" % g for g in groups) + "<br>Tần số: " + "; ".join(str(x) for x in f)
    return groups, f, tab


def t_stat(R, lv):
    k = pick(R, ["mid", "medgrp", "modegrp", "rel", "sd", "shift", "scale", "range"])
    if k in ("mid", "medgrp", "modegrp", "rel", "range"):
        groups, f, tab = _grouped(R)
        n = sum(f)
        if k == "mid":
            i = r1(R, 0, len(groups) - 1)
            a, b = groups[i]
            return nq("Cho mẫu số liệu ghép nhóm:<br>%s<br>Giá trị đại diện của nhóm [%d; %d) là" % (tab, a, b), (a + b) / 2, [b - a, a + b, b], "",
                      "Giá trị đại diện là trung điểm của nhóm: (%d + %d)/2 = %s." % (a, b, N((a + b) / 2)))
        if k == "medgrp":
            cum, i = 0, 0
            while cum + f[i] < n / 2:
                cum += f[i]
                i += 1
            if cum + f[i] == n / 2:
                return None
            ans = "[%d; %d)" % groups[i]
            wr = ["[%d; %d)" % g for j, g in enumerate(groups) if j != i]
            return it("Cho mẫu số liệu ghép nhóm:<br>%s<br>Nhóm chứa trung vị là" % tab, ans, R.sample(wr, 3),
                      "Cỡ mẫu n = %d, trung vị là giá trị thứ %s. Cộng dồn tần số, giá trị này nằm trong nhóm %s." % (n, N(n / 2), ans))
        if k == "modegrp":
            m = max(f)
            if f.count(m) > 1:
                return None
            i = f.index(m)
            ans = "[%d; %d)" % groups[i]
            return it("Cho mẫu số liệu ghép nhóm:<br>%s<br>Nhóm chứa mốt là" % tab, ans, R.sample(["[%d; %d)" % g for j, g in enumerate(groups) if j != i], 3),
                      "Mốt nằm trong nhóm có tần số lớn nhất (%d): %s." % (m, ans))
        if k == "rel":
            i = r1(R, 0, len(groups) - 1)
            v = f[i] / n * 100
            if abs(v * 10 - round(v * 10)) > 1e-9:
                return None
            return nq("Cho mẫu số liệu ghép nhóm:<br>%s<br>Tần số tương đối của nhóm [%d; %d) là" % (tab, groups[i][0], groups[i][1]), v, [f[i], v * 2, 100 - v], "%",
                      "Tần số tương đối = %d/%d · 100%% = %s%%." % (f[i], n, N(v)))
        return nq("Cho mẫu số liệu ghép nhóm:<br>%s<br>Khoảng biến thiên của mẫu số liệu ghép nhóm là" % tab, groups[-1][1] - groups[0][0],
                  [groups[-1][0] - groups[0][0], groups[-1][1] - groups[0][1], max(f) - min(f)], "",
                  "R = đầu mút phải của nhóm cuối − đầu mút trái của nhóm đầu = %d − %d = %d." % (groups[-1][1], groups[0][0], groups[-1][1] - groups[0][0]))
    if k == "sd":
        s = r1(R, 2, 12)
        return nq("Một mẫu số liệu có phương sai bằng %d. Độ lệch chuẩn của mẫu số liệu là" % (s * s), s, [s * s / 2, s * s, 2 * s], "",
                  "Độ lệch chuẩn = √(phương sai) = √%d = %d." % (s * s, s))
    if k == "shift":
        m, s, c = r1(R, 10, 60), r1(R, 2, 9), r1(R, 2, 15)
        if R.random() < 0.5:
            return nq("Mẫu số liệu có số trung bình %d. Cộng thêm %d vào mỗi giá trị. Số trung bình mới là" % (m, c), m + c, [m, m * c, m + 2 * c], "",
                      "Cộng cùng một số vào mọi giá trị thì số trung bình tăng đúng số đó: %d + %d = %d." % (m, c, m + c))
        return nq("Mẫu số liệu có độ lệch chuẩn %d. Cộng thêm %d vào mỗi giá trị. Độ lệch chuẩn mới là" % (s, c), s, [s + c, s * c, s + 2 * c], "",
                  "Cộng cùng một số vào mọi giá trị không làm thay đổi độ phân tán: độ lệch chuẩn vẫn là %d." % s)
    if k == "scale":
        m, s, c = r1(R, 5, 40), r1(R, 2, 9), r1(R, 2, 5)
        if R.random() < 0.5:
            return nq("Mẫu số liệu có độ lệch chuẩn %d. Nhân mỗi giá trị với %d. Độ lệch chuẩn mới là" % (s, c), s * c, [s, s * c * c, s + c], "",
                      "Nhân mọi giá trị với %d thì độ lệch chuẩn cũng nhân %d: %d · %d = %d." % (c, c, s, c, s * c))
        return nq("Mẫu số liệu có phương sai %d. Nhân mỗi giá trị với %d. Phương sai mới là" % (s * s, c), s * s * c * c, [s * s * c, s * s, s * c], "",
                  "Nhân mọi giá trị với %d thì phương sai nhân %d² = %d: %d · %d = %d." % (c, c, c * c, s * s, c * c, s * s * c * c))
    xs = sorted(r1(R, 1, 30) for _ in range(r1(R, 6, 9)))
    return nq("Khoảng biến thiên của mẫu số liệu %s là" % "; ".join(str(x) for x in xs), xs[-1] - xs[0], [xs[-1], xs[-1] + xs[0], xs[-2] - xs[1]], "",
              "R = giá trị lớn nhất − giá trị nhỏ nhất = %d − %d = %d." % (xs[-1], xs[0], xs[-1] - xs[0]))


def t_prob9(R, lv):
    k = pick(R, ["dice", "coin", "ball", "card", "two"])
    if k == "dice":
        ev = pick(R, [("số chấm là số chẵn", 3), ("số chấm là số nguyên tố", 3), ("số chấm lớn hơn 4", 2), ("số chấm chia hết cho 3", 2), ("số chấm nhỏ hơn 3", 2)])
        from fractions import Fraction as F
        p = F(ev[1], 6)
        return it("Gieo một con xúc xắc cân đối. Xác suất của biến cố “%s” là" % ev[0], "%d/%d" % (p.numerator, p.denominator),
                  [s for s in ("%d/6" % (6 - ev[1]), "1/6", "%d/%d" % (ev[1], 5), "2/3", "1/2", "1/3") if s != "%d/%d" % (p.numerator, p.denominator)][:3],
                  "Có %d kết quả thuận lợi trong 6 kết quả: P = %d/6 = %d/%d." % (ev[1], ev[1], p.numerator, p.denominator))
    if k == "coin":
        n = pick(R, [2, 3])
        tot = 2 ** n
        ev = pick(R, [("cả %d lần đều xuất hiện mặt sấp" % n, 1), ("có ít nhất một lần xuất hiện mặt ngửa" % (), tot - 1)])
        return it("Gieo một đồng xu cân đối %d lần. Xác suất để %s là" % (n, ev[0]), "%d/%d" % (ev[1], tot),
                  [s for s in ("1/%d" % n, "%d/%d" % (tot - ev[1], tot), "1/2", "%d/%d" % (ev[1], tot + 1)) if s != "%d/%d" % (ev[1], tot)][:3],
                  "Không gian mẫu có 2^%d = %d kết quả, trong đó %d kết quả thuận lợi." % (n, tot, ev[1]))
    if k == "ball":
        a, b = r1(R, 2, 9), r1(R, 2, 9)
        from fractions import Fraction as F
        p = F(a, a + b)
        return it("Một hộp có %d bi đỏ và %d bi xanh. Lấy ngẫu nhiên một viên bi. Xác suất lấy được bi đỏ là" % (a, b), "%d/%d" % (p.numerator, p.denominator),
                  [s for s in ("%d/%d" % (a, b), "%d/%d" % (b, a + b), "1/%d" % a, "1/2") if s != "%d/%d" % (p.numerator, p.denominator)][:3],
                  "P = %d/(%d + %d) = %d/%d." % (a, a, b, p.numerator, p.denominator))
    if k == "card":
        n = r1(R, 10, 30)
        m = n // r1(R, 2, 5)
        d = n // m
        cnt = n // d
        from fractions import Fraction as F
        p = F(cnt, n)
        return it("Một hộp có %d tấm thẻ đánh số từ 1 đến %d. Rút ngẫu nhiên một thẻ. Xác suất rút được thẻ ghi số chia hết cho %d là" % (n, n, d), "%d/%d" % (p.numerator, p.denominator),
                  [s for s in ("1/%d" % d, "%d/%d" % (cnt + 1, n), "%d/%d" % (n - cnt, n), "%d/%d" % (cnt, n - 1)) if s != "%d/%d" % (p.numerator, p.denominator)][:3],
                  "Từ 1 đến %d có %d số chia hết cho %d, nên P = %d/%d = %d/%d." % (n, cnt, d, cnt, n, p.numerator, p.denominator))
    s = r1(R, 4, 11)
    ways = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
    from fractions import Fraction as F
    p = F(ways, 36)
    return it("Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm bằng %d là" % s, "%d/%d" % (p.numerator, p.denominator),
              [x for x in ("%d/36" % (ways + 1), "1/%d" % s, "%d/6" % ways if ways < 6 else "1/6", "1/36", "1/12") if x != "%d/%d" % (p.numerator, p.denominator)][:3],
              "Có %d cặp (a; b) có tổng %d trong 36 kết quả: P = %d/36 = %d/%d." % (ways, s, ways, p.numerator, p.denominator))


def t_solid9(R, lv):
    k = pick(R, ["ratio", "cyl", "sph", "cone"])
    r, h = r1(R, 2, 12), r1(R, 3, 15)
    if k == "ratio":
        c = r1(R, 2, 4)
        if R.random() < 0.5:
            return nq("Nếu tăng bán kính của một hình cầu lên %d lần thì thể tích của nó tăng lên bao nhiêu lần?" % c, c ** 3, [c, c * c, 3 * c], "",
                      "V = 4/3·πr³ tỉ lệ với r³, nên thể tích tăng %d³ = %d lần." % (c, c ** 3))
        return nq("Nếu tăng bán kính đáy của một hình trụ lên %d lần và giữ nguyên chiều cao thì thể tích tăng lên bao nhiêu lần?" % c, c * c, [c, c ** 3, 2 * c], "",
                  "V = πr²h tỉ lệ với r², nên thể tích tăng %d² = %d lần." % (c, c * c))
    if k == "cyl":
        return it("Hình trụ có bán kính đáy %d cm và chiều cao %d cm. Diện tích xung quanh của hình trụ là" % (r, h), "%dπ cm²" % (2 * r * h),
                  ["%dπ cm²" % (r * h), "%dπ cm²" % (2 * r * h + 2 * r * r), "%dπ cm²" % (r * r * h)], "S xq = 2πrh = 2π·%d·%d = %dπ cm²." % (r, h, 2 * r * h))
    if k == "sph":
        return it("Hình cầu có đường kính %d cm. Diện tích mặt cầu là" % (2 * r), "%dπ cm²" % (4 * r * r),
                  ["%dπ cm²" % (16 * r * r), "%dπ cm²" % (2 * r * r), "%dπ cm²" % (4 * r)], "Bán kính %d cm, S = 4πr² = 4π·%d² = %dπ cm²." % (r, r, 4 * r * r))
    tr = [t for t in TRIP if t[2] <= 30]
    a, b, l = pick(R, tr)
    return it("Hình nón có bán kính đáy %d cm và chiều cao %d cm. Độ dài đường sinh của hình nón là" % (a, b), "%d cm" % l,
              ["%d cm" % (a + b), "%d cm" % (b - a if b > a else a - b + 1), "%d cm" % (l + 1)], "l = √(r² + h²) = √(%d² + %d²) = %d cm." % (a, b, l))
MAKERS.update({"t_stat": t_stat, "t_prob9": t_prob9, "t_solid9": t_solid9})
