# -*- coding: utf-8 -*-
"""
Biển báo hiệu đường bộ cho bài luyện thi lý thuyết lái xe (drv.py vn), vẽ trong hộp 100 x 100.
Nhóm theo QCVN 41 về báo hiệu đường bộ:
  C = biển báo cấm (hình tròn viền đỏ), N = biển báo nguy hiểm và cảnh báo (tam giác viền đỏ, nền vàng),
  H = biển hiệu lệnh (hình tròn nền xanh), I = biển chỉ dẫn (hình vuông hoặc chữ nhật nền xanh).
Ở Việt Nam xe đi bên PHẢI; tại vòng xuyến xe đi ngược chiều kim đồng hồ.
  SIGNS[key]: group, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import pl_drv_signs as PL
import kr_drv_signs as KR
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light, n

RED, BLU, BLK, WHT, YEL = KR.RED, KR.BLU, KR.BLK, KR.WHT, KR.YEL
ytri, ring, bcirc, bsq = KR.ytri, KR.ring, KR.bcirc, KR.bsq

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def pl(k):
    return PL.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def mirror(f):
    return lambda: "<g transform='translate(100 0) scale(-1 1)'>%s</g>" % f()


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def no_car():
    return ring(rect(26, 40, 48, 18, BLK, r=5) + rect(32, 32, 36, 12, BLK, r=4) + circ(36, 62, 6, BLK) + circ(64, 62, 6, BLK)
                + path("M20 20L80 80", RED, 7))


def no_horn():
    return ring(poly([(28, 42), (40, 42), (60, 28), (60, 72), (40, 58), (28, 58)], BLK) + path("M20 20L80 80", RED, 7))


def stop():
    return octagon() + T(50, 59, "STOP", 24, WHT)


def give_way_main():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 75)], YEL)


def min_speed(v):
    return lambda: bcirc(T(50, 62, str(v), 34, WHT))


def end_min(v):
    return lambda: bcirc(T(50, 62, str(v), 34, WHT) + path("M24 24L76 76", RED, 7))


def houses(end=False):
    g = bsq(poly([(18, 70), (18, 50), (30, 38), (42, 50), (42, 70)], WHT) + poly([(46, 70), (46, 42), (58, 30), (70, 42), (70, 70)], WHT)
            + poly([(72, 70), (72, 54), (80, 46), (88, 54), (88, 70)], WHT))
    if end:
        g += path("M14 86L86 14", RED, 7)
    return g


def hospital():
    return bsq(rect(26, 22, 48, 56, WHT, r=4) + T(50, 66, "H", 42, BLU))


def fuel():
    return bsq(rect(32, 26, 26, 50, WHT, r=3) + rect(36, 32, 18, 12, BLU, r=1) + path("M58 40H66V70", WHT, 4))


def bus_stop():
    return bsq(rect(22, 30, 56, 32, WHT, r=5) + rect(28, 36, 44, 10, BLU, r=2) + circ(34, 66, 5, WHT) + circ(66, 66, 5, WHT))


def u_ok():
    return bsq(path("M62 80V44Q62 28 48 28Q34 28 34 44V58", WHT, 8) + poly([(24, 56), (44, 56), (34, 72)], WHT))


def express(end=False):
    g = rect(6, 6, 88, 88, "#00704a", WHT, 2, 6) + path("M26 84L42 30M74 84L58 30", WHT, 6) + path("M50 80V68M50 58V48M50 40V32", WHT, 4)
    if end:
        g += path("M14 86L86 14", RED, 7)
    return g


def lane_dir():
    return bsq(arrow("M30 82V40", (30, 28), 270, 7, 14, WHT) + arrow("M50 82V40", (50, 28), 270, 7, 14, WHT)
               + path("M70 82V54Q70 40 80 40", WHT, 6) + poly([(78, 30), (78, 50), (92, 40)], WHT))


# ---------------------------------------------------------------- C: biển báo cấm
S("duong-cam", "C", "Đường cấm", "cấm mọi loại xe đi lại cả hai hướng, trừ xe ưu tiên theo luật định", "Không cho xe đi vào đường này.", de("verbot-fahrzeuge"))
S("nguoc-chieu", "C", "Cấm đi ngược chiều", "cấm các loại xe đi vào theo chiều đặt biển", "Không đi vào; tìm đường khác.", uk("no-entry"))
S("cam-oto", "C", "Cấm xe ô tô", "cấm các loại xe ô tô đi qua", "Không lái ô tô vào đường này.", no_car)
S("cam-re-trai", "C", "Cấm rẽ trái", "cấm các loại xe rẽ trái", "Không rẽ trái ở nơi đặt biển.", uk("no-left-turn"))
S("cam-re-phai", "C", "Cấm rẽ phải", "cấm các loại xe rẽ phải", "Không rẽ phải ở nơi đặt biển.", uk("no-right-turn"))
S("cam-quay-dau", "C", "Cấm quay đầu xe", "cấm các loại xe quay đầu", "Không quay đầu xe ở nơi này.", uk("no-u-turn"))
S("cam-vuot", "C", "Cấm vượt", "cấm các loại xe cơ giới vượt nhau", "Đi sau xe phía trước cho đến hết đoạn cấm vượt.", de("ueberholverbot"))
S("cam-bop-coi", "C", "Cấm sử dụng còi", "cấm các loại xe dùng còi", "Không bấm còi trong đoạn đường này.", no_horn)
for v in (40, 50, 60, 80):
    S("toc-do-%d" % v, "C", "Hạn chế tốc độ tối đa %d km/h" % v, "cấm các loại xe chạy nhanh hơn %d km/h" % v,
      "Chạy không quá %d km/h, chậm hơn nếu đường xấu hoặc đông xe." % v, speed(v))
S("cam-dung-do", "C", "Cấm dừng xe và đỗ xe", "cấm dừng xe và đỗ xe ở phía đường đặt biển", "Không dừng xe, kể cả để đón trả người.", uk("no-stopping"))
S("cam-do", "C", "Cấm đỗ xe", "cấm đỗ xe ở phía đường đặt biển; dừng xe trong thời gian ngắn vẫn được", "Không đỗ xe; có thể dừng ngắn để đón trả người.", uk("no-waiting"))
S("cam-di-bo", "C", "Cấm người đi bộ", "cấm người đi bộ qua lại", "Người đi bộ đi đường khác.", uk("no-pedestrians"))
S("cam-xe-dap", "C", "Cấm xe đạp", "cấm xe đạp đi qua", "Không đi xe đạp vào đường này.", uk("no-cycling"))
S("het-cam", "C", "Hết tất cả các lệnh cấm", "hết các lệnh cấm đã đặt trước đó bằng biển", "Từ đây áp dụng lại quy tắc chung.", de("ende-verbote"))

# ---------------------------------------------------------------- N: biển báo nguy hiểm và cảnh báo
S("cong-phai", "N", "Chỗ ngoặt nguy hiểm vòng bên phải", "phía trước có đoạn đường cong nguy hiểm vòng sang phải", "Giảm tốc độ trước khúc cua và đi đúng phần đường.", pl("zakret-prawo"))
S("cong-trai", "N", "Chỗ ngoặt nguy hiểm vòng bên trái", "phía trước có đoạn đường cong nguy hiểm vòng sang trái", "Giảm tốc độ, không lấn sang phần đường bên trái.", mirror(pl("zakret-prawo")))
S("cong-lien", "N", "Nhiều chỗ ngoặt nguy hiểm liên tiếp", "phía trước có nhiều đoạn cong nối tiếp nhau", "Giảm tốc độ và giữ đúng làn suốt đoạn cong.", pl("zakrety-lewo"))
S("giao-nhau", "N", "Giao nhau của các tuyến đường cùng cấp", "phía trước có nơi giao nhau của các đường cùng cấp, không có đường nào ưu tiên", "Giảm tốc độ, nhường đường cho xe đi đến từ bên phải.", KR.plus_x)
S("giao-khong-uu-tien", "N", "Giao nhau với đường không ưu tiên", "phía trước có nơi giao nhau mà đường em đang đi là đường ưu tiên", "Đi tiếp thận trọng, chú ý xe từ đường nhánh có thể đi ra.", pl("podporzadkowana"))
S("giao-uu-tien", "N", "Giao nhau với đường ưu tiên", "phía trước có nơi giao nhau với đường ưu tiên", "Giảm tốc độ, nhường đường cho xe đi trên đường ưu tiên.", give_way_main)
S("vong-xuyen", "N", "Giao nhau chạy theo vòng xuyến", "phía trước có nơi giao nhau có vòng xuyến", "Giảm tốc độ và chuẩn bị nhường xe đi đến từ bên trái.", pl("rondo-a"))
S("den-tin-hieu-n", "N", "Giao nhau có tín hiệu đèn", "phía trước có nơi giao nhau có đèn tín hiệu", "Chuẩn bị dừng lại vì đèn có thể chuyển sang đỏ.", pl("sygnaly-a"))
S("duong-sat-rao", "N", "Giao nhau với đường sắt có rào chắn", "phía trước có nơi đường bộ giao với đường sắt có rào chắn", "Giảm tốc độ; dừng lại khi rào chắn đang đóng hoặc đèn đỏ nháy.", pl("przejazd-zapory"))
S("duong-sat-khong-rao", "N", "Giao nhau với đường sắt không có rào chắn", "phía trước có nơi đường bộ giao với đường sắt không có rào chắn", "Giảm tốc độ, dừng lại quan sát hai phía, không có tàu mới đi qua.", pl("przejazd-bez"))
S("hai-chieu", "N", "Đường hai chiều", "phía trước đường đang đi một chiều chuyển sang hai chiều", "Đi bên phải, chú ý xe đi ngược chiều.", KR.two_way)
S("doc-xuong", "N", "Dốc xuống nguy hiểm", "phía trước có đoạn dốc xuống nguy hiểm", "Về số thấp từ trước và dùng phanh động cơ.", pl("zjazd"))
S("doc-len", "N", "Dốc lên nguy hiểm", "phía trước có đoạn dốc lên nguy hiểm", "Về số thấp kịp thời, giữ khoảng cách với xe trước.", pl("podjazd"))
S("go-giam-toc", "N", "Gồ giảm tốc", "phía trước có gồ giảm tốc trên mặt đường", "Giảm tốc độ trước gồ để xe không bị nảy mạnh.", KR.hump)
S("khong-bang-phang", "N", "Đường không bằng phẳng", "phía trước mặt đường lồi lõm, không bằng phẳng", "Giảm tốc độ và giữ chặt vô lăng.", pl("nierowna"))
S("tron", "N", "Đường trơn", "phía trước mặt đường có thể trơn trượt", "Tránh phanh gấp, đánh lái gấp và tăng ga đột ngột.", pl("sliska"))
S("hep", "N", "Đường bị hẹp cả hai bên", "phía trước đường bị thu hẹp cả hai bên", "Giảm tốc độ, chú ý xe đi ngược chiều.", pl("zwezenie"))
S("cong-truong", "N", "Công trường", "phía trước có công trường đang thi công trên đường", "Giảm tốc độ, chú ý công nhân và máy thi công.", pl("roboty"))
S("di-bo-n", "N", "Đường người đi bộ cắt ngang", "phía trước có nơi người đi bộ qua đường", "Giảm tốc độ và sẵn sàng nhường đường cho người đi bộ.", pl("piesi-a"))
S("tre-em", "N", "Trẻ em", "phía trước là khu vực có trẻ em qua lại, như trường học", "Đi chậm và sẵn sàng dừng lại khi trẻ em chạy ra đường.", pl("dzieci"))
S("xe-dap-n", "N", "Đường người đi xe đạp cắt ngang", "phía trước có nơi xe đạp cắt ngang hoặc đi ra đường", "Chú ý người đi xe đạp và giữ khoảng cách khi vượt.", pl("rowerzysci"))
S("gia-suc", "N", "Gia súc", "gia súc có thể đi trên đường hoặc băng qua đường", "Giảm tốc độ, không bấm còi dọa gia súc.", pl("zwierzeta"))
S("ham", "N", "Đường hầm", "phía trước có đường hầm", "Bật đèn chiếu sáng và giảm tốc độ trước khi vào hầm.", KR.tunnel)
S("nguy-hiem-khac", "N", "Nguy hiểm khác", "phía trước có nguy hiểm khác không có biển riêng", "Giảm tốc độ và đọc biển phụ (nếu có).", pl("inne"))

# ---------------------------------------------------------------- H: biển hiệu lệnh
S("dung-lai", "H", "Dừng lại", "các loại xe phải dừng lại trước vạch dừng rồi mới được đi", "Dừng hẳn trước vạch dừng, quan sát an toàn rồi mới đi.", stop)
S("di-thang", "H", "Hướng đi phải theo: đi thẳng", "các xe chỉ được đi thẳng", "Đi thẳng; không rẽ trái, rẽ phải.", pl("nakaz-prosto"))
S("re-phai", "H", "Hướng đi phải theo: rẽ phải", "các xe chỉ được rẽ phải", "Rẽ phải ở nơi đặt biển.", pl("nakaz-prawo"))
S("re-trai", "H", "Hướng đi phải theo: rẽ trái", "các xe chỉ được rẽ trái", "Rẽ trái ở nơi đặt biển.", mirror(pl("nakaz-prawo")))
S("vong-chuong-ngai", "H", "Hướng phải đi vòng chướng ngại vật sang phải", "các xe phải đi vòng sang bên phải chướng ngại vật", "Đi về phía bên phải của dải phân cách hoặc chướng ngại vật.", pl("nakaz-omijania"))
S("vong-xuyen-h", "H", "Nơi giao nhau chạy theo vòng xuyến", "các xe phải chạy vòng theo đảo giao thông, ngược chiều kim đồng hồ", "Đi vòng theo chiều mũi tên và nhường xe đến từ bên trái.", pl("ruch-okrezny"))
S("duong-xe-dap", "H", "Đường dành cho xe thô sơ", "đường chỉ dành cho xe thô sơ như xe đạp", "Không lái ô tô vào đường này.", pl("droga-rowerow"))
S("duong-di-bo", "H", "Đường dành cho người đi bộ", "đường chỉ dành cho người đi bộ", "Không lái xe vào đường này.", pl("droga-pieszych"))
S("toi-thieu-50", "H", "Tốc độ tối thiểu cho phép 50 km/h", "xe cơ giới không được chạy chậm hơn 50 km/h", "Khi điều kiện cho phép, chạy từ 50 km/h trở lên.", min_speed(50))
S("het-toi-thieu", "H", "Hết hạn chế tốc độ tối thiểu", "hết đoạn bắt buộc chạy không chậm hơn tốc độ tối thiểu", "Từ đây không còn bị bắt buộc chạy từ 50 km/h trở lên.", end_min(50))

# ---------------------------------------------------------------- I: biển chỉ dẫn
S("uu-tien", "I", "Bắt đầu đường ưu tiên", "đường em đang đi là đường ưu tiên; xe từ đường khác phải nhường", "Đi tiếp thận trọng; tại nơi giao nhau em được đi trước.", de("vorfahrtstrasse"))
S("het-uu-tien", "I", "Hết đoạn đường ưu tiên", "đường ưu tiên kết thúc tại đây", "Chú ý vì tại nơi giao nhau phía trước em có thể phải nhường đường.", de("ende-vorfahrtstrasse"))
S("mot-chieu", "I", "Đường một chiều", "xe chỉ được đi theo một chiều theo mũi tên", "Chỉ đi theo chiều mũi tên.", pl("jednokierunkowa"))
S("di-bo-i", "I", "Đường người đi bộ sang ngang", "đây là nơi dành cho người đi bộ sang ngang đường", "Nhường đường cho người đi bộ đang qua hoặc chuẩn bị qua.", pl("przejscie"))
S("do-xe", "I", "Nơi đỗ xe", "đây là nơi được phép đỗ xe", "Có thể đỗ xe ở nơi chỉ dẫn.", pl("parking"))
S("duong-cut", "I", "Đường cụt", "đường phía trước là đường cụt, không đi tiếp được", "Chỉ vào đường này khi có việc ở đó.", pl("bez-przejazdu"))
S("dong-dan-cu", "I", "Bắt đầu khu đông dân cư", "bắt đầu khu đông dân cư; áp dụng tốc độ tối đa trong khu đông dân cư", "Giảm tốc độ theo quy định trong khu đông dân cư.", lambda: houses())
S("het-dong-dan-cu", "I", "Hết khu đông dân cư", "hết khu đông dân cư; áp dụng tốc độ tối đa ngoài khu đông dân cư", "Chạy theo tốc độ cho phép ngoài khu đông dân cư.", lambda: houses(True))
S("cao-toc", "I", "Bắt đầu đường cao tốc", "bắt đầu đường cao tốc; áp dụng quy tắc trên đường cao tốc", "Không quay đầu, không lùi xe, không dừng đỗ trên làn xe chạy.", lambda: express())
S("het-cao-toc", "I", "Hết đường cao tốc", "đường cao tốc kết thúc tại đây", "Giảm tốc độ; phía trước có thể có xe đi ngược chiều.", lambda: express(True))
S("benh-vien", "I", "Bệnh viện", "gần đây có bệnh viện", "Đi chậm, không bấm còi ồn ào.", hospital)
S("tram-xang", "I", "Trạm cung cấp xăng dầu", "gần đây có trạm xăng dầu", "Đi theo hướng chỉ dẫn nếu cần đổ xăng.", fuel)
S("tram-xe-buyt", "I", "Trạm dừng xe buýt", "đây là nơi xe buýt dừng đón trả khách", "Không dừng đỗ xe khác làm cản trở xe buýt.", bus_stop)
S("quay-dau", "I", "Nơi quay xe", "đây là nơi được phép quay đầu xe", "Quan sát an toàn rồi mới quay đầu.", u_ok)
S("huong-lan", "I", "Hướng đi trên mỗi làn đường", "chỉ hướng đi cho phép trên từng làn đường", "Chọn làn theo hướng mình định đi từ trước.", lane_dir)

GROUP_NAMES = {"C": "biển báo cấm", "N": "biển báo nguy hiểm và cảnh báo", "H": "biển hiệu lệnh", "I": "biển chỉ dẫn"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='biển báo hiệu đường bộ'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='bốn biển báo từ A đến D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- đèn tín hiệu ----------
LIGHTS = [
    ("do", ["on", None, None], "đèn đỏ", "dừng lại trước vạch dừng."),
    ("vang", [None, "on", None], "đèn vàng", "dừng lại trước vạch dừng; nếu đã đi quá vạch dừng thì được đi tiếp."),
    ("xanh", [None, None, "on"], "đèn xanh", "được đi; khi rẽ phải nhường đường cho người đi bộ."),
    ("vang-nhay", [None, "flash", None], "đèn vàng nhấp nháy", "được đi nhưng phải giảm tốc độ, chú ý quan sát và nhường đường."),
]


def light_svg(states):
    st = ["on" if s == "flash" else s for s in states]
    fl = "flash" in states
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='đèn tín hiệu giao thông'>%s</svg></div>" % light(st, fl)


# ---------- vạch kẻ đường giữa (màu vàng; xe xanh đi làn bên phải, hướng lên) ----------
YL = "#f2c200"
CENTRE = {
    "lien": ("vạch liền đơn màu vàng", "S", False),
    "doi-lien": ("vạch liền kép màu vàng", "SS", False),
    "dut": ("vạch đứt màu vàng", "B", True),
    "dut-lien": ("vạch kép: phía em là vạch đứt, phía bên kia là vạch liền", "BS", True),
    "lien-dut": ("vạch kép: phía em là vạch liền, phía bên kia là vạch đứt", "SB", False),
}


def centre_svg(kind):
    """pat[0] = vạch phía em (bên phải), vẽ ở x = 104"""
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, YL, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, YL)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='mặt đường nhìn từ trên xuống với vạch giữa'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
