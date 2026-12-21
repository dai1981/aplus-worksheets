# -*- coding: utf-8 -*-
"""Thi lý thuyết lái xe (Việt Nam), phần 1: biển báo cấm, biển nguy hiểm, biển hiệu lệnh và chỉ dẫn, đèn tín hiệu, người điều khiển giao thông và vạch kẻ đường (drv.py vn bien-bao-hieu)."""
import drv
import vn_drv_signs as S
import vn_drv_q as Q
from sci_common import item
from us_dmv import near

C_, N_, H_, I_ = S.keys("C"), S.keys("N"), S.keys("H"), S.keys("I")
ALL = list(S.SIGNS)
cap, dot = Q.cap, Q.dot


def U(*a, **k):
    return drv.U("vn", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


def dec(x, d=1):
    return (("%." + str(d) + "f") % x).replace(".", ",")


GEN = ["", "Em đang lái ô tô của gia đình.", "Em lái xe đi làm.", "Em đưa con đi học bằng ô tô.", "Em đang tập lái cùng thầy dạy lái.",
       "Em lái xe thuê tự lái.", "Em đi du lịch đường dài bằng ô tô.", "Trên xe có hai người ngồi phía sau.", "Em vừa được cấp giấy phép lái xe."]
WX = ["", "Trời đã tối.", "Trời đang mưa.", "Có sương mù.", "Đang là sáng sớm.", "Nắng chiều chiếu thẳng vào mắt.", "Mặt đường còn ướt.", "Trời sắp tối."]


# ================================================================ biển báo cấm
C_QA = [
    ("Biển báo cấm thường có hình dạng và màu sắc như thế nào?", "Hình tròn, viền đỏ, nền trắng, hình vẽ màu đen",
     ["Hình tam giác, viền đỏ, nền vàng", "Hình tròn, nền xanh lam, hình vẽ màu trắng", "Hình vuông nền xanh lam"],
     "Biển báo cấm biểu thị các điều cấm hoặc hạn chế. Phần lớn có dạng hình tròn, viền đỏ, nền trắng, hình vẽ màu đen."),
    ("Biển “Cấm dừng xe và đỗ xe” có đặc điểm gì?", "Hình tròn nền xanh, viền đỏ, có hai vạch đỏ chéo nhau",
     ["Hình tròn nền xanh, viền đỏ, có một vạch đỏ chéo", "Hình tam giác viền đỏ, nền vàng", "Hình vuông nền xanh có chữ P"],
     "Biển cấm dừng và đỗ có hai vạch đỏ chéo nhau; biển chỉ cấm đỗ có một vạch đỏ chéo."),
    ("Biển “Cấm đỗ xe” cho phép làm gì?", "Dừng xe trong thời gian ngắn để đón, trả người", ["Đỗ xe qua đêm", "Đỗ xe nếu bật đèn cảnh báo", "Không được dừng xe dù chỉ một giây"],
     "Biển cấm đỗ chỉ cấm đỗ xe. Dừng xe là đứng yên tạm thời trong một thời gian cần thiết; đỗ xe là đứng yên không giới hạn thời gian."),
    ("Dừng xe khác đỗ xe như thế nào?", "Dừng xe là đứng yên tạm thời; đỗ xe là đứng yên không giới hạn thời gian",
     ["Dừng xe là tắt máy; đỗ xe là để máy nổ", "Dừng xe chỉ được ban đêm; đỗ xe chỉ được ban ngày", "Hai khái niệm này giống nhau"],
     "Dừng xe là trạng thái đứng yên tạm thời trong một khoảng thời gian cần thiết đủ để đón, trả người, xếp dỡ hàng hóa. Đỗ xe là đứng yên không giới hạn thời gian."),
    ("Biển “Hạn chế tốc độ tối đa” có hiệu lực đến đâu?", "Đến biển hết hạn chế tốc độ tối đa hoặc biển hết tất cả các lệnh cấm",
     ["Chỉ trong 100 m sau biển", "Đến nơi giao nhau tiếp theo, kể cả khi có biển nhắc lại", "Chỉ khi có cảnh sát giao thông đứng gần"],
     "Biển hạn chế tốc độ có hiệu lực cho đến khi gặp biển hết hạn chế hoặc biển hết tất cả các lệnh cấm, hoặc biển hạn chế tốc độ khác."),
    ("Biển “Cấm đi ngược chiều” cấm điều gì?", "Cấm các loại xe đi vào theo chiều đặt biển", ["Cấm người đi bộ", "Cấm dừng xe", "Cấm xe đi theo cả hai chiều"],
     "Biển cấm đi ngược chiều có dạng tròn nền đỏ với vạch trắng nằm ngang: xe không được đi vào theo chiều đặt biển."),
    ("Biển “Đường cấm” khác biển “Cấm đi ngược chiều” như thế nào?", "Đường cấm cấm xe đi cả hai hướng; cấm đi ngược chiều chỉ cấm đi vào theo chiều đặt biển",
     ["Hai biển có cùng ý nghĩa", "Đường cấm chỉ cấm xe tải", "Cấm đi ngược chiều cấm cả hai hướng"],
     "Biển đường cấm (tròn trắng viền đỏ, không có hình vẽ) cấm mọi loại xe đi lại cả hai hướng, trừ xe ưu tiên theo luật định."),
    ("Gặp biển “Cấm vượt”, người lái ô tô phải làm gì?", "Không vượt xe cơ giới phía trước cho đến hết đoạn cấm", ["Chỉ được vượt bên phải", "Được vượt nếu bấm còi", "Được vượt nếu đường vắng"],
     "Biển cấm vượt cấm các loại xe cơ giới vượt nhau trong đoạn đường có hiệu lực của biển."),
    ("Biển “Hết tất cả các lệnh cấm” có ý nghĩa gì?", "Hết hiệu lực của các biển cấm đã đặt trước đó", ["Bắt đầu đường cao tốc", "Bắt đầu khu đông dân cư", "Cấm tất cả các loại xe"],
     "Biển hết tất cả các lệnh cấm báo cho biết hết đoạn đường áp dụng các biển cấm như cấm vượt, hạn chế tốc độ."),
    ("Biển “Cấm rẽ trái” có cấm quay đầu xe không?", "Không, biển cấm rẽ trái không có giá trị cấm quay đầu xe", ["Có, cấm cả quay đầu xe", "Có, cấm cả đi thẳng", "Chỉ cho quay đầu vào ban đêm"],
     "Theo QCVN 41:2024/BGTVT, biển cấm rẽ trái chỉ cấm rẽ trái, không có giá trị cấm quay đầu xe. Muốn cấm cả hai thì đặt biển “Cấm rẽ trái và quay đầu xe”."),
    ("Biển “Cấm quay đầu xe” có cấm rẽ trái không?", "Không, biển cấm quay đầu không cấm rẽ trái", ["Có, cấm cả rẽ trái", "Có, cấm cả rẽ phải", "Có, cấm cả đi thẳng"],
     "Biển cấm quay đầu xe chỉ cấm quay đầu, không cấm rẽ trái."),
]
C_TF = [
    "Biển báo cấm phần lớn có dạng [hình tròn viền đỏ|hình tam giác viền đỏ|hình vuông nền xanh|hình chữ nhật nền xanh]",
    "Biển cấm đỗ xe có [một vạch đỏ chéo|hai vạch đỏ chéo nhau|nền vàng|hình tam giác]",
    "Biển cấm dừng xe và đỗ xe có [hai vạch đỏ chéo nhau|một vạch đỏ chéo|hình mũi tên trắng|nền vàng]",
    "Biển cấm quay đầu xe [không cấm rẽ trái|cấm cả rẽ trái|cấm cả đi thẳng|cấm cả rẽ phải]",
    "Gặp biển cấm đỗ xe, người lái xe vẫn được [dừng xe tạm thời để đón trả người|đỗ xe qua đêm|đỗ xe nếu bật đèn cảnh báo|đỗ xe nếu có người ngồi trong xe]",
    "Biển hạn chế tốc độ tối đa có hiệu lực đến khi gặp [biển hết hạn chế tốc độ|nơi giao nhau tiếp theo|trạm xăng tiếp theo|cầu tiếp theo]",
    "Biển cấm vượt cấm các loại xe [cơ giới vượt nhau|thô sơ đi trên đường|dừng bên đường|bật đèn chiếu sáng]",
    ("Biển đường cấm cấm mọi loại xe đi lại cả hai hướng, trừ xe ưu tiên theo luật định", "Biển đường cấm chỉ cấm xe tải, ô tô con vẫn được đi"),
    ("Biển cấm đi ngược chiều cấm xe đi vào theo chiều đặt biển", "Biển cấm đi ngược chiều chỉ có hiệu lực vào ban đêm"),
    ("Biển cấm quay đầu xe không cấm rẽ trái", "Biển cấm quay đầu xe đồng thời cấm rẽ trái và rẽ phải"),
    ("Biển cấm rẽ trái không có giá trị cấm quay đầu xe", "Biển cấm rẽ trái đồng thời cấm quay đầu xe"),
    ("Dừng xe là đứng yên tạm thời trong một khoảng thời gian cần thiết", "Dừng xe và đỗ xe là hai khái niệm hoàn toàn giống nhau"),
    ("Tốc độ ghi trên biển hạn chế là tốc độ tối đa, không phải tốc độ bắt buộc", "Gặp biển hạn chế 60 km/h, xe phải chạy đúng 60 km/h"),
    ("Biển hết tất cả các lệnh cấm làm hết hiệu lực các biển cấm đặt trước đó", "Biển hết tất cả các lệnh cấm có nghĩa là cấm tất cả các loại xe"),
]

SPEED = [40, 50, 60, 80]


def speed_scene(R, lv):
    lim = R.choice(SPEED)
    v = lim + R.choice([-15, -10, -5, -3, 0, 4, 7, 9, 12, 15, 18, 22, 25, 30, 38])
    if v <= 5:
        return None
    k = R.randrange(3)
    sg = S.one("toc-do-%d" % lim)
    if k == 0:
        a = "Có, vượt quá %d km/h" % (v - lim) if v > lim else "Không, vẫn trong tốc độ cho phép"
        w = pick3(R, ["Không, vẫn trong tốc độ cho phép"] + ["Có, vượt quá %d km/h" % x for x in sorted({abs(v - lim) + 5, abs(v - lim) + 10, max(1, abs(v - lim) - 3), lim // 10, 5})], a)
        return item(sg + "Sau biển này, đồng hồ tốc độ của em chỉ %d km/h. Em có chạy quá tốc độ không?" % v, a, w,
                    "Số trên biển là tốc độ tối đa: %d km/h. Em chạy %d km/h, %s." % (lim, v, "là quá tốc độ" if v > lim else "vẫn trong giới hạn"))
    if k == 1:
        a = "%d km/h" % lim
        w = pick3(R, ["%d km/h" % x for x in SPEED + [30, 70, 90, 100] if x != lim], a)
        return item(sg + "Sau biển này, ô tô được chạy với tốc độ tối đa là bao nhiêu?", a, w, "Biển cho biết không được chạy quá %d km/h." % lim)
    a = "Giảm xuống %d km/h hoặc thấp hơn" % lim if v > lim else "Đi tiếp, không chạy quá %d km/h" % lim
    w = pick3(R, [a, "Giữ %d km/h vì đường vắng" % max(v, lim + 10), "Tăng lên %d km/h cho kịp dòng xe" % (lim + 10),
                  "Chỉ giảm tốc khi thấy cảnh sát giao thông", "Tăng lên %d km/h nếu không có xe khác" % (lim + 20)], a)
    return item(sg + "Em đang chạy %d km/h thì gặp biển này. Em làm gì?" % v, a, w,
                "Tốc độ tối đa là %d km/h; phải tuân theo dù đường vắng hay không có cảnh sát." % lim)


WANT = [("dừng lại cho một người khách xuống xe, em vẫn ngồi trên xe", True), ("dừng lại đón con đang đứng chờ bên đường", True),
        ("để xe một tiếng để vào ngân hàng", False), ("để xe rồi đi ăn sáng", False), ("để xe qua đêm", False),
        ("dừng một phút lấy hành lý, em vẫn đứng cạnh xe", True), ("để xe cả buổi chiều để đi làm", False)]


def halt_scene(R, lv):
    want, brief = R.choice(WANT)
    if R.random() < 0.5:
        k, nm = "cam-do", "Cấm đỗ xe"
        ok = brief
    else:
        k, nm = "cam-dung-do", "Cấm dừng xe và đỗ xe"
        ok = False
    a = "Được" if ok else "Không được"
    why = ("Biển cấm đỗ chỉ cấm đỗ xe; dừng xe tạm thời, người lái vẫn ở bên xe thì được phép." if (ok and k == "cam-do") else
           "Biển này cấm cả dừng xe lẫn đỗ xe, kể cả dừng ngắn để đón trả người." if k == "cam-dung-do" else
           "Để xe rồi rời đi là đỗ xe, mà biển cấm đỗ xe.")
    w = [x for x in ["Được", "Không được", "Chỉ được nếu bật đèn cảnh báo nguy hiểm", "Chỉ được vào ban đêm"] if x != a]
    return item(S.one(k) + "Ở đây có biển “%s”. Em muốn %s. Có được không?" % (nm, want), a, w, why)


TURN = [("cam-re-trai", "Đi thẳng, rẽ phải hoặc quay đầu, nhưng không rẽ trái"), ("cam-re-phai", "Đi thẳng hoặc rẽ trái"),
        ("cam-quay-dau", "Đi thẳng, rẽ trái hoặc rẽ phải, nhưng không quay đầu")]


def turn_scene(R, lv):
    k, a = R.choice(TURN)
    dest = R.choice(["về nhà", "ra chợ", "đến trường", "đến bệnh viện", "đến trạm xăng", "vào trung tâm"])
    w = pick3(R, [x[1] for x in TURN] + ["Làm theo ý mình nếu không có xe", "Rẽ nếu bật đèn cảnh báo nguy hiểm", "Chỉ được quay đầu xe"], a)
    return item(S.one(k) + "Em đang đi %s thì đến nơi giao nhau có biển này. Em được làm gì?" % dest, a, w,
                "Biển “%s”: %s. Lưu ý: biển cấm rẽ trái không cấm quay đầu, biển cấm quay đầu không cấm rẽ trái." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"]))


def km_ok(R, lv):
    lim = R.choice(SPEED)
    s_ = R.choice([d for d in (5, 10, 15, 20, 30, 40) if d * 60 % lim == 0])
    t = s_ * 60 // lim
    a = "Khoảng %d phút" % t
    w = pick3(R, ["Khoảng %d phút" % x for x in sorted({t * 2, max(1, t // 2), t + 5, max(1, t - 4), s_, t + 10})], a)
    return item(S.one("toc-do-%d" % lim) + "Đoạn đường có biển này dài %d km. Nếu chạy đều đúng tốc độ tối đa, em đi hết đoạn đường trong bao lâu?" % s_, a, w,
                "Thời gian = quãng đường ÷ tốc độ = %d ÷ %d giờ = %d phút." % (s_, lim, t))


# ================================================================ biển báo nguy hiểm
N_QA = [
    ("Biển báo nguy hiểm và cảnh báo có hình dạng, màu sắc như thế nào?", "Hình tam giác đều, viền đỏ, nền vàng, hình vẽ màu đen",
     ["Hình tròn, viền đỏ, nền trắng", "Hình tròn, nền xanh lam", "Hình vuông, nền xanh lam"],
     "Biển báo nguy hiểm báo trước tình huống nguy hiểm. Chúng có dạng tam giác đều, viền đỏ, nền vàng, hình vẽ màu đen."),
    ("Mục đích của biển báo nguy hiểm là gì?", "Báo trước tính chất nguy hiểm trên đường để người lái xe chủ động phòng ngừa",
     ["Cấm người lái xe làm một việc", "Bắt buộc phải đi theo một hướng", "Chỉ dẫn hướng đi đến các thành phố"],
     "Biển nguy hiểm không cấm điều gì; nó báo trước để người lái xe giảm tốc độ và chú ý."),
    ("Gặp biển “Giao nhau với đường sắt không có rào chắn”, người lái xe phải làm gì?", "Giảm tốc độ, dừng lại quan sát hai phía, khi không có tàu mới đi qua",
     ["Tăng tốc để qua nhanh", "Bấm còi rồi đi qua không cần dừng", "Bám sát xe phía trước để đi qua"],
     "Tại nơi giao nhau với đường sắt, tàu hỏa luôn được ưu tiên. Không có rào chắn thì phải tự quan sát kỹ hai phía."),
    ("Tại nơi đường bộ giao với đường sắt, phương tiện nào được quyền ưu tiên đi trước?", "Phương tiện giao thông đường sắt",
     ["Xe đến trước", "Xe đi từ bên phải", "Xe ô tô con"], "Tại nơi giao nhau giữa đường bộ và đường sắt, phương tiện đường sắt được quyền ưu tiên đi trước."),
    ("Xe bị hỏng ngay trên đường sắt, tàu đang đến. Việc đầu tiên phải làm là gì?", "Đưa tất cả mọi người ra khỏi xe và xa khỏi đường ray",
     ["Cố khởi động lại xe nhiều lần", "Ngồi trong xe chờ xe cứu hộ", "Đẩy xe khi mọi người vẫn ngồi trong xe"],
     "Tính mạng con người quan trọng nhất. Đưa mọi người ra xa đường ray, rồi báo cho nhân viên đường sắt hoặc gọi 113."),
    ("Khi xuống dốc dài, nên sử dụng phanh như thế nào?", "Về số thấp để dùng phanh động cơ, kết hợp phanh chân khi cần",
     ["Về số 0 (số mo) cho xe trôi", "Đạp phanh chân liên tục suốt dốc", "Kéo phanh tay để xuống dốc"],
     "Đạp phanh chân liên tục khiến phanh nóng và có thể mất tác dụng. Số thấp giúp phanh động cơ hãm xe."),
    ("Gặp biển “Đường trơn”, người lái xe phải tránh làm gì?", "Phanh gấp, đánh lái gấp và tăng ga đột ngột",
     ["Giảm tốc độ", "Tăng khoảng cách với xe trước", "Giữ chặt vô lăng bằng hai tay"],
     "Trên đường trơn, bánh xe dễ trượt; mọi thao tác gấp đều có thể làm xe mất lái."),
    ("Gặp biển “Trẻ em”, người lái xe nên làm gì?", "Giảm tốc độ và sẵn sàng dừng lại khi trẻ em chạy ra đường",
     ["Bấm còi liên tục để trẻ em tránh", "Tăng tốc để qua nhanh khu vực", "Đi vào giữa đường"],
     "Trẻ em có thể chạy ra đường bất ngờ, nhất là gần trường học. Phải đi với tốc độ có thể dừng lại ngay."),
    ("Gặp biển “Giao nhau với đường ưu tiên”, em phải nhường đường cho ai?", "Xe đi trên đường ưu tiên", ["Xe đi từ đường nhánh", "Xe đến sau em", "Xe máy đi phía sau em"],
     "Biển hình tam giác ngược báo phía trước giao nhau với đường ưu tiên: xe đi trên đường ưu tiên được đi trước."),
    ("Gặp biển “Giao nhau của các tuyến đường cùng cấp” (không có đường ưu tiên), phải nhường đường cho xe nào?", "Xe đi đến từ bên phải",
     ["Xe đi đến từ bên trái", "Xe to hơn", "Xe chạy nhanh hơn"],
     "Tại nơi giao nhau không có báo hiệu đi theo vòng xuyến và không có đường ưu tiên, phải nhường đường cho xe đi đến từ bên phải."),
    ("Biển “Gia súc” thường đặt ở đâu và người lái xe nên làm gì?", "Nơi gia súc hay qua đường; giảm tốc độ và không bấm còi dọa gia súc",
     ["Trong khu đô thị; tăng tốc độ", "Trên đường cao tốc; bật đèn pha", "Trước trạm xăng; dừng xe"],
     "Gia súc có thể hoảng sợ khi bị bấm còi và chạy ra đường. Đi chậm và chờ chúng qua."),
]
N_TF = [
    "Biển báo nguy hiểm có dạng [tam giác đều viền đỏ nền vàng|hình tròn viền đỏ nền trắng|hình tròn nền xanh|hình vuông nền xanh]",
    "Tại nơi giao nhau với đường sắt, quyền ưu tiên đi trước thuộc về [phương tiện đường sắt|xe đến trước|xe đi từ bên phải|xe ô tô con]",
    "Tại nơi giao nhau cùng cấp không có báo hiệu, phải nhường đường cho xe đi đến từ bên [phải|trái|sau|trên cầu]",
    "Khi xuống dốc dài, để phanh không bị nóng, người lái xe nên [về số thấp|về số 0|đạp phanh liên tục|kéo phanh tay]",
    "Biển “Chỗ ngoặt nguy hiểm vòng bên trái” báo phía trước đường cong vòng sang [trái|phải|xuống dốc|lên dốc]",
    "Biển tam giác ngược viền đỏ báo phía trước giao nhau với [đường ưu tiên|đường sắt|đường cụt|đường cao tốc]",
    ("Biển báo nguy hiểm không cấm điều gì mà báo trước để người lái xe chủ động phòng ngừa", "Gặp biển báo nguy hiểm, xe nào cũng phải dừng hẳn lại"),
    ("Trên đường trơn, phanh gấp có thể làm xe bị trượt", "Trên đường trơn, cách dừng xe an toàn nhất là phanh gấp"),
    ("Gặp biển trẻ em, người lái xe phải đi chậm và sẵn sàng dừng lại", "Gặp biển trẻ em, người lái xe nên bấm còi liên tục để trẻ em tránh"),
    ("Khi rào chắn đường sắt đang đóng, người lái xe phải dừng lại", "Khi rào chắn đường sắt đang đóng xuống, có thể tăng tốc để qua kịp"),
    ("Xe hỏng trên đường ray thì trước tiên phải đưa mọi người ra khỏi xe", "Xe hỏng trên đường ray thì mọi người nên ngồi yên trong xe"),
    ("Gặp biển công trường, phải giảm tốc độ và chú ý công nhân", "Gặp biển công trường, nên tăng tốc để qua nhanh khu vực thi công"),
    ("Trước khi vào hầm phải bật đèn chiếu sáng", "Trong hầm đường bộ không cần bật đèn vì có đèn chiếu sáng của hầm"),
]

HAZ = [("cong-phai", "Đường cong vòng sang phải"), ("cong-trai", "Đường cong vòng sang trái"), ("cong-lien", "Nhiều đoạn cong liên tiếp"),
       ("doc-xuong", "Một đoạn dốc xuống nguy hiểm"), ("doc-len", "Một đoạn dốc lên nguy hiểm"), ("khong-bang-phang", "Mặt đường lồi lõm"),
       ("tron", "Mặt đường có thể trơn trượt"), ("hep", "Đường bị hẹp cả hai bên"), ("cong-truong", "Công trường đang thi công"),
       ("den-tin-hieu-n", "Nơi giao nhau có đèn tín hiệu"), ("di-bo-n", "Nơi người đi bộ cắt ngang"), ("tre-em", "Khu vực có trẻ em qua lại"),
       ("xe-dap-n", "Nơi xe đạp cắt ngang"), ("gia-suc", "Gia súc có thể đi trên đường"), ("giao-nhau", "Nơi giao nhau cùng cấp"),
       ("vong-xuyen", "Nơi giao nhau có vòng xuyến"), ("duong-sat-rao", "Đường sắt có rào chắn"), ("duong-sat-khong-rao", "Đường sắt không có rào chắn"),
       ("go-giam-toc", "Gồ giảm tốc trên mặt đường"), ("ham", "Đường hầm phía trước"), ("hai-chieu", "Đường chuyển sang hai chiều"),
       ("nguy-hiem-khac", "Một nguy hiểm khác")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Biển này báo trước điều gì?", a, w, "Đây là %s: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def dist_time(R, lv):
    d = R.choice([50, 100, 150, 200, 250])
    v = R.choice([36, 40, 50, 54, 60, 72, 80, 90])
    k = R.choice(N_)
    ms = v / 3.6
    s = round(d / ms)
    if s < 2:
        return None
    a = "Khoảng %d giây" % s
    w = ["Khoảng %d giây" % x for x in sorted({max(1, s - 3), s + 3, s * 2, max(1, s // 2), s + 6}) if x != s]
    R.shuffle(w)
    return item(S.one(k) + "Em chạy %d km/h và thấy biển này cách chỗ nguy hiểm %d m. Nếu không giảm tốc độ, sau bao lâu em đến chỗ đó?" % (v, d),
                a, w[:3], "%d km/h ≈ %s m/giây (chia cho 3,6). %d ÷ %s ≈ %d giây." % (v, dec(ms), d, dec(ms), s))


def plate(R, lv):
    k = R.choice(N_)
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500])
    opts = ["Cách khoảng %d m phía trước" % x for x in (50, 100, 150, 200, 250, 300, 400, 500) if x != z]
    R.shuffle(opts)
    return item(S.one(k) + "Dưới biển này có biển phụ ghi “%d m”. Chỗ nguy hiểm ở đâu?" % z, "Cách khoảng %d m phía trước" % z, opts[:3],
                "Biển phụ ghi khoảng cách cho biết từ biển đến chỗ nguy hiểm còn khoảng %d m." % z)


PREP = [("một đoạn cong nguy hiểm", "Giảm tốc độ trước khi vào đường cong"), ("một đoạn dốc xuống dài", "Về số thấp và dùng phanh động cơ"),
        ("một gồ giảm tốc", "Giảm tốc độ rõ rệt trước gồ"), ("đường bị hẹp", "Quan sát xe đi ngược chiều trước khi vào đoạn hẹp"),
        ("nơi giao nhau với đường sắt", "Quan sát và lắng nghe xem có tàu đến không"), ("khu vực trường học", "Chú ý trẻ em có thể chạy ra đường"),
        ("đường trơn", "Tránh phanh gấp và đánh lái gấp"), ("đường hầm", "Bật đèn chiếu sáng và giảm tốc độ")]


def prep(R, lv):
    what, a = R.choice(PREP)
    w = pick3(R, [x[1] for x in PREP] + ["Tăng tốc để qua nhanh", "Bấm còi liên tục"], a)
    return item("Một biển báo nguy hiểm báo trước %s. Việc quan trọng nhất là gì?" % what, a, w,
                "Biển báo nguy hiểm báo trước để em kịp điều chỉnh cách lái. Với %s: %s." % (what, a[0].lower() + a[1:]))


def reaction(R, lv):
    v = R.choice([36, 45, 54, 63, 72, 81, 90, 108])
    t = R.choice([1, 1, 1.5, 2])
    d = round(v / 3.6 * t)
    a = "Khoảng %d m" % d
    w = ["Khoảng %d m" % x for x in sorted({round(v / 3.6), round(v * t), max(3, d - 8), d + 10, round(v / 10 * t)}) if x != d]
    R.shuffle(w)
    an = R.choice(["một con trâu", "một con bò", "một đàn vịt", "một con chó", "một đàn dê"])
    return item(S.one("gia-suc") + "Em chạy %d km/h thì thấy %s ra đường. Em mất %s giây mới đạp được phanh. Trong thời gian đó xe đi được bao xa?"
                % (v, an, dec(t, 1).replace(",0", "")), a, w[:3],
                "%d km/h ≈ %s m/giây. %s × %s ≈ %d m. Xe đi quãng đường này trước khi bắt đầu phanh." % (v, dec(v / 3.6), dec(v / 3.6), dec(t, 1).replace(",0", ""), d))


# ================================================================ biển hiệu lệnh và chỉ dẫn
H_QA = [
    ("Biển hiệu lệnh có hình dạng và màu sắc như thế nào?", "Hình tròn, nền xanh lam, hình vẽ màu trắng",
     ["Hình tròn, viền đỏ, nền trắng", "Hình tam giác, viền đỏ, nền vàng", "Hình vuông, nền xanh lam"],
     "Biển hiệu lệnh báo các hiệu lệnh phải thi hành. Chúng có dạng hình tròn, nền xanh lam, hình vẽ màu trắng."),
    ("Biển chỉ dẫn có hình dạng và màu sắc như thế nào?", "Hình vuông hoặc chữ nhật, nền xanh lam",
     ["Hình tròn, nền xanh lam", "Hình tam giác, nền vàng", "Hình tròn, viền đỏ"],
     "Biển chỉ dẫn cung cấp thông tin để định hướng: đường một chiều, nơi đỗ xe, bệnh viện, trạm xăng..."),
    ("Biển “Dừng lại” (STOP) bắt buộc người lái xe làm gì?", "Dừng hẳn trước vạch dừng rồi mới được đi tiếp",
     ["Chỉ giảm tốc độ, không cần dừng", "Dừng lại nếu có xe khác đến", "Bấm còi rồi đi tiếp"],
     "Biển Dừng lại bắt buộc mọi xe phải dừng hẳn trước vạch dừng, kể cả khi không có xe khác, rồi quan sát an toàn mới đi."),
    ("Biển “Bắt đầu đường ưu tiên” có hình dạng gì?", "Hình vuông đặt chéo (hình thoi), nền vàng, viền trắng",
     ["Hình tròn nền đỏ", "Hình tam giác ngược", "Hình bát giác màu đỏ"],
     "Biển bắt đầu đường ưu tiên là hình thoi màu vàng, viền trắng: xe đi trên đường này được ưu tiên tại nơi giao nhau."),
    ("Biển “Tốc độ tối thiểu cho phép” có ý nghĩa gì?", "Xe cơ giới không được chạy chậm hơn tốc độ ghi trên biển khi điều kiện cho phép",
     ["Không được chạy nhanh hơn tốc độ trên biển", "Chỉ xe tải phải chạy theo tốc độ trên biển", "Tốc độ khuyến nghị khi trời mưa"],
     "Biển tốc độ tối thiểu là biển hiệu lệnh nền xanh: khi đường thông thoáng, xe không được chạy chậm hơn mức này."),
    ("Biển “Bắt đầu khu đông dân cư” có ý nghĩa gì?", "Từ đây áp dụng các quy định trong khu đông dân cư, như tốc độ tối đa thấp hơn",
     ["Từ đây được chạy nhanh hơn", "Cấm ô tô đi vào", "Bắt đầu đường cao tốc"],
     "Trong khu đông dân cư, tốc độ tối đa thấp hơn: 60 km/h trên đường đôi, 50 km/h trên đường hai chiều không có dải phân cách."),
    ("Biển “Đường một chiều” cho biết điều gì?", "Xe chỉ được đi theo chiều mũi tên", ["Cấm đi thẳng", "Bắt đầu đường ưu tiên", "Phải rẽ phải"],
     "Biển đường một chiều là biển chỉ dẫn nền xanh có mũi tên: xe chỉ được đi theo chiều đó."),
    ("Trên đường cao tốc, người lái xe KHÔNG được làm gì?", "Quay đầu xe, lùi xe hoặc dừng đỗ trên làn xe chạy",
     ["Chạy theo tốc độ ghi trên biển", "Giữ khoảng cách an toàn", "Ra khỏi cao tốc ở lối ra"],
     "Trên đường cao tốc cấm quay đầu, lùi xe, đi ngược chiều và dừng, đỗ xe trên làn xe chạy."),
    ("Gặp biển “Hướng phải đi vòng chướng ngại vật sang phải”, em đi thế nào?", "Đi về phía bên phải của chướng ngại vật hoặc dải phân cách",
     ["Đi về phía bên trái chướng ngại vật", "Dừng lại chờ cảnh sát hướng dẫn", "Quay đầu xe"],
     "Đây là biển hiệu lệnh: xe phải đi vòng sang phải theo mũi tên."),
    ("Tại vòng xuyến có biển “Nơi giao nhau chạy theo vòng xuyến”, xe đi theo chiều nào?", "Ngược chiều kim đồng hồ, theo mũi tên trên biển",
     ["Cùng chiều kim đồng hồ", "Theo chiều tùy ý", "Đi thẳng qua giữa đảo"],
     "Ở Việt Nam xe đi bên phải, nên xe chạy vòng ngược chiều kim đồng hồ quanh đảo giao thông và nhường xe đến từ bên trái."),
]
H_TF = [
    "Biển hiệu lệnh có dạng hình tròn, nền [xanh lam|vàng|đỏ|trắng viền đỏ]",
    "Biển chỉ dẫn có dạng hình vuông hoặc chữ nhật, nền [xanh lam|vàng|đỏ|đen]",
    "Biển bắt đầu đường ưu tiên có dạng [hình thoi màu vàng|hình tròn màu đỏ|hình tam giác ngược|hình bát giác]",
    "Biển Dừng lại có dạng [hình bát giác màu đỏ|hình tam giác ngược|hình tròn nền xanh|hình vuông nền xanh]",
    "Tại vòng xuyến, xe chạy vòng [ngược chiều kim đồng hồ|cùng chiều kim đồng hồ|theo chiều tùy ý|thẳng qua đảo]",
    "Biển tốc độ tối thiểu là biển [hiệu lệnh nền xanh|cấm viền đỏ|nguy hiểm nền vàng|chỉ dẫn nền xanh lá]",
    ("Biển Dừng lại bắt buộc dừng hẳn kể cả khi không có xe khác", "Gặp biển Dừng lại, nếu đường vắng thì chỉ cần giảm tốc độ"),
    ("Trên đường cao tốc cấm quay đầu xe và lùi xe", "Trên đường cao tốc được lùi xe nếu lỡ lối ra"),
    ("Biển đường một chiều cho biết xe chỉ được đi theo chiều mũi tên", "Biển đường một chiều cấm tất cả các loại xe"),
    ("Biển hết khu đông dân cư cho biết từ đó áp dụng tốc độ ngoài khu đông dân cư", "Biển hết khu đông dân cư cho biết cấm ô tô đi tiếp"),
    ("Đi trên đường ưu tiên, tại nơi giao nhau xe từ đường khác phải nhường đường", "Đi trên đường ưu tiên thì không cần quan sát ở nơi giao nhau"),
    ("Biển hiệu lệnh báo điều bắt buộc phải làm theo", "Biển hiệu lệnh chỉ là lời khuyên, không bắt buộc"),
]

DIRS = [("đến bệnh viện", "benh-vien"), ("đổ xăng", "tram-xang"), ("tìm chỗ đỗ xe", "do-xe"), ("quay đầu xe", "quay-dau"),
        ("tìm trạm xe buýt", "tram-xe-buyt"), ("đi đúng làn để rẽ phải", "huong-lan")]


def need(R, lv):
    what, k = R.choice(DIRS)
    order = [k] + R.sample([x for x in I_ + H_ if x != k], 3)
    R.shuffle(order)
    i = order.index(k)
    it = item("Em muốn %s. Biển nào giúp em?%s" % (what, S.board(order)), "ABCD"[i], [x for x in "ABCD" if x != "ABCD"[i]],
              "Đáp án %s: %s, nghĩa là %s." % ("ABCD"[i], Q.nm(k), S.SIGNS[k]["meaning"]))
    it["key"] = "need," + ",".join(order)
    return it


AREA = [("trong khu đông dân cư, đường đôi (có dải phân cách giữa)", "60 km/h"), ("trong khu đông dân cư, đường hai chiều không có dải phân cách giữa", "50 km/h"),
        ("ngoài khu đông dân cư, đường đôi, ô tô con", "90 km/h"), ("ngoài khu đông dân cư, đường hai chiều không có dải phân cách giữa, ô tô con", "80 km/h"),
        ("trên đường cao tốc, khi không có biển báo tốc độ thấp hơn", "120 km/h")]


def area_speed(R, lv):
    sit, a = R.choice(AREA)
    k = "dong-dan-cu" if "trong khu" in sit else "het-dong-dan-cu" if "ngoài" in sit else "cao-toc"
    w = pick3(R, [x[1] for x in AREA] + ["40 km/h", "70 km/h", "100 km/h"], a)
    return item(S.one(k) + "Em lái ô tô con %s, không có biển hạn chế tốc độ riêng. Tốc độ tối đa là bao nhiêu?" % sit, a, w,
                "Tốc độ tối đa của ô tô: trong khu đông dân cư 60 km/h (đường đôi) hoặc 50 km/h (đường hai chiều); ngoài khu đông dân cư ô tô con 90 km/h (đường đôi) "
                "hoặc 80 km/h (đường hai chiều); đường cao tốc không quá 120 km/h.")


# ================================================================ đèn, người điều khiển, vạch kẻ đường
M_QA = [
    ("Thứ tự chấp hành báo hiệu đường bộ nào đúng?", "Người điều khiển giao thông, đèn tín hiệu, biển báo, vạch kẻ đường",
     ["Biển báo, đèn tín hiệu, vạch kẻ đường, người điều khiển giao thông", "Đèn tín hiệu, người điều khiển giao thông, vạch kẻ đường, biển báo",
      "Vạch kẻ đường, biển báo, người điều khiển giao thông, đèn tín hiệu"],
     "Khi các báo hiệu khác nhau, phải chấp hành hiệu lệnh của người điều khiển giao thông trước, rồi đến đèn tín hiệu, biển báo, vạch kẻ đường."),
    ("Khi đèn vàng bật sáng, người lái xe phải làm gì?", "Dừng trước vạch dừng; nếu đã đi quá vạch dừng thì được đi tiếp",
     ["Tăng tốc để qua trước khi đèn đỏ", "Dừng ngay lập tức dù đang ở giữa nơi giao nhau", "Bấm còi rồi đi tiếp"],
     "Đèn vàng báo phải dừng trước vạch dừng; chỉ được đi tiếp nếu đã đi quá vạch dừng."),
    ("Đèn vàng nhấp nháy có ý nghĩa gì?", "Được đi nhưng phải giảm tốc độ, chú ý quan sát và nhường đường",
     ["Phải dừng hẳn rồi mới được đi", "Được đi nhanh vì không có ai", "Đèn bị hỏng, không cần chú ý"],
     "Đèn vàng nhấp nháy cho phép đi, nhưng phải giảm tốc độ, quan sát và nhường người đi bộ, xe khác theo quy tắc."),
    ("Người điều khiển giao thông giơ tay thẳng đứng có ý nghĩa gì?", "Người tham gia giao thông ở tất cả các hướng phải dừng lại",
     ["Xe ở mọi hướng được đi", "Chỉ xe phía trước phải dừng", "Chỉ người đi bộ được đi"],
     "Tay giơ thẳng đứng: mọi người tham gia giao thông ở các hướng phải dừng lại."),
    ("Người điều khiển giao thông dang ngang hai tay có ý nghĩa gì?", "Xe ở phía trước và phía sau phải dừng; xe ở bên phải và bên trái được đi",
     ["Xe ở mọi hướng phải dừng", "Xe ở phía trước và phía sau được đi", "Chỉ xe ưu tiên được đi"],
     "Hai tay hoặc một tay dang ngang: người ở phía trước và phía sau người điều khiển phải dừng; người ở bên phải và bên trái được đi."),
    ("Vạch kẻ đường màu vàng ở giữa đường dùng để làm gì?", "Phân chia hai chiều xe chạy ngược chiều nhau",
     ["Phân chia các làn xe cùng chiều", "Chỉ nơi đỗ xe", "Chỉ nơi người đi bộ qua đường"],
     "Vạch màu vàng phân chia hai chiều xe chạy ngược nhau; vạch màu trắng phân chia các làn xe cùng chiều."),
    ("Vạch liền ở giữa đường có ý nghĩa gì?", "Không được đè lên hay vượt qua vạch", ["Được vượt qua khi đường vắng", "Chỉ là vạch trang trí", "Được vượt qua khi bấm còi"],
     "Vạch liền không cho phép xe cắt qua; vạch đứt cho phép cắt qua khi bảo đảm an toàn."),
    ("Khi đèn đỏ đang sáng, xe có được rẽ phải không?", "Chỉ được rẽ khi có biển báo hoặc đèn tín hiệu cho phép",
     ["Luôn được rẽ phải", "Được rẽ nếu bấm còi", "Được rẽ nếu không có cảnh sát"],
     "Đèn đỏ là tín hiệu dừng. Chỉ được rẽ phải khi có biển báo hiệu hoặc đèn mũi tên cho phép."),
    ("Biển báo tạm thời và biển báo cố định có ý nghĩa khác nhau thì làm theo biển nào?", "Biển báo tạm thời",
     ["Biển báo cố định", "Biển nào đặt cao hơn", "Tùy người lái xe chọn"],
     "Khi biển báo tạm thời và biển báo cố định có ý nghĩa khác nhau, phải chấp hành biển báo tạm thời."),
    ("Vạch vằn ngựa (các vạch trắng song song kẻ ngang đường) dùng để làm gì?", "Chỉ nơi dành cho người đi bộ qua đường",
     ["Chỉ nơi được đỗ xe", "Chỉ làn xe buýt", "Chỉ nơi được quay đầu xe"],
     "Gặp vạch đi bộ qua đường, phải giảm tốc độ và nhường đường cho người đi bộ đang qua."),
]
M_TF = [
    "Người điều khiển giao thông giơ tay thẳng đứng thì xe ở [tất cả các hướng|chỉ phía trước|chỉ bên phải|chỉ bên trái] phải dừng lại",
    "Khi đèn vàng sáng, xe đã đi quá vạch dừng thì [được đi tiếp|phải lùi lại|phải dừng ngay giữa ngã tư|phải bấm còi]",
    "Vạch màu vàng ở giữa đường phân chia [hai chiều xe chạy ngược nhau|các làn xe cùng chiều|nơi đỗ xe|làn xe buýt]",
    "Vạch màu trắng giữa các làn phân chia [các làn xe cùng chiều|hai chiều ngược nhau|nơi dừng xe buýt|đường người đi bộ]",
    "Hiệu lệnh của [người điều khiển giao thông|đèn tín hiệu|biển báo|vạch kẻ đường] có hiệu lực cao nhất",
    "Khi biển tạm thời và biển cố định khác nhau, phải chấp hành biển [tạm thời|cố định|lớn hơn|cũ hơn]",
    ("Đèn vàng nhấp nháy cho phép đi nhưng phải giảm tốc độ và chú ý quan sát", "Đèn vàng nhấp nháy bắt buộc mọi xe phải dừng hẳn"),
    ("Không được đè lên hay vượt qua vạch liền ở giữa đường", "Vạch liền ở giữa đường được vượt qua khi không có xe ngược chiều"),
    ("Đèn đỏ là tín hiệu dừng lại", "Đèn đỏ cho phép đi nếu đường vắng"),
    ("Khi đèn xanh, xe rẽ phải phải nhường đường cho người đi bộ đang qua đường", "Khi đèn xanh, xe rẽ phải không cần để ý người đi bộ"),
    ("Đèn tín hiệu xanh cho phép đi nhưng vẫn phải quan sát an toàn", "Khi đèn xanh, xe được đi ngay dù trong nơi giao nhau còn kẹt xe"),
]

GO = "Đi tiếp nhưng chú ý quan sát, vì xe đã qua vạch dừng"
STOPL = "Dừng lại trước vạch dừng"


def yellow(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    if R.random() < 0.6:
        d = R.choice([10, 15, 20, 25, 30, 40, 50, 60, 80])
        pos, a = "xe còn cách vạch dừng khoảng %d m" % d, STOPL
    else:
        d = R.choice([1, 2, 3, 4, 5])
        pos, a = "đầu xe vừa đi qua vạch dừng khoảng %d m" % d, GO
    w = pick3(R, [GO, STOPL, "Tăng tốc để qua trước khi đèn đỏ", "Lùi xe lại sau vạch dừng", "Bấm còi liên tục rồi đi tiếp"], a)
    return item(S.light_svg([None, "on", None]) + "Em chạy %d km/h thì đèn chuyển sang vàng khi %s. Em làm gì?" % (v, pos),
                a, w, "Đèn vàng báo phải dừng trước vạch dừng; chỉ khi đã đi quá vạch dừng thì được đi tiếp. Không được tăng tốc để vượt đèn.")


AGENT = [("giơ tay thẳng đứng", "Dừng lại"), ("dang ngang hai tay và đứng quay mặt về phía em", "Dừng lại"),
         ("dang ngang hai tay và đứng quay lưng về phía em", "Dừng lại"), ("dang ngang hai tay, em đứng ở bên trái người đó", "Được đi"),
         ("dang ngang hai tay, em đứng ở bên phải người đó", "Được đi")]


def agent(R, lv):
    pos, a = R.choice(AGENT)
    light = R.choice(["", " Đèn tín hiệu đang xanh.", " Đèn tín hiệu đang đỏ."])
    w = pick3(R, ["Dừng lại", "Được đi", "Làm theo đèn tín hiệu", "Bấm còi xin đường rồi đi", "Quay đầu xe"], a)
    return item("Một cảnh sát giao thông đang điều khiển ở ngã tư và %s.%s Em phải làm gì?" % (pos, light), a, w,
                "Hiệu lệnh của người điều khiển giao thông có hiệu lực cao hơn đèn tín hiệu. Tay giơ thẳng đứng: mọi hướng dừng. "
                "Dang ngang tay: phía trước và phía sau dừng, bên phải và bên trái được đi.")


ARROWS = [("Đèn đỏ đang sáng nhưng có đèn mũi tên xanh chỉ sang phải; em muốn rẽ phải", "Rẽ phải thận trọng theo mũi tên, nhường người đi bộ"),
          ("Đèn đỏ đang sáng, có đèn mũi tên xanh chỉ sang phải; em muốn đi thẳng", "Dừng lại chờ đèn xanh"),
          ("Đèn đỏ đang sáng, không có mũi tên hay biển nào cho phép; em muốn rẽ phải", "Dừng lại chờ đèn xanh"),
          ("Đèn đỏ đang sáng và có biển phụ cho phép rẽ phải; em muốn rẽ phải", "Rẽ phải thận trọng, nhường người đi bộ và xe khác")]


def arrows(R, lv):
    sit, a = R.choice(ARROWS)
    w = pick3(R, [x[1] for x in ARROWS] + ["Đi nếu không có xe", "Bấm còi rồi đi"], a)
    return item("%s. Em làm gì?" % sit, a, w,
                "Đèn mũi tên xanh cho phép đi theo hướng mũi tên. Khi đèn đỏ, chỉ được rẽ nếu có đèn hoặc biển báo cho phép.")


ORDER = [("đèn xanh nhưng cảnh sát giao thông giơ tay thẳng đứng", "Dừng lại theo hiệu lệnh của cảnh sát"),
         ("biển cố định ghi 60 km/h nhưng biển tạm thời của công trường ghi 40 km/h", "Chạy không quá 40 km/h theo biển tạm thời"),
         ("vạch kẻ cho phép rẽ trái nhưng có biển cấm rẽ trái", "Không rẽ trái, làm theo biển báo"),
         ("đèn tắt, cảnh sát ra hiệu cho em đi", "Đi theo hiệu lệnh của cảnh sát")]


def priority(R, lv):
    sit, a = R.choice(ORDER)
    w = pick3(R, [x[1] for x in ORDER] + ["Làm theo báo hiệu nào thuận tiện hơn", "Dừng lại chờ đến khi mọi báo hiệu giống nhau"], a)
    return item("Tại một nơi giao nhau có %s. Em làm gì?" % sit, a, w,
                "Thứ tự hiệu lực: người điều khiển giao thông, đèn tín hiệu, biển báo, vạch kẻ đường. Biển tạm thời có hiệu lực hơn biển cố định.")


UNITS = [
    U("bien-bao-cam", 1, "Biển báo cấm: hạn chế tốc độ, cấm rẽ, cấm dừng và đỗ xe", "Biển báo cấm",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về biển báo cấm: đường cấm, cấm đi ngược chiều, hạn chế tốc độ, cấm rẽ, cấm quay đầu, cấm dừng và đỗ xe.",
      "Biển tròn viền đỏ cho biết điều bị cấm", "Ý nghĩa từng biển cấm, khác nhau giữa dừng xe và đỗ xe, và biển cấm rẽ trái có cấm quay đầu không.",
      "Biển báo cấm theo Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ",
      ["<b>Biển báo cấm</b> phần lớn là hình tròn <b>viền đỏ</b>, nền trắng, hình vẽ màu đen. Có vạch đỏ chéo nghĩa là điều trong hình bị cấm.",
       "<b>Dừng xe</b> là đứng yên tạm thời; <b>đỗ xe</b> là đứng yên không giới hạn thời gian. Biển cấm đỗ có một vạch chéo; biển cấm dừng và đỗ có hai vạch chéo.",
       "<b>Biển cấm rẽ trái không cấm quay đầu xe</b>, và biển cấm quay đầu không cấm rẽ trái. Muốn cấm cả hai phải có biển “Cấm rẽ trái và quay đầu xe”."],
      [("Biển ghi 60 và đồng hồ tốc độ chỉ 72 km/h. Em có chạy quá tốc độ không?", ["72 − 60 = 12", "Chạy quá 12 km/h"], "Có, quá 12 km/h")],
      ["Đỗ xe ở nơi có biển cấm đỗ vì nghĩ “chỉ một lát”.", "Hiểu tốc độ trên biển là tốc độ bắt buộc.", "Rẽ trái ở nơi có biển cấm quay đầu vì nghĩ hai biển giống nhau."],
      [("Biển cấm đỗ xe có cho phép dừng xe không?", "Có. Được dừng xe tạm thời để đón, trả người, nhưng không được đỗ xe."),
       ("Biển hạn chế tốc độ có hiệu lực đến đâu?", "Đến khi gặp biển hết hạn chế tốc độ, biển hết tất cả các lệnh cấm hoặc một biển hạn chế tốc độ khác.")],
      dict(qa=C_QA, tf=C_TF, topic="biển báo cấm"),
      [(12, ctx(Q.meaning(C_), GEN)), (10, ctx(Q.action(C_), GEN)), (7, Q.name(C_)), (10, Q.pick(C_, ALL)), (5, Q.odd_kind(C_, ALL)),
       (5, Q.pair(C_)), (4, Q.group_of(ALL)), (4, Q.shape), (18, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (12, ctx(turn_scene, GEN)),
       (8, ctx(km_ok, GEN))]),
    U("bien-bao-nguy-hiem", 2, "Biển báo nguy hiểm: đường cong, giao nhau, đường sắt và trẻ em", "Biển báo nguy hiểm",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về biển báo nguy hiểm và cảnh báo: đường cong, giao nhau, đường sắt, dốc, đường trơn, trẻ em và gia súc.",
      "Tam giác viền đỏ, nền vàng báo trước nguy hiểm", "Mỗi biển nguy hiểm báo điều gì, cách chuẩn bị từ xa và cách qua nơi giao nhau với đường sắt.",
      "Biển báo nguy hiểm và cảnh báo theo Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ",
      ["<b>Biển báo nguy hiểm</b> là hình tam giác <b>viền đỏ, nền vàng</b>. Biển không cấm điều gì mà báo trước để em giảm tốc độ và chú ý.",
       "Biển đặt <b>trước</b> chỗ nguy hiểm; biển phụ có thể ghi khoảng cách. Gặp đường cong, dốc, đường hẹp, trường học thì giảm tốc độ từ sớm.",
       "Tại nơi giao nhau với <b>đường sắt</b>, tàu luôn được đi trước. Không có rào chắn thì dừng lại, quan sát hai phía rồi mới đi."],
      [("Em chạy 72 km/h, biển cách chỗ nguy hiểm 200 m. Sau bao lâu em đến đó?", ["72 ÷ 3,6 = 20 m/giây", "200 ÷ 20 = 10 giây"], "Khoảng 10 giây")],
      ["Chờ thấy nguy hiểm rồi mới giảm tốc độ.", "Đánh lái gấp khi gặp gia súc trên đường.", "Cố vượt qua đường sắt vì nghĩ tàu “còn xa”."],
      [("Biển báo nguy hiểm có bắt buộc dừng xe không?", "Không. Biển báo trước nguy hiểm; em phải tự điều chỉnh: chú ý hơn và giảm tốc độ khi cần."),
       ("Biển tam giác ngược khác biển tam giác thường thế nào?", "Biển tam giác ngược báo phía trước giao nhau với đường ưu tiên: em phải nhường xe trên đường ưu tiên.")],
      dict(qa=N_QA, tf=N_TF, topic="biển báo nguy hiểm"),
      [(14, ctx(Q.meaning(N_), GEN)), (10, ctx(Q.action(N_), GEN)), (8, ctx(Q.name(N_), GEN)), (12, Q.pick(N_, ALL)), (8, Q.odd_kind(N_, ALL)),
       (6, Q.pair(N_)), (10, ctx(hazard, WX)), (12, ctx(dist_time, GEN)), (8, ctx(plate, GEN)), (10, ctx(prep, WX)), (8, ctx(reaction, WX))]),
    U("bien-hieu-lenh-va-chi-dan", 3, "Biển hiệu lệnh và biển chỉ dẫn: STOP, đường ưu tiên, khu đông dân cư", "Biển hiệu lệnh và chỉ dẫn",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về biển hiệu lệnh và biển chỉ dẫn: Dừng lại, hướng đi phải theo, vòng xuyến, đường ưu tiên, đường một chiều, khu đông dân cư và cao tốc.",
      "Tròn nền xanh là bắt buộc; vuông nền xanh là chỉ dẫn", "Biển nào bắt buộc phải làm theo, biển nào chỉ dẫn, và tốc độ tối đa trong và ngoài khu đông dân cư.",
      "Biển hiệu lệnh và biển chỉ dẫn theo Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ",
      ["<b>Biển hiệu lệnh</b> là hình tròn <b>nền xanh lam</b>: điều bắt buộc phải làm, như hướng đi phải theo hay tốc độ tối thiểu. Riêng biển <b>Dừng lại</b> là hình bát giác màu đỏ.",
       "<b>Biển chỉ dẫn</b> là hình vuông hoặc chữ nhật nền xanh: đường một chiều, nơi đỗ xe, bệnh viện. Biển <b>đường ưu tiên</b> là hình thoi màu vàng.",
       "Biển <b>khu đông dân cư</b> báo tốc độ tối đa thấp hơn: ô tô 60 km/h trên đường đôi, 50 km/h trên đường hai chiều không có dải phân cách."],
      [("Ra khỏi khu đông dân cư, em lái ô tô con trên đường đôi, không có biển hạn chế. Tốc độ tối đa là bao nhiêu?", ["Ngoài khu đông dân cư", "Đường đôi, ô tô con"], "90 km/h")],
      ["Chỉ giảm tốc độ mà không dừng hẳn ở biển Dừng lại.", "Nhầm biển hiệu lệnh nền xanh với biển chỉ dẫn.", "Lùi xe trên đường cao tốc khi lỡ lối ra."],
      [("Biển Dừng lại có cần dừng khi không có xe khác không?", "Có. Phải dừng hẳn trước vạch dừng, quan sát rồi mới đi, kể cả khi đường vắng."),
       ("Tốc độ tối đa trên đường cao tốc là bao nhiêu?", "Không quá 120 km/h và không được chạy dưới tốc độ tối thiểu ghi trên biển; phải theo biển báo trên từng đoạn.")],
      dict(qa=H_QA, tf=H_TF, topic="biển hiệu lệnh và biển chỉ dẫn"),
      [(12, ctx(Q.meaning(H_ + I_), GEN)), (10, ctx(Q.action(H_ + I_), GEN)), (6, Q.name(H_ + I_)), (10, Q.pick(H_ + I_, ALL)), (6, Q.odd_kind(H_ + I_, ALL)),
       (5, Q.pair(H_ + I_)), (4, Q.group_of(ALL)), (6, Q.shape), (12, need), (16, ctx(area_speed, GEN))]),
    U("den-tin-hieu-va-vach-ke-duong", 4, "Đèn tín hiệu, người điều khiển giao thông và vạch kẻ đường", "Đèn tín hiệu và vạch kẻ đường",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về đèn tín hiệu, hiệu lệnh của cảnh sát giao thông, thứ tự chấp hành báo hiệu và vạch kẻ đường.",
      "Người điều khiển, rồi đèn, rồi biển, rồi vạch", "Ý nghĩa của từng màu đèn, hiệu lệnh tay của cảnh sát giao thông và vạch nào được cắt qua.",
      "Đèn tín hiệu, hiệu lệnh của người điều khiển giao thông và vạch kẻ đường (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["<b>Đèn vàng</b> báo phải dừng trước vạch dừng; chỉ đi tiếp nếu đã qua vạch. <b>Đèn vàng nhấp nháy</b>: được đi nhưng giảm tốc độ và nhường đường.",
       "Hiệu lệnh của <b>người điều khiển giao thông</b> có hiệu lực cao nhất, rồi đến đèn, biển báo, vạch kẻ đường. Biển tạm thời có hiệu lực hơn biển cố định.",
       "Vạch giữa màu <b>vàng</b> chia hai chiều; <b>vạch liền</b> không được đè lên hay vượt qua, <b>vạch đứt</b> được cắt qua khi an toàn."],
      [("Đèn xanh nhưng cảnh sát giao thông giơ tay thẳng đứng. Em làm gì?", ["Đèn và cảnh sát báo khác nhau", "Làm theo cảnh sát"], "Dừng lại")],
      ["Tăng tốc khi thấy đèn vàng.", "Rẽ phải khi đèn đỏ mà không có biển hay đèn cho phép.", "Vượt qua vạch liền để vượt xe."],
      [("Đèn đỏ có được rẽ phải không?", "Chỉ được rẽ khi có đèn mũi tên xanh hoặc biển báo cho phép, và phải nhường người đi bộ, xe khác."),
       ("Nếu đèn tín hiệu bị tắt thì sao?", "Giảm tốc độ, đi thận trọng theo biển báo và quy tắc nhường đường, hoặc theo hiệu lệnh của người điều khiển giao thông.")],
      dict(qa=M_QA, tf=M_TF, topic="đèn tín hiệu và vạch kẻ đường", w_roman=3, w_count=2),
      [(12, ctx(Q.lights, GEN)), (8, Q.sequence), (12, ctx(Q.centre, GEN)), (8, Q.line_name), (14, ctx(yellow, WX)), (14, ctx(agent, GEN)),
       (12, ctx(arrows, GEN)), (10, ctx(priority, GEN)), (6, Q.shape)]),
]
