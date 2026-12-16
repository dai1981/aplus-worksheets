# -*- coding: utf-8 -*-
"""수능 단원에 더하는 자체 문항 (여러 가지 물음 형식). OWN[name] = [(weight, fn(R, lv))]"""
from uk_alsci import tq

TRI = [(3, 5, 7, 120), (5, 7, 8, 60), (3, 7, 8, 60), (7, 8, 13, 120), (5, 19, 21, 60), (3, 8, 7, 60), (6, 10, 14, 120), (10, 14, 16, 60), (5, 3, 7, 120)]


def law_ratio(R, lv):
    if R.random() < 0.5:
        a, b, c = R.sample(range(2, 10), 3)
        return tq("삼각형 ABC에서 a : b : c = %d : %d : %d일 때, sin A : sin B : sin C는?" % (a, b, c), "%d : %d : %d" % (a, b, c),
                  ["%d : %d : %d" % (c, b, a), "%d : %d : %d" % (a * a, b * b, c * c), "%d : %d : %d" % (b, c, a)],
                  "사인법칙에서 a = 2R sin A, b = 2R sin B, c = 2R sin C이므로 sin A : sin B : sin C = a : b : c = %d : %d : %d예요." % (a, b, c))
    A = R.choice([(30, 60, 90, "1 : √3 : 2"), (30, 30, 120, "1 : 1 : √3"), (45, 45, 90, "1 : 1 : √2"), (30, 120, 30, "1 : √3 : 1")])
    wr = [w for w in ("1 : 2 : 3", "1 : √3 : 2", "1 : 1 : √3", "1 : 1 : √2", "√3 : 1 : 2", "1 : 2 : √3", "1 : 4 : 1") if w != A[3]]
    return tq("삼각형 ABC에서 A = %d°, B = %d°, C = %d°일 때, a : b : c는?" % A[:3], A[3], R.sample(wr, 3),
              "사인법칙에서 a : b : c = sin A : sin B : sin C예요. 각의 비 %d : %d : %d를 그대로 쓰지 않도록 주의해요. 답은 %s예요." % (A[0], A[1], A[2], A[3]))


def law_angle(R, lv):
    a, b, c, C = R.choice(TRI)
    k = R.randint(1, 4)
    a, b, c = a * k, b * k, c * k
    if R.random() < 0.5:
        return tq("삼각형 ABC에서 a = %d, b = %d, c = %d일 때, 각 C의 크기는?" % (a, b, c), "%d°" % C,
                  ["%d°" % x for x in (30, 45, 60, 90, 120, 135, 150) if x != C][:3] if C == 120 else ["%d°" % x for x in (30, 45, 120, 90) if x != C],
                  "코사인법칙에서 cos C = (a² + b² − c²)/(2ab) = (%d + %d − %d)/(2·%d·%d) = %s이므로 C = %d°예요." % (
                      a * a, b * b, c * c, a, b, "−1/2" if C == 120 else "1/2", C))
    t = "둔각삼각형" if a * a + b * b < c * c else "직각삼각형" if a * a + b * b == c * c else "예각삼각형"
    x, y, z = sorted((R.randint(3, 15), R.randint(3, 15), R.randint(3, 15)))
    if x + y <= z:
        return None
    t = "둔각삼각형" if x * x + y * y < z * z else "직각삼각형" if x * x + y * y == z * z else "예각삼각형"
    return tq("세 변의 길이가 %d, %d, %d인 삼각형은 어떤 삼각형인가요?" % (x, y, z), t, [w for w in ("예각삼각형", "직각삼각형", "둔각삼각형", "이등변삼각형") if w != t],
              "가장 긴 변 %d에 대해 %d² + %d² = %d, %d² = %d이므로 %s예요." % (z, x, y, x * x + y * y, z, z * z, t))


def law_area(R, lv):
    a, b = R.randint(2, 12), R.randint(2, 12)
    C, s = R.choice([(30, "1/2"), (150, "1/2"), (90, "1")])
    S = a * b / 2 * (1 if C == 90 else 0.5)
    ans = ("%g" % S)
    return tq("삼각형 ABC에서 a = %d, b = %d, C = %d°일 때, 삼각형 ABC의 넓이는?" % (a, b, C), ans,
              ["%g" % (a * b), "%g" % (a * b / 2), "%g" % (S * 2 if C != 90 else a * b / 4), "%g" % (S + a)][:4],
              "넓이 = 1/2 · ab · sin C = 1/2 · %d · %d · %s = %s예요." % (a, b, s, ans))


def law_proj(R, lv):
    c = R.randint(3, 20)
    return tq("삼각형 ABC에서 c = %d일 때, a cos B + b cos A의 값은?" % c, str(c), [str(2 * c), str(c * c), str(c // 2 if c % 2 == 0 else c + 1)],
              "변 AB에 내린 수선을 생각하면 a cos B + b cos A = c (제1코사인법칙)이므로 값은 %d예요." % c)


OWN = {"law": [(12.0, law_ratio), (12.0, law_angle), (8.0, law_area), (6.0, law_proj)]}
