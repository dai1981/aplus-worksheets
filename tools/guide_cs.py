# -*- coding: utf-8 -*-
"""
Code and pictures for the computer science guides (used by guide.py):
  ```py            Python; ```py n = with line numbers; also ```java ```csp ```sql ```html ```text ```blocks
  print(2 ** 3)
  ---              (optional) what the program shows; checked by  python3 tools/guide_cs.py verify
  8                (```py keep: files stay for the next keep program; ```py norun: not checked)
                   (lines "# input: 5" at the top are typed in by the user and stay visible)
  ```
  ```blocks        Scratch-like blocks; indent 2 spaces inside repeat / forever / if / else
  !robot 5 4 1,4,U R R U U goal=3,2 wall=2,3 | c      grid 5 x 4, start column,row,direction; arrows U D L R, or F2 (forward 2) TL TR
  !bits 01011010 | c          place values 128..1 above the bits, the sum below
  !cells 5 8* 2 9 | c         list with index; * green, ! orange, ~ gray; " / " = next row, "Pass_1:" = label of a row, "noidx" = no index row
  !pixel 0110 1001 RRGG | c   grid of squares (0 white, 1 black, letters = colors)
  !chart Start ; /Input_age ; ?age_≥_13 => Say_yes => Say_no ; loop i_<_4 => Print_i ; End | c      flowchart
  !tree Can_it_fly?(Bird,Can_it_swim?(Fish,Cat)) yn | c       tree; yn = Yes (left) and No (right) on the branches
  !net A=60,40 B=180,40,Server A-B A-B:5 A>B 360x160 | c      points joined by lines (:text on the line, > arrow, ~ dashed)
  !gate AND OR NOT | c        gate symbols with their truth tables
"""
import html, math, re, sys, unicodedata
import guide_sci as S

INK = "#2b2b2b"
KW = {"py": "and as assert break class continue def del elif else except False finally for from global if import in is lambda None not or pass raise return self True try while with".split(),
      "java": "abstract boolean break case catch char class continue default do double else extends false final for if implements import int interface long new null private protected public return static String super switch this throw throws true try void while".split(),
      "csp": "IF ELSE REPEAT TIMES UNTIL FOR EACH IN PROCEDURE RETURN AND OR NOT MOD DISPLAY INPUT RANDOM INSERT APPEND REMOVE LENGTH".split(),
      "sql": "SELECT FROM WHERE AND OR NOT ORDER BY ASC DESC INSERT INTO VALUES UPDATE SET DELETE JOIN INNER ON GROUP COUNT SUM AVG MIN MAX LIKE CREATE TABLE PRIMARY KEY FOREIGN REFERENCES INTEGER TEXT REAL DISTINCT HAVING".split()}


def color(line, lang):
    e = lambda s: html.escape(s, quote=False).replace("'", "&#39;").replace('"', "&quot;")
    if lang == "html":
        return "".join("<span class='ck'>%s</span>" % e(z) if z.startswith("<") else e(z) for z in re.split(r"(<[^<>]*>)", line) if z)
    if lang not in KW:
        return e(line)
    com = {"py": r"#.*", "java": r"//.*", "csp": r"//.*", "sql": r"--.*"}[lang]
    out = []
    for z in re.split(r"""(%s|f?"(?:[^"\\]|\\.)*"|f?'(?:[^'\\]|\\.)*'|[A-Za-z_]\w*)""" % com, line):
        if not z: continue
        c = "cc" if re.match(com, z) else "cs" if re.match(r"""f?["']""", z) else "ck" if z in KW[lang] else ""
        out.append("<span class='%s'>%s</span>" % (c, e(z)) if c else e(z))
    return "".join(out)


def fence(head, lines, fig):
    p = head.split(); lang = p[0] if p else "text"; num = "n" in p[1:]
    if lang == "blocks":
        cap = ""
        if lines and lines[-1].startswith("| "): cap = lines.pop()[2:]
        return blocks(lines, cap, fig)
    k = lines.index("---") if "---" in lines else len(lines); code, res = lines[:k], lines[k + 1:]
    sp = lambda h: re.sub(r"^ +", lambda m: "\u00a0" * len(m.group(0)), h)
    rows = [("<span class='cn'>%d</span>" % (i + 1) if num else "") + sp(re.sub(r"  +", lambda m: "\u00a0" * len(m.group(0)), color(x, lang))) for i, x in enumerate(code)]
    h = "<span class='code g-cd%s'>%s</span>" % (" has" if res else "", "<br>".join(rows))
    if res:
        h += "<span class='code g-out'><span class='ct'>Output</span>%s</span>" % "<br>".join(html.escape(x, quote=False).replace("'", "&#39;").replace(" ", "\u00a0") for x in res)
    return h


# ---------------------------------------------------------------- blocks
def kind(t):
    w = t.lower()
    if re.search("[가-힣]", t) :                                  # Korean blocks: the verb comes last
        for rx, c in ((r"때$|정의하기$|받았을 때", "#d99a00"), (r"반복하기$|면$|기다리기$|멈추기$", "#d9822b"), (r"움직이기$|돌기$|이동하기$|가기$|향하기$|튕기기$", "#3b7dd8"), (r"말하기$|보이기$|숨기기$|모양.*바꾸기$|출력하기$", "#7a5bc7"),
                      (r"재생하기$|소리 내기$|박수 치기$", "#b84fb0"), (r"정하기$|바꾸기$|추가하기$|더하기$|삭제하기$", "#d0651c"), (r"묻기$|묻고 기다리기$|입력받기$", "#2e8fb0")):
            if re.search(rx, w): return c
        return "#c2456b"
    for rx, c in ((r"tıklanınca$|basılınca$|başlayınca$|alınca$|^tanımla ", "#d99a00"), (r"tekrarla$|^eğer |^değilse|bekle$|durdur$", "#d9822b"), (r"adım git$|dön$|konumuna git$|yönüne dön$|sektir$|ilerle$|(^| )[xy] değerini", "#3b7dd8"), (r" söyle$|göster$|gizle$|kılığa geç$|dekor", "#7a5bc7"), (r"çal$|alkışla$", "#b84fb0"), (r" yap$|değiştir$|listesine ekle$|sil$", "#d0651c"), (r" sor$|sor ve", "#2e8fb0")):
        if re.search(rx, w): return c                              # Turkish blocks: the verb comes last
    if re.search("[ก-๛]", t):                                    # Thai blocks (the order matters: ถ้า … แล้ว before the others)
        for rx, c in ((r"เมื่อ|นิยาม", "#d99a00"), (r"ทำซ้ำ|ถ้า|มิฉะนั้น|รอ |หยุด|ตลอดไป", "#d9822b"), (r"เคลื่อนที่|หมุน|ไปที่|หันไป|เลื่อน|สะท้อน|เปลี่ยนค่า [xy] |กำหนด [xy] |เดินหน้า|เลี้ยว", "#3b7dd8"), (r"พูด|คิด |แสดง|ซ่อน|เปลี่ยนชุด|เปลี่ยนฉาก|ลบทั้งหมด", "#7a5bc7"),
                      (r"เล่นเสียง|เริ่มเสียง|เล่นโน้ต|ปรบมือ|ตีกลอง", "#b84fb0"), (r"ตั้งค่า|เปลี่ยนค่า|เพิ่ม |ลบ |แทรก", "#d0651c"), (r"ถาม|รับ", "#2e8fb0")):
            if re.match(rx, t): return c
        return "#c2456b"
    if re.match(r"(när (start|flagg|gröna|jag |mellanslag|tangent|figur)|definiera |upprepa|för alltid|om .+ så$|annars|vänta|stoppa|gå |vänd |sväng|peka |glid |sätt [xy] |ändra [xy] |studsa|hoppa |säg |tänk |visa|göm|byt |nästa klädsel|spela |klappa|stampa|sätt |ändra |lägg till|ta bort |fråga |skriv )", w):   # Swedish blocks
        for rx, c in ((r"när |definiera ", "#d99a00"), (r"upprepa|för alltid|om |annars|vänta|stoppa", "#d9822b"), (r"gå |vänd |sväng|peka |glid |sätt [xy] |ändra [xy] |studsa|hoppa ", "#3b7dd8"), (r"säg |tänk |visa|göm|byt |nästa|skriv ", "#7a5bc7"), (r"spela |klappa|stampa", "#b84fb0"), (r"sätt |ändra |lägg till|ta bort ", "#d0651c"), (r"fråga ", "#2e8fb0")):
            if re.match(rx, w): return c
    if re.search("[ąćęłńśźż]", w) or re.match(r"(zawsze|powtórz|zaczekaj|czekaj|w przeciwnym|zatrzymaj|pokaż|ukryj|idź|leć|w prawo|w lewo|powiedz|zagraj|zapytaj|ustaw|zapisz)", w):   # Polish blocks
        for rx, c in ((r"kiedy |definiuj ", "#d99a00"), (r"powtórz|powtarzaj|zawsze|jeżeli|w przeciwnym|zaczekaj|czekaj|zatrzymaj", "#d9822b"), (r"przesuń|obróć|idź|leć|ustaw kierunek|naprzód|w prawo|w lewo|zmień [xy] |ustaw [xy] |jeżeli na brzegu", "#3b7dd8"), (r"powiedz|pomyśl|pokaż|ukryj|zmień kostium|następny kostium|zmień tło", "#7a5bc7"), (r"zagraj|klaśnij|tupnij|podskocz", "#b84fb0"), (r"ustaw|zmień|dodaj|usuń|wstaw", "#d0651c"), (r"zapytaj|podaj", "#2e8fb0")):
            if re.match(rx, w): return c
    for rx, c in ((r"when |define |wenn |definiere |quand |définir |cuando |definir |al empezar|quando |saat |khi |định nghĩa ", "#d99a00"), (r"repeat|forever|if |else|wait|stop|create|wiederhole|falls |sonst|warte|fortlaufend|répéter|si |sinon|attendre|stop|tant que|repetir|por siempre|si no|esperar|detener|mientras|repita|sempre|se |senão|espere|pare|enquanto|ulangi|jika |tunggu|berhenti|lặp |nếu |đợi|dừng", "#d9822b"), (r"mover|avanzar|girar|ir a|deslizar|apuntar|mova|avance|gire|ande|vire|pule|vá para|move|turn|go to|glide|point|change x|change y|set x|set y|forward|bounce|gehe|drehe|gleite|setze [xy]\b|ändere [xy]\b|avancer|reculer|tourner|aller|glisser|mettre [xy]\b|ajouter .* à [xy]\b|s’orienter|maju|mundur|putar|belok|di chuyển|xoay |quay |đi |lướt |bật lại|đặt [xy]\b|thay đổi [xy]\b", "#3b7dd8"),
                  (r"say|think|show|hide|switch|next cost|next back|print|sage|zeige|dire|penser|montrer|cacher|afficher|decir|pensar|mostrar|esconder|escribir|diga|pense|mostre|esconda|escreva|katakan|tampilkan|sembunyikan|nói |nghĩ |hiện|ẩn|trang phục", "#7a5bc7"), (r"play|start sound|jouer|tocar|toque|phát âm|phát nhạc|bật âm", "#b84fb0"), (r"set |change |add |delete |replace|insert|setze |ändere |mettre |ajouter |dar a |sumar a|cambiar |añadir |poner |mude |some |adicione |defina |supprimer |atur |ubah |tambah |đặt |thay đổi |thêm |xoá ", "#d0651c"), (r"ask|frage|demander|tanyakan|hỏi ", "#2e8fb0")):
        if re.match(rx, w): return c
    return "#c2456b"


def blocks(lines, cap, fig):
    H, G = 30, 12; items = []
    for x in lines:
        if x.strip(): items.append(((len(x) - len(x.lstrip())) // 2, x.strip()))
    s, y, wmax, stack = [], 6, 0, []   # stack of open C blocks: depth, y of top, color, width
    W = lambda t: 26 + sum(13.6 if "가" <= z <= "힣" else 7.6 if not z.isspace() else 4.6 for z in t) if re.search("[가-힣]", t) else 26 + 8.2 * sum(1 for z in t if unicodedata.category(z) != "Mn") if re.search("[ก-๛]", t) else 26 + 7.6 * len(t)
    def close(d):
        nonlocal y
        while stack and stack[-1][0] >= d:
            dd, y0, c, w = stack.pop(); x = 8 + dd * 16
            s.insert(0, "<path d='M%d %.1fV%.1f' stroke='%s' stroke-width='14'/>" % (x + 7, y0 + 10, y + 8, c))
            s.append("<rect x='%d' y='%.1f' width='%.1f' height='13' rx='5' fill='%s'/>" % (x, y, w, c)); y += 15
    for d, t in items:
        c = kind(t); is_else = t.startswith(("else", "sonst", "sinon", "si no", "senão", "아니면", "jika tidak", "nếu không", "มิฉะนั้น", "değilse", "w przeciwnym", "annars"))
        if is_else:
            while stack and stack[-1][0] > d: close(stack[-1][0])
        else: close(d)
        x, w = 8 + d * 16, W(t); wmax = max(wmax, x + w); hat = t.lower().startswith(("when ", "define ", "wenn ", "definiere ", "quand ", "définir ", "cuando ", "definir ", "quando ", "defina ", "saat ", "khi ", "định nghĩa ", "เมื่อ", "นิยาม", "kiedy ", "definiuj ", "när ", "definiera ")) or bool(re.search("[가-힣] 때$|때$|(tıklanınca|basılınca|başlayınca|alınca)$|^tanımla ", t))
        if hat: s.append("<path d='M%d %.1fq34 -16 70 0z' fill='%s'/>" % (x, y + 9, c)); y += 4
        s.append("<rect x='%d' y='%.1f' width='%.1f' height='%d' rx='6' fill='%s' stroke='#fff' stroke-width='1.2'/>" % (x, y, w, H, c))
        s.append("<text x='%d' y='%.1f' font-size='14' font-weight='700' fill='#fff'>%s</text>" % (x + 13, y + 20, S.esc(t)))
        if not is_else and re.match(r"(repeat|forever|if |wiederhole|falls |fortlaufend|répéter|si |tant que|repetir|por siempre|mientras|repita|sempre|se |enquanto|ulangi|jika |lặp |nếu (?!không)|ทำซ้ำ|ถ้า|ตลอดไป|eğer |powtórz|powtarzaj|zawsze$|jeżeli (?!na brzegu)|upprepa|för alltid|om .+ så$)|.*(반복하기|면|tekrarla)$", t.lower()): stack.append((d, y, c, w))
        y += H
    close(0)
    return fig("".join(s), max(wmax + 8, 150), y + 6, "program: " + "; ".join(t for d, t in items), cap)


# ---------------------------------------------------------------- pictures
DIR = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def robot(a, cap, fig):
    W, H = int(a[0]), int(a[1]); x, y, d = a[2].split(","); x, y = int(x), int(y); C = 40; s = ""; opt = {}
    cmds = []
    for t in a[3:]:
        if "=" in t: k, v = t.split("=", 1); opt.setdefault(k, []).extend(tuple(map(int, p.split(","))) for p in v.split(";"))
        else: cmds.append(t)
    for i in range(W):
        for j in range(H):
            wall = (i + 1, j + 1) in opt.get("wall", [])
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#9aa5b1' stroke-width='1.3'/>" % (6 + C * i, 6 + C * j, C, C, "#6b7480" if wall else "#f6faf7" if (i + j) % 2 else "#fff")
    P = [(x, y)]; D = d; order = "URDL"
    for t in cmds:
        if t == "TR": D = order[(order.index(D) + 1) % 4]
        elif t == "TL": D = order[(order.index(D) - 1) % 4]
        elif t[0] in "FB":
            for _ in range(int(t[1:] or 1)):
                k = 1 if t[0] == "F" else -1; P.append((P[-1][0] + k * DIR[D][0], P[-1][1] + k * DIR[D][1]))
        else: P.append((P[-1][0] + DIR[t][0], P[-1][1] + DIR[t][1])); D = t
    c = lambda p: (6 + C * (p[0] - .5), 6 + C * (p[1] - .5))
    for gx, gy in opt.get("goal", []):
        cx, cy = c((gx, gy)); s += "<path d='M%sZ' fill='#f6c431' stroke='#a8741a' stroke-width='1.3'/>" % "L".join("%.1f %.1f" % (cx + r * math.sin(k * math.pi / 5), cy - r * math.cos(k * math.pi / 5)) for k in range(10) for r in [15 if k % 2 == 0 else 6.5])
    if len(P) > 1:
        q = [c(p) for p in P]; ux, uy = q[-1][0] - q[-2][0], q[-1][1] - q[-2][1]; L = math.hypot(ux, uy); goal = P[-1] in opt.get("goal", [])
        e = (q[-1][0] - ux / L * (12 if goal else 2), q[-1][1] - uy / L * (12 if goal else 2))
        s += "<path d='M%s' fill='none' stroke='#d98a1f' stroke-width='4' stroke-linejoin='round'/>" % "L".join("%.1f %.1f" % p for p in q[:-1]) if len(q) > 2 else ""
        s += S.arrow(q[-2][0], q[-2][1], e[0], e[1], "#d98a1f", 4)
        s += "".join("<circle cx='%.1f' cy='%.1f' r='3.4' fill='#d98a1f'/>" % p for p in q[1:-1])
    cx, cy = c((x, y)); vx, vy = DIR[d]
    s += "<circle cx='%.1f' cy='%.1f' r='13' fill='#006633'/><path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='#fff'/>" % (cx, cy, cx + 9 * vx, cy + 9 * vy, cx - 5 * vx - 6 * vy, cy - 5 * vy + 6 * vx, cx - 5 * vx + 6 * vy, cy - 5 * vy - 6 * vx)
    return fig(s, 12 + C * W, 12 + C * H, "robot on a grid, it stops at column %d, row %d" % P[-1], cap)


def bits(a, cap, fig):
    b = a[0]; n = len(b); C = 42 if n <= 8 else 336 // n; s = ""; V = [2 ** (n - 1 - i) for i in range(n)]
    for i, z in enumerate(b):
        x = 6 + C * i
        s += S.txt(x + C / 2, 18, str(V[i]), 13 if n <= 8 else 11, "#5f5a52") + "<rect x='%d' y='26' width='%d' height='38' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x, C, "#dcefe3" if z == "1" else "#fff", INK) + S.txt(x + C / 2, 52, z, 20 if n <= 8 else 15, "G" if z == "1" else "S")
    on = [v for v, z in zip(V, b) if z == "1"]
    s += S.txt(6 + C * n / 2, 86, (" + ".join(map(str, on)) + " = " if len(on) > 1 else "") + str(int(b, 2)), 15 if len(on) < 7 else 13)
    return fig(s, 12 + C * n, 96, "binary number %s = %d" % (b, int(b, 2)), cap)


def cells(a, cap, fig):
    idx = "noidx" not in a; a = [x for x in a if x != "noidx"]; rows = [r.split() for r in " ".join(a).split(" / ")]
    lab = [r.pop(0)[:-1].replace("_", " ") if r[0].endswith(":") else "" for r in rows]; n = max(map(len, rows)); clean = lambda t: t.rstrip("*!~").replace("_", " ")
    m = max(len(clean(t)) for r in rows for t in r); L = (10 + 8.4 * max(map(len, lab))) if any(lab) else 0; C = max(34, min(16 + 8.2 * m, (352 - L) / n)); fs = 16 if 10.2 * m + 6 <= C else max(11, (C - 6) / m / .6); s, y = "", 6
    for r, l in zip(rows, lab):
        if l: s += S.txt(4, y + 24, l, 13, INK, True, "start")
        for i, t in enumerate(r):
            f = {"*": "#bfe3cb", "!": "#fbd9a8", "~": "#e4e4e4"}.get(t[-1] if len(t) > 1 else "", "#fff")
            s += "<rect x='%.1f' y='%d' width='%.1f' height='36' fill='%s' stroke='%s' stroke-width='1.6'/>" % (L + 4 + C * i, y, C, f, INK) + S.txt(L + 4 + C * (i + .5), y + 24, clean(t) if len(t) > 1 else t.replace("_", " "), fs, "S" if t[-1] == "~" and len(t) > 1 else INK)
        y += 42
    if idx:
        for i in range(n): s += S.txt(L + 4 + C * (i + .5), y + 8, str(i), 13, "#5f5a52", False)
        y += 16
    return fig(s, L + 8 + C * n, y, "list: " + " / ".join(" ".join(clean(t) for t in r) for r in rows), cap)


def pixel(a, cap, fig):
    C = min(26, 340 // max(map(len, a))); s = ""
    for j, r in enumerate(a):
        for i, z in enumerate(r):
            s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s' stroke='#b9b9b9' stroke-width='1'/>" % (4 + C * i, 4 + C * j, C, C, {"0": "#fff", "1": "#222"}.get(z) or S.col(z))
        s += S.txt(12 + C * len(r), 4 + C * j + C * .7, r, 13, "#5f5a52", False, "start") if len(a[0]) * C < 220 else ""
    return fig(s, 8 + C * len(a[0]) + (20 + 8.5 * len(a[0]) if len(a[0]) * C < 220 else 0), 8 + C * len(a), "picture made of pixels: " + " ".join(a), cap)


def chart(a, cap, fig):
    it = [z.strip() for z in " ".join(a).split(" ; ")]; W, cx = 364, 108 if any(z.startswith("loop ") for z in it) else 182; s, y = "", 6; T = lambda t: t.replace("_", " ")
    def box(x, y, w, t, shape="r"):
        L = S.wrap(t, max(6, int((w - (34 if shape == "d" else 14)) / 7.6))); h = (16 * len(L) + 14) if shape != "d" else 18 * len(L) + 36
        X = x - w / 2
        if shape == "o": g = "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='%.1f' fill='#006633'/>" % (X, y, w, h, h / 2)
        elif shape == "p": g = "<path d='M%.1f %.1fh%.1fl-12 %.1fh%.1fZ' fill='#cfe8fb' stroke='#2f7fc1' stroke-width='2'/>" % (X + 12, y, w - 12, h, -(w - 12))
        elif shape == "d": g = "<path d='M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fZ' fill='#fbe3b5' stroke='#d98a1f' stroke-width='2'/>" % (x, y, X + w, y + h / 2, x, y + h, X, y + h / 2)
        else: g = "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='4' fill='#eaf4ec' stroke='#006633' stroke-width='2'/>" % (X, y, w, h)
        g += "".join(S.txt(x, y + h / 2 + 5 + 16 * (i - (len(L) - 1) / 2), l, 13, "W" if shape == "o" else INK) for i, l in enumerate(L))
        return g, h
    ln = lambda *p: "<path d='M%s' fill='none' stroke='%s' stroke-width='2'/>" % ("L".join("%.1f %.1f" % q for q in p), INK)
    ar = lambda x0, y0, x1, y1: S.arrow(x0, y0, x1, y1, INK, 2)
    for k, t in enumerate(it):
        if k: s += ar(cx, y, cx, y + 20); y += 20
        if t.startswith("?"):
            if cx != 182: raise ValueError("!chart: a loop and a ? do not fit in one chart")
            q, yes, no = [T(z.strip()) for z in t[1:].split("=>")]; g, h = box(cx, y, 170, q, "d"); s += g; m = y + h / 2
            g1, h1 = box(76, m + 40, 128, yes); g2, h2 = box(288, m + 40, 128, no) if no != "-" else ("", 0)
            s += ln((97, m), (76, m)) + ar(76, m, 76, m + 40) + g1 + S.txt(84, m - 8, "Yes", 13, "G") + ln((267, m), (288, m)) + S.txt(280, m - 8, "No", 13, "R")
            b = max(m + 40 + h1, m + 40 + h2, y + h) + 14; s += (ar(288, m, 288, m + 40) + g2 if g2 else "") + ln((76, m + 40 + h1), (76, b), (288, b), (288, m + 40 + h2 if g2 else m)); y = b
        elif t.startswith("loop "):
            q, body = [T(z.strip()) for z in t[5:].split("=>")]; g, h = box(cx, y, 172, q, "d"); m = y + h / 2; g1, h1 = box(299, m, 122, body); top = m - h1 / 2; g1, h1 = box(299, top, 122, body)
            s += g + ar(cx + 86, m, 238, m) + S.txt(cx + 90, m - 8, "Yes", 13, "G", True, "start") + g1 + ln((299, top), (299, y - 11), (cx + 12, y - 11)) + ar(cx + 14, y - 11, cx + 1, y - 11) + S.txt(cx + 10, y + h + 15, "No", 13, "R", True, "start"); y += max(h, h / 2 + h1 / 2) + 2
        else:
            sh = "p" if t[0] == "/" else "o" if t in ("Start", "End", "Stop", "Ende") else "r"; t = T(t.lstrip("/")); g, h = box(cx, y, 90 if sh == "o" else min(230, max(120, 30 + 7.8 * len(t))), t, sh); s += g; y += h
    return fig(s, W, y + 6, "flowchart: " + "; ".join(T(t).replace("=>", ", then") for t in it), cap)


def tree(a, cap, fig):
    yn = "yn" in a; src = "".join(x for x in a if x != "yn"); pos = 0
    def parse():
        nonlocal pos
        m = re.compile(r"[^(),]*").match(src, pos); pos = m.end(); ch = []
        if pos < len(src) and src[pos] == "(":
            pos += 1
            while True:
                ch.append(parse())
                pos += 1
                if src[pos - 1] == ")": break
        return [m.group(0), ch]
    root = parse(); N = []
    def lay(n, d):   # leaves side by side, parents above the middle of their children
        name, ch = n; kids = [lay(c, d + 1) for c in ch]
        if not kids: x = len([1 for z in N if z[3]]); N.append([name, x, d, True, []])
        else: N.append([name, (kids[0] + kids[-1]) / 2, d, False, kids])
        n.append(N[-1]); return N[-1][1]
    def order(n):   # binary search trees: every node has its own column
        name, ch = n[0], n[1]
        return (order(ch[0]) if ch else []) + [n] + sum((order(c) for c in ch[1:]), [])
    lay(root, 0); bst = not yn and all(re.fullmatch(r"[^\s가-힣]{0,3}|[가-힣]{0,2}", z[0]) for z in N)
    if bst:
        L = [n for n in order(root) if n[0]]
        for i, n in enumerate(L): n[2][1] = i
        k = len(L)
    else: k = sum(1 for z in N if z[3])
    D = max(z[2] for z in N); W = 364; C = (W - 8) / k if not bst else min(44, (W - 8) / k); W = C * k + 8; R = 58 + 16 * max(0, max(len(S.wrap(z[0], 14)) for z in N) - 2) if not bst else 50; s = back = ""
    X = lambda z: 4 + C * (z[1] + .5); Y = lambda z: 24 + R * z[2] + (6 if not bst else 0)
    def draw(n):
        nonlocal s, back
        z = n[2]; ch = [c for c in n[1] if c[0]]
        for i, c in enumerate(n[1]):
            if not c[0]: continue
            x0, y0, x1, y1 = X(z), Y(z), X(c[2]), Y(c[2]); back += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='2'/>" % (x0, y0, x1, y1, INK)
            if yn: mx = x0 + (x1 - x0) * .55; back += S.txt(mx + (-16 if i == 0 else 16), y0 + (y1 - y0) * .55 + 2, "Yes" if i == 0 else "No", 13, "G" if i == 0 else "R")
            draw(c)
        t = z[0]; hi = t.endswith("*"); t = t.rstrip("*")
        if bst: s += "<circle cx='%.1f' cy='%.1f' r='17' fill='%s' stroke='#006633' stroke-width='2'/>" % (X(z), Y(z), "#fbd9a8" if hi else "#eaf4ec") + S.txt(X(z), Y(z) + 5, t, 14)
        else:
            ko = 1.75 if re.search("[가-힣]", t) else 1; L = S.wrap(t, int(14 / ko) if n[1] else max(int(8 / ko), int(C / 8 / ko))); w = 16 + 7.6 * ko * max(map(len, L)); w = min(w, max(C - 3, 13.4 * max(map(len, L)) + 4)) if ko > 1 and not n[1] else w; h = 12 + 16 * len(L)
            s += "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='6' fill='%s' stroke='%s' stroke-width='2'/>" % (min(max(X(z) - w / 2, 2), W - w - 2), Y(z) - h / 2, w, h, "#fbe3b5" if n[1] else "#eaf4ec", "#d98a1f" if n[1] else "#006633")
            s += "".join(S.txt(min(max(X(z), 2 + w / 2), W - 2 - w / 2), Y(z) + 5 + 16 * (i - (len(L) - 1) / 2), l, 13) for i, l in enumerate(L))
    draw(root)
    return fig(back + s, W, 24 + R * D + 34, "tree: " + src.replace("_", " "), cap)


def net(a, cap, fig):
    P, E, W, H = {}, [], 364, 180
    for t in a:
        m = re.fullmatch(r"(\w+)=(-?[\d.]+),(-?[\d.]+)(?:,(.*))?", t)
        if m: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), m.group(4) if m.group(4) is not None else m.group(1))
        elif re.fullmatch(r"\d+x\d+", t): W, H = map(int, t.split("x"))
        else: E.append(re.fullmatch(r"(\w+)([-~>=])(\w+)(?::(.*))?", t).groups())
    s = top = ""
    def size(n):
        t = P[n][2].lstrip("@!"); L = S.wrap(t, 11); return L, (34 if len(t) <= 2 else 16 + 7.8 * max(map(len, L))), (34 if len(t) <= 2 else 14 + 16 * len(L))
    for u, k, v, t in E:
        x0, y0, x1, y1 = P[u][:2] + P[v][:2]; d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
        if k == ">":
            L, w, h = size(v); r = min(w / 2 / abs(ux) if abs(ux) > .01 else 1e9, h / 2 / abs(uy) if abs(uy) > .01 else 1e9) + 2
            s += S.arrow(x0, y0, x1 - ux * r, y1 - uy * r, "#d98a1f", 3)
        else: s += "<path d='M%.1f %.1fL%.1f %.1f' stroke='%s' stroke-width='%s'%s/>" % (x0, y0, x1, y1, "#d98a1f" if k == "=" else "#6b7480", 5 if k == "=" else 2.4, " stroke-dasharray='6 5'" if k == "~" else "")
        if t: mx, my = (x0 + x1) / 2, (y0 + y1) / 2; t = t.replace("_", " "); w = 8 + 7.6 * len(t); s += "<rect x='%.1f' y='%.1f' width='%.1f' height='18' rx='4' fill='#fff'/>" % (mx - w / 2, my - 9, w) + S.txt(mx, my + 5, t, 13, "#a8641a")
    for n, (x, y, t) in P.items():
        L, w, h = size(n); f = "#fbe3b5" if t[:1] == "@" else "#cfe8fb" if t[:1] == "!" else "#eaf4ec"
        top += ("<circle cx='%.1f' cy='%.1f' r='17' fill='%s' stroke='#006633' stroke-width='2'/>" % (x, y, f) if len(t.lstrip("@!")) <= 2 else "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='6' fill='%s' stroke='#006633' stroke-width='2'/>" % (x - w / 2, y - h / 2, w, h, f))
        top += "".join(S.txt(x, y + 5 + 16 * (i - (len(L) - 1) / 2), l.lstrip("@!"), 13 if len(t) > 2 else 15) for i, l in enumerate(L))
    return fig(s + top, W, H, "network: " + ", ".join("%s to %s%s" % (P[u][2].replace("_", " ").lstrip("@!"), P[v][2].replace("_", " ").lstrip("@!"), " (%s)" % t.replace("_", " ") if t else "") for u, k, v, t in E), cap)


def gate(a, cap, fig):
    F = {"AND": lambda p, q: p & q, "OR": lambda p, q: p | q, "XOR": lambda p, q: p ^ q, "NAND": lambda p, q: 1 - (p & q), "NOR": lambda p, q: 1 - (p | q), "NOT": lambda p, q: 1 - p}
    n = len(a); C = 364 / max(3, n); s = ""
    for k, g in enumerate(a):
        x = C * k + C / 2 - 26; y = 12; st = "fill='#eaf4ec' stroke='#006633' stroke-width='2.4'"; one = g == "NOT"
        s += "".join("<path d='M%.1f %dh18' stroke='%s' stroke-width='2.4'/>" % (x - 18 + (4 if g in ("OR", "NOR", "XOR") else 0), y + q, INK) for q in ((20,) if one else (11, 29)))
        base = {"AND": "AND", "NAND": "AND", "OR": "OR", "NOR": "OR", "XOR": "OR", "NOT": "NOT"}[g]
        s += "<path d='%s' %s/>" % ({"AND": "M%.1f %dh18a20 20 0 0 1 0 40h-18z", "OR": "M%.1f %dq26 0 42 20q-16 20 -42 20q12 -20 0 -40z", "NOT": "M%.1f %dl34 20l-34 20z"}[base] % (x, y), st)
        if g == "XOR": s += "<path d='M%.1f %dq12 20 0 40' fill='none' stroke='#006633' stroke-width='2.4'/>" % (x - 6, y)
        e = x + {"AND": 38, "OR": 42, "NOT": 34}[base]
        if g in ("NAND", "NOR", "NOT"): s += "<circle cx='%.1f' cy='%d' r='4.5' fill='#fff' stroke='#006633' stroke-width='2.2'/>" % (e + 5, y + 20); e += 9
        s += "<path d='M%.1f %dh14' stroke='%s' stroke-width='2.4'/>" % (e, y + 20, INK) + S.txt(C * k + C / 2, y + 62, g, 15, "G")
        R = [("A", "Q")] + [(p, F[g](p, 0)) for p in (0, 1)] if one else [("A", "B", "Q")] + [(p, q, F[g](p, q)) for p in (0, 1) for q in (0, 1)]; w = 24
        for r, row in enumerate(R):
            for c, v in enumerate(row):
                X0 = C * k + C / 2 - w * len(row) / 2 + w * c; Y0 = y + 72 + 22 * r
                s += "<rect x='%.1f' y='%d' width='%d' height='22' fill='%s' stroke='#9aa5b1'/>" % (X0, Y0, w, "#e9efe9" if r == 0 else "#dcefe3" if c == len(row) - 1 and v == 1 else "#fff") + S.txt(X0 + w / 2, Y0 + 16, str(v), 13, INK, r == 0 or c == len(row) - 1)
    return fig(s, C * n, 12 + 72 + 22 * (3 if a == ["NOT"] else 5) + 6, "logic gates with truth tables: " + ", ".join(a), cap)


FIG = {"robot": robot, "bits": bits, "cells": cells, "pixel": pixel, "chart": chart, "tree": tree, "net": net, "gate": gate}


# ---------------------------------------------------------------- run the programs and compare
def verify(files):
    import os, subprocess, tempfile
    bad = n = 0
    for f in files:
        keep = tempfile.TemporaryDirectory()      # ```py keep = uses the files written by the earlier "keep" programs of the page
        for m in re.finditer(r"(?ms)^```(\w+)([^\n]*)\n(.*?)^```", open(f, encoding="utf-8").read()):
            lang, code = m.group(1), m.group(3).rstrip("\n")
            if lang not in ("py", "java", "csp") or "norun" in m.group(2): continue
            code, _, res = code.partition("\n---\n"); inp = "\n".join(re.findall(r"(?m)^(?:#|//) input: ?(.*)$", code)) + "\n"; n += 1
            with tempfile.TemporaryDirectory() as d:
                if "keep" in m.group(2): d = keep.name
                if lang == "csp":
                    import csp_run
                    r = subprocess.run([sys.executable, "-c", csp_run.to_py(code)], input=inp, capture_output=True, text=True, timeout=10, cwd=d)
                elif lang == "py": r = subprocess.run([sys.executable, "-c", "import builtins\n_i = builtins.input\ndef input(p=''): return _i()\n" + code], input=inp, capture_output=True, text=True, timeout=10, cwd=d)
                else:
                    src = "import java.util.*;\nimport java.io.*;\n"
                    cls = re.sub(r"public class", "class", code)
                    if "class " in cls and " main(" in cls: src += cls
                    else:
                        parts = cls.split("\n// main\n"); body = parts[-1]; pre = parts[0] if len(parts) > 1 else ""
                        top = "" if "class " not in pre else pre; mem = pre if "class " not in pre else ""
                        src += top + "\nclass Main {\n" + mem + "\npublic static void main(String[] args) throws Exception {\n" + body + "\n}\n}"
                    name = re.search(r"class (\w+)[^{]*\{(?:(?!\nclass ).)*? main\(", src, re.S); name = "Main" if "class Main" in src else name.group(1)
                    open(os.path.join(d, name + ".java"), "w").write(src); r = subprocess.run(["javac", name + ".java"], capture_output=True, text=True, cwd=d)
                    if r.returncode == 0: r = subprocess.run(["java", name], input=inp, capture_output=True, text=True, timeout=20, cwd=d)
            r.stderr = re.sub(r'(?m)^Picked up .*\n?', '', r.stderr)
            out = [x.rstrip() for x in r.stdout.rstrip("\n").split("\n")]; want = [x.rstrip() for x in res.split("\n")]
            if r.stderr and "norm" not in m.group(2) and not (want and want[-1].split(":")[0] in r.stderr and out == [x for x in want[:-1]] or (len(want) == 1 and want[0].split(":")[0] and want[0].split(":")[0] in r.stderr)):
                bad += 1; print("ERROR", f, "\n", code[:200], "\n", r.stderr[-400:])
            elif res and not r.stderr and out != want:
                bad += 1; print("OUTPUT", f, "\n", code[:300], "\n got:", out, "\nwant:", want)
    print("%d programs, %d wrong" % (n, bad)); return bad


if __name__ == "__main__":
    import glob, os
    R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")
    a = sys.argv[2:] or ["us/computer-science"]
    sys.exit(1 if verify(sorted(x for p in a for x in glob.glob(os.path.join(R, p, "**", "*.guide.md"), recursive=True))) else 0)
