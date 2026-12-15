# -*- coding: utf-8 -*-
"""
CBSE Class 10 Maths board-exam data for cbse_exam (per NCERT chapter):
AR = assertion–reason rows (A true, A false, R true, R false; R explains A), TF = (true, false) statements,
OWN = extra calculation makers (more variety for the chapters whose worksheet makers give few questions).
"""
import math
from fractions import Fraction as F
from ws_common import mcq, num, fr, MINUS
from in_common import fv, QN, comma

PI = F(22, 7)
SQ = "√"


def n(x):
    x = F(x)
    return num(x) if num(x) is not None else fv(x)


def QX(q, ans, wrongs, e, unit=""):
    """answer and wrong values as numbers (decimal if it ends, else fraction)"""
    ans = F(ans)
    cands = []
    for w in list(wrongs) + [ans * 2, ans / 2, ans + 1, ans - 1, ans + 7, ans * 3 / 2]:
        if w is None:
            continue
        w = F(w)
        if w != ans and w > 0:
            cands.append((n(w) + unit, w))
    return mcq(q, (n(ans) + unit, ans), cands, e)


# ------------------------------------------------------------------ areas related to circles
def sector(R, lv):
    r = R.choice([7, 14, 21, 28, 35, 42, 49, 56, 63, 70, F(7, 2), F(21, 2)])
    th = R.choice([30, 40, 45, 60, 72, 90, 120, 135, 150, 180, 210, 240, 270, 300])
    kind = R.choice(["area", "arc", "per", "major"])
    full = PI * r * r
    area = F(th, 360) * full
    arc = F(th, 360) * 2 * PI * r
    if kind == "area":
        return QX("Find the area of a sector of a circle of radius %s cm with central angle %d°. (Use π = 22/7.)" % (n(r), th), area,
                  [arc, F(th, 180) * full, full - area, F(th, 360) * PI * r], "Area = (θ/360) × πr² = (%d/360) × (22/7) × %s² = %s cm²." % (th, n(r), n(area)), " cm²")
    if kind == "arc":
        return QX("Find the length of the arc of a circle of radius %s cm that subtends an angle of %d° at the centre. (Use π = 22/7.)" % (n(r), th), arc,
                  [area, F(th, 360) * PI * r, arc + 2 * r, 2 * arc], "Arc length = (θ/360) × 2πr = (%d/360) × 2 × (22/7) × %s = %s cm." % (th, n(r), n(arc)), " cm")
    if kind == "per":
        p = arc + 2 * r
        return QX("Find the perimeter of a sector of radius %s cm and angle %d°. (Use π = 22/7.)" % (n(r), th), p,
                  [arc, arc + r, area, p + 2 * r], "Perimeter = 2r + arc = %s + %s = %s cm." % (n(2 * r), n(arc), n(p)), " cm")
    if th > 180:
        return None
    big = full - area
    return QX("A circle has radius %s cm. A minor sector has angle %d°. Find the area of the major sector. (Use π = 22/7.)" % (n(r), th), big,
              [area, full, F(360 - th, 180) * full], "Major sector = πr² − minor sector = %s − %s = %s cm²." % (n(full), n(area), n(big)), " cm²")


def clock(R, lv):
    L = R.choice([7, 14, 21, 3.5])
    L = F(L).limit_denominator(2)
    t = R.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    th = 6 * t
    area = F(th, 360) * PI * L * L
    return QX("The minute hand of a clock is %s cm long. Find the area swept by it in %d minutes. (Use π = 22/7.)" % (n(L), t), area,
              [F(th, 360) * 2 * PI * L, F(t, 12 * 60) * PI * L * L * 12, PI * L * L * F(t, 30)],
              "In 1 minute the minute hand turns 6°, so in %d minutes it turns %d°. Area = (%d/360) × (22/7) × %s² = %s cm²." % (t, th, th, n(L), n(area)), " cm²")


def segment(R, lv):
    r = R.choice([5, 10, 14, 15, 20, 21, 28, 30])
    th = R.choice([90, 60])
    pi = F(314, 100)
    if th == 90:
        sec = F(1, 4) * pi * r * r
        tri = F(r * r, 2)
        how = "Area of triangle = ½ r² = %s" % n(tri)
    else:
        sec = F(1, 6) * pi * r * r
        tri = F(173, 400) * r * r
        how = "Area of equilateral triangle = (√3/4) r² = %s" % n(tri)
    seg = sec - tri
    return QX("A chord of a circle of radius %d cm subtends a right angle at the centre. Find the area of the minor segment. (Use π = 3.14.)" % r if th == 90 else
              "A chord of a circle of radius %d cm subtends an angle of 60° at the centre. Find the area of the minor segment. (Use π = 3.14 and √3 = 1.73.)" % r,
              seg, [sec, tri, sec + tri, pi * r * r - seg], "Segment = sector − triangle. Sector = %s; %s; segment = %s cm²." % (n(sec), how, n(seg)), " cm²")


def square_quadrants(R, lv):
    a = R.choice([14, 28, 42, 56, 70, 7, 21, 35])
    kind = R.choice(["corners", "inside"])
    if kind == "corners":
        sh = a * a - PI * F(a, 2) ** 2
        return QX("Four quadrants of radius %s cm are drawn at the corners of a square of side %d cm. Find the area of the square not covered by them. (Use π = 22/7.)" % (n(F(a, 2)), a), sh,
                  [PI * F(a, 2) ** 2, a * a - PI * a * a / 4 * 4, a * a - PI * F(a, 2) ** 2 / 4],
                  "The four quadrants make one full circle of radius %s cm: πr² = %s. Shaded = %d − %s = %s cm²." % (n(F(a, 2)), n(PI * F(a, 2) ** 2), a * a, n(PI * F(a, 2) ** 2), n(sh)), " cm²")
    sh = a * a - PI * F(a, 2) ** 2
    return QX("A circle is inscribed in a square of side %d cm. Find the area of the square outside the circle. (Use π = 22/7.)" % a, sh,
              [PI * F(a, 2) ** 2, a * a - PI * a * a, 4 * a - 2 * PI * F(a, 2)],
              "Radius = %s cm. Area outside = side² − πr² = %d − %s = %s cm²." % (n(F(a, 2)), a * a, n(PI * F(a, 2) ** 2), n(sh)), " cm²")


def ring(R, lv):
    a, b = sorted(R.sample([7, 14, 21, 28, 35, 42], 2))
    area = PI * (b * b - a * a)
    return QX("Find the area of the ring between two concentric circles of radii %d cm and %d cm. (Use π = 22/7.)" % (a, b), area,
              [PI * (b - a) ** 2, PI * b * b, 2 * PI * (b - a)], "Area = π(R² − r²) = (22/7)(%d − %d) = %s cm²." % (b * b, a * a, n(area)), " cm²")


def wheel(R, lv):
    r = R.choice([21, 28, 35, 42, 49])
    turns = R.choice([100, 200, 250, 500, 1000])
    d = 2 * PI * r * turns
    return QX("A wheel of radius %d cm makes %d revolutions. How far does it travel? (Use π = 22/7.)" % (r, turns), d / 100,
              [PI * r * turns / 100, PI * r * r * turns / 100, 2 * PI * r * turns / 1000], "Distance = revolutions × 2πr = %d × 2 × (22/7) × %d = %s cm = %s m." % (turns, r, n(d), n(d / 100)), " m")


# ------------------------------------------------------------------ introduction to trigonometry
TRIP = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61)]
RATIO = {"sin": lambda o, a, h: (o, h), "cos": lambda o, a, h: (a, h), "tan": lambda o, a, h: (o, a),
         "cosec": lambda o, a, h: (h, o), "sec": lambda o, a, h: (h, a), "cot": lambda o, a, h: (a, o)}


def ratio_q(R, lv):
    o, a, h = R.choice(TRIP)
    if R.random() < 0.5:
        o, a = a, o
    give, ask = R.sample(list(RATIO), 2)
    gn, gd = RATIO[give](o, a, h)
    an, ad = RATIO[ask](o, a, h)
    ws = []
    for k in RATIO:
        if k not in (ask, give):
            x = RATIO[k](o, a, h)
            ws.append((fr(x[0], x[1]), F(x[0], x[1])))
    ws.append((fr(ad, an), F(ad, an)))
    R.shuffle(ws)
    return mcq("If %s A = %s, where A is acute, find %s A." % (give, fr(gn, gd), ask), (fr(an, ad), F(an, ad)), ws,
               "Draw a right triangle with opposite side %d, adjacent side %d and hypotenuse %d (from %s A = %s). Then %s A = %s." % (o, a, h, give, fr(gn, gd), ask, fr(an, ad)))


# squares of the trig values at standard angles
SQV = {"sin": {0: F(0), 30: F(1, 4), 45: F(1, 2), 60: F(3, 4), 90: F(1)},
       "cos": {0: F(1), 30: F(3, 4), 45: F(1, 2), 60: F(1, 4), 90: F(0)},
       "tan": {0: F(0), 30: F(1, 3), 45: F(1), 60: F(3)},
       "cot": {30: F(3), 45: F(1), 60: F(1, 3), 90: F(0)},
       "sec": {0: F(1), 30: F(4, 3), 45: F(2), 60: F(4)},
       "cosec": {30: F(4), 45: F(2), 60: F(4, 3), 90: F(1)}}
SWAP = {"sin": "cos", "cos": "sin", "tan": "cot", "cot": "tan", "sec": "cosec", "cosec": "sec"}


def std_expr(R, lv):
    k = 2 if lv < 0.5 else 3
    terms = []
    for _ in range(k):
        fn = R.choice(list(SQV))
        ang = R.choice(list(SQV[fn]))
        c = R.choice([1, 1, 2, 3, 4])
        sg = R.choice([1, 1, -1])
        terms.append((sg * c, fn, ang))
    if len({(f, a) for _, f, a in terms}) < k:
        return None
    val = sum(c * SQV[f][a] for c, f, a in terms)
    wrong1 = sum(c * SQV.get(SWAP[f], {}).get(a, SQV[f][a]) for c, f, a in terms)
    wrong2 = sum(c * SQV[f][a] * 2 for c, f, a in terms)          # forgot to square (rough)
    wrong3 = sum(abs(c) * SQV[f][a] for c, f, a in terms)
    txt = ""
    for c, f, a in terms:
        mag = abs(c)
        t = "%s%s²%d°" % ("" if mag == 1 else str(mag) + " ", f + " ", a)
        t = ("%s%s²%d°" % ("" if mag == 1 else str(mag), f, a))
        if txt == "":
            txt = (MINUS if c < 0 else "") + t
        else:
            txt += (" %s " % (MINUS if c < 0 else "+")) + t
    cands = [(fv(w), w) for w in (wrong1, wrong2, wrong3, val + 1, val - 1, val + F(1, 2)) if w != val]
    return mcq("Evaluate: %s" % txt, (fv(val), val), cands,
               "Use the squares of the standard values: " + ", ".join("%s²%d° = %s" % (f, a, fv(SQV[f][a])) for _, f, a in terms) + ". Value = %s." % fv(val))


def complement(R, lv):
    a = R.choice([5, 10, 15, 18, 20, 25, 27, 32, 36, 40, 44])
    f = R.choice(["sin", "tan", "sec"])
    g = SWAP[f]
    k = R.choice([1, 2, 3])
    if R.random() < 0.5:
        q = "Evaluate: %s%s %d° / %s %d°" % ("" if k == 1 else str(k) + " ", f, a, g, 90 - a)
        q = "Evaluate: (%s %d°) ÷ (%s %d°)" % (f, a, g, 90 - a)
        return mcq(q, ("1", F(1)), [("0", F(0)), ("2", F(2)), (MINUS + "1", F(-1)), (fr(1, 2), F(1, 2))],
                   "%s %d° = %s (90° − %d°) = %s %d°, so the quotient is 1." % (f, a, g, a, g, 90 - a))
    q = "Find the value of %s²%d° + %s²%d°." % ("sin" if f == "sin" else "cos", a, "sin" if f != "sin" else "cos", a) if False else \
        "Find the value of sin²%d° + sin²%d°." % (a, 90 - a)
    return mcq(q, ("1", F(1)), [("0", F(0)), ("2", F(2)), (fr(1, 2), F(1, 2))],
               "sin(90° − %d°) = cos %d°, so the sum is sin²%d° + cos²%d° = 1." % (a, a, a, a))


def find_angle(R, lv):
    fn, val, ang = R.choice([("sin", fr(1, 2), 30), ("sin", fr("√3", 2), 60), ("cos", fr(1, 2), 60), ("cos", fr("√3", 2), 30),
                             ("tan", "1", 45), ("tan", "√3", 60), ("tan", fr(1, "√3"), 30), ("sin", fr(1, "√2"), 45)])
    k = R.choice([1, 2, 3])
    if k == 1:
        return mcq("If %s θ = %s and θ is acute, find θ." % (fn, val), ("%d°" % ang, ang),
                   [("%d°" % x, x) for x in (30, 45, 60, 90) if x != ang], "%s %d° = %s, so θ = %d°." % (fn, ang, val, ang))
    if ang % k or ang // k == 0:
        return None
    return mcq("If %s %dθ = %s and %dθ is acute, find θ." % (fn, k, val, k), ("%d°" % (ang // k), ang // k),
               [("%d°" % x, x) for x in (ang, ang * k, ang // k + 5, 90 - ang) if x != ang // k],
               "%s %d° = %s, so %dθ = %d° and θ = %d°." % (fn, ang, val, k, ang, ang // k))


# ------------------------------------------------------------------ heights and distances
def height(R, lv):
    ang = R.choice([30, 45, 60])
    d = R.choice([10, 12, 15, 20, 24, 25, 30, 36, 40, 45, 50, 60, 75, 80, 100])
    obj = R.choice(["tower", "building", "tree", "pole", "temple spire", "water tank"])
    kind = R.choice(["h", "d", "two"])
    if kind == "h":
        if ang == 45:
            ans, ws = "%d m" % d, ["%d√3 m" % d, "%d m" % (2 * d), "%s m" % n(F(d, 2))]
        elif ang == 60:
            ans, ws = "%d√3 m" % d, ["%d m" % d, "%s√3 m" % n(F(d, 3)) if d % 3 == 0 else "%d m" % (2 * d), "%d m" % (2 * d)]
        else:
            ans = ("%d√3 m" % (d // 3)) if d % 3 == 0 else "%s√3 m" % fv(F(d, 3))
            ws = ["%d√3 m" % d, "%d m" % d, "%d m" % (2 * d)]
        tn = {30: "1/√3", 45: "1", 60: "√3"}[ang]
        return mcq("From a point on the ground %d m from the foot of a %s, the angle of elevation of its top is %d°. Find the height of the %s." % (d, obj, ang, obj),
                   (ans, ans), [(w, w) for w in ws], "tan %d° = height / %d, so height = %d × %s = %s." % (ang, d, d, tn, ans))
    if kind == "d":
        h = d
        if ang == 45:
            ans, ws = "%d m" % h, ["%d√3 m" % h, "%d m" % (2 * h), "%s m" % n(F(h, 2))]
        elif ang == 30:
            ans, ws = "%d√3 m" % h, ["%d m" % h, "%d m" % (2 * h), "%s m" % n(F(h, 2))]
        else:
            if h % 3:
                return None
            ans, ws = "%d√3 m" % (h // 3), ["%d√3 m" % h, "%d m" % h, "%d m" % (2 * h)]
        return mcq("A %s is %d m high. The angle of elevation of its top from a point on the ground is %d°. How far is the point from the foot of the %s?" % (obj, h, ang, obj),
                   (ans, ans), [(w, w) for w in ws], "tan %d° = %d / distance, so distance = %d / tan %d° = %s." % (ang, h, h, ang, ans))
    h = R.choice([30, 45, 60, 75, 90, 120, 150, 210, 240])
    # angles change from 30° to 60° as the observer walks towards the tower: distance = h√3 − h/√3 = 2h√3/3
    ans = "%d√3 m" % (2 * h // 3)
    ws = ["%d√3 m" % (h // 3), "%d m" % (2 * h), "%d√3 m" % h]
    return mcq("The angle of elevation of the top of a %d m high %s changes from 30° to 60° as a man walks straight towards it. How far did he walk?" % (h, obj),
               (ans, ans), [(w, w) for w in ws] + [("%d m" % h, 0)],
               "At 30° the distance is %d√3 m; at 60° it is %d/√3 = %d√3 m. He walked %d√3 − %d√3 = %s." % (h, h, h // 3, h, h // 3, ans))


def kite(R, lv):
    h = R.choice([30, 40, 45, 50, 60, 75, 80, 90, 100, 120])
    ang = R.choice([30, 60])
    if ang == 30:
        ans, ws = "%d m" % (2 * h), ["%d m" % h, "%d√3 m" % h, "%s m" % n(F(h, 2))]
        why = "sin 30° = height / string, so string = %d ÷ ½ = %d m." % (h, 2 * h)
    else:
        if h % 3:
            return None
        ans, ws = "%d√3 m" % (2 * h // 3), ["%d m" % (2 * h), "%d√3 m" % h, "%d m" % h]
        why = "sin 60° = height / string, so string = %d × 2/√3 = %s." % (h, ans)
    return mcq("A kite is flying at a height of %d m. Its string makes an angle of %d° with the ground. Find the length of the string (assume it is straight)." % (h, ang),
               (ans, ans), [(w, w) for w in ws], why)


# ------------------------------------------------------------------ surface areas and volumes
def combo(R, lv):
    r = R.choice([7, 14, 21, 28, 35, F(7, 2), F(21, 2), F(35, 2)])
    h = R.choice([5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 24, 25, 28, 30, 35, 40])
    kind = R.choice(["cone-hemi-v", "cyl-hemi-v", "capsule-v", "cyl-hemi-sa", "cone-hemi-sa", "tent", "scoop", "bowl", "cyl-cone-v"])
    if kind == "tent":
        h2 = R.choice([3, 4, 5, 6, 7, 8, 10])
        sl = F(math.isqrt(int(r * r + h2 * h2)))
        if sl * sl != r * r + h2 * h2:
            return None
        a = 2 * PI * r * h + PI * r * sl
        return QX("A tent is a cylinder of radius %s m and height %d m surmounted by a cone of the same radius and height %d m. Find the area of canvas needed (no floor). (Use π = 22/7.)" % (n(r), h, h2), a,
                  [2 * PI * r * h + PI * r * h2, 2 * PI * r * h + PI * r * sl + PI * r * r, PI * r * h + PI * r * sl],
                  "Slant height l = √(%s² + %d²) = %s m. Canvas = 2πrh + πrl = %s m²." % (n(r), h2, n(sl), n(a)), " m²")
    if kind == "scoop":
        if h < r:
            return None
        v = PI * r * r * h - F(2, 3) * PI * r ** 3
        return QX("A hemispherical hollow of radius %s cm is scooped out of one end of a solid cylinder of the same radius and height %d cm. Find the volume of the remaining solid. (Use π = 22/7.)" % (n(r), h), v,
                  [PI * r * r * h + F(2, 3) * PI * r ** 3, PI * r * r * h - F(4, 3) * PI * r ** 3, PI * r * r * h],
                  "Remaining volume = πr²h − (2/3)πr³ = %s cm³." % n(v), " cm³")
    if kind == "bowl":
        v = F(2, 3) * PI * r ** 3
        if R.random() < 0.5:
            return QX("Find the volume of a hemispherical bowl of radius %s cm. (Use π = 22/7.)" % n(r), v,
                      [F(4, 3) * PI * r ** 3, F(1, 3) * PI * r ** 3, 2 * PI * r * r], "Volume = (2/3)πr³ = %s cm³." % n(v), " cm³")
        a = 2 * PI * r * r
        return QX("Find the inner curved surface area of a hemispherical bowl of radius %s cm. (Use π = 22/7.)" % n(r), a,
                  [3 * PI * r * r, 4 * PI * r * r, PI * r * r], "Curved surface area of a hemisphere = 2πr² = %s cm²." % n(a), " cm²")
    if kind == "cyl-cone-v":
        h2 = R.choice([3, 6, 9, 12, 21])
        v = PI * r * r * h + F(1, 3) * PI * r * r * h2
        return QX("A solid is a cylinder of radius %s cm and height %d cm with a cone of the same radius and height %d cm on top. Find its volume. (Use π = 22/7.)" % (n(r), h, h2), v,
                  [PI * r * r * (h + h2), PI * r * r * h + F(2, 3) * PI * r * r * h2, F(1, 3) * PI * r * r * (h + h2)],
                  "Volume = πr²h + (1/3)πr²h₂ = %s cm³." % n(v), " cm³")
    if kind == "cone-hemi-v":
        v = F(2, 3) * PI * r ** 3 + F(1, 3) * PI * r * r * h
        return QX("A toy is a cone of radius %s cm and height %d cm mounted on a hemisphere of the same radius. Find its volume. (Use π = 22/7.)" % (n(r), h), v,
                  [F(4, 3) * PI * r ** 3 + F(1, 3) * PI * r * r * h, F(2, 3) * PI * r ** 3 + PI * r * r * h, F(1, 3) * PI * r * r * h],
                  "Volume = hemisphere + cone = (2/3)πr³ + (1/3)πr²h = %s cm³." % n(v), " cm³")
    if kind == "cyl-hemi-v":
        v = PI * r * r * h + F(2, 3) * PI * r ** 3
        return QX("A vessel is a cylinder of radius %s cm and height %d cm with a hemispherical bottom of the same radius. Find its volume. (Use π = 22/7.)" % (n(r), h), v,
                  [PI * r * r * h + F(4, 3) * PI * r ** 3, PI * r * r * h, F(1, 3) * PI * r * r * h + F(2, 3) * PI * r ** 3],
                  "Volume = cylinder + hemisphere = πr²h + (2/3)πr³ = %s cm³." % n(v), " cm³")
    if kind == "capsule-v":
        v = PI * r * r * h + F(4, 3) * PI * r ** 3
        return QX("A capsule is a cylinder of radius %s mm and length %d mm with a hemisphere at each end. Find its volume. (Use π = 22/7.)" % (n(r), h), v,
                  [PI * r * r * h + F(2, 3) * PI * r ** 3, PI * r * r * h, PI * r * r * (h + 2 * r)],
                  "Volume = cylinder + two hemispheres = πr²h + (4/3)πr³ = %s mm³." % n(v), " mm³")
    if kind == "cyl-hemi-sa":
        s = 2 * PI * r * h + 2 * PI * r * r + PI * r * r
        return QX("A solid is a cylinder of radius %s cm and height %d cm with a hemisphere on top. Find its total surface area. (Use π = 22/7.)" % (n(r), h), s,
                  [2 * PI * r * h + 2 * PI * r * r + 2 * PI * r * r, 2 * PI * r * h + 2 * PI * r * r, 2 * PI * r * h + 3 * PI * r * r + PI * r * r],
                  "TSA = curved cylinder + hemisphere curved + base = 2πrh + 2πr² + πr² = %s cm²." % n(s), " cm²")
    for l in (h,):
        pass
    sl = F(math.isqrt(int(r * r + h * h)))
    if sl * sl != r * r + h * h:
        return None
    s = PI * r * sl + 2 * PI * r * r
    return QX("A toy is a cone (radius %s cm, height %d cm) on a hemisphere of the same radius. Find its total surface area. (Use π = 22/7.)" % (n(r), h), s,
              [PI * r * sl + 3 * PI * r * r, PI * r * h + 2 * PI * r * r, PI * r * sl + PI * r * r],
              "Slant height l = √(r² + h²) = %s cm. TSA = πrl + 2πr² = %s cm²." % (n(sl), n(s)), " cm²")


def cone_pairs(R, lv):
    o, a, h = R.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (7, 24, 25), (9, 12, 15), (8, 15, 17), (21, 20, 29), (14, 48, 50)])
    r, hh = (o, a) if R.random() < 0.5 else (a, o)
    if r % 7 and R.random() < 0.6:
        return None
    csa = PI * r * h
    return QX("Find the curved surface area of a cone of radius %d cm and height %d cm. (Use π = 22/7.)" % (r, hh), csa,
              [PI * r * hh, PI * r * (h + r), F(1, 3) * PI * r * r * hh], "Slant height l = √(%d² + %d²) = %d cm. CSA = πrl = %s cm²." % (r, hh, h, n(csa)), " cm²")


# ------------------------------------------------------------------ probability
def prob(R, lv):
    kind = R.choice(["dice", "dice", "cards", "bag", "num", "coins"])
    if kind == "dice":
        ev = R.choice(["sum", "double", "sum-more", "prod", "prime-sum"])
        outs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
        if ev == "sum":
            s = R.randint(2, 12)
            k = sum(1 for a, b in outs if a + b == s)
            txt = "the sum of the numbers is %d" % s
        elif ev == "double":
            k, txt = 6, "a doublet (the same number on both dice)"
        elif ev == "sum-more":
            s = R.randint(5, 10)
            k = sum(1 for a, b in outs if a + b > s)
            txt = "the sum is more than %d" % s
        elif ev == "prod":
            s = R.choice([6, 12, 4, 8, 18, 24])
            k = sum(1 for a, b in outs if a * b == s)
            txt = "the product of the numbers is %d" % s
        else:
            k = sum(1 for a, b in outs if a + b in (2, 3, 5, 7, 11))
            txt = "the sum is a prime number"
        p = F(k, 36)
        return mcq("Two dice are thrown together. Find the probability that %s." % txt, (fv(p), p),
                   [(fv(w), w) for w in (F(k, 12), F(k + 1, 36), F(k, 6) if k < 6 else F(k - 1, 36), F(max(k - 1, 1), 36), F(36 - k, 36))],
                   "There are 36 equally likely outcomes; %d of them are favourable. P = %d/36 = %s." % (k, k, fv(p)))
    if kind == "cards":
        ev, k = R.choice([("a king", 4), ("a red card", 26), ("a face card", 12), ("a spade", 13), ("the queen of hearts", 1), ("a red king", 2),
                          ("a black face card", 6), ("an ace", 4), ("a card that is not a face card", 40), ("a jack or a queen", 8)])
        p = F(k, 52)
        return mcq("One card is drawn at random from a well-shuffled deck of 52 cards. Find the probability that it is %s." % ev, (fv(p), p),
                   [(fv(w), w) for w in (F(52 - k, 52), F(k, 13) if k < 13 else F(k, 26), F(k + 1, 52), F(1, k + 1), F(k, 26))],
                   "Favourable outcomes = %d out of 52, so P = %d/52 = %s." % (k, k, fv(p)))
    if kind == "bag":
        a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(1, 8)
        cols = R.sample(["red", "blue", "green", "white", "black", "yellow"], 3)
        t = a + b + c
        ask = R.choice([0, 1, 2, 3])
        if ask < 3:
            k = [a, b, c][ask]
            what = "%s" % cols[ask]
        else:
            k = a + b
            what = "not %s" % cols[2]
        p = F(k, t)
        return mcq("A bag contains %d %s, %d %s and %d %s balls. One ball is drawn at random. Find the probability that it is %s." % (a, cols[0], b, cols[1], c, cols[2], what),
                   (fv(p), p), [(fv(w), w) for w in (F(t - k, t), F(k, t - k) if t - k else None, F(k, t + 1), F(1, 3), F(k + 1, t)) if w is not None],
                   "Total balls = %d; favourable = %d. P = %d/%d = %s." % (t, k, k, t, fv(p)))
    if kind == "num":
        N = R.choice([20, 25, 30, 35, 40, 50, 60, 90, 100])
        ev = R.choice(["prime", "square", "mult", "even"])
        xs = range(1, N + 1)
        if ev == "prime":
            k = sum(1 for x in xs if x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1)))
            what = "a prime number"
        elif ev == "square":
            k = int(N ** 0.5)
            what = "a perfect square"
        elif ev == "mult":
            m = R.choice([3, 4, 5, 6, 7])
            k = N // m
            what = "a multiple of %d" % m
        else:
            k = N // 2
            what = "an even number"
        p = F(k, N)
        return mcq("A number is chosen at random from 1 to %d. Find the probability that it is %s." % (N, what), (fv(p), p),
                   [(fv(w), w) for w in (F(N - k, N), F(k + 1, N), F(k - 1, N) if k > 1 else F(k, N + 1), F(k, N - 1))],
                   "There are %d favourable numbers out of %d, so P = %s." % (k, N, fv(p)))
    c = R.choice([2, 3])
    if c == 2:
        ev, k = R.choice([("exactly one head", 2), ("at least one head", 3), ("no head", 1), ("two heads", 1), ("at most one head", 3)])
        tot = 4
    else:
        ev, k = R.choice([("exactly two heads", 3), ("at least two heads", 4), ("no tail", 1), ("at least one tail", 7), ("exactly one tail", 3)])
        tot = 8
    p = F(k, tot)
    return mcq("%s coins are tossed together. Find the probability of getting %s." % ("Two" if c == 2 else "Three", ev), (fv(p), p),
               [(fv(w), w) for w in (F(k, tot + 1), F(tot - k, tot), F(1, c + 1), F(k, c + 1) if k <= c else F(1, 2))],
               "There are %d equally likely outcomes; %d are favourable. P = %s." % (tot, k, fv(p)))


# ------------------------------------------------------------------ circles
def tangent(R, lv):
    o, a, h = R.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (9, 40, 41), (6, 8, 10), (12, 16, 20), (20, 21, 29)])
    kind = R.choice(["len", "rad", "angle", "quad", "chord"])
    if kind == "len":
        return QX("The length of the tangent from a point A at distance %d cm from the centre of a circle of radius %d cm is:" % (h, o), a,
                  [h + o, h - o, F(o * h, a)], "The radius is perpendicular to the tangent: tangent² = %d² − %d² = %d, so the tangent = %d cm." % (h, o, a * a, a), " cm")
    if kind == "rad":
        return QX("From a point Q, the length of the tangent to a circle is %d cm and the distance of Q from the centre is %d cm. Find the radius." % (a, h), o,
                  [h - a, h + a, F(a * h, o)], "radius² = %d² − %d² = %d, so the radius = %d cm." % (h, a, o * o, o), " cm")
    if kind == "angle":
        t = R.choice([50, 60, 70, 80, 100, 110, 120, 130, 140])
        return mcq("Two tangents PA and PB are drawn from an external point P to a circle with centre O. If ∠AOB = %d°, find ∠APB." % t,
                   ("%d°" % (180 - t), 180 - t), [("%d°" % x, x) for x in (t, 90 - t // 2, (180 - t) // 2, 360 - t) if 0 < x < 360],
                   "OA ⟂ PA and OB ⟂ PB, so ∠APB = 180° − ∠AOB = %d°." % (180 - t))
    if kind == "quad":
        ab, bc, cd = R.randint(5, 12), R.randint(6, 14), R.randint(5, 13)
        da = ab + cd - bc
        if da <= 1:
            return None
        return QX("A quadrilateral ABCD is drawn to circumscribe a circle. If AB = %d cm, BC = %d cm and CD = %d cm, find AD." % (ab, bc, cd), da,
                  [ab + bc - cd, bc + cd - ab, ab + cd], "For a quadrilateral around a circle, AB + CD = BC + AD, so AD = %d + %d − %d = %d cm." % (ab, cd, bc, da), " cm")
    big, small = h, o
    ch = 2 * a
    return QX("Two concentric circles have radii %d cm and %d cm. Find the length of a chord of the larger circle that touches the smaller circle." % (big, small), ch,
              [a, big + small, 2 * (big - small)], "The radius to the point of contact bisects the chord: half chord = √(%d² − %d²) = %d cm, so chord = %d cm." % (big, small, a, ch), " cm")


# ------------------------------------------------------------------ data per chapter
DATA = {
    "real-numbers": {
        "AR": [("The HCF of two consecutive natural numbers is 1.", "The HCF of two consecutive natural numbers is 2.",
                "Two consecutive natural numbers have no common factor other than 1.", "Two consecutive natural numbers always have 2 as a common factor."),
               ("√5 is an irrational number.", "√5 is a rational number.", "The square root of a prime number is irrational.", "The square root of every natural number is rational."),
               ("6ⁿ can never end with the digit 0 for any natural number n.", "6ⁿ ends with the digit 0 when n = 5.",
                "A number ends with 0 only if it has both 2 and 5 as prime factors.", "A number ends with 0 only if it has 3 as a prime factor."),
               ("If HCF(a, b) = 8 and a × b = 1,280, then LCM(a, b) = 160.", "If HCF(a, b) = 8 and a × b = 1,280, then LCM(a, b) = 320.",
                "For two positive integers, HCF × LCM = product of the numbers.", "For two positive integers, HCF + LCM = product of the numbers."),
               ("2 + √3 is irrational.", "2 + √3 is rational.", "The sum of a rational number and an irrational number is irrational.", "The sum of a rational and an irrational number is always rational."),
               ("The HCF of 12 and 18 is 6.", "The HCF of 12 and 18 is 36.", "The HCF takes the smallest power of each common prime factor.", "The HCF takes the greatest power of each common prime factor."),
               ("The LCM of 12 and 18 is 36.", "The LCM of 12 and 18 is 6.", "The LCM takes the greatest power of each prime factor that occurs.", "The LCM takes the smallest power of each common prime factor."),
               ("For any two primes p and q, HCF(p, q) = 1.", "For any two primes p and q, HCF(p, q) = pq.", "Distinct primes have no common factor except 1.", "Distinct primes always share a prime factor."),
               ("3 × 5 × 7 + 7 is a composite number.", "3 × 5 × 7 + 7 is a prime number.", "3 × 5 × 7 + 7 = 7 × 16, so it has factors other than 1 and itself.", "3 × 5 × 7 + 7 = 112 has no factor other than 1 and itself."),
               ("140 = 2² × 5 × 7 is its unique prime factorisation.", "140 has two different prime factorisations.", "By the Fundamental Theorem of Arithmetic, every composite number has a unique prime factorisation.", "The Fundamental Theorem of Arithmetic says every number is a product of two primes."),
               ("√9 is a rational number.", "√9 is an irrational number.", "9 is a perfect square, so √9 = 3.", "9 is a prime number, so √9 is irrational."),
               ("The product of √2 and √8 is rational.", "The product of √2 and √8 is irrational.", "√2 × √8 = √16 = 4.", "√2 × √8 = √10, which is irrational.")],
        "TF": [("Every composite number can be written as a product of primes.", "Every prime number can be written as a product of two smaller primes."),
               ("The LCM of two numbers is a multiple of their HCF.", "The HCF of two numbers is always greater than their LCM."),
               ("1 is neither prime nor composite.", "1 is the smallest prime number."),
               ("π is an irrational number.", "π is exactly equal to 22/7."),
               ("The HCF of 26 and 91 is 13.", "The HCF of 26 and 91 is 7.")],
    },
    "polynomials": {
        "AR": [("The polynomial x² + 4x + 4 has two equal zeroes.", "The polynomial x² + 4x + 4 has two different zeroes.", "x² + 4x + 4 = (x + 2)², so both zeroes are −2.", "x² + 4x + 4 = (x + 4)(x + 1)."),
               ("A quadratic polynomial has at most two zeroes.", "A quadratic polynomial can have three zeroes.", "A polynomial of degree n has at most n zeroes.", "A polynomial of degree n has exactly n + 1 zeroes."),
               ("The sum of the zeroes of x² − 5x + 6 is 5.", "The sum of the zeroes of x² − 5x + 6 is −5.", "For ax² + bx + c, the sum of the zeroes is −b/a.", "For ax² + bx + c, the sum of the zeroes is b/a."),
               ("The product of the zeroes of 2x² − 3x − 8 is −4.", "The product of the zeroes of 2x² − 3x − 8 is 4.", "For ax² + bx + c, the product of the zeroes is c/a.", "For ax² + bx + c, the product of the zeroes is −c/a."),
               ("The graph of y = x² − 4 cuts the x-axis at two points.", "The graph of y = x² − 4 does not meet the x-axis.", "The zeroes of x² − 4 are 2 and −2.", "x² − 4 has no real zeroes."),
               ("The graph of y = x² + 1 does not meet the x-axis.", "The graph of y = x² + 1 cuts the x-axis twice.", "x² + 1 is always positive, so it has no real zeroes.", "x² + 1 has zeroes 1 and −1."),
               ("3 is a zero of x² − 9.", "9 is a zero of x² − 9.", "3² − 9 = 0.", "9² − 9 = 0."),
               ("x² − 2x − 8 has zeroes 4 and −2.", "x² − 2x − 8 has zeroes −4 and 2.", "x² − 2x − 8 = (x − 4)(x + 2).", "x² − 2x − 8 = (x + 4)(x − 2)."),
               ("A linear polynomial ax + b (a ≠ 0) has exactly one zero.", "A linear polynomial ax + b has two zeroes.", "The zero of ax + b is −b/a.", "The zero of ax + b is b/a."),
               ("If the zeroes of a quadratic are 2 and 3, the polynomial can be x² − 5x + 6.", "If the zeroes of a quadratic are 2 and 3, the polynomial can be x² + 5x + 6.",
                "A quadratic with zeroes α and β is k[x² − (α + β)x + αβ].", "A quadratic with zeroes α and β is x² + (α + β)x − αβ.")],
        "TF": [("The degree of 5x³ − 2x + 7 is 3.", "The degree of 5x³ − 2x + 7 is 7."),
               ("A cubic polynomial can have at most 3 zeroes.", "A cubic polynomial always has exactly 2 zeroes."),
               ("The number of zeroes of a polynomial equals the number of times its graph meets the x-axis.", "The number of zeroes of a polynomial equals the number of times its graph meets the y-axis."),
               ("If one zero of x² + kx + 6 is 2, then k = −5.", "If one zero of x² + kx + 6 is 2, then k = 5.")],
    },
    "pair-of-linear-equations": {
        "AR": [("x + 2y = 3 and 2x + 4y = 6 have infinitely many solutions.", "x + 2y = 3 and 2x + 4y = 6 have no solution.",
                "Here a₁/a₂ = b₁/b₂ = c₁/c₂, so the lines coincide.", "Here a₁/a₂ ≠ b₁/b₂, so the lines intersect at one point."),
               ("x + y = 4 and x + y = 6 have no solution.", "x + y = 4 and x + y = 6 have a unique solution.", "The lines are parallel because a₁/a₂ = b₁/b₂ ≠ c₁/c₂.", "The lines meet because a₁/a₂ ≠ b₁/b₂."),
               ("x + y = 5 and x − y = 1 have a unique solution.", "x + y = 5 and x − y = 1 have no solution.", "a₁/a₂ ≠ b₁/b₂, so the lines intersect at exactly one point.", "a₁/a₂ = b₁/b₂, so the lines are parallel."),
               ("The solution of x + y = 7 and x − y = 3 is x = 5, y = 2.", "The solution of x + y = 7 and x − y = 3 is x = 2, y = 5.", "Adding the equations gives 2x = 10, so x = 5 and then y = 2.", "Subtracting the equations gives 2x = 4, so x = 2."),
               ("A pair of linear equations that has a solution is called consistent.", "A pair of linear equations with no solution is called consistent.", "A consistent pair has at least one common solution.", "A consistent pair has no common point."),
               ("The graph of 2x + 3y = 6 cuts the y-axis at (0, 2).", "The graph of 2x + 3y = 6 cuts the y-axis at (0, 3).", "On the y-axis x = 0, so 3y = 6 and y = 2.", "On the y-axis y = 0."),
               ("kx + 2y = 5 and 3x + y = 1 have a unique solution when k ≠ 6.", "kx + 2y = 5 and 3x + y = 1 have a unique solution only when k = 6.", "A unique solution needs a₁/a₂ ≠ b₁/b₂, that is k/3 ≠ 2.", "A unique solution needs a₁/a₂ = b₁/b₂."),
               ("Two lines that intersect at one point give a unique solution.", "Two lines that intersect at one point give infinitely many solutions.", "The point of intersection is the only point on both lines.", "Every point of one line lies on the other line.")],
        "TF": [("Parallel lines represent an inconsistent pair.", "Parallel lines represent a dependent pair."),
               ("Coincident lines give infinitely many solutions.", "Coincident lines give no solution."),
               ("In the substitution method we express one variable in terms of the other.", "In the substitution method we add the two equations."),
               ("The elimination method makes the coefficients of one variable equal.", "The elimination method needs a graph.")],
    },
    "quadratic-equations": {
        "AR": [("x² − 6x + 9 = 0 has two equal real roots.", "x² − 6x + 9 = 0 has two distinct real roots.", "Its discriminant b² − 4ac = 36 − 36 = 0.", "Its discriminant is positive."),
               ("x² + x + 1 = 0 has no real roots.", "x² + x + 1 = 0 has two real roots.", "Its discriminant is 1 − 4 = −3, which is negative.", "Its discriminant is 1 + 4 = 5, which is positive."),
               ("2x² − 7x + 3 = 0 has two distinct real roots.", "2x² − 7x + 3 = 0 has no real roots.", "Its discriminant 49 − 24 = 25 is positive.", "Its discriminant 49 − 24 = 25 is negative."),
               ("x² − 5x + 6 = 0 has roots 2 and 3.", "x² − 5x + 6 = 0 has roots −2 and −3.", "x² − 5x + 6 = (x − 2)(x − 3).", "x² − 5x + 6 = (x + 2)(x + 3)."),
               ("(x − 1)² = x² + 3 is not a quadratic equation.", "(x − 1)² = x² + 3 is a quadratic equation.", "The x² terms cancel, leaving the linear equation −2x − 2 = 0.", "The equation keeps the x² term after simplifying."),
               ("kx² + 4x + 1 = 0 has equal roots when k = 4.", "kx² + 4x + 1 = 0 has equal roots when k = 2.", "Equal roots need b² − 4ac = 0: 16 − 4k = 0.", "Equal roots need b² + 4ac = 0."),
               ("The roots of x² = 49 are 7 and −7.", "The only root of x² = 49 is 7.", "Both 7² and (−7)² equal 49.", "A square cannot equal a negative number squared."),
               ("A quadratic equation has at most two roots.", "A quadratic equation can have three roots.", "The degree of a quadratic equation is 2.", "The degree of a quadratic equation is 3.")],
        "TF": [("The quadratic formula is x = (−b ± √(b² − 4ac)) / 2a.", "The quadratic formula is x = (b ± √(b² − 4ac)) / 2a."),
               ("If the discriminant is negative, there are no real roots.", "If the discriminant is negative, the roots are equal."),
               ("The standard form of a quadratic equation is ax² + bx + c = 0 with a ≠ 0.", "The standard form of a quadratic equation is ax² + bx + c = 0 with a = 0.")],
    },
    "arithmetic-progressions": {
        "AR": [("3, 7, 11, 15, … is an AP.", "3, 7, 11, 15, … is not an AP.", "The difference between consecutive terms is always 4.", "The ratio between consecutive terms is always 4."),
               ("1, 4, 9, 16, … is not an AP.", "1, 4, 9, 16, … is an AP.", "The differences 3, 5, 7 are not equal.", "The differences 3, 3, 3 are equal."),
               ("The 10th term of 2, 5, 8, … is 29.", "The 10th term of 2, 5, 8, … is 32.", "aₙ = a + (n − 1)d = 2 + 9 × 3.", "aₙ = a + nd = 2 + 10 × 3."),
               ("The sum of the first 10 natural numbers is 55.", "The sum of the first 10 natural numbers is 50.", "Sₙ = n(n + 1)/2 for the first n natural numbers.", "Sₙ = n(n − 1)/2 for the first n natural numbers."),
               ("The common difference of 10, 7, 4, 1, … is −3.", "The common difference of 10, 7, 4, 1, … is 3.", "d = a₂ − a₁ = 7 − 10.", "d = a₁ − a₂ = 10 − 7."),
               ("If a, b, c are in AP, then 2b = a + c.", "If a, b, c are in AP, then b² = ac.", "b − a = c − b, because the common difference is the same.", "b/a = c/b, because the common ratio is the same."),
               ("The sum of the first n odd numbers is n².", "The sum of the first n odd numbers is 2n.", "Sₙ = (n/2)[2 × 1 + (n − 1) × 2] = n².", "Sₙ = n × 2 for the odd numbers."),
               ("A constant sequence 5, 5, 5, … is an AP.", "A constant sequence 5, 5, 5, … is not an AP.", "Its common difference is 0.", "An AP must have a non-zero common difference.")],
        "TF": [("aₙ = a + (n − 1)d gives the nth term of an AP.", "aₙ = a + nd gives the nth term of an AP."),
               ("Sₙ = (n/2)(a + l), where l is the last term.", "Sₙ = n(a + l), where l is the last term."),
               ("In an AP the common difference can be negative.", "In an AP the common difference must be positive.")],
    },
    "triangles": {
        "AR": [("A line drawn parallel to one side of a triangle divides the other two sides in the same ratio.", "A line parallel to one side of a triangle bisects the other two sides only.",
                "This is the Basic Proportionality Theorem (Thales).", "This is the Pythagoras theorem."),
               ("All equilateral triangles are similar.", "All isosceles triangles are similar.", "In every equilateral triangle each angle is 60°, so the AAA criterion holds.", "Every equilateral triangle has the same side length."),
               ("If two triangles have their angles equal, they are similar.", "If two triangles have their angles equal, they are congruent.", "AAA similarity: equal corresponding angles make corresponding sides proportional.", "Equal angles make the corresponding sides equal."),
               ("All circles are similar.", "Only circles of equal radius are similar.", "Any two circles have the same shape.", "Any two circles have the same size."),
               ("Two congruent figures are always similar.", "Two similar figures are always congruent.", "Congruent figures have the same shape and the same size.", "Similar figures always have the same size."),
               ("If DE ∥ BC in △ABC with AD/DB = 2/3 and AE = 4 cm, then EC = 6 cm.", "If DE ∥ BC with AD/DB = 2/3 and AE = 4 cm, then EC = 8/3 cm.",
                "By the Basic Proportionality Theorem AD/DB = AE/EC.", "By the Basic Proportionality Theorem AD/DB = EC/AE."),
               ("A square and a rhombus are not always similar.", "A square and a rhombus are always similar.", "Their sides are proportional, but their angles need not be equal.", "A rhombus always has four right angles."),
               ("Two triangles with sides 3, 4, 5 and 6, 8, 10 are similar.", "Two triangles with sides 3, 4, 5 and 6, 8, 11 are similar.", "The corresponding sides are in the same ratio 1 : 2 (SSS similarity).", "Two triangles are similar if one side of each is equal.")],
        "TF": [("Similar triangles have corresponding angles equal.", "Similar triangles have corresponding sides equal."),
               ("SAS similarity needs one pair of equal angles and the sides including them in proportion.", "SAS similarity needs two pairs of equal sides."),
               ("Two polygons with the same number of sides are similar if their angles are equal and sides are proportional.", "Two polygons with the same number of sides are always similar.")],
    },
    "coordinate-geometry": {
        "AR": [("The distance of P(3, 4) from the origin is 5 units.", "The distance of P(3, 4) from the origin is 7 units.", "The distance of (x, y) from the origin is √(x² + y²).", "The distance of (x, y) from the origin is x + y."),
               ("The midpoint of (2, 4) and (6, 8) is (4, 6).", "The midpoint of (2, 4) and (6, 8) is (8, 12).", "Midpoint = ((x₁ + x₂)/2, (y₁ + y₂)/2).", "Midpoint = (x₁ + x₂, y₁ + y₂)."),
               ("The point (0, −5) lies on the y-axis.", "The point (0, −5) lies on the x-axis.", "Every point on the y-axis has x-coordinate 0.", "Every point on the y-axis has y-coordinate 0."),
               ("The points (1, 1), (2, 2) and (3, 3) are collinear.", "The points (1, 1), (2, 2) and (3, 3) form a triangle.", "All three points lie on the line y = x.", "The three points are not on one straight line."),
               ("The point dividing (0, 0) and (6, 9) in the ratio 1 : 2 is (2, 3).", "The point dividing (0, 0) and (6, 9) in the ratio 1 : 2 is (3, 4.5).",
                "Section formula: ((m x₂ + n x₁)/(m + n), (m y₂ + n y₁)/(m + n)).", "Section formula: ((x₁ + x₂)/2, (y₁ + y₂)/2) for every ratio."),
               ("The distance between (1, 2) and (4, 6) is 5 units.", "The distance between (1, 2) and (4, 6) is 7 units.", "√((4 − 1)² + (6 − 2)²) = √25.", "The distance is (4 − 1) + (6 − 2)."),
               ("The x-axis divides the join of (2, −3) and (5, 6) in the ratio 1 : 2.", "The x-axis divides the join of (2, −3) and (5, 6) in the ratio 2 : 1.",
                "On the x-axis y = 0: (6k − 3)/(k + 1) = 0 gives k = 1/2.", "On the x-axis x = 0.")],
        "TF": [("The point (−3, 2) lies in the second quadrant.", "The point (−3, 2) lies in the fourth quadrant."),
               ("The abscissa of (4, −7) is 4.", "The abscissa of (4, −7) is −7."),
               ("A point equidistant from A and B lies on the perpendicular bisector of AB.", "A point equidistant from A and B lies on AB extended.")],
    },
    "introduction-to-trigonometry": {
        "AR": [("sin 60° cos 30° + cos 60° sin 30° = 1.", "sin 60° cos 30° + cos 60° sin 30° = 0.", "The expression equals 3/4 + 1/4.", "The expression equals 3/4 − 1/4."),
               ("sin²A + cos²A = 1 for every acute angle A.", "sin²A + cos²A = 2 for every acute angle A.", "In a right triangle, (opposite)² + (adjacent)² = (hypotenuse)².", "In a right triangle, opposite + adjacent = hypotenuse."),
               ("The value of sin A can never exceed 1 for an acute angle.", "The value of sin A can be 2 for some acute angle.", "The hypotenuse is the longest side of a right triangle.", "The opposite side can be longer than the hypotenuse."),
               ("tan 45° = 1.", "tan 45° = √3.", "In a right isosceles triangle the opposite and adjacent sides are equal.", "In a right isosceles triangle the hypotenuse equals each leg."),
               ("sec²A − tan²A = 1.", "sec²A + tan²A = 1.", "Dividing sin²A + cos²A = 1 by cos²A gives tan²A + 1 = sec²A.", "Dividing sin²A + cos²A = 1 by sin²A gives tan²A + 1 = sec²A."),
               ("sin 30° = cos 60°.", "sin 30° = cos 30°.", "sin (90° − A) = cos A.", "sin (90° − A) = sin A."),
               ("cot A is not defined when A = 0°.", "cot A is not defined when A = 90°.", "cot A = cos A / sin A and sin 0° = 0.", "cot A = sin A / cos A and cos 90° = 0."),
               ("If tan A = 3/4, then sin A = 3/5.", "If tan A = 3/4, then sin A = 4/5.", "The sides are 3 and 4, so the hypotenuse is 5.", "The sides are 3 and 4, so the hypotenuse is 7.")],
        "TF": [("cos A decreases as A increases from 0° to 90°.", "cos A increases as A increases from 0° to 90°."),
               ("tan 90° is not defined.", "tan 90° = 1."),
               ("cosec A = 1 / sin A.", "cosec A = 1 / cos A.")],
        "OWN": [(1.5, ratio_q), (2.0, std_expr), (0.6, complement), (0.8, find_angle)],
    },
    "some-applications-of-trigonometry": {
        "AR": [("The angle of elevation of the top of a tower increases as you walk towards it.", "The angle of elevation of the top of a tower decreases as you walk towards it.",
                "tan θ = height / distance, and the distance gets smaller.", "tan θ = distance / height, and the distance gets smaller."),
               ("The angle of depression of a boat from a cliff equals its angle of elevation from the boat.", "The angle of depression from a cliff is always 90° minus the angle of elevation.",
                "The two angles are alternate angles between parallel horizontal lines.", "The two angles are complementary because they form a right angle."),
               ("If a 10 m pole casts a 10 m shadow, the Sun’s altitude is 45°.", "If a 10 m pole casts a 10 m shadow, the Sun’s altitude is 60°.", "tan θ = 10/10 = 1 gives θ = 45°.", "tan θ = 10/10 = √3 gives θ = 60°."),
               ("When the Sun’s altitude decreases, a pole’s shadow becomes longer.", "When the Sun’s altitude decreases, a pole’s shadow becomes shorter.", "Shadow = height / tan θ, and tan θ decreases.", "Shadow = height × tan θ."),
               ("A ladder that makes 60° with the ground reaches higher up a wall than the same ladder at 30°.", "A ladder at 30° with the ground reaches higher than the same ladder at 60°.",
                "Height = length × sin θ, and sin 60° > sin 30°.", "Height = length × cos θ, and cos 30° > cos 60°."),
               ("The line of sight to an object above the eye makes an angle of elevation.", "The line of sight to an object above the eye makes an angle of depression.",
                "The angle of elevation is measured upward from the horizontal.", "The angle of elevation is measured downward from the horizontal.")],
        "TF": [("The angle of depression is measured below the horizontal line through the eye.", "The angle of depression is measured above the horizontal line."),
               ("In heights and distances, tan θ links height and horizontal distance.", "In heights and distances, sin θ links height and horizontal distance."),
               ("If the height of a tower is doubled and the distance stays the same, the angle of elevation increases.", "If the height of a tower is doubled, the angle of elevation is doubled.")],
        "OWN": [(3.0, height), (1.2, kite)],
    },
    "circles": {
        "AR": [("The tangent at any point of a circle is perpendicular to the radius through that point.", "The tangent at any point of a circle makes 45° with the radius.",
                "The radius is the shortest distance from the centre to the tangent line.", "The radius is the longest distance from the centre to the tangent line."),
               ("The two tangents drawn from an external point to a circle are equal in length.", "The two tangents drawn from an external point to a circle are always unequal.",
                "The two right triangles formed with the centre are congruent (RHS).", "The two triangles formed with the centre are equilateral."),
               ("A circle can have infinitely many tangents.", "A circle can have only two tangents.", "There is exactly one tangent at each point of the circle.", "Only the end points of a diameter have tangents."),
               ("No tangent can be drawn to a circle from a point inside it.", "Two tangents can be drawn to a circle from a point inside it.", "Every line through an inside point cuts the circle at two points.", "Every line through an inside point touches the circle once."),
               ("Tangents at the ends of a diameter are parallel.", "Tangents at the ends of a diameter meet at the centre.", "Both tangents are perpendicular to the same diameter.", "Both tangents pass through the centre."),
               ("If ∠AOB = 110° for tangents PA, PB from P, then ∠APB = 70°.", "If ∠AOB = 110° for tangents PA, PB from P, then ∠APB = 110°.",
                "In quadrilateral OAPB the angles at A and B are 90°, so ∠APB = 180° − ∠AOB.", "∠APB = ∠AOB because they are vertically opposite."),
               ("A secant meets a circle in two points.", "A secant meets a circle in exactly one point.", "A secant is a line that cuts the circle.", "A secant is a line that touches the circle."),
               ("In a quadrilateral circumscribing a circle, AB + CD = AD + BC.", "In a quadrilateral circumscribing a circle, AB + BC = CD + DA always.", "Tangents from each vertex to the circle are equal.", "All sides of such a quadrilateral are equal.")],
        "TF": [("The point where a tangent touches a circle is the point of contact.", "The point where a tangent touches a circle is the centre."),
               ("The centre lies on the bisector of the angle between two tangents from an external point.", "The centre lies outside the angle between two tangents from an external point."),
               ("A circle can have two parallel tangents at most.", "A circle can have three tangents parallel to a given line.")],
        "OWN": [(2.5, tangent)],
    },
    "areas-related-to-circles": {
        "AR": [("The area of a sector of angle θ is (θ/360) × πr².", "The area of a sector of angle θ is (θ/180) × πr².", "A sector is θ/360 of the whole circle.", "A sector is θ/180 of the whole circle."),
               ("A quadrant of a circle of radius 14 cm has area 154 cm².", "A quadrant of a circle of radius 14 cm has area 616 cm².", "A quadrant is one-fourth of the circle: (1/4) × (22/7) × 14².", "A quadrant is the whole circle."),
               ("The minute hand turns through 6° every minute.", "The minute hand turns through 30° every minute.", "It turns 360° in 60 minutes.", "It turns 360° in 12 minutes."),
               ("Area of a segment = area of sector − area of triangle.", "Area of a segment = area of sector + area of triangle.", "The segment is the sector without the triangle formed with the centre.", "The segment includes the triangle formed with the centre."),
               ("The length of an arc of angle 60° in a circle of radius 21 cm is 22 cm.", "The length of an arc of angle 60° in a circle of radius 21 cm is 231 cm.",
                "Arc = (60/360) × 2 × (22/7) × 21.", "Arc = (60/360) × (22/7) × 21²."),
               ("If the radius of a circle is doubled, its area becomes four times.", "If the radius of a circle is doubled, its area becomes two times.", "Area is proportional to the square of the radius.", "Area is proportional to the radius."),
               ("Major sector area + minor sector area = area of the circle.", "Major sector area = minor sector area for every chord.", "The two sectors together make the whole circle.", "The two sectors always have equal angles.")],
        "TF": [("A semicircle is a sector with angle 180°.", "A semicircle is a sector with angle 90°."),
               ("The perimeter of a sector = 2r + arc length.", "The perimeter of a sector = r + arc length."),
               ("The distance covered by a wheel in one revolution equals its circumference.", "The distance covered by a wheel in one revolution equals its area.")],
        "OWN": [(3.0, sector), (1.0, clock), (1.0, segment), (0.7, ring), (0.7, wheel), (0.8, square_quadrants)],
    },
    "surface-areas-and-volumes": {
        "AR": [("The total surface area of a hemisphere is 3πr².", "The total surface area of a hemisphere is 2πr².", "It is the curved surface 2πr² plus the flat circular base πr².", "It is only the curved surface 2πr²."),
               ("The volume of a cone is one-third of the volume of a cylinder with the same base and height.", "The volume of a cone equals the volume of a cylinder with the same base and height.",
                "V(cone) = (1/3)πr²h and V(cylinder) = πr²h.", "V(cone) = πr²h."),
               ("When a solid is melted and recast, its volume does not change.", "When a solid is melted and recast, its surface area does not change.", "The amount of material stays the same.", "The shape stays the same."),
               ("Two hemispheres joined face to face make a sphere of volume (4/3)πr³.", "Two hemispheres joined face to face have volume (2/3)πr³.", "Each hemisphere has volume (2/3)πr³.", "Each hemisphere has volume (1/3)πr³."),
               ("Joining two cubes of side 5 cm end to end gives a cuboid of surface area 250 cm².", "Joining two cubes of side 5 cm gives a cuboid of surface area 300 cm².",
                "Two faces are hidden where the cubes meet, so the area is 10 × 25 cm².", "All 12 faces of the two cubes remain on the outside."),
               ("The slant height of a cone with r = 6 cm and h = 8 cm is 10 cm.", "The slant height of a cone with r = 6 cm and h = 8 cm is 14 cm.", "l = √(r² + h²) = √100.", "l = r + h.")],
        "TF": [("The curved surface area of a cylinder is 2πrh.", "The curved surface area of a cylinder is πr²h."),
               ("The volume of a sphere is (4/3)πr³.", "The volume of a sphere is 4πr²."),
               ("The curved surface area of a cone is πrl.", "The curved surface area of a cone is πrh.")],
        "OWN": [(4.0, combo), (1.0, cone_pairs)],
    },
    "statistics": {
        "AR": [("The mode of 2, 3, 3, 5, 7 is 3.", "The mode of 2, 3, 3, 5, 7 is 5.", "The mode is the value that occurs most often.", "The mode is the middle value."),
               ("The median of 3, 5, 9, 12, 15 is 9.", "The median of 3, 5, 9, 12, 15 is 8.8.", "The median is the middle value of the ordered data.", "The median is the average of all values."),
               ("3 Median = Mode + 2 Mean is an empirical relationship.", "Mode = 3 Mean + 2 Median exactly.", "For moderately skewed data, Mode ≈ 3 Median − 2 Mean.", "For all data, Mode = Mean."),
               ("The class mark of 10–20 is 15.", "The class mark of 10–20 is 10.", "Class mark = (lower limit + upper limit)/2.", "Class mark = upper limit − lower limit."),
               ("The modal class is the class with the highest frequency.", "The modal class is the class with the lowest frequency.", "The mode lies where the data are most crowded.", "The mode lies where the data are fewest."),
               ("The step-deviation method gives the same mean as the direct method.", "The step-deviation method gives a smaller mean than the direct method.", "It only changes the working numbers, not the data.", "It changes the data values.")],
        "TF": [("Mean = Σfᵢxᵢ / Σfᵢ.", "Mean = Σfᵢ / Σxᵢ."),
               ("The median class contains the (n/2)th observation.", "The median class is always the first class."),
               ("The cumulative frequency of a class is the sum of frequencies up to that class.", "The cumulative frequency of a class is its own frequency only.")],
    },
    "probability": {
        "AR": [("The probability of an impossible event is 0.", "The probability of an impossible event is 1.", "No outcome is favourable to an impossible event.", "Every outcome is favourable to an impossible event."),
               ("P(E) + P(not E) = 1.", "P(E) + P(not E) = 0.", "An event and its complement together cover all outcomes.", "An event and its complement have no outcome."),
               ("The probability of getting a 7 on an ordinary die is 0.", "The probability of getting a 7 on an ordinary die is 1/7.", "The faces of a die are 1 to 6.", "A die has 7 faces."),
               ("The probability of an event cannot be 1.5.", "The probability of an event can be 1.5.", "0 ≤ P(E) ≤ 1 for every event.", "P(E) can be any positive number."),
               ("When a coin is tossed, getting a head and a tail are equally likely.", "When a coin is tossed, a head is twice as likely as a tail.", "A fair coin has two equally likely outcomes.", "A coin has three outcomes."),
               ("The probability of drawing a red card from a deck of 52 is 1/2.", "The probability of drawing a red card from a deck of 52 is 1/4.", "There are 26 red cards in 52.", "There are 13 red cards in 52.")],
        "TF": [("The probability of a sure event is 1.", "The probability of a sure event is 0."),
               ("An elementary event has only one outcome.", "An elementary event has two outcomes."),
               ("The sum of the probabilities of all elementary events is 1.", "The sum of the probabilities of all elementary events is 0.")],
        "OWN": [(3.0, prob)],
    },
}
