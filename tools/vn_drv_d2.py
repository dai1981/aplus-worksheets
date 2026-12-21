# -*- coding: utf-8 -*-
"""Thi lý thuyết lái xe (Việt Nam), phần 2: tốc độ và khoảng cách, nhường đường và nơi giao nhau, vượt xe và đường cao tốc, dừng đỗ, quay đầu và lùi xe (drv.py vn quy-tac-giao-thong)."""
import drv
import vn_drv_signs as S
import vn_drv_q as Q
from sci_common import item
from vn_drv_d1 import ctx, pick3, dec, GEN, WX

cap, dot = Q.cap, Q.dot


def U(*a, **k):
    return drv.U("vn", *a, **k)


def wl(R, vals, a, fmt):
    out = []
    for v in vals:
        s = fmt(v)
        if s != fmt(a) and s not in out:
            out.append(s)
    R.shuffle(out)
    return out[:3] if len(out) >= 3 else None


# ================================================================ tốc độ và khoảng cách
V_QA = [
    ("Trong khu đông dân cư, trên đường đôi, ô tô được chạy tối đa bao nhiêu km/h?", "60 km/h", ["50 km/h", "80 km/h", "40 km/h"],
     "Trong khu đông dân cư: đường đôi hoặc đường một chiều có từ hai làn xe cơ giới trở lên tối đa 60 km/h; đường hai chiều hoặc đường một chiều một làn tối đa 50 km/h."),
    ("Trong khu đông dân cư, trên đường hai chiều không có dải phân cách giữa, ô tô được chạy tối đa bao nhiêu km/h?", "50 km/h", ["60 km/h", "40 km/h", "70 km/h"],
     "Đường hai chiều trong khu đông dân cư có tốc độ tối đa 50 km/h."),
    ("Ngoài khu đông dân cư, ô tô con chạy trên đường đôi được tối đa bao nhiêu km/h?", "90 km/h", ["80 km/h", "100 km/h", "70 km/h"],
     "Ngoài khu đông dân cư, ô tô chở người đến 28 chỗ (trừ xe buýt) và ô tô tải đến 3,5 tấn: đường đôi tối đa 90 km/h, đường hai chiều tối đa 80 km/h."),
    ("Ngoài khu đông dân cư, ô tô con chạy trên đường hai chiều không có dải phân cách giữa được tối đa bao nhiêu km/h?", "80 km/h", ["90 km/h", "70 km/h", "60 km/h"],
     "Đường hai chiều ngoài khu đông dân cư: ô tô con tối đa 80 km/h."),
    ("Trên đường cao tốc, ô tô được chạy tối đa bao nhiêu km/h?", "120 km/h", ["100 km/h", "130 km/h", "90 km/h"],
     "Tốc độ tối đa trên đường cao tốc không quá 120 km/h; phải theo tốc độ ghi trên biển của từng đoạn."),
    ("Tốc độ tối thiểu trên đường cao tốc là bao nhiêu?", "60 km/h", ["40 km/h", "80 km/h", "50 km/h"],
     "Trên đường cao tốc, tốc độ khai thác tối thiểu là 60 km/h (trừ khi biển báo ghi khác). Chạy quá chậm cũng gây nguy hiểm."),
    ("Khi chạy 60 km/h trên đường khô ráo, khoảng cách an toàn tối thiểu với xe phía trước là bao nhiêu?", "35 m", ["20 m", "55 m", "70 m"],
     "Khoảng cách an toàn tối thiểu khi mặt đường khô ráo: 60 km/h là 35 m; trên 60 đến 80 km/h là 55 m; trên 80 đến 100 km/h là 70 m; trên 100 đến 120 km/h là 100 m."),
    ("Khi chạy trên 80 km/h đến 100 km/h trên đường khô ráo, khoảng cách an toàn tối thiểu là bao nhiêu?", "70 m", ["55 m", "100 m", "35 m"],
     "Ở tốc độ trên 80 km/h đến 100 km/h, phải giữ khoảng cách tối thiểu 70 m với xe phía trước."),
    ("Khi trời mưa hoặc đường trơn, khoảng cách an toàn phải thế nào so với khi đường khô?", "Lớn hơn khoảng cách khi đường khô ráo",
     ["Nhỏ hơn để không bị chen ngang", "Giữ nguyên như khi đường khô", "Không cần giữ khoảng cách"],
     "Khi trời mưa, sương mù, mặt đường trơn trượt, đường đèo dốc, tầm nhìn hạn chế, phải giữ khoảng cách lớn hơn trị số ghi trên biển hoặc quy định."),
    ("Xe gắn máy được chạy với tốc độ tối đa bao nhiêu?", "40 km/h", ["50 km/h", "60 km/h", "30 km/h"],
     "Xe máy chuyên dùng và xe gắn máy (dưới 50 cm³) chạy tối đa 40 km/h."),
    ("Khi nào phải giảm tốc độ thấp hơn tốc độ tối đa cho phép?", "Khi đường hẹp, đường cong, trời mưa, sương mù hoặc có nhiều người đi bộ",
     ["Chỉ khi có cảnh sát giao thông", "Chỉ khi xe bị hỏng", "Không bao giờ, vì tốc độ tối đa là tốc độ phải chạy"],
     "Tốc độ tối đa là giới hạn trong điều kiện tốt. Khi điều kiện xấu, người lái xe phải giảm tốc độ để có thể dừng lại an toàn."),
]
V_TF = [
    "Trong khu đông dân cư, đường đôi, ô tô chạy tối đa [60|50|80|90] km/h",
    "Trong khu đông dân cư, đường hai chiều, ô tô chạy tối đa [50|60|40|70] km/h",
    "Ngoài khu đông dân cư, ô tô con chạy trên đường đôi tối đa [90|80|100|120] km/h",
    "Trên đường cao tốc, tốc độ tối đa không quá [120|100|130|140] km/h",
    "Khi chạy 60 km/h trên đường khô, khoảng cách an toàn tối thiểu là [35|20|55|100] m",
    "Khi chạy trên 100 km/h đến 120 km/h trên đường khô, khoảng cách an toàn tối thiểu là [100|70|55|35] m",
    "Xe gắn máy chạy với tốc độ tối đa [40|50|60|70] km/h",
    ("Tốc độ ghi trên biển là tốc độ tối đa, không phải tốc độ bắt buộc", "Khi đường vắng, được chạy nhanh hơn tốc độ tối đa một chút"),
    ("Khi trời mưa, phải giữ khoảng cách lớn hơn khi đường khô", "Khi trời mưa, có thể giữ khoảng cách ngắn hơn vì xe chạy chậm"),
    ("Quãng đường dừng xe gồm quãng đường phản ứng cộng quãng đường phanh", "Quãng đường dừng xe chỉ là quãng đường phanh"),
    ("Tốc độ tăng gấp đôi thì quãng đường phanh tăng khoảng gấp bốn lần", "Tốc độ tăng gấp đôi thì quãng đường phanh cũng chỉ tăng gấp đôi"),
    ("Chạy quá chậm trên đường cao tốc cũng gây nguy hiểm", "Trên đường cao tốc, chạy càng chậm càng an toàn"),
]

ROADS = [("trong khu đông dân cư, trên đường đôi có dải phân cách giữa", 60), ("trong khu đông dân cư, trên đường hai chiều không có dải phân cách", 50),
         ("trong khu đông dân cư, trên đường một chiều có hai làn xe", 60), ("trong khu đông dân cư, trên đường một chiều chỉ có một làn xe", 50),
         ("ngoài khu đông dân cư, trên đường đôi", 90), ("ngoài khu đông dân cư, trên đường hai chiều", 80), ("trên đường cao tốc, không có biển hạn chế thấp hơn", 120)]


def road_speed(R, lv):
    road, v = R.choice(ROADS)
    w = wl(R, [40, 50, 60, 70, 80, 90, 100, 120], v, lambda x: "%d km/h" % x)
    return item("Em lái ô tô con %s, không có biển báo tốc độ riêng. Tốc độ tối đa là bao nhiêu?" % road, "%d km/h" % v, w,
                "Tốc độ tối đa của ô tô con: trong khu đông dân cư 60 km/h (đường đôi, đường một chiều từ hai làn) hoặc 50 km/h (đường hai chiều, "
                "đường một chiều một làn); ngoài khu đông dân cư 90 km/h (đường đôi) hoặc 80 km/h (đường hai chiều); đường cao tốc không quá 120 km/h.")


GAP = [(60, 35), (70, 55), (75, 55), (80, 55), (85, 70), (90, 70), (100, 70), (110, 100), (120, 100)]


def gap(R, lv):
    v, d = R.choice(GAP)
    w = wl(R, [20, 35, 55, 70, 100], d, lambda x: "%d m" % x)
    return item("Mặt đường khô ráo, em chạy %d km/h. Khoảng cách an toàn tối thiểu với xe phía trước là bao nhiêu?" % v, "%d m" % d, w,
                "Khoảng cách an toàn tối thiểu khi đường khô: 60 km/h là 35 m; trên 60 đến 80 km/h là 55 m; trên 80 đến 100 km/h là 70 m; trên 100 đến 120 km/h là 100 m.")


def stop_sum(R, lv):
    r = R.choice([10, 12, 14, 15, 17, 20, 22, 25, 28, 30])
    b = R.choice([8, 12, 15, 18, 20, 25, 32, 40, 45, 50, 60])
    a = r + b
    if R.random() < 0.5:
        w = wl(R, [abs(b - r), r, b, a + 10, a * 2, a - 5], a, lambda x: "%d m" % x)
        if not w:
            return None
        return item("Quãng đường phản ứng là %d m, quãng đường phanh là %d m. Quãng đường dừng xe là bao nhiêu?" % (r, b), "%d m" % a, w,
                    "Quãng đường dừng xe = phản ứng + phanh = %d + %d = %d m." % (r, b, a))
    w = wl(R, [a, r + 5, abs(a - r - 7), b + 10, b - 5], b, lambda x: "%d m" % x)
    if not w:
        return None
    return item("Quãng đường dừng xe là %d m, quãng đường phản ứng là %d m. Quãng đường phanh là bao nhiêu?" % (a, r), "%d m" % b, w,
                "Quãng đường phanh = dừng xe − phản ứng = %d − %d = %d m." % (a, r, b))


def brake_scale(R, lv):
    d0 = R.choice([5, 6, 8, 10, 12, 15, 20])
    v0 = R.choice([30, 40, 50, 60])
    k = R.choice([2, 2, 3])
    a = d0 * k * k
    w = wl(R, [d0 * k, d0 + k, d0 * k * 3, a + d0, d0], a, lambda x: "Khoảng %d m" % x)
    if not w:
        return None
    return item("Trên đường khô, ở %d km/h quãng đường phanh của xe em khoảng %d m. Cũng trên đường đó, ở %d km/h quãng đường phanh khoảng bao nhiêu?" % (v0, d0, v0 * k),
                "Khoảng %d m" % a, w,
                "Quãng đường phanh tăng theo bình phương tốc độ: tốc độ gấp %d lần thì quãng đường phanh gấp %d × %d = %d lần: %d × %d = %d m."
                % (k, k, k, k * k, d0, k * k, a))


def reaction(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([1, 1, 2, 3])
    d = round(v / 3.6 * t)
    who = {1: "Em tỉnh táo, tập trung", 2: "Em đang mệt", 3: "Em liếc nhìn điện thoại một lúc"}[t]
    w = wl(R, [round(v / 3.6), v * t, d * 2, d + 10, max(1, d - 8)], d, lambda x: "Khoảng %d m" % x)
    if not w:
        return None
    return item("%s nên mất khoảng %d giây mới phản ứng. Xe đang chạy %d km/h. Xe đi được bao xa trước khi em bắt đầu phanh?" % (who, t, v),
                "Khoảng %d m" % d, w, "%d km/h ≈ %s m/giây. Trong %d giây xe đi khoảng %d m mà chưa phanh." % (v, dec(v / 3.6), t, d))


COND = [("Trời bắt đầu mưa, mặt đường ướt.", "Giảm tốc độ và tăng khoảng cách với xe trước"),
        ("Sương mù dày, tầm nhìn rất hạn chế.", "Giảm tốc độ nhiều và bật đèn chiếu gần, đèn sương mù nếu có"),
        ("Một xe tải lớn chạy phía trước che hết tầm nhìn.", "Lùi xa xe tải một chút để quan sát đường tốt hơn"),
        ("Em rất buồn ngủ, mắt díp lại.", "Dừng xe ở nơi an toàn và nghỉ ngơi"),
        ("Em đi qua một con đường hẹp có trẻ em đang chơi.", "Đi thật chậm, sẵn sàng dừng lại"),
        ("Đường đèo, dốc xuống dài.", "Về số thấp và dùng phanh động cơ")]


def cond(R, lv):
    sit, a = R.choice(COND)
    w = pick3(R, [x[1] for x in COND] + ["Tăng tốc để qua đoạn đó nhanh", "Bám sát xe phía trước để đi theo"], a)
    return item("%s Em nên làm gì?" % sit, a, w, "Tốc độ và khoảng cách phải phù hợp với điều kiện đường, thời tiết và tình trạng của người lái xe.")


VTYPE = [("ô tô con 5 chỗ", 90, 80), ("ô tô bán tải (khối lượng toàn bộ 3 tấn)", 90, 80), ("ô tô khách 45 chỗ", 80, 70),
         ("ô tô tải 10 tấn", 80, 70), ("xe buýt", 70, 60), ("ô tô đầu kéo sơ mi rơ moóc", 70, 60), ("xe mô tô", 70, 60)]


def vtype(R, lv):
    nm, v2, v1 = R.choice(VTYPE)
    double = R.random() < 0.5
    v = v2 if double else v1
    road = "đường đôi có dải phân cách giữa" if double else "đường hai chiều không có dải phân cách giữa"
    w = wl(R, [50, 60, 70, 80, 90, 100], v, lambda x: "%d km/h" % x)
    return item("Ngoài khu đông dân cư, trên %s, không có biển hạn chế riêng. %s được chạy tối đa bao nhiêu?" % (road, cap(nm)), "%d km/h" % v, w,
                "Ngoài khu đông dân cư (đường đôi / đường hai chiều): ô tô con, ô tô tải đến 3,5 tấn 90/80 km/h; ô tô chở người trên 28 chỗ, ô tô tải trên 3,5 tấn 80/70 km/h; "
                "xe buýt, đầu kéo sơ mi rơ moóc, xe mô tô 70/60 km/h.")


def over(R, lv):
    road, lim = R.choice(ROADS)
    v = lim + R.choice([-10, -5, 3, 5, 8, 10, 12, 15, 18, 20, 25, 30, 35, 40])
    a = "Quá %d km/h" % (v - lim) if v > lim else "Không quá tốc độ"
    w = wl(R, ["Không quá tốc độ"] + ["Quá %d km/h" % x for x in (abs(v - lim) + 10, abs(v - lim) + 5, max(1, abs(v - lim) - 5), 10, 20)], a, lambda x: x)
    if not w:
        return None
    return item("Em lái ô tô con %s (không có biển báo tốc độ riêng) và đồng hồ chỉ %d km/h. Em có chạy quá tốc độ không?" % (road, v), a, w,
                "Tốc độ tối đa ở đây là %d km/h. Em chạy %d km/h: %s." % (lim, v, "quá %d km/h" % (v - lim) if v > lim else "không quá tốc độ"))


def ms(R, lv):
    v = R.choice([18, 27, 36, 45, 54, 63, 72, 81, 90, 99, 108, 117])
    t = R.choice([1, 2, 3, 4, 5])
    d = v * t / 3.6
    a = "%d m" % round(d)
    w = wl(R, [round(v * t / 10), v * t, round(d / 2), round(d * 2), round(v / 3.6), round(d) + 10], round(d), lambda x: "%d m" % x)
    if not w:
        return None
    return item("Xe chạy đều %d km/h. Trong %d giây xe đi được bao nhiêu mét?" % (v, t), a, w,
                "Đổi km/h ra m/giây: chia cho 3,6. %d ÷ 3,6 = %s m/giây; × %d giây = %d m." % (v, dec(v / 3.6), t, round(d)))


# ================================================================ nhường đường và nơi giao nhau
P_QA = [
    ("Tại nơi giao nhau không có báo hiệu đi theo vòng xuyến và không có đường ưu tiên, phải nhường đường cho xe nào?", "Xe đi đến từ bên phải",
     ["Xe đi đến từ bên trái", "Xe to hơn", "Xe đến sau"],
     "Tại nơi giao nhau không có báo hiệu đi theo vòng xuyến, phải nhường đường cho xe đi đến từ bên phải."),
    ("Tại nơi giao nhau có báo hiệu đi theo vòng xuyến, phải nhường đường cho xe nào?", "Xe đi đến từ bên trái",
     ["Xe đi đến từ bên phải", "Xe sắp đi vào vòng xuyến", "Xe nhỏ hơn"],
     "Tại nơi giao nhau có báo hiệu đi theo vòng xuyến, phải nhường đường cho xe đi đến từ bên trái."),
    ("Xe từ đường nhánh đi ra đường chính phải làm gì?", "Nhường đường cho xe đi trên đường chính", ["Được đi trước", "Bấm còi để xe trên đường chính tránh", "Đi ra nhanh để không cản trở"],
     "Xe đi từ đường không ưu tiên, đường nhánh ra phải nhường đường cho xe đi trên đường ưu tiên, đường chính từ bất kỳ hướng nào tới."),
    ("Khi xe ưu tiên đang phát tín hiệu ưu tiên đến gần, người lái xe phải làm gì?", "Giảm tốc độ, tránh hoặc dừng sát lề bên phải để nhường đường",
     ["Tăng tốc chạy trước xe ưu tiên", "Dừng ngay giữa làn đường", "Bám theo sau xe ưu tiên để đi nhanh"],
     "Khi có tín hiệu của xe ưu tiên, người tham gia giao thông phải nhanh chóng giảm tốc độ, tránh hoặc dừng sát lề bên phải để nhường đường, không gây cản trở."),
    ("Trong các xe ưu tiên sau, xe nào được quyền đi trước?", "Xe chữa cháy đi làm nhiệm vụ", ["Xe cứu thương đang làm nhiệm vụ cấp cứu", "Đoàn xe tang", "Xe hộ đê"],
     "Thứ tự xe ưu tiên: xe chữa cháy đi làm nhiệm vụ; xe quân sự, xe công an đi làm nhiệm vụ khẩn cấp; xe cứu thương đang cấp cứu; xe cứu hộ, khắc phục thiên tai, dịch bệnh; đoàn xe tang."),
    ("Khi rẽ trái tại nơi giao nhau, phải nhường đường cho ai?", "Người đi bộ, xe đi ngược chiều và xe đi trên đường ưu tiên",
     ["Không phải nhường ai nếu đã bật xi nhan", "Chỉ nhường xe máy", "Chỉ nhường xe đi phía sau"],
     "Khi chuyển hướng phải nhường quyền đi trước cho người đi bộ, nhường đường cho xe đi ngược chiều và các xe đi trên đường ưu tiên, đường chính."),
    ("Người đi bộ đang qua đường trên vạch dành cho người đi bộ, người lái xe phải làm gì?", "Giảm tốc độ và nhường đường cho người đi bộ",
     ["Bấm còi để người đi bộ đi nhanh", "Đi vòng qua phía sau người đi bộ", "Đi tiếp vì xe có quyền ưu tiên"],
     "Người lái xe phải nhường đường cho người đi bộ, người đi xe lăn đang qua đường ở nơi có vạch kẻ đường dành cho người đi bộ."),
    ("Khi đến gần nơi giao nhau, người lái xe phải làm gì?", "Giảm tốc độ, quan sát và nhường đường theo quy tắc",
     ["Tăng tốc để qua trước xe khác", "Bấm còi liên tục để báo", "Đi sát xe phía trước"],
     "Khi đến gần đường giao nhau, người lái xe phải giảm tốc độ và nhường đường theo quy định."),
]
P_TF = [
    "Tại nơi giao nhau không có báo hiệu đi theo vòng xuyến, phải nhường đường cho xe đi đến từ bên [phải|trái|sau|đường nhánh]",
    "Tại vòng xuyến, phải nhường đường cho xe đi đến từ bên [trái|phải|sau|đường nhánh]",
    "Trong các xe ưu tiên, [xe chữa cháy đi làm nhiệm vụ|đoàn xe tang|xe cứu hộ|xe hộ đê] được đi trước tiên",
    "Khi xe ưu tiên phát tín hiệu, các xe khác phải dừng sát lề bên [phải|trái|giữa đường|trên vỉa hè]",
    "Xe từ đường nhánh ra đường chính phải nhường đường cho xe đi trên [đường chính|đường nhánh|vỉa hè|làn ngược chiều]",
    ("Khi chuyển hướng phải nhường đường cho người đi bộ đang qua đường", "Khi chuyển hướng, nếu đã bật xi nhan thì người đi bộ phải nhường"),
    ("Xe cứu thương đang cấp cứu được quyền ưu tiên khi phát tín hiệu", "Xe cứu thương không chở bệnh nhân vẫn luôn được ưu tiên khi không phát tín hiệu"),
    ("Đến gần nơi giao nhau phải giảm tốc độ", "Đến gần nơi giao nhau nên tăng tốc để qua trước"),
    ("Xe rẽ trái phải nhường đường cho xe đi thẳng ngược chiều", "Xe rẽ trái được đi trước xe đi thẳng ngược chiều"),
    ("Không được bám theo xe ưu tiên để đi nhanh hơn", "Được bám sát sau xe ưu tiên khi nó đang phát tín hiệu"),
]

SIT = [("Em sắp vào vòng xuyến, trong vòng xuyến có một xe đang chạy đến từ bên trái", "Xe đang chạy trong vòng xuyến"),
       ("Em rẽ phải, một người đi bộ đang qua đường trên vạch kẻ ở đường em rẽ vào", "Người đi bộ"),
       ("Em lái xe từ ngõ nhỏ ra đường chính, trên đường chính có xe máy đang đến", "Xe máy trên đường chính"),
       ("Một xe cứu thương đang phát còi và đèn ưu tiên chạy phía sau em", "Xe cứu thương"),
       ("Đường em đi có biển giao nhau với đường ưu tiên, xe trên đường kia đang đến", "Xe trên đường ưu tiên"),
       ("Em rẽ trái, có xe ô tô đi thẳng từ hướng ngược lại", "Xe ô tô đi thẳng ngược chiều"),
       ("Ở nơi giao nhau cùng cấp không có báo hiệu, một xe đến từ bên phải em", "Xe đến từ bên phải"),
       ("Em đi trên đường ưu tiên, một xe từ đường nhánh muốn đi ra", "Em, vì đang đi trên đường ưu tiên"),
       ("Một xe chữa cháy đang phát tín hiệu ưu tiên muốn qua nơi giao nhau khi đèn đỏ", "Xe chữa cháy"),
       ("Một người đi xe lăn đang qua đường ở vạch dành cho người đi bộ", "Người đi xe lăn")]


def who_first(R, lv):
    sit, a = R.choice(SIT)
    if a.startswith("Em,"):
        w = ["Xe từ đường nhánh", "Xe nào bấm còi trước", "Xe to hơn"]
    else:
        PED = ("Người đi bộ", "Người đi xe lăn")
        w = pick3(R, [x[1] for x in SIT if not x[1].startswith("Em,") and not (a in PED and x[1] in PED)] + ["Em", "Xe nào bấm còi trước", "Xe to hơn"], a)
    return item("%s. Ai được đi trước?" % sit, a, w,
                "Nhường đường cho người đi bộ, xe ưu tiên đang làm nhiệm vụ, xe trên đường ưu tiên hoặc đường chính, xe đang chạy trong vòng xuyến; "
                "nơi giao nhau cùng cấp không có báo hiệu thì nhường xe đến từ bên phải.")


PRIO = ["Xe chữa cháy đi làm nhiệm vụ", "Xe công an đi làm nhiệm vụ khẩn cấp", "Xe cứu thương đang thực hiện nhiệm vụ cấp cứu",
        "Xe đi làm nhiệm vụ khắc phục sự cố thiên tai, dịch bệnh", "Đoàn xe tang"]


def prio(R, lv):
    i, j = sorted(R.sample(range(5), 2))
    a = PRIO[i]
    first, second = (PRIO[i], PRIO[j]) if R.random() < 0.5 else (PRIO[j], PRIO[i])
    w = [PRIO[j], "Hai xe như nhau, xe nào đến trước đi trước", "Xe nào chạy nhanh hơn đi trước"]
    return item("Hai xe ưu tiên cùng phát tín hiệu và đến nơi giao nhau cùng lúc: %s và %s. Xe nào được đi trước?" % (first.lower(), second.lower()),
                a, w, "Thứ tự xe ưu tiên: " + "; ".join(x.lower() for x in PRIO) + ".")


EXITS = [(1, "rẽ phải"), (2, "đi thẳng"), (3, "rẽ trái"), (4, "quay lại hướng cũ")]
ORD = ["thứ nhất", "thứ hai", "thứ ba", "thứ tư"]


def roundabout(R, lv):
    n, d = R.choice(EXITS)
    a = "Lối ra %s" % ORD[n - 1]
    w = wl(R, ORD, ORD[n - 1], lambda x: "Lối ra %s" % x)
    return item(S.one("vong-xuyen-h") + "Em vào một vòng xuyến có bốn lối ra cách đều nhau như ngã tư. Em muốn %s. Em ra ở lối thứ mấy, tính từ lối em vào?" % d,
                a, w, "Ở Việt Nam xe chạy vòng ngược chiều kim đồng hồ: lối ra thứ nhất là rẽ phải, thứ hai là đi thẳng, thứ ba là rẽ trái, thứ tư là quay lại.")


SIREN = [("Em đang đi trên làn đường thì xe cứu thương phát còi chạy đến phía sau", "Giảm tốc độ, tránh sang phải để xe cứu thương vượt"),
         ("Em đang dừng đèn đỏ, xe chữa cháy cần đi qua", "Chỉ nhích xe khi an toàn để mở đường, không vượt đèn ẩu"),
         ("Đường hẹp, xe công an phát tín hiệu ưu tiên đi ngược chiều đến", "Dừng sát lề bên phải chờ xe đi qua"),
         ("Xe cứu thương vừa qua, phía sau còn một xe ưu tiên nữa đang phát tín hiệu", "Tiếp tục chờ bên lề cho đến khi các xe ưu tiên đi hết"),
         ("Một xe cứu thương đi qua nhưng không phát còi và đèn ưu tiên", "Đi bình thường theo quy tắc, nhường đường khi cần")]


def siren(R, lv):
    sit, a = R.choice(SIREN)
    w = pick3(R, [x[1] for x in SIREN] + ["Bám theo sau xe ưu tiên để đi nhanh", "Tăng tốc chạy trước xe ưu tiên"], a)
    return item("%s. Em làm gì?" % sit, a, w,
                "Xe ưu tiên chỉ được ưu tiên khi đang làm nhiệm vụ và phát tín hiệu. Khi đó phải giảm tốc độ, tránh hoặc dừng sát lề phải, không cản trở và không bám theo.")


CROSS = [("có người đi bộ đang đứng chờ ở đầu vạch đi bộ", "Giảm tốc độ, dừng lại nhường người đi bộ qua"),
         ("người đi bộ đang ở giữa vạch đi bộ", "Dừng lại và chờ người đi bộ qua hết"),
         ("một cụ già đi chậm qua đường không có vạch đi bộ", "Giảm tốc độ, sẵn sàng dừng lại để cụ qua an toàn"),
         ("một nhóm học sinh đứng ở lề đường gần cổng trường", "Đi chậm và chú ý vì các em có thể chạy ra đường"),
         ("một quả bóng lăn ra đường từ sau xe đang đỗ", "Phanh giảm tốc ngay vì trẻ em có thể chạy theo")]


def peds(R, lv):
    sit, a = R.choice(CROSS)
    w = pick3(R, [x[1] for x in CROSS] + ["Bấm còi để người đi bộ tránh", "Đi vòng nhanh qua sau lưng người đi bộ"], a)
    return item(R.choice([S.one("di-bo-i"), S.one("di-bo-n"), ""]) + "Em đang lái xe thì thấy %s. Em làm gì?" % sit, a, w,
                "Người lái xe phải giảm tốc độ và nhường đường cho người đi bộ, đặc biệt là trẻ em, người già và người khuyết tật.")


VEH = ["một xe máy", "một ô tô con", "một xe tải", "một xe khách", "một xe bán tải", "một xe taxi"]
MOVE = {"thang": "đi thẳng", "trai": "rẽ trái", "phai": "rẽ phải"}


def cross(R, lv):
    other = R.choice(VEH)
    kind = R.choice(["cung-cap", "cung-cap", "uu-tien", "nhanh", "vong"])
    if kind == "vong":
        sit = "Em sắp đi vào vòng xuyến có báo hiệu đi theo vòng xuyến; %s đang chạy trong vòng xuyến, đến từ bên trái em" % other
        a, why = "Xe kia", "Tại vòng xuyến có báo hiệu, nhường xe đến từ bên trái (xe đang chạy trong vòng xuyến)."
    elif kind == "uu-tien":
        sit = "Em đi trên đường ưu tiên và muốn %s; %s từ đường nhánh muốn đi ra" % (R.choice(["đi thẳng", "rẽ phải"]), other)
        a, why = "Em", "Xe đi trên đường ưu tiên được đi trước; xe từ đường nhánh phải nhường."
    elif kind == "nhanh":
        sit = "Em từ đường nhánh đi ra đường chính để %s; %s đang chạy trên đường chính" % (R.choice(["rẽ phải", "rẽ trái", "đi thẳng sang đường đối diện"]), other)
        a, why = "Xe kia", "Xe từ đường nhánh phải nhường xe trên đường chính, đường ưu tiên từ bất kỳ hướng nào tới."
    else:
        me = R.choice(["thang", "trai", "phai"])
        side = R.choice(["phải", "trái", "đối diện"])
        if side == "đối diện":
            if me == "trai":
                om = R.choice(["thang", "phai"])
                a, why = "Xe kia", "Xe rẽ trái phải nhường đường cho xe đi ngược chiều."
            else:
                om = "trai"
                a, why = "Em", "Xe đi ngược chiều muốn rẽ trái phải nhường em."
            sit = ("Ở nơi giao nhau cùng cấp, không có đèn, không có biển báo. Em muốn %s; %s ở hướng đối diện muốn %s"
                   % (MOVE[me], other, MOVE[om]))
        else:
            sit = ("Ở nơi giao nhau cùng cấp, không có đèn, không có biển báo. Em muốn %s; %s đến từ bên %s em" % (MOVE[me], other, side))
            if side == "phải":
                a, why = "Xe kia", "Nơi giao nhau không có báo hiệu: nhường xe đến từ bên phải."
            else:
                a, why = "Em", "Xe kia đến từ bên trái em, nên xe kia phải nhường em (xe đến từ bên phải được đi trước)."
    w = [x for x in ["Em", "Xe kia", "Xe nào đến nơi giao nhau trước", "Xe nào bấm còi trước"] if x != a]
    return item("%s. Xe nào được đi trước?" % sit, a, w, why)


NONPRIO = ["Xe buýt đang chở khách", "Xe taxi chở người ốm nhưng không có tín hiệu ưu tiên", "Xe tải chở hàng gấp", "Xe đưa đón học sinh",
           "Xe khách liên tỉnh bị trễ giờ", "Xe chở hoa quả tươi", "Xe đi đám cưới"]


def which_prio(R, lv):
    a = R.choice(PRIO)
    w = R.sample(NONPRIO, 3)
    return item("Khi đang làm nhiệm vụ và phát tín hiệu ưu tiên theo quy định, xe nào sau đây là xe được quyền ưu tiên?", a, w,
                "Xe được quyền ưu tiên: " + "; ".join(x.lower() for x in PRIO) + ". Các xe khác không được ưu tiên dù đang vội.")


# ================================================================ vượt xe, chuyển làn, đường cao tốc
O_QA = [
    ("Khi vượt xe, người lái xe phải vượt về phía nào?", "Bên trái", ["Bên phải", "Bên nào cũng được", "Đi trên lề đường"],
     "Xe xin vượt phải vượt về bên trái, trừ một số trường hợp được vượt bên phải như xe phía trước đang rẽ trái."),
    ("Khi nào được vượt xe bên phải?", "Khi xe phía trước đang rẽ trái hoặc có tín hiệu rẽ trái",
     ["Bất cứ khi nào làn bên phải trống", "Khi bấm còi mà xe trước không tránh", "Không bao giờ được vượt bên phải"],
     "Được vượt bên phải khi xe phía trước đang rẽ trái hoặc đã có tín hiệu rẽ trái, hoặc đang đi ở giữa đường; xe chuyên dùng đang làm việc không vượt bên trái được."),
    ("Khi bị xe khác xin vượt, nếu đủ điều kiện an toàn thì người lái xe phía trước phải làm gì?", "Giảm tốc độ, đi sát về bên phải và không gây trở ngại",
     ["Tăng tốc để không bị vượt", "Đi vào giữa đường", "Bấm còi phản đối"],
     "Xe bị vượt, khi không có chướng ngại vật phía trước và không có xe ngược chiều, phải giảm tốc độ, đi sát về bên phải."),
    ("Ở đâu KHÔNG được vượt xe?", "Trên cầu hẹp có một làn đường, đường cong tầm nhìn hạn chế, trong hầm, nơi giao nhau",
     ["Trên đường thẳng, tầm nhìn tốt, vạch đứt", "Trên đường cao tốc có nhiều làn", "Trên đường đôi khi làn trái trống"],
     "Không được vượt trên cầu hẹp có một làn đường, đường cong có tầm nhìn hạn chế, đỉnh dốc có tầm nhìn hạn chế trên đường hai chiều, nơi giao nhau, nơi giao với đường sắt, trong hầm đường bộ, khi có người đi bộ hoặc xe lăn qua đường, khi xe ưu tiên phát tín hiệu, khi thời tiết xấu và ở nơi có biển cấm vượt."),
    ("Trong đô thị, từ 22 giờ đến 5 giờ sáng hôm sau, xin vượt bằng cách nào?", "Chỉ bằng đèn", ["Chỉ bằng còi", "Bằng còi và đèn", "Không cần báo hiệu"],
     "Xe xin vượt phải báo hiệu bằng đèn hoặc còi; trong đô thị từ 22 giờ đến 5 giờ sáng hôm sau chỉ được báo hiệu xin vượt bằng đèn."),
    ("Trên đường cao tốc, người lái xe không được làm gì?", "Quay đầu, lùi xe, đi ngược chiều hoặc dừng đỗ trên làn xe chạy",
     ["Chạy đúng tốc độ trên biển", "Giữ khoảng cách an toàn", "Ra khỏi cao tốc ở lối ra"],
     "Trên đường cao tốc cấm quay đầu, lùi xe, đi ngược chiều, dừng và đỗ xe trên làn xe chạy, cho xe chạy trên làn dừng khẩn cấp khi không có sự cố."),
    ("Xe gặp sự cố trên đường cao tốc, phải đặt biển hoặc vật báo hiệu nguy hiểm cách phía sau xe tối thiểu bao nhiêu?", "150 m", ["50 m", "20 m", "300 m"],
     "Khi xe gặp sự cố trên cao tốc: đưa xe vào làn dừng khẩn cấp (nếu được), bật đèn cảnh báo và đặt biển hoặc vật báo hiệu nguy hiểm phía sau xe cách tối thiểu 150 m."),
    ("Làn dừng khẩn cấp trên cao tốc được dùng khi nào?", "Khi xe gặp sự cố hoặc trường hợp khẩn cấp", ["Khi muốn vượt xe chạy chậm", "Khi đường bị ùn tắc", "Khi muốn nghỉ ngơi, nghe điện thoại"],
     "Làn dừng khẩn cấp chỉ để dừng, đỗ khi xe gặp sự cố hoặc tình huống khẩn cấp, không dùng để chạy hay vượt."),
    ("Trước khi chuyển làn, người lái xe phải làm gì?", "Quan sát gương, điểm mù và bật đèn xi nhan báo trước",
     ["Bật xi nhan khi đã sang làn", "Bấm còi rồi chuyển làn ngay", "Chuyển làn nhanh để không bị xe khác chen"],
     "Chỉ được chuyển làn ở nơi cho phép, phải có tín hiệu báo trước và bảo đảm an toàn."),
]
O_TF = [
    "Khi vượt xe, xe xin vượt phải vượt về bên [trái|phải|lề đường|nào cũng được]",
    "Xe gặp sự cố trên cao tốc phải đặt biển báo hiệu nguy hiểm cách phía sau xe tối thiểu [150|50|20|500] m",
    "Trong đô thị từ 22 giờ đến 5 giờ, chỉ được xin vượt bằng [đèn|còi|còi và đèn|tay]",
    "Xe bị vượt phải giảm tốc độ và đi sát về bên [phải|trái|giữa đường|làn ngược chiều]",
    "Tốc độ tối thiểu trên đường cao tốc là [60|40|50|80] km/h",
    ("Không được vượt xe trên cầu hẹp có một làn đường", "Trên cầu hẹp chỉ có một làn đường, có thể vượt nếu bấm còi"),
    ("Không được vượt xe trong hầm đường bộ", "Trong hầm đường bộ được vượt nếu bật đèn pha"),
    ("Được vượt bên phải khi xe phía trước đang rẽ trái", "Khi làn phải trống, luôn được vượt bên phải"),
    ("Trên đường cao tốc không được lùi xe, kể cả khi lỡ lối ra", "Trên đường cao tốc được lùi xe sát lề nếu lỡ lối ra"),
    ("Làn dừng khẩn cấp chỉ dùng khi xe gặp sự cố hoặc khẩn cấp", "Làn dừng khẩn cấp có thể dùng để vượt khi đường cao tốc ùn tắc"),
    ("Phải bật xi nhan trước khi chuyển làn", "Chỉ cần bật xi nhan sau khi đã chuyển sang làn mới"),
    ("Không được vượt khi xe ưu tiên đang phát tín hiệu", "Được vượt xe ưu tiên đang phát tín hiệu nếu đường rộng"),
]

SLOW = ["một máy cày chạy chậm", "một xe tải chở hàng", "một xe chở đồ đạc", "một xe khách", "một xe đạp", "một xe máy chở hàng cồng kềnh"]


def ov_decide(R, lv):
    line = R.choice(["đứt", "liền"])
    vis = R.choice(["tầm nhìn tốt", "một khúc cua phía trước", "một con dốc che khuất tầm nhìn"])
    opp = R.choice(["làn ngược chiều không có xe", "một ô tô đang đi ngược chiều đến"])
    why = []
    if line == "liền":
        why.append("Vạch liền không được vượt qua.")
    if vis != "tầm nhìn tốt":
        why.append("Có %s nên không thấy xe ngược chiều." % vis)
    if opp != "làn ngược chiều không có xe":
        why.append("Đang có xe ngược chiều đến.")
    a = "Không" if why else "Có, bật xi nhan, vượt bên trái và trở về làn khi đủ khoảng cách"
    w = [x for x in ["Không", "Có, bật xi nhan, vượt bên trái và trở về làn khi đủ khoảng cách", "Có, nếu bấm còi liên tục", "Có, nếu vượt thật nhanh"] if x != a]
    return item("Phía trước là %s. Giữa đường là vạch vàng %s, %s và %s. Em có được vượt không?" % (R.choice(SLOW), line, vis, opp), a, w[:3],
                " ".join(why) if why else "Vạch đứt, tầm nhìn tốt và làn ngược chiều trống: em được vượt bên trái một cách thận trọng.")


def ov_time(R, lv):
    dv = R.choice([9, 10, 12, 15, 18, 20, 24, 27, 30, 36])
    L = R.choice([25, 30, 36, 40, 45, 50, 54, 60, 72, 80, 90])
    t = L / (dv / 3.6)
    f = lambda x: "Khoảng %s giây" % dec(x, 1).replace(",0", "")
    w = wl(R, [L / dv, t / 2, t * 2, L / 3.6, t + 5], t, f)
    if not w:
        return None
    return item("Khi vượt, em chạy nhanh hơn xe phía trước %d km/h và cần đi hơn xe đó %d m. Việc vượt mất bao lâu?" % (dv, L), f(t), w,
                "%d km/h ≈ %s m/giây. %d ÷ %s ≈ %s giây. Trong suốt thời gian đó làn ngược chiều phải trống."
                % (dv, dec(dv / 3.6), L, dec(dv / 3.6), dec(t, 1).replace(",0", "")))


BREAK = [("Xe bị nổ lốp trên đường cao tốc", "Giữ chặt vô lăng, giảm tốc từ từ, đưa xe vào làn dừng khẩn cấp và bật đèn cảnh báo"),
         ("Xe hết xăng trên đường cao tốc", "Đưa xe vào làn dừng khẩn cấp, bật đèn cảnh báo, đặt biển báo phía sau và gọi cứu hộ"),
         ("Động cơ quá nóng, nắp ca-pô bốc hơi", "Dừng xe ở nơi an toàn, tắt máy và chờ nguội rồi mới mở nắp két nước"),
         ("Phía trước xảy ra tai nạn, các xe đang dừng lại", "Giảm tốc độ, bật đèn cảnh báo và không dừng lại để xem"),
         ("Em lỡ lối ra cần đi trên đường cao tốc", "Đi tiếp đến lối ra kế tiếp, không lùi xe hay quay đầu")]


def breakdown(R, lv):
    sit, a = R.choice(BREAK)
    w = pick3(R, [x[1] for x in BREAK] + ["Dừng ngay trên làn xe chạy và xuống xe kiểm tra", "Lùi xe sát lề để quay lại"], a)
    return item("%s. Em làm gì?" % sit, a, w,
                "Trên cao tốc, dừng đỗ chỉ ở làn dừng khẩn cấp hoặc nơi quy định; khi có sự cố phải bật đèn cảnh báo và đặt biển báo phía sau xe cách tối thiểu 150 m.")


LANES = ["làn bên phải", "làn giữa", "làn bên trái"]
GOAL = [("rẽ phải", "làn bên phải"), ("rẽ trái", "làn bên trái"), ("đi thẳng", None)]


def lane_turn(R, lv):
    ln = R.choice(LANES)
    goal, need = R.choice(GOAL)
    dist = R.choice([30, 50, 80, 150, 300])
    if need is None:
        a = "Đi tiếp trên làn hiện tại"
        why = "Đi thẳng có thể dùng làn không dành riêng cho rẽ."
    elif need == ln:
        a = "Giữ nguyên làn, em đã ở đúng làn"
        why = "Muốn %s thì đi ở %s, và em đang ở làn đó." % (goal, need)
    elif dist >= 80:
        a = "Chuyển dần sang %s từ sớm, bật xi nhan và quan sát điểm mù" % need
        why = "Còn đủ khoảng cách: chuyển sang %s một cách từ từ." % need
    else:
        a = "Không cắt ngang các làn: đi tiếp và tìm chỗ rẽ phía trước"
        why = "Chỉ còn %d m, cắt ngang nhiều làn sẽ nguy hiểm; nên đi tiếp và rẽ ở chỗ sau." % dist
    opts = ["Đi tiếp trên làn hiện tại", "Giữ nguyên làn, em đã ở đúng làn",
            "Chuyển dần sang %s từ sớm, bật xi nhan và quan sát điểm mù" % (need or "làn bên phải"),
            "Không cắt ngang các làn: đi tiếp và tìm chỗ rẽ phía trước", "Rẽ ngay từ làn đang đi và bấm còi báo",
            "Dừng lại giữa làn chờ các xe khác nhường"]
    w = pick3(R, opts, a)
    return item("Em đang đi ở %s của một đường có ba làn cùng chiều và muốn %s ở nơi giao nhau cách %d m. Em làm gì?" % (ln, goal, dist), a, w, why)


def signal(R, lv):
    h = R.randrange(24)
    m = R.choice([0, 15, 30, 45])
    town = R.random() < 0.6
    night = h >= 22 or h < 5
    a = "Chỉ bằng đèn" if (town and night) else "Bằng đèn hoặc còi"
    w = [x for x in ["Chỉ bằng đèn", "Bằng đèn hoặc còi", "Chỉ bằng còi", "Không cần báo hiệu"] if x != a]
    where = "trong thành phố" if town else "trên quốc lộ ngoài đô thị"
    return item("Lúc %d giờ %02d, em lái xe %s và muốn xin vượt xe phía trước. Em báo hiệu xin vượt bằng cách nào?" % (h, m, where), a, w,
                "Xe xin vượt phải báo hiệu bằng đèn hoặc còi. Trong đô thị, từ 22 giờ đến 5 giờ sáng hôm sau chỉ được báo hiệu xin vượt bằng đèn.")


NO_OV = ["trên cầu hẹp chỉ có một làn đường", "ở đường cong có tầm nhìn bị hạn chế", "ở đỉnh dốc trên đường hai chiều, tầm nhìn bị hạn chế", "ở nơi đường giao nhau",
         "ở nơi đường bộ giao nhau với đường sắt", "khi xe ưu tiên đang phát tín hiệu", "khi có người đi bộ đang qua đường", "ở nơi có biển cấm vượt", "trong hầm đường bộ",
         "khi trời sương mù dày không nhìn rõ phía trước"]
OK_OV = ["trên đường thẳng, vạch đứt, tầm nhìn tốt, làn ngược chiều trống", "trên đường đôi nhiều làn, làn bên trái trống và đủ khoảng cách",
         "khi xe phía trước đã có tín hiệu rẽ trái và em vượt bên phải an toàn", "trên đường cao tốc, ở làn bên trái, khi làn đó trống"]


def no_ov(R, lv):
    if R.random() < 0.5:
        a = R.choice(NO_OV)
        w = R.sample(OK_OV, 3)
        q = "Trường hợp nào sau đây KHÔNG được vượt xe?"
    else:
        a = R.choice(OK_OV)
        w = R.sample(NO_OV, 3)
        q = "Trường hợp nào sau đây được phép vượt xe (khi bảo đảm an toàn)?"
    return item(q, cap(a), [cap(x) for x in w], "Không được vượt " + "; ".join(NO_OV) + ".")


def hw_gap(R, lv):
    v, d = R.choice([(100, 70), (110, 100), (120, 100), (90, 70), (80, 55), (70, 55)])
    wet = R.random() < 0.4
    if wet:
        a = "Lớn hơn %d m" % d
        w = ["Đúng %d m" % d, "Nhỏ hơn %d m" % d, "Không cần giữ khoảng cách"]
        why = "Khi trời mưa, khoảng cách phải lớn hơn trị số %d m quy định cho đường khô ráo." % d
        q = "Trên đường cao tốc trời đang mưa, em chạy %d km/h. Khoảng cách với xe phía trước phải thế nào?" % v
    else:
        a = "%d m" % d
        w = wl(R, [35, 55, 70, 100, 150], d, lambda x: "%d m" % x)
        why = "Đường khô: 60 km/h là 35 m; đến 80 km/h là 55 m; đến 100 km/h là 70 m; đến 120 km/h là 100 m."
        q = "Trên đường cao tốc khô ráo, em chạy %d km/h. Khoảng cách an toàn tối thiểu là bao nhiêu?" % v
    return item(q, a, w, why)


# ================================================================ dừng đỗ, quay đầu, lùi xe
E_QA = [
    ("Không được dừng xe, đỗ xe trong phạm vi bao nhiêu mét tính từ mép đường giao nhau?", "5 m", ["2 m", "10 m", "20 m"],
     "Không được dừng xe, đỗ xe tại nơi đường giao nhau và trong phạm vi 5 m tính từ mép đường giao nhau."),
    ("Khi dừng, đỗ xe trên đường phố, bánh xe gần nhất cách lề đường không quá bao nhiêu?", "0,25 m", ["1 m", "0,5 m", "2 m"],
     "Khi dừng xe, đỗ xe trên đường phố phải cho xe dừng, đỗ sát theo lề đường, bánh xe gần nhất không cách xa lề đường quá 0,25 m."),
    ("Ở nơi nào KHÔNG được quay đầu xe?", "Trên cầu, đầu cầu, gầm cầu vượt, trong hầm, trên đường cao tốc, nơi giao với đường sắt",
     ["Ở nơi đường giao nhau có biển nơi quay xe", "Ở nơi đường rộng, tầm nhìn tốt, không có biển cấm", "Ở chỗ mở dải phân cách cho phép quay đầu"],
     "Không được quay đầu xe ở phần đường dành cho người đi bộ qua đường, trên cầu, đầu cầu, gầm cầu vượt, ngầm, trong hầm, trên đường cao tốc, nơi giao nhau với đường sắt, đường hẹp, đường dốc, đường cong tầm nhìn bị che khuất."),
    ("Ở nơi nào KHÔNG được lùi xe?", "Nơi đường giao nhau, phần đường dành cho người đi bộ, trong hầm, trên đường cao tốc",
     ["Trong bãi đỗ xe khi đã quan sát kỹ", "Trên đường vắng, tầm nhìn tốt", "Khi lùi vào chỗ đỗ ven đường cho phép"],
     "Không được lùi xe ở khu vực cấm dừng, trên phần đường dành cho người đi bộ, nơi đường giao nhau, nơi giao với đường sắt, nơi tầm nhìn bị che khuất, trong hầm và trên cao tốc."),
    ("Trước khi mở cửa xe, người lái xe và hành khách phải làm gì?", "Quan sát phía sau qua gương và ngoảnh lại xem có xe đến không",
     ["Mở cửa thật nhanh để không cản trở", "Bấm còi rồi mở cửa", "Chỉ cần nhìn phía trước"],
     "Mở cửa xe đột ngột có thể gây tai nạn cho xe máy, xe đạp phía sau. Phải quan sát kỹ, mở hé rồi mới mở hẳn."),
    ("Khi rời khỏi xe đang đỗ, người lái xe phải làm gì?", "Tắt máy, kéo phanh tay và khóa xe", ["Để máy nổ cho mát xe", "Chỉ cần đóng cửa", "Để xe ở số 0 không kéo phanh tay"],
     "Khi rời khỏi xe phải tắt máy, kéo phanh tay và thực hiện các biện pháp an toàn."),
    ("Dừng đỗ xe ở nơi nào là KHÔNG được phép?", "Song song với một xe khác đang dừng, đỗ", ["Ở nơi có biển nơi đỗ xe", "Ở bãi đỗ xe", "Ở lề đường rộng không có biển cấm"],
     "Không được dừng, đỗ xe song song cạnh một xe khác đang dừng, đỗ; trên đoạn đường cong, đầu dốc tầm nhìn bị che khuất; trên cầu; nơi dừng của xe buýt; trước cổng trụ sở cơ quan."),
    ("Khi đỗ xe ở nơi đường dốc, nên làm gì?", "Kéo phanh tay, vào số và đánh lái để bánh xe hướng vào lề", ["Để số 0 và không kéo phanh tay", "Đánh lái ra giữa đường", "Chỉ cần tắt máy"],
     "Ở đường dốc phải kéo phanh tay, cài số (số 1 khi lên dốc, số lùi khi xuống dốc) hoặc chữ P với xe số tự động, và đánh lái để xe không lăn ra giữa đường."),
]
E_TF = [
    "Không được dừng, đỗ xe trong phạm vi [5|2|10|20] m tính từ mép đường giao nhau",
    "Khi dừng, đỗ trên đường phố, bánh xe gần nhất không cách lề đường quá [0,25|1|0,5|2] m",
    "Không được quay đầu xe trên [cầu|đường rộng có biển nơi quay xe|chỗ mở dải phân cách cho phép|bãi đỗ xe]",
    "Không được lùi xe trên [đường cao tốc|bãi đỗ xe|đường vắng tầm nhìn tốt|chỗ đỗ ven đường cho phép]",
    ("Không được dừng xe, đỗ xe ở nơi dừng của xe buýt", "Được đỗ xe ở nơi dừng của xe buýt nếu không có xe buýt"),
    ("Trước khi mở cửa xe phải quan sát phía sau", "Khi đỗ sát lề có thể mở cửa xe mà không cần nhìn phía sau"),
    ("Khi rời xe phải tắt máy và kéo phanh tay", "Khi rời xe chỉ vài phút có thể để máy nổ, không cần kéo phanh tay"),
    ("Không được quay đầu xe ở phần đường dành cho người đi bộ qua đường", "Có thể quay đầu xe trên vạch đi bộ nếu không có người đi bộ"),
    ("Không được dừng, đỗ xe song song với một xe khác đang dừng, đỗ", "Được đỗ xe song song cạnh xe khác nếu bật đèn cảnh báo"),
]

PARK = [("ngay trên cầu", False), ("trong phạm vi 3 m tính từ mép đường giao nhau", False), ("ở nơi dừng của xe buýt", False),
        ("trên vạch đi bộ qua đường", False), ("song song cạnh một ô tô đang đỗ", False), ("trước cổng một trụ sở cơ quan", False),
        ("ở khúc cua bị che khuất tầm nhìn", False), ("ở nơi có biển chỉ dẫn nơi đỗ xe", True), ("trong bãi đỗ xe có trả phí", True),
        ("sát lề đường phố rộng, không có biển cấm, cách nơi giao nhau 20 m", True), ("trên miệng cống thoát nước", False)]


def park_ok(R, lv):
    where, ok = R.choice(PARK)
    a = "Được" if ok else "Không được"
    w = [x for x in ["Được", "Không được", "Được nếu bật đèn cảnh báo", "Được nếu chỉ đỗ dưới 30 phút"] if x != a]
    return item("Em muốn đỗ xe %s. Có được không?" % where, a, w,
                "Được đỗ ở nơi cho phép. Không được dừng, đỗ trên cầu, nơi giao nhau và 5 m quanh đó, nơi dừng xe buýt, vạch đi bộ, cạnh xe đang đỗ, "
                "trước cổng cơ quan, đường cong tầm nhìn bị che khuất, trên miệng cống.")


UT = [("ở nơi có biển cấm quay đầu", False), ("ở khúc cua tầm nhìn bị che khuất", False), ("ở trên cầu", False), ("trong hầm đường bộ", False),
      ("ở chỗ mở dải phân cách có biển nơi quay xe, tầm nhìn tốt", True), ("trên đường cao tốc, vì lỡ lối ra", False),
      ("ở nơi giao nhau có đèn, không có biển cấm, em đi ở làn trong cùng bên trái", True), ("trên đường dốc", False), ("trên vạch đi bộ qua đường", False)]


def uturn(R, lv):
    where, ok = R.choice(UT)
    a = "Được, sau khi quan sát an toàn" if ok else "Không được"
    w = [x for x in ["Được, sau khi quan sát an toàn", "Không được", "Được nếu bấm còi báo hiệu", "Được nếu đi thật nhanh"] if x != a]
    return item("Em muốn quay đầu xe %s. Có được không?" % where, a, w,
                "Không quay đầu trên cầu, trong hầm, trên cao tốc, đường dốc, đường cong che khuất, phần đường cho người đi bộ, nơi có biển cấm. "
                "Ở nơi cho phép vẫn phải giảm tốc độ, bật xi nhan và quan sát.")


SLOPE = [("lên dốc", "Kéo phanh tay, cài số 1 (hoặc P) và đánh lái ra xa lề nếu đường có lề cao"),
         ("xuống dốc", "Kéo phanh tay, cài số lùi (hoặc P) và đánh lái vào phía lề"),
         ("trên đường bằng phẳng", "Kéo phanh tay và cài số, để bánh xe thẳng")]


def slope(R, lv):
    where, a = R.choice(SLOPE)
    w = pick3(R, [x[1] for x in SLOPE] + ["Để số 0 và không cần kéo phanh tay", "Để máy nổ và không cài số"], a)
    return item("Em đỗ xe số sàn %s, sát lề đường có bó vỉa. Cách đỗ đúng là gì?" % where, a, w,
                "Phanh tay và số giữ xe đứng yên; đánh lái giúp xe dừng lại ở bó vỉa nếu bị trôi, không lăn ra giữa đường.")


DOOR = [("Em sắp mở cửa phía bên trái, phía đường xe chạy", "Nhìn gương và ngoảnh lại xem có xe máy, xe đạp đến không"),
        ("Hành khách ngồi sau muốn xuống xe ở phía lòng đường", "Nhắc hành khách xuống ở phía lề đường"),
        ("Em đã đỗ xe và muốn đi vào cửa hàng", "Tắt máy, kéo phanh tay và khóa xe"),
        ("Một đứa trẻ ngồi ở ghế sau", "Bật khóa trẻ em ở cửa sau")]


def door(R, lv):
    sit, a = R.choice(DOOR)
    w = pick3(R, [x[1] for x in DOOR] + ["Mở cửa thật nhanh để không cản trở", "Để máy nổ để quay lại cho nhanh"], a)
    return item("%s. Em nên làm gì?" % sit, a, w, "Mở cửa xe là lúc dễ gây tai nạn cho xe máy, xe đạp đi sau. Luôn quan sát và cho người xuống ở phía lề.")


def junc(R, lv):
    d = R.choice([1, 2, 3, 4, 4.5, 5, 6, 7, 8, 10, 12, 15, 20])
    ok = d >= 5
    a = "Được" if ok else "Không được"
    w = [x for x in ["Được", "Không được", "Được nếu bật đèn cảnh báo", "Được nếu chỉ đỗ dưới 5 phút"] if x != a]
    ds = dec(d, 1).replace(",0", "")
    return item("Đường phố không có biển cấm. Em định đỗ xe cách mép đường giao nhau %s m. Có được không?" % ds, a, w,
                "Không được dừng, đỗ xe ở nơi đường giao nhau và trong phạm vi 5 m tính từ mép đường giao nhau. %s m %s 5 m." % (ds, "≥" if ok else "<"))


def curb(R, lv):
    d = R.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0])
    ok = d <= 0.25
    a = "Đúng quy định" if ok else "Chưa đúng, xe cách lề quá xa"
    w = [x for x in ["Đúng quy định", "Chưa đúng, xe cách lề quá xa", "Chưa đúng, xe phải cách lề ít nhất 1 m", "Chỉ đúng nếu bật đèn cảnh báo"] if x != a]
    ds = dec(d, 2).rstrip("0").rstrip(",")
    return item("Em đỗ xe sát lề trên đường phố, bánh xe gần nhất cách lề đường %s m. Như vậy có đúng quy định không?" % ds, a, w,
                "Khi dừng, đỗ xe trên đường phố, bánh xe gần nhất không được cách xa lề đường quá 0,25 m.")


LUI = [("ở nơi đường giao nhau", False), ("trong hầm đường bộ", False), ("trên đường cao tốc", False), ("trên vạch đi bộ qua đường", False),
       ("ở khúc cua tầm nhìn bị che khuất", False), ("ở nơi đường bộ giao nhau với đường sắt", False), ("ở nơi có biển cấm dừng xe và đỗ xe", False),
       ("trong bãi đỗ xe, sau khi quan sát phía sau", True), ("vào chỗ đỗ xe ven đường được phép, đường vắng, tầm nhìn tốt", True)]


def back(R, lv):
    where, ok = R.choice(LUI)
    a = "Được, nếu quan sát kỹ và có tín hiệu" if ok else "Không được"
    w = [x for x in ["Được, nếu quan sát kỹ và có tín hiệu", "Không được", "Được nếu bấm còi liên tục", "Được nếu lùi thật nhanh"] if x != a]
    return item("Em muốn lùi xe %s. Có được không?" % where, a, w,
                "Khi lùi xe phải quan sát phía sau, có tín hiệu cần thiết. Không được lùi xe ở khu vực cấm dừng, phần đường dành cho người đi bộ, nơi đường giao nhau, "
                "nơi giao với đường sắt, nơi tầm nhìn bị che khuất, trong hầm và trên đường cao tốc.")


DS = [("Em dừng 1 phút cho con xuống xe, em vẫn ngồi sau tay lái", "Dừng xe"), ("Em để xe bên đường rồi vào nhà hàng ăn tối", "Đỗ xe"),
      ("Em dừng lại 3 phút để xếp hàng lên xe", "Dừng xe"), ("Em để xe qua đêm trước cửa nhà", "Đỗ xe"),
      ("Em dừng lại đón một người bạn đang đứng chờ", "Dừng xe"), ("Em khóa xe rồi đi làm cả buổi sáng", "Đỗ xe"),
      ("Em dừng ngắn để trả khách rồi đi ngay", "Dừng xe"), ("Em để xe ở bãi rồi đi xem phim", "Đỗ xe")]


def stop_or_park(R, lv):
    sit, a = R.choice(DS)
    w = [x for x in ["Dừng xe", "Đỗ xe", "Không phải dừng xe cũng không phải đỗ xe", "Vừa là dừng xe vừa là đỗ xe"] if x != a]
    return item("%s. Đây là dừng xe hay đỗ xe?" % sit, a, w,
                "Dừng xe là đứng yên tạm thời trong thời gian cần thiết để đón, trả người, xếp dỡ hàng hóa. Đỗ xe là đứng yên không giới hạn thời gian.")


def bad_place(R, lv):
    bad = [x[0] for x in PARK if not x[1]]
    good = [x[0] for x in PARK if x[1]]
    a = R.choice(bad)
    w = R.sample(good, 2) + [R.choice(["trong bãi đỗ xe của chung cư", "ở chỗ đỗ ven đường có vạch kẻ cho phép", "trên lề đường có biển cho phép đỗ"])]
    return item("Em muốn đỗ xe. Nơi nào sau đây KHÔNG được đỗ xe?", cap(a), [cap(x) for x in w],
                "Không được dừng, đỗ %s." % a)


def gate(R, lv):
    d = R.choice([1, 2, 3, 4, 5, 6, 8, 10, 15])
    ok = d > 5
    a = "Được" if ok else "Không được"
    w = [x for x in ["Được", "Không được", "Được nếu để người ngồi trong xe", "Được nếu chỉ đỗ ban đêm"] if x != a]
    return item("Một trụ sở cơ quan có cổng cho xe ra vào. Em muốn đỗ xe cách mép cổng %d m, không có biển cấm. Có được không?" % d, a, w,
                "Không được dừng, đỗ xe trước cổng và trong phạm vi 5 m hai bên cổng trụ sở cơ quan, tổ chức có bố trí đường cho xe ra vào.")


def bad_turn(R, lv):
    bad = [x[0] for x in UT if not x[1]]
    good = [x[0] for x in UT if x[1]] + ["ở nơi có biển chỉ dẫn nơi quay xe", "ở chỗ mở dải phân cách cho phép quay đầu, đường vắng"]
    if R.random() < 0.5:
        a = R.choice(bad)
        w = R.sample(good, 3)
        q = "Em muốn quay đầu xe. Nơi nào sau đây KHÔNG được quay đầu?"
    else:
        a = R.choice(good)
        w = R.sample(bad, 3)
        q = "Em muốn quay đầu xe. Nơi nào sau đây được quay đầu (khi bảo đảm an toàn)?"
    return item(q, cap(a), [cap(x) for x in w], "Không được quay đầu trên cầu, đầu cầu, trong hầm, trên cao tốc, đường dốc, đường cong che khuất, phần đường cho người đi bộ và nơi có biển cấm.")


UNITS = [
    U("toc-do-va-khoang-cach-an-toan", 1, "Tốc độ và khoảng cách an toàn: giới hạn tốc độ, quãng đường dừng xe", "Tốc độ và khoảng cách",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về tốc độ tối đa trong và ngoài khu đông dân cư, đường cao tốc, khoảng cách an toàn và quãng đường dừng xe.",
      "Tốc độ tối đa là giới hạn, không phải mục tiêu", "Tốc độ tối đa theo loại đường, khoảng cách an toàn theo tốc độ và cách tính quãng đường dừng xe.",
      "Tốc độ và khoảng cách an toàn (Luật Trật tự, an toàn giao thông đường bộ năm 2024 và Thông tư 38/2024/TT-BGTVT)",
      ["Ô tô con: trong khu đông dân cư tối đa <b>60 km/h</b> (đường đôi) hoặc <b>50 km/h</b> (đường hai chiều); ngoài khu đông dân cư <b>90 km/h</b> (đường đôi) hoặc <b>80 km/h</b> (đường hai chiều); cao tốc không quá <b>120 km/h</b>.",
       "Khoảng cách an toàn khi đường khô: <b>35 m</b> ở 60 km/h, <b>55 m</b> đến 80 km/h, <b>70 m</b> đến 100 km/h, <b>100 m</b> đến 120 km/h. Trời mưa phải giữ xa hơn.",
       "Quãng đường dừng xe = quãng đường <b>phản ứng</b> + quãng đường <b>phanh</b>. Tốc độ gấp đôi thì quãng đường phanh gấp khoảng bốn."],
      [("Em chạy 72 km/h và mất 1 giây để phản ứng. Xe đi bao xa trước khi phanh?", ["72 ÷ 3,6 = 20 m/giây", "20 × 1 = 20 m"], "Khoảng 20 m")],
      ["Nghĩ rằng đường vắng thì được chạy quá tốc độ.", "Giữ khoảng cách như khi đường khô lúc trời mưa.", "Nghĩ tốc độ gấp đôi thì quãng đường phanh chỉ gấp đôi."],
      [("Tốc độ tối đa của ô tô con ngoài khu đông dân cư là bao nhiêu?", "90 km/h trên đường đôi và 80 km/h trên đường hai chiều, nếu không có biển báo tốc độ khác."),
       ("Đi dưới 60 km/h thì giữ khoảng cách bao nhiêu?", "Không có trị số cố định; người lái xe phải chủ động giữ khoảng cách an toàn phù hợp với mật độ xe và điều kiện đường.")],
      dict(qa=V_QA, tf=V_TF, topic="tốc độ và khoảng cách an toàn"),
      [(16, ctx(road_speed, GEN)), (14, ctx(gap, WX)), (12, stop_sum), (10, brake_scale), (12, ctx(reaction, WX)), (10, ctx(cond, GEN)), (12, ctx(vtype, GEN)), (14, ctx(over, GEN)), (10, ms)]),
    U("nhuong-duong-va-noi-giao-nhau", 2, "Nhường đường và nơi giao nhau: bên phải, vòng xuyến, xe ưu tiên", "Nhường đường và nơi giao nhau",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về nhường đường: nơi giao nhau cùng cấp, đường ưu tiên, vòng xuyến, xe ưu tiên và người đi bộ.",
      "Không báo hiệu: nhường phải; vòng xuyến: nhường trái", "Ai được đi trước ở nơi giao nhau, thứ tự xe ưu tiên và cách nhường đường cho người đi bộ.",
      "Nhường đường tại nơi giao nhau và quyền ưu tiên (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["Nơi giao nhau <b>cùng cấp, không có báo hiệu</b> đi theo vòng xuyến: nhường xe đến từ <b>bên phải</b>. Có báo hiệu <b>vòng xuyến</b>: nhường xe đến từ <b>bên trái</b>.",
       "Xe từ <b>đường nhánh</b> phải nhường xe trên <b>đường ưu tiên, đường chính</b>. Khi rẽ, nhường người đi bộ, xe đi ngược chiều và xe trên đường ưu tiên.",
       "Xe ưu tiên đang phát tín hiệu: giảm tốc độ, tránh hoặc dừng sát lề phải. Thứ tự: <b>xe chữa cháy</b>, xe quân sự và công an khẩn cấp, xe cứu thương, xe cứu hộ thiên tai, đoàn xe tang."],
      [("Em vào vòng xuyến có bốn lối ra như ngã tư và muốn rẽ trái. Em ra ở lối nào?", ["Chạy vòng ngược chiều kim đồng hồ", "Lối 1 rẽ phải, 2 đi thẳng, 3 rẽ trái"], "Lối ra thứ ba")],
      ["Nhầm quy tắc bên phải với quy tắc vòng xuyến.", "Rẽ trái trước xe đi thẳng ngược chiều.", "Bám theo xe ưu tiên để đi nhanh."],
      [("Ở vòng xuyến phải nhường ai?", "Nhường đường cho xe đi đến từ bên trái, tức là xe đang chạy trong vòng xuyến."),
       ("Xe cứu thương không bật còi, đèn có được ưu tiên không?", "Không. Xe ưu tiên chỉ được ưu tiên khi đang làm nhiệm vụ và phát tín hiệu ưu tiên.")],
      dict(qa=P_QA, tf=P_TF, topic="nhường đường và nơi giao nhau"),
      [(18, ctx(who_first, GEN)), (12, ctx(prio, GEN)), (8, ctx(roundabout, GEN)), (12, ctx(siren, GEN)), (12, ctx(peds, WX)), (30, ctx(cross, WX)), (12, ctx(which_prio, GEN))]),
    U("vuot-xe-chuyen-lan-va-cao-toc", 3, "Vượt xe, chuyển làn và đường cao tốc", "Vượt xe và đường cao tốc",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về vượt xe, nơi không được vượt, chuyển làn, lái xe trên đường cao tốc và xử lý khi xe gặp sự cố.",
      "Vượt bên trái, chỉ khi thấy rõ và an toàn", "Khi nào được vượt, nơi cấm vượt, quy tắc trên đường cao tốc và cách xử lý sự cố.",
      "Vượt xe, chuyển làn đường và quy tắc trên đường cao tốc (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["Vượt về <b>bên trái</b>; chỉ vượt bên phải khi xe trước đang rẽ trái hoặc có tín hiệu rẽ trái. Không vượt trên <b>cầu hẹp</b>, <b>đường cong</b>, <b>đỉnh dốc</b> che khuất, <b>nơi giao nhau</b>, <b>trong hầm</b>.",
       "Xe bị vượt phải giảm tốc độ và đi sát bên phải. Từ 22 giờ đến 5 giờ trong đô thị chỉ xin vượt bằng <b>đèn</b>.",
       "Trên <b>cao tốc</b>: không quay đầu, không lùi, không dừng đỗ trên làn xe chạy. Xe sự cố: vào làn dừng khẩn cấp, bật đèn cảnh báo, đặt biển phía sau cách tối thiểu <b>150 m</b>."],
      [("Em nhanh hơn xe trước 18 km/h và cần đi hơn nó 45 m. Vượt mất bao lâu?", ["18 ÷ 3,6 = 5 m/giây", "45 ÷ 5 = 9 giây"], "Khoảng 9 giây")],
      ["Vượt ở khúc cua vì nghĩ “không có xe”.", "Tăng tốc khi bị xe khác xin vượt.", "Lùi xe trên cao tốc khi lỡ lối ra."],
      [("Lỡ lối ra trên cao tốc thì làm sao?", "Đi tiếp đến lối ra kế tiếp. Tuyệt đối không lùi xe, không quay đầu."),
       ("Có được chạy trên làn dừng khẩn cấp khi kẹt xe không?", "Không. Làn dừng khẩn cấp chỉ dùng khi xe gặp sự cố hoặc tình huống khẩn cấp.")],
      dict(qa=O_QA, tf=O_TF, topic="vượt xe và đường cao tốc"),
      [(18, ctx(ov_decide, GEN)), (12, ov_time), (14, ctx(breakdown, WX)), (16, ctx(lane_turn, GEN)), (14, ctx(signal, GEN)), (16, no_ov), (12, ctx(hw_gap, GEN))]),
    U("dung-do-quay-dau-va-lui-xe", 4, "Dừng xe, đỗ xe, quay đầu và lùi xe", "Dừng đỗ, quay đầu và lùi xe",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về nơi được và không được dừng, đỗ xe, quay đầu, lùi xe, đỗ xe trên dốc và mở cửa xe an toàn.",
      "Không dừng đỗ trong 5 m quanh nơi giao nhau", "Những nơi cấm dừng đỗ, cấm quay đầu, cấm lùi xe và cách đỗ xe, mở cửa an toàn.",
      "Dừng xe, đỗ xe, quay đầu và lùi xe (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["<b>Dừng xe</b> là đứng yên tạm thời; <b>đỗ xe</b> là đứng yên không giới hạn thời gian. Trên đường phố, đỗ sát lề, bánh xe cách lề không quá <b>0,25 m</b>.",
       "Không dừng, đỗ <b>trong 5 m</b> quanh nơi giao nhau, trên cầu, nơi dừng xe buýt, vạch đi bộ, cạnh xe đang đỗ, khúc cua bị che khuất.",
       "Không quay đầu trên cầu, trong hầm, trên cao tốc, đường dốc, đường cong che khuất. Không lùi xe ở nơi giao nhau, trong hầm, trên cao tốc."],
      [("Em đỗ cách mép đường giao nhau 3 m. Có được không?", ["Phải cách tối thiểu 5 m", "3 m < 5 m"], "Không được")],
      ["Đỗ xe sát nơi giao nhau vì “chỉ một lát”.", "Mở cửa xe phía lòng đường mà không quan sát.", "Quay đầu xe ở đầu cầu hoặc trong hầm."],
      [("Tôi có được đỗ xe ở bến xe buýt khi không có xe buýt không?", "Không. Nơi dừng của xe buýt là nơi cấm dừng, đỗ xe khác."),
       ("Đỗ xe xuống dốc thì đánh lái thế nào?", "Kéo phanh tay, cài số lùi (hoặc P) và đánh lái để bánh trước hướng vào lề đường.")],
      dict(qa=E_QA, tf=E_TF, topic="dừng xe, đỗ xe, quay đầu và lùi xe", w_roman=3, w_count=2),
      [(18, ctx(park_ok, GEN)), (16, ctx(uturn, GEN)), (8, ctx(slope, GEN)), (8, ctx(door, GEN)), (14, ctx(junc, GEN)), (12, ctx(curb, GEN)), (14, ctx(back, GEN)), (12, ctx(stop_or_park, GEN)), (14, ctx(bad_place, GEN)), (12, ctx(gate, GEN)), (14, ctx(bad_turn, GEN))]),
]
