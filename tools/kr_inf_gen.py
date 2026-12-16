# -*- coding: utf-8 -*-
"""대한민국 / 정보（2022 개정 정보과 교육과정）: 한국어 문제 생성기。fn(R) -> item 또는 None。
Python 코드는 실제로 실행해서 답을 만든다（run）。助詞は数字・単位の後は kr_common.tidy が直す。語の後は josa を使う"""
import math
from kr_sci import it, num
from kr_common import josa
from fr_inf_gen import code, run, lst, b, blank_form as _blank, NB

OUT = "다음 프로그램을 실행했을 때 출력되는 결과는?"


def mil(n):
    return "{:,}".format(n).replace("-", "−")


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


NOSP = ("바이트", "비트", "°", "%", "초", "분", "시간", "배", "개", "번", "가지", "명", "회", "줄", "칸", "층", "번째", "원")


def nq(q, ans, wrongs, unit, e, neg=False):
    """수의 답。정수는 그대로（1,000 단위 쉼표）, 소수는 kr_sci.num"""
    def f(x):
        if isinstance(x, int):
            return mil(x)
        return num(x)
    a = f(ans)
    out = []
    for w in wrongs:
        if w is None:
            continue
        s = f(w)
        if s == a or s in out or (s.startswith("−") and not neg):
            continue
        if s == "0" and ans != 0 and not neg:
            continue
        out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in NOSP else " ") + unit if unit else ""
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
    bf = _blank(lines, a, "kr")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ 블록 코딩（초등）
DIRS = ["북쪽", "동쪽", "남쪽", "서쪽"]


def robot(R):
    """격자 위의 로봇：앞으로, 오른쪽으로 돌기, 왼쪽으로 돌기"""
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["앞으로 1칸", "앞으로 1칸", "앞으로 2칸", "오른쪽으로 돌기", "왼쪽으로 돌기"])
        cmds.append(c)
        if c.startswith("앞으로"):
            n = int(c[4])
            x += [0, 1, 0, -1][d] * n
            y += [1, 0, -1, 0][d] * n
        elif c.startswith("오른쪽"):
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = code(cmds) + "로봇은 (0, 0)에서 <b>북쪽</b>을 보고 출발합니다. ‘돌기’는 제자리에서 90° 돕니다. "
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "명령을 모두 실행한 뒤 로봇의 위치는?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "명령을 하나씩 따라가며 로봇이 바라보는 방향을 함께 기억합니다. 북쪽으로 가면 y가 1 커지고, 동쪽으로 가면 x가 1 커집니다.")
    return sq(q + "명령을 모두 실행한 뒤 로봇이 바라보는 방향은?", DIRS[d], [z for z in DIRS if z != DIRS[d]],
              "오른쪽으로 돌면 북쪽 → 동쪽 → 남쪽 → 서쪽 순서로, 왼쪽으로 돌면 그 반대 순서로 바뀝니다.")


def block_loop(R):
    k = R.randrange(4)
    n, m = R.randint(2, 5), R.randint(2, 4)
    if k == 0:
        L = ["점수를 0으로 정하기", "[%d번 반복하기]" % n, "  점수를 %d만큼 바꾸기" % m, "점수 말하기"]
        return nq(code(L) + "마지막에 말하는 점수는?", n * m, [n + m, m, n * m + m, n * (m + 1)], "", "점수에 %d를 %d번 더하므로 %d × %d = %d입니다." % (m, n, n, m, n * m))
    if k == 1:
        L = ["[%d번 반복하기]" % n, "  [%d번 반복하기]" % m, "    박수 치기"]
        return nq(code(L) + "박수는 모두 몇 번 칩니까?", n * m, [n + m, n, m, n * m + 1], "번", "안쪽 반복이 %d번, 바깥 반복이 %d번이므로 %d × %d = %d번입니다." % (m, n, n, m, n * m))
    if k == 2:
        s = R.choice([3, 4, 5, 6, 8])
        L = ["[%d번 반복하기]" % s, "  앞으로 50만큼 이동하기", "  오른쪽으로 %d° 돌기" % (360 // s)]
        names = {3: "정삼각형", 4: "정사각형", 5: "정오각형", 6: "정육각형", 8: "정팔각형"}
        return sq(code(L) + "이 블록을 실행하면 그려지는 도형은?", names[s], [v for kk, v in names.items() if kk != s],
                  "같은 길이로 %d번 가고 매번 %d°씩 돌면, 변이 %d개인 %s이 됩니다." % (s, 360 // s, s, names[s]))
    a = R.randint(1, 4)
    L = ["x를 %d로 정하기" % a, "[x > 10 이 될 때까지 반복하기]", "  x를 %d만큼 바꾸기" % m]
    xx, c = a, 0
    while not xx > 10:
        xx += m
        c += 1
    q = code(L) + "반복 안의 블록은 몇 번 실행됩니까?"
    return nq(q, c, [c + 1, c - 1 if c > 1 else c + 2, 10 // m, 10], "번", "x가 %d에서 시작해 %d씩 커지다가 %d이 되면 멈춥니다: %d번." % (a, m, xx, c))


def block_if(R):
    k = R.randrange(3)
    if k == 0:
        t = R.randint(10, 35)
        lim = R.choice([20, 25, 28])
        L = ["온도 센서 값을 온도로 정하기", "[만약 온도 > %d 이라면]" % lim, "  선풍기 켜기", "[아니면]", "  선풍기 끄기"]
        a = "선풍기 켜기" if t > lim else "선풍기 끄기"
        return sq(code(L) + "온도 센서 값이 <b>%d</b>일 때 실행되는 블록은?" % t, a,
                  ["선풍기 끄기" if a == "선풍기 켜기" else "선풍기 켜기", "두 블록 모두", "아무 블록도 실행되지 않음"], "%d이 %d보다 %s 조건이 %s입니다." % (t, lim, "크므로" if t > lim else "크지 않으므로", "참" if t > lim else "거짓"))
    if k == 1:
        n = R.randint(1, 30)
        L = ["[만약 수를 2로 나눈 나머지 = 0 이라면]", "  ‘짝수’ 말하기", "[아니면]", "  ‘홀수’ 말하기"]
        a = "짝수" if n % 2 == 0 else "홀수"
        return sq(code(L) + "수가 <b>%d</b>일 때 말하는 것은?" % n, a, ["홀수" if a == "짝수" else "짝수", "아무것도 말하지 않음", "짝수, 홀수"],
                  "%d을 2로 나눈 나머지는 %d입니다." % (n, n % 2))
    v = R.randint(0, 100)
    L = ["[만약 빛의 밝기 < 30 이라면]", "  전등 밝게 켜기", "[아니면 만약 빛의 밝기 < 70 이라면]", "  전등 조금 켜기", "[아니면]", "  전등 끄기"]
    a = "전등 밝게 켜기" if v < 30 else ("전등 조금 켜기" if v < 70 else "전등 끄기")
    return sq(code(L) + "빛 센서 값이 <b>%d</b>일 때 실행되는 블록은?" % v, a, [x for x in ["전등 밝게 켜기", "전등 조금 켜기", "전등 끄기", "아무 블록도 실행되지 않음"] if x != a],
              "위의 조건부터 차례로 확인하고, 처음으로 참이 되는 블록만 실행합니다.")


def seq_order(R):
    tasks = [(["물을 끓인다", "컵라면 뚜껑을 연다", "끓는 물을 붓는다", "3분 기다린다"], "컵라면 만들기"),
             (["칫솔에 치약을 짠다", "이를 닦는다", "입을 헹군다", "칫솔을 씻는다"], "이 닦기"),
             (["화분에 흙을 담는다", "씨앗을 심는다", "흙을 덮는다", "물을 준다"], "씨앗 심기"),
             (["컴퓨터를 켠다", "로그인한다", "프로그램을 연다", "파일을 저장한다"], "컴퓨터로 작업하기"),
             (["빵 두 장을 꺼낸다", "빵에 잼을 바른다", "빵을 겹친다", "반으로 자른다"], "잼 샌드위치 만들기"),
             (["신호등을 본다", "초록불을 기다린다", "좌우를 살핀다", "횡단보도를 건넌다"], "횡단보도 건너기"),
             (["우유를 컵에 붓는다", "코코아 가루를 넣는다", "숟가락으로 젓는다", "마신다"], "코코아 타기"),
             (["사진을 고른다", "사진을 편집한다", "설명을 쓴다", "게시한다"], "학급 누리집에 사진 올리기")]
    st, name = R.choice(tasks)
    if R.random() < 0.5:
        i = R.randint(0, 3)
        return sq("‘%s’의 알고리즘에서 <b>%d번째</b>에 올 단계는?" % (name, i + 1), st[i], [s for s in st if s != st[i]], "순서: %s." % " → ".join(st))
    p = st[:]
    while p == st:
        R.shuffle(p)
    return sq("‘%s’의 단계를 바른 순서로 나열한 것은?" % name, " → ".join(st), [" → ".join(p), " → ".join(st[::-1]), " → ".join(st[1:] + st[:1])], "순서: %s." % " → ".join(st))


# ------------------------------------------------------------ 데이터 표현
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("이진수 <b>%s</b>₂를 십진수로 나타내면?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "1이 있는 자리의 2의 거듭제곱을 더합니다: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("십진수 <b>%d</b>를 이진수로 나타내면?" % n, a + "₂", [format(n + 1, "b") + "₂", (a[::-1].lstrip("0") or "0") + "₂", format(n - 1, "b") + "₂", format(n * 2, "b") + "₂"],
                  "2로 계속 나누고 나머지를 아래에서 위로 읽습니다: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("십육진수 <b>%s</b>₁₆을 십진수로 나타내면?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("십진수 <b>%d</b>를 십육진수로 나타내면?" % n, h + "₁₆", [format(n + 1, "X") + "₁₆", h[::-1] + "₁₆", format(n - 1, "X") + "₁₆", str(n) + "₁₆"],
                  "%d = %d × 16 + %d이므로 %s₁₆입니다." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("이진수 <b>%s</b>₂를 십육진수로 나타내면?" % s, h + "₁₆", [format(n + 1, "X") + "₁₆", h[::-1] + "₁₆", format(n ^ 1, "X") + "₁₆", format(n ^ 16, "X") + "₁₆"],
                  "4비트씩 묶습니다: %s %s → %s₁₆." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("<b>%d비트</b>로 나타낼 수 있는 가장 큰 자연수는?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "%d비트로는 2^%d = %s가지를 나타낼 수 있고, 0부터 시작하므로 가장 큰 수는 %s입니다." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def bin_add(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("이진수 덧셈 <b>%s + %s</b>의 결과는?" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d이므로 이진수로 %s입니다（받아올림에 주의）." % (a, c, s, b(s)))


def text_code(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("아스키(ASCII) 코드에서 ‘A’는 65입니다. ‘%s’의 코드는?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "알파벳은 차례로 번호가 붙어 있습니다: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("아스키(ASCII) 코드에서 ‘a’는 97입니다. ‘%s’의 코드는?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["정보", "학교", "코딩", "컴퓨터", "데이터", "인공지능", "알고리즘", "네트워크", "abc", "Hi", "AI", "코드A", "PC방", "OK"])
    n = len(w.encode("utf-8"))
    return nq("다음 문자열을 UTF-8로 저장하면 몇 바이트입니까? (영문자는 1바이트, 한글 음절은 3바이트) <b>%s</b>" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "바이트",
              "글자마다 바이트 수를 더하면 %d바이트입니다." % n)


def image(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("가로 %s × 세로 %s 픽셀인 이미지의 픽셀 수는?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "개", "%s × %s = %s개입니다." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("가로 %s × 세로 %s 픽셀인 이미지를 한 픽셀에 3바이트(RGB)로 압축 없이 저장하면 약 몇 MB입니까? (1 MB = 1,000,000바이트)" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s바이트입니다." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("한 픽셀에 <b>%d비트</b>를 쓰면 나타낼 수 있는 색은 몇 가지입니까?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "가지",
              "%d비트로 2^%d = %s가지를 나타냅니다." % (bits, bits, mil(2 ** bits)))


def units(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("KB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("<b>%d %s</b>는 몇 바이트입니까? (1 KB = 1,000바이트로 계산)" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "바이트",
                  "%d × %s = %s바이트입니다." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("<b>%d바이트</b>는 몇 비트입니까?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "비트", "1바이트 = 8비트: %d × 8 = %d비트." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("<b>%d GB</b> USB 메모리에 %d MB짜리 파일을 최대 몇 개 저장할 수 있습니까? (1 GB = 1,000 MB)" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "개",
                  "%d GB = %s MB, %s ÷ %d = %s개입니다." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("<b>%d KiB</b>는 몇 바이트입니까? (1 KiB = 1,024바이트)" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "바이트", "%d × 1,024 = %s바이트입니다." % (n, mil(n * 1024)))


def sound(R):
    hz = R.choice([8000, 16000, 22050, 44100, 48000])
    bit = R.choice([8, 16])
    s = R.choice([1, 2, 5, 10])
    by = hz * bit // 8 * s
    return nq("표본화 주파수 %s Hz, 양자화 %d비트, 모노(1채널)로 <b>%d초</b> 동안 녹음하면 압축하지 않은 크기는 몇 바이트입니까?" % (mil(hz), bit, s), by,
              [hz * bit * s, hz * s, by * 2, hz * bit // 8], "바이트", "%s × %d ÷ 8 × %d = %s바이트입니다." % (mil(hz), bit, s, mil(by)))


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
        return sq("흰색(W)과 검은색(B) 픽셀 한 줄이 <b>%s</b>입니다. 같은 값이 이어지는 개수를 앞에 쓰는 런 렝스 부호화(RLE)로 나타내면?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "같은 색이 이어지는 개수를 셉니다: %s." % enc)
    if len(enc) >= len(s):
        return None
    return nq("픽셀 한 줄(<b>%s</b>)을 런 렝스 부호화(RLE)로 나타낸 결과는 <b>%s</b>입니다. 압축 후 글자 수는 압축 전보다 몇 개 줄었습니까?" % (s, enc), len(s) - len(enc),
              [len(enc), len(s), len(s) - len(enc) + 1, len(runs)], "개", "%d글자가 %d글자가 되어 %d개 줄었습니다." % (len(s), len(enc), len(s) - len(enc)))


def compress(R):
    a = R.choice([200, 400, 500, 800, 1000, 1200, 2000])
    r = R.choice([20, 25, 40, 50, 60, 75, 80])
    c = a * r // 100
    if R.random() < 0.5:
        return nq("%s KB 파일을 압축했더니 원래 크기의 %d%%가 되었습니다. 압축된 파일의 크기는?" % (mil(a), r), c, [a - r, a * (100 - r) // 100, a // r, c + 100], "KB",
                  "%s × %d ÷ 100 = %s KB입니다." % (mil(a), r, mil(c)))
    return nq("%s KB 파일을 압축했더니 %s KB가 되었습니다. 압축률(줄어든 크기의 비율)은 몇 %%입니까?" % (mil(a), mil(c)), 100 - r, [r, 100 - r + 10, (a - c) // 10, 100 * c // a + 5], "%",
              "줄어든 크기는 %s KB이고, %s ÷ %s × 100 = %d%%입니다." % (mil(a - c), mil(a - c), mil(a), 100 - r))


def comp2(R):
    k = R.randrange(3)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("<b>−%d</b>를 8비트 2의 보수로 나타내면?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "%d = %s의 비트를 뒤집고(%s) 1을 더합니다: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("8비트 2의 보수로 나타낸 <b>%s</b>의 값(정수)은?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "맨 앞 비트가 1이므로 음수입니다: %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    lo = -(2 ** (w - 1))
    return nq("<b>%d비트</b> 2의 보수로 나타낼 수 있는 가장 작은 정수는?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
              "%d비트로는 −%s부터 %s까지 나타냅니다." % (w, mil(-lo), mil(-lo - 1)), neg=True)


# ------------------------------------------------------------ 논리
def boolean(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "오류", str(a)],
                 "비교를 하나씩 계산합니다. and는 둘 다 참일 때만 참, or는 하나라도 참이면 참, not은 참과 거짓을 바꿉니다.")


GATES = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def gate(R):
    g = R.choice(sorted(GATES))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = GATES[g](x, y)
        return sq("<b>%s</b> 게이트에 입력 A = %d, B = %d를 넣었을 때 출력은?" % (g, x, y), str(v), [str(1 - v), "2", "알 수 없음"], "%s의 진리표에서 (%d, %d)의 출력은 %d입니다." % (g, x, y, v))
    c = sum(GATES[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("입력이 2개인 <b>%s</b> 게이트의 진리표에서 출력이 1인 줄은 몇 줄입니까?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "줄",
              "네 가지 입력을 모두 확인하면 출력이 1인 경우는 %d가지입니다." % c)


# ------------------------------------------------------------ Python
def assign(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "한 줄씩 차례로 변수의 값을 바꾸며 따라갑니다.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "//는 몫, %는 나머지를 구합니다.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n은 %d → %d → %d로 바뀝니다." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "**는 거듭제곱이고, /의 결과는 항상 실수(float)입니다.")


def types(R):
    vals = [("42", "int"), ("3.5", "float"), ("'안녕'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'서울'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'가' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str"), ("int('12')", "int"), ("float(3)", "float"), ("str(10)", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "파이썬에서 %s의 자료형은 %s입니다." % (v, t), q="변수 x에 저장된 값의 자료형은?")


def io_conv(R):
    k = R.randrange(4)
    a, c = R.randint(2, 30), R.randint(2, 30)
    if k == 0:
        return pyout(["a = '%d'" % a, "b = '%d'" % c, "print(a + b)"], [a + c, "%d %d" % (a, c), "오류", "%d%d" % (c, a)], "문자열끼리 +를 하면 이어 붙입니다.")
    if k == 1:
        return pyout(["a = '%d'" % a, "b = '%d'" % c, "print(int(a) + int(b))"], ["%d%d" % (a, c), "오류", a * c, a + c + 1], "int()로 정수로 바꾼 뒤 더합니다.")
    if k == 2:
        return pyout(["n = %d" % a, "print('점수: ' + str(n * 2))"], ["점수: %d" % a, "점수: n * 2", "오류", "점수: %d%d" % (a, a)], "str()로 수를 문자열로 바꾸어 이어 붙입니다.")
    return pyout(["x = %d.%d" % (a, R.randint(1, 9)), "print(int(x))"], [a + 1, "%d.0" % a, "오류", a * 10], "int()는 소수점 아래를 버립니다.")


def loop(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d)는 %d부터 %d까지입니다（끝 값은 들어가지 않음）. s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "%d을 %d로 계속 나누어 0이 될 때까지의 횟수를 셉니다." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "중첩 반복: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "%d보다 큰 값의 개수를 셉니다." % v)


def select(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('음수')", "elif n < 10:", "  print('작은 수')", "elif n < 20:", "  print('중간 수')", "else:", "  print('큰 수')"],
                 ["음수", "작은 수", "중간 수", "큰 수"], "조건을 위에서부터 차례로 확인하고, 처음으로 참이 되는 부분만 실행합니다.")


def grade_if(R):
    s = R.randint(50, 100)
    return pyout(["score = %d" % s, "if score >= 90:", "  print('A')", "elif score >= 80:", "  print('B')", "elif score >= 70:", "  print('C')", "else:", "  print('D')"],
                 ["A", "B", "C", "D"], "점수 %d은 위에서부터 처음으로 만족하는 조건의 등급을 받습니다." % s)


def listq(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "인덱스는 0부터 시작합니다. t[%d]는 %d번째 원소입니다." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1]은 마지막 원소, t[0]은 첫 번째 원소입니다.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append는 맨 뒤에 원소 하나를 추가하므로 길이가 1 늘어납니다.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "짝수만 골라서 각각 2를 곱합니다.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "슬라이싱 t[%d:%d]는 인덱스 %d 앞에서 멈춥니다." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "m에는 지금까지 본 값 중 가장 큰 값이 저장됩니다.")


def matrix(R):
    r, c = R.randint(2, 3), R.randint(3, 4)
    M = [[R.randint(1, 9) for _ in range(c)] for _ in range(r)]
    T = "m = [" + ", ".join(lst(row) for row in M) + "]"
    k = R.randrange(4)
    if k == 0:
        i, j = R.randrange(r), R.randrange(c)
        alt = [M[j % r][i % c] if (j < r and i < c) else M[i][(j + 1) % c], M[(i + 1) % r][j], M[i][(j + 1) % c], i + j]
        return pyout([T, "print(m[%d][%d])" % (i, j)], alt, "m[%d]는 %d번째 행, 그 안의 [%d]는 %d번째 열입니다." % (i, i + 1, j, j + 1))
    if k == 1:
        return pyout([T, "print(len(m), len(m[0]))"], ["%d %d" % (c, r), "%d %d" % (r * c, c), "%d" % (r * c), "%d %d" % (r, r)], "len(m)은 행의 수, len(m[0])은 첫 행의 열의 수입니다.")
    if k == 2:
        i = R.randrange(r)
        return pynum([T, "print(sum(m[%d]))" % i], [sum(row[0] for row in M), sum(M[(i + 1) % r]), sum(map(sum, M)), sum(M[i]) + 1], "%d번째 행의 원소를 모두 더합니다." % (i + 1))
    j = R.randrange(c)
    return pynum([T, "s = 0", "for row in m:", "  s = s + row[%d]" % j, "print(s)" ], [sum(M[0]), sum(row[(j + 1) % c] for row in M), sum(map(sum, M)), sum(row[j] for row in M) + 1],
                 "각 행에서 %d번째 열의 값을 꺼내 더합니다." % (j + 1))


NAMES = ["민준", "서연", "도윤", "지우", "하준", "서윤", "시우", "하은"]


def dictq(R):
    k = R.randrange(4)
    nn = R.sample(NAMES, 3)
    vv = R.sample(range(4, 11), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "키를 이용해 값을 꺼냅니다.")
    if k == 1:
        return pyout([D, "d['지호'] = 9", "print(len(d))"], ["3", "9", "5", "1"], "새로운 키를 넣으면 쌍이 하나 늘어나 4가 됩니다.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "반복문은 키를 하나씩 꺼내고, d[c]로 값을 더합니다.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["지호"])], ["True", "False", "None", "KeyError"], "in은 그 키가 딕셔너리에 있는지 확인합니다.")


def func(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d, f(%d) = %d입니다." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def total(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(total(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d입니다." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def area(w, h):", "  return w * h", "print(area(%d, %d) + area(%d, 2))" % (w, h, h)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "같은 함수를 두 번 호출합니다: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d, g(%d) = %d입니다." % (c + a, a, c, c + a))


def stringq(R):
    w = R.choice(["computer", "algorithm", "python", "keyboard", "variable", "program", "internet", "network"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len은 글자 수를 구합니다.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "s[1:4]는 인덱스 1, 2, 3의 글자입니다.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "문자 ‘%s’의 개수를 셉니다: %d번." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "[::-1]은 문자열을 거꾸로 뒤집습니다.")


def debug(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('합:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('합:', s"}[bad]
        why = {1: "for 문 끝에 콜론(:)이 없습니다", 2: "반복할 문장은 들여쓰기를 해야 합니다", 3: "괄호를 닫지 않았습니다"}[bad]
    elif k == 1:
        L2 = ["age = input('나이: ')", "year = 2026 - age", "print(year)"]
        bad, why = 1, "input은 문자열을 돌려주므로 int(age)로 바꾸어야 합니다"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "인덱스는 0, 1, 2뿐이므로 t[3]은 없습니다"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('같다')"]
        bad, why = 1, "같은지 비교할 때는 =가 아니라 ==를 씁니다"
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1이 들여쓰기 되지 않아 반복이 끝나지 않습니다"
    opts = ["%d번째 줄" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("오류 없음")
    a = "%d번째 줄" % (bad + 1)
    return sq(code(L2) + "이 프로그램에는 오류가 있습니다. 오류가 있는 줄은?", a, [o for o in opts if o != a], "%d번째 줄: %s." % (bad + 1, why))


# ------------------------------------------------------------ 탐색과 정렬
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
    return sq("%s를 삽입 정렬로 오름차순 정렬합니다. 인덱스 1부터 %d까지의 원소를 삽입한 뒤의 리스트는?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "%d단계가 끝나면 앞의 %d개가 서로 정렬되어 있습니다." % (k, k + 1))


def selection_sort(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("%s를 선택 정렬로 오름차순 정렬합니다. %d단계 뒤의 리스트는?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "단계마다 정렬되지 않은 부분에서 가장 작은 값을 찾아 그 부분의 맨 앞과 바꿉니다.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("%s를 버블 정렬(오름차순)로 정렬합니다. 첫 번째 회전이 끝난 뒤의 리스트는?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "이웃한 두 값을 비교해 순서가 틀리면 바꿉니다. 한 회전이 끝나면 가장 큰 값이 맨 뒤로 갑니다.")
    return nq("%s를 버블 정렬(오름차순)로 정렬할 때 첫 번째 회전에서 자리를 바꾸는 횟수는?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "번", "자리를 바꾼 이웃 쌍을 세면 %d번입니다." % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("%s에서 순차 탐색으로 <b>%d</b>를 앞에서부터 찾습니다. 찾을 때까지 몇 번 비교합니까?" % (lst(xs), x), i + 1,
                  [i, 8, i + 2, 8 - i], "번", "하나씩 비교하므로 %d번째에서 찾습니다." % (i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("정렬된 원소 <b>%s</b>개에서 이진 탐색을 하면 최대 몇 번 비교합니까?" % mil(n), c, [n // 2, n, c * 2, c + 3], "번",
                  "비교할 때마다 범위가 절반으로 줄어 약 log₂(n) + 1 = %d번입니다." % c)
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
    return nq("%s에서 이진 탐색으로 <b>%d</b>를 찾습니다（가운데 = (시작 + 끝) // 2）. 몇 개의 값과 비교합니까?" % (lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "개", "비교한 값: %s." % ", ".join(map(str, s)))


def complexity(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("O(n²)인 알고리즘이 n = %s일 때 1초 걸립니다. n = %s이면 약 몇 초 걸립니까?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "초",
                  "n이 %d배가 되면 시간은 %d² = %d배가 됩니다." % (f, f, f * f))
    if k == 1:
        return nq("O(n)인 알고리즘이 n = %s일 때 2초 걸립니다. n = %s이면 약 몇 초 걸립니까?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "초",
                  "시간이 n에 비례하므로 2 × %d = %d초입니다." % (f, 2 * f))
    xs = [("리스트의 모든 값 더하기", "O(n)"), ("이중 반복으로 모든 쌍 비교하기", "O(n²)"), ("리스트의 첫 번째 값 읽기", "O(1)"),
          ("정렬된 리스트에서 이진 탐색", "O(log n)"), ("선택 정렬", "O(n²)"), ("병합 정렬", "O(n log n)"), ("리스트에서 가장 큰 값 찾기", "O(n)"), ("버블 정렬", "O(n²)")]
    c, a = R.choice(xs)
    return sq("‘%s’의 시간 복잡도는?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "n이 커질 때 계산 횟수가 늘어나는 정도를 봅니다: %s." % a)


def merge(R):
    a = sorted(R.sample(range(1, 50), 4))
    c = sorted(R.sample([x for x in range(1, 50) if x not in a], 4))
    return sq("정렬된 두 리스트 %s와 %s를 병합(merge)한 결과는?" % (lst(a), lst(c)), lst(sorted(a + c)), [lst(a + c), lst(c + a), lst(sorted(a + c, reverse=True))],
              "두 리스트의 맨 앞 값을 비교해 더 작은 값을 차례로 꺼냅니다.")


# ------------------------------------------------------------ 객체
def objects(R):
    a, c = R.randint(10, 90), R.randint(1, 30)
    k = R.randrange(3)
    if k == 0:
        return pynum(["class Account:", "  def __init__(self, money):", "    self.money = money", "  def deposit(self, x):", "    self.money = self.money + x",
                      "c = Account(%d)" % a, "c.deposit(%d)" % c, "c.deposit(%d)" % c, "print(c.money)"], [a + c, a, c * 2, a + 3 * c], "생성자가 money를 %d로 정하고, 입금할 때마다 %d씩 더합니다." % (a, c))
    if k == 1:
        return pynum(["class Point:", "  def __init__(self, x, y):", "    self.x = x", "    self.y = y", "  def move(self, dx):", "    self.x = self.x + dx",
                      "p = Point(%d, %d)" % (a, c), "q = Point(%d, %d)" % (c, a), "p.move(5)", "print(p.x + q.x)"], [a + c, a + 5, c + 5, a + c + 10], "인스턴스마다 속성이 따로 있어서 p만 움직입니다.")
    return pynum(["class Counter:", "  def __init__(self):", "    self.n = 0", "  def up(self):", "    self.n = self.n + 1",
                  "a = Counter()", "b = Counter()", "for i in range(%d):" % (c % 6 + 2), "  a.up()", "b.up()", "print(a.n * 10 + b.n)"],
                 [(c % 6 + 2) * 10, c % 6 + 3, (c % 6 + 3) * 10 + 1, 11], "a와 b는 같은 클래스의 서로 다른 인스턴스이므로 n을 따로 가집니다.")


def recursion(R):
    k = R.randrange(3)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f는 팩토리얼을 계산합니다: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p는 거듭제곱입니다: %d^%d = %d." % (a, n, a ** n))
    n = R.randint(100, 9999)
    return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                 "s는 %d의 각 자리 숫자를 더합니다." % n)


def stack_queue(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("pop" if k == 0 else "dequeue")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("push(%d)" if k == 0 else "enqueue(%d)") % x)
    if not st or not out:
        return None
    nm = "스택" if k == 0 else "큐"
    a = st[-1] if k == 0 else st[0]
    return sq("빈 %s에 차례로 %s를 했습니다. 다음에 꺼내지는 값은?" % (nm, ", ".join(ops)), str(a),
              [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "스택은 나중에 넣은 것이 먼저 나오고(LIFO), 큐는 먼저 넣은 것이 먼저 나옵니다(FIFO).")


# ------------------------------------------------------------ 네트워크
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("호스트 <b>%s/%d</b>의 네트워크 주소는?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "/%d은 앞의 %d비트(%d바이트)를 그대로 두고 나머지를 0으로 만듭니다." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("<b>/%d</b> 네트워크에서 호스트에 줄 수 있는 주소는 몇 개입니까?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "개",
                  "호스트 부분이 %d비트이므로 2^%d − 2 = %s개입니다（네트워크 주소와 브로드캐스트 주소 제외）." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("서브넷 마스크가 /%d인 두 호스트 <b>%s</b>와 <b>%s</b>는 같은 네트워크에 있습니까?" % (m, addr, o), "예" if same else "아니요", ["아니요" if same else "예", "라우터가 있을 때만 같다", "알 수 없다"],
              "앞의 %d바이트를 비교합니다." % (m // 8))


def speed(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("<b>%d MB</b> 파일을 <b>%d Mbps</b>로 전송하면 몇 초 걸립니까?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "초",
              "%d MB = %s Mb, %s ÷ %d = %d초입니다." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def packets(R):
    f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
    p = R.choice([500, 1000, 1500])
    n = -(-f // p)
    return nq("%s바이트 파일을 데이터가 최대 %s바이트인 패킷으로 나누면 패킷은 몇 개 필요합니까?" % (mil(f), mil(p)), n,
              [n + 1, f // 100, n * 2, p // 100], "개", "%s ÷ %s를 올림하면 %d개입니다." % (mil(f), mil(p), n))


# ------------------------------------------------------------ 데이터 분석
def sheet(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(5)
    if k == 0:
        return nq(tab + "수식 <b>=SUM(A1:A4)</b>의 결과는?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "A1부터 A4까지 더하면 %d입니다." % sum(A))
    if k == 1:
        return nq(tab + "수식 <b>=MAX(B1:B4)</b>의 결과는?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "B1부터 B4 중 가장 큰 값은 %d입니다." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "수식 <b>=A%d*B%d</b>의 결과는?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d입니다." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "수식 <b>=COUNTIF(A1:A4,\"&gt;%d\")</b>의 결과는?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "%d보다 큰 칸의 개수를 셉니다." % v)
    return sq("C1 칸에 <b>=A1+B$1</b>을 입력하고 C3 칸으로 복사하면 C3의 수식은?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "상대 참조 A1은 A3으로 바뀌고, B$1은 $ 때문에 행이 고정됩니다.")


STU = [("민준", "1반", 8), ("서연", "2반", 6), ("도윤", "1반", 9), ("지우", "3반", 5), ("하준", "2반", 7), ("서윤", "3반", 6), ("시우", "1반", 7), ("하은", "2반", 10)]


def stats(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "정렬한 뒤 가운데 값이 중앙값입니다: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "범위는 가장 큰 값 − 가장 작은 값입니다: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "합을 개수로 나눈 몫(평균의 정수 부분)입니다: %d // %d." % (tot, len(xs)))


def table_count(R):
    rows = R.sample(STU, 6)
    tab = "<table class='sn-table'><tr><th>이름</th><th>반</th><th>점수</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"
    k = R.randrange(3)
    if k == 0:
        n = R.choice([6, 7, 8])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(tab + "점수가 <b>%d점 이상</b>인 학생은 몇 명입니까?" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "명", "%d점 이상인 행을 셉니다." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(tab + "%s 학생의 점수 합계는?" % cl, sum(s), [max(s), sum(r[2] for r in rows), len(s), sum(s) + 1], "점", "%s 행의 점수를 더합니다." % cl)
    c = len({r[1] for r in rows})
    return nq(tab + "표에 나오는 반은 모두 몇 개입니까?", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "개", "같은 반은 한 번만 셉니다.")


# ------------------------------------------------------------ 보안
def caesar(R):
    w = R.choice(["SECRET", "PYTHON", "ROUTER", "BINARY", "MESSAGE", "KEYBOARD", "SCHOOL", "CIPHER"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("평문이 <b>%s</b>입니다. 키가 %d인 카이사르 암호(알파벳을 오른쪽으로 밀기)로 암호화한 결과는?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "각 글자를 알파벳 순서로 %d칸씩 밉니다." % k)
    return sq("키가 %d인 카이사르 암호로 만든 암호문이 <b>%s</b>입니다. 원래의 평문은?" % (k, c), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "각 글자를 거꾸로 %d칸씩 되돌립니다." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("비트별 XOR 연산 <b>%s XOR %s</b>의 결과는?" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "XOR은 두 비트가 다를 때 1입니다.")


def password(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("숫자(0~9) <b>%d자리</b>로 만든 비밀번호는 모두 몇 가지입니까?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "가지", "자리마다 10가지씩: 10^%d = %s가지." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("영어 소문자(26개) <b>%d자리</b>로 만든 비밀번호는 모두 몇 가지입니까?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), 26 * 26 * n], "가지", "자리마다 26가지씩: 26^%d = %s가지." % (n, mil(26 ** n)))
    if k == 2:
        m = R.choice([10, 26, 36, 62])
        return nq("%d가지 문자 중에서 고르는 비밀번호에 <b>한 자리</b>를 더하면 가능한 비밀번호의 수는 몇 배가 됩니까?" % m, m, [2, m + 1, m * 2, m - 1], "배",
                  "새 자리마다 %d가지를 고를 수 있으므로 %d배가 됩니다." % (m, m))
    n = R.randint(4, 6)
    r = R.choice([10, 100, 1000])
    t = 10 ** n // r
    return nq("초당 <b>%s개</b>의 비밀번호를 시험하는 프로그램이 숫자 %d자리 비밀번호를 모두 시험하는 데 최대 몇 초 걸립니까?" % (mil(r), n), t, [t * 10, t // 10, n * r, t + 1], "초",
              "10^%d = %s가지, %s ÷ %s = %s초입니다." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))


# ------------------------------------------------------------ 피지컬 컴퓨팅
def sensor(R):
    k = R.randrange(3)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["distance = %d" % v, "if distance < %d:" % lim, "  print('멈춤')", "else:", "  print('전진')"], ["멈춤", "전진", "회전", "오류"],
                     "초음파 센서 값은 %d cm이고 기준은 %d cm입니다." % (v, lim))
    if k == 1:
        luz = R.randint(0, 100)
        return pyout(["light = %d" % luz, "if light < 30:", "  print('전등 켜기')", "elif light < 70:", "  print('은은하게')", "else:", "  print('전등 끄기')"],
                     ["전등 켜기", "은은하게", "전등 끄기", "오류"], "빛 센서 값 %d을 기준값 30, 70과 비교합니다." % luz)
    t = R.randint(15, 35)
    h = R.randint(20, 90)
    return pyout(["temp = %d" % t, "hum = %d" % h, "if temp > 28 and hum > 60:", "  print('에어컨')", "elif temp > 28:", "  print('선풍기')", "else:", "  print('끄기')"],
                 ["에어컨", "선풍기", "끄기", "오류"], "온도 %d, 습도 %d로 조건을 위에서부터 확인합니다." % (t, h))


def iot(R):
    rows = [("온도 센서", "입력"), ("조도 센서", "입력"), ("초음파 센서", "입력"), ("버튼", "입력"), ("마이크", "입력"), ("기울기 센서", "입력"), ("습도 센서", "입력"),
            ("LED", "출력"), ("스피커", "출력"), ("서보 모터", "출력"), ("디스플레이", "출력"), ("부저", "출력"), ("DC 모터", "출력")]
    x, k = R.choice(rows)
    return sq("피지컬 컴퓨팅에서 <b>%s</b> 어떤 장치입니까?" % josa(x, "은/는"), k + " 장치", ["출력 장치" if k == "입력" else "입력 장치", "저장 장치", "처리 장치"],
              "%s: 주변의 정보를 받아들이면 입력 장치, 빛·소리·움직임으로 결과를 내보내면 출력 장치입니다." % x)


# ------------------------------------------------------------ 인공지능
def accuracy(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    tab = ("<table class='sn-table'><tr><th></th><th>스팸으로 예측</th><th>정상으로 예측</th></tr><tr><th>실제 스팸</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>실제 정상</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if R.random() < 0.5:
        return nq(tab + "인공지능 모델이 메일 %d개를 분류했습니다. 맞게 분류한 메일은 몇 개입니까?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "개", "%d + %d = %d개입니다." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "이 모델의 정확도(맞힌 비율)는 약 몇 %입니까? (반올림)", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "정확도 = 맞힌 개수 ÷ 전체 = %d ÷ %d ≈ %d%%." % (tp + tn, tot, p))


def knn(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["고양이", "강아지"]))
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
    return sq("학습 데이터: %s. k-최근접 이웃(<b>k = %d</b>, 직선 거리)으로 분류할 때, 점 (%d, %d)의 분류 결과는?" % (txt, k, x, y),
              a, ["고양이" if a == "강아지" else "강아지", "분류할 수 없음", "둘 다"], "가장 가까운 %d개: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


def ml_kind(R):
    rows = [("고양이와 강아지 사진에 이름표를 붙여 학습시키고 새 사진을 분류하기", "지도 학습"), ("집의 넓이와 가격 데이터로 새 집의 가격 예측하기", "지도 학습"),
            ("스팸과 정상 메일을 표시한 데이터로 스팸 걸러내기", "지도 학습"), ("손글씨 숫자와 정답으로 숫자 인식하기", "지도 학습"),
            ("공부 시간과 점수 데이터로 점수 예측하기", "지도 학습"), ("고객의 구매 기록을 비슷한 무리로 묶기", "비지도 학습"),
            ("이름표 없는 꽃 사진을 비슷한 것끼리 묶기", "비지도 학습"), ("뉴스 기사를 주제가 비슷한 것끼리 묶기", "비지도 학습"),
            ("음악 취향이 비슷한 사용자 무리 찾기", "비지도 학습"), ("게임을 하며 점수(보상)가 커지는 행동 배우기", "강화 학습"),
            ("로봇이 넘어지지 않고 걷는 방법을 시행착오로 배우기", "강화 학습"), ("바둑에서 이기면 보상을 받으며 수를 배우기", "강화 학습")]
    x, k = R.choice(rows)
    return sq("‘%s’에 알맞은 기계학습의 종류는?" % x, k, [z for z in ["지도 학습", "비지도 학습", "강화 학습", "규칙 기반 프로그래밍"] if z != k],
              "정답(레이블)이 있는 데이터로 배우면 지도 학습, 정답 없이 묶으면 비지도 학습, 보상을 받으며 배우면 강화 학습입니다.")


def regress(R):
    a = R.choice([2, 3, 4, 5, 10])
    c = R.choice([0, 5, 10, 20, 30])
    x = R.randint(3, 12)
    return nq("기계학습으로 공부 시간 x와 점수 y 사이에서 <b>y = %dx + %d</b>라는 모델을 얻었습니다. 공부 시간이 %d시간이면 예측 점수는?" % (a, c, x), a * x + c,
              [a * x, a + x + c, a * (x + c), a * x + c + a], "점", "%d × %d + %d = %d점입니다." % (a, x, c, a * x + c))


def simulate(R):
    k = R.randrange(2)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["pop = %d" % p, "for year in range(%d):" % n, "  pop = pop * %d" % r, "print(pop)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "해마다 %d배씩 %d번 늘어납니다: %d × %d^%d." % (r, n, p, r, n))
    s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
    return pynum(["water = %d" % s, "day = 0", "while water > %d:" % (s - d * n), "  water = water - %d" % d, "  day = day + 1", "print(day)"], [n + 1, n - 1, s // d, d],
                 "하루에 %d씩 줄어 %d이 될 때까지: %d일." % (d, s - d * n, n))
