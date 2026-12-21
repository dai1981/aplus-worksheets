# -*- coding: utf-8 -*-
"""Thi lý thuyết lái xe (Việt Nam), phần 3: giấy phép lái xe và giấy tờ, rượu bia và điện thoại, dây an toàn và trẻ em, đèn xe, thời tiết và tai nạn (drv.py vn lai-xe-an-toan)."""
import drv
import vn_drv_signs as S
import vn_drv_q as Q
from sci_common import item
from vn_drv_d1 import ctx, pick3, dec, GEN, WX
from vn_drv_d2 import wl

cap, dot = Q.cap, Q.dot


def U(*a, **k):
    return drv.U("vn", *a, **k)


# ================================================================ giấy phép lái xe và giấy tờ
L_QA = [
    ("Giấy phép lái xe hạng B cho phép lái loại xe nào?", "Ô tô chở người đến 8 chỗ (không kể chỗ người lái) và ô tô tải đến 3.500 kg",
     ["Ô tô chở người đến 29 chỗ", "Xe mô tô trên 125 cm³", "Ô tô tải trên 7.500 kg"],
     "Hạng B: ô tô chở người đến 8 chỗ (không kể chỗ của người lái xe), ô tô tải và ô tô chuyên dùng có khối lượng toàn bộ theo thiết kế đến 3.500 kg."),
    ("Người đủ bao nhiêu tuổi thì được cấp giấy phép lái xe hạng B?", "Đủ 18 tuổi", ["Đủ 16 tuổi", "Đủ 21 tuổi", "Đủ 24 tuổi"],
     "Người đủ 18 tuổi trở lên được cấp giấy phép lái xe hạng A1, A, B1, B và C1."),
    ("Giấy phép lái xe hạng B có thời hạn bao lâu?", "10 năm kể từ ngày cấp", ["Không thời hạn", "5 năm", "3 năm"],
     "Giấy phép lái xe hạng B và C1 có thời hạn 10 năm kể từ ngày cấp; hạng A1, A, B1 không thời hạn."),
    ("Mỗi giấy phép lái xe có bao nhiêu điểm?", "12 điểm", ["10 điểm", "20 điểm", "100 điểm"],
     "Điểm của giấy phép lái xe là 12 điểm; khi vi phạm sẽ bị trừ điểm tùy mức độ."),
    ("Giấy phép lái xe bị trừ hết điểm thì sao?", "Không được lái xe; sau ít nhất 6 tháng phải kiểm tra kiến thức pháp luật để được phục hồi điểm",
     ["Được lái tiếp nếu nộp phạt", "Tự động phục hồi sau 1 tháng", "Chỉ được lái xe vào ban ngày"],
     "Bị trừ hết điểm thì không được lái xe. Sau ít nhất 6 tháng, kiểm tra kiến thức pháp luật về trật tự, an toàn giao thông do Cảnh sát giao thông tổ chức đạt yêu cầu thì được phục hồi đủ 12 điểm."),
    ("Giấy phép lái xe chưa bị trừ hết điểm sẽ được phục hồi đủ 12 điểm khi nào?", "Khi không bị trừ điểm trong 12 tháng kể từ lần bị trừ điểm gần nhất",
     ["Sau 1 tháng kể từ lần bị trừ điểm", "Khi đổi xe mới", "Không bao giờ được phục hồi"],
     "Giấy phép lái xe chưa bị trừ hết điểm và không bị trừ điểm trong 12 tháng kể từ lần bị trừ gần nhất thì được phục hồi đủ 12 điểm."),
    ("Khi lái ô tô, người lái xe phải mang theo những giấy tờ nào?", "Giấy phép lái xe, chứng nhận đăng ký xe, chứng nhận kiểm định và bảo hiểm trách nhiệm dân sự bắt buộc",
     ["Chỉ cần căn cước", "Hộ chiếu và giấy khai sinh", "Hóa đơn mua xe và sổ hộ khẩu"],
     "Người lái ô tô phải mang giấy phép lái xe, chứng nhận đăng ký xe, chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường, chứng nhận bảo hiểm trách nhiệm dân sự bắt buộc. "
     "Có thể xuất trình qua tài khoản định danh điện tử (VNeID) khi đã được tích hợp."),
    ("Bảo hiểm bắt buộc đối với chủ xe ô tô là loại nào?", "Bảo hiểm trách nhiệm dân sự của chủ xe cơ giới", ["Bảo hiểm vật chất thân vỏ xe", "Bảo hiểm nhân thọ", "Bảo hiểm du lịch"],
     "Chủ xe cơ giới phải mua bảo hiểm trách nhiệm dân sự bắt buộc; bảo hiểm thân vỏ là tự nguyện."),
    ("Khi cảnh sát giao thông ra hiệu dừng xe để kiểm tra, người lái xe nên làm gì?", "Cho xe dừng sát lề an toàn, giữ bình tĩnh và xuất trình giấy tờ",
     ["Tăng tốc bỏ chạy", "Dừng ngay giữa làn đường", "Xuống xe tranh cãi với cảnh sát"],
     "Phải chấp hành hiệu lệnh, dừng ở nơi an toàn và xuất trình giấy tờ theo yêu cầu."),
    ("Ô tô chở người dưới 9 chỗ không kinh doanh vận tải, sản xuất chưa quá 7 năm, phải kiểm định lần đầu sau bao lâu?", "36 tháng", ["12 tháng", "6 tháng", "60 tháng"],
     "Ô tô chở người đến 9 chỗ không kinh doanh vận tải: chu kỳ kiểm định đầu tiên 36 tháng; các lần sau 24 tháng khi xe sản xuất đến 7 năm."),
]
L_TF = [
    "Giấy phép lái xe hạng B cho phép lái ô tô chở người đến [8|16|29|45] chỗ, không kể chỗ của người lái xe",
    "Người đủ [18|16|21|24] tuổi trở lên được cấp giấy phép lái xe hạng B",
    "Giấy phép lái xe hạng B có thời hạn [10 năm|5 năm|không thời hạn|3 năm]",
    "Điểm của giấy phép lái xe là [12|10|20|100] điểm",
    "Giấy phép lái xe bị trừ hết điểm, sau ít nhất [6 tháng|1 tháng|12 tháng|2 năm] mới được kiểm tra để phục hồi điểm",
    "Không bị trừ điểm trong [12 tháng|1 tháng|3 tháng|5 năm] thì giấy phép lái xe được phục hồi đủ 12 điểm",
    "Ô tô tải lái bằng giấy phép hạng B có khối lượng toàn bộ đến [3.500|7.500|10.000|1.000] kg",
    ("Bảo hiểm trách nhiệm dân sự của chủ xe cơ giới là bắt buộc", "Bảo hiểm trách nhiệm dân sự của chủ xe chỉ là tự nguyện"),
    ("Bị trừ hết điểm thì không được lái xe", "Bị trừ hết điểm vẫn được lái xe nếu đã nộp phạt"),
    ("Người lái xe phải chấp hành hiệu lệnh dừng xe của cảnh sát giao thông", "Có thể không dừng xe khi cảnh sát ra hiệu nếu đang vội"),
    ("Giấy phép lái xe hạng A1 không có thời hạn", "Giấy phép lái xe hạng B không có thời hạn"),
]

CAR = [("ô tô con 5 chỗ", True), ("ô tô 7 chỗ", True), ("ô tô bán tải có khối lượng toàn bộ 3.000 kg", True), ("ô tô tải có khối lượng toàn bộ 3.500 kg", True),
       ("ô tô 16 chỗ", False), ("ô tô khách 29 chỗ", False), ("ô tô tải có khối lượng toàn bộ 8.000 kg", False), ("ô tô 9 chỗ (không kể chỗ người lái)", False),
       ("xe mô tô 150 cm³", False), ("ô tô 4 chỗ chạy điện", True)]


def can_drive(R, lv):
    car, ok = R.choice(CAR)
    a = "Được" if ok else "Không được"
    w = [x for x in ["Được", "Không được", "Được nếu có người lái hạng D ngồi bên cạnh", "Chỉ được lái ban ngày"] if x != a]
    return item("Em có giấy phép lái xe hạng B. Em có được lái %s không?" % car, a, w,
                "Hạng B cho phép lái ô tô chở người đến 8 chỗ (không kể chỗ người lái), ô tô tải và ô tô chuyên dùng có khối lượng toàn bộ theo thiết kế đến 3.500 kg. "
                "Xe mô tô cần hạng A1 hoặc A.")


def points(R, lv):
    k = R.choice([1, 2, 3, 4, 5, 6, 8, 10])
    left = 12 - k
    if left <= 0:
        return None
    if R.random() < 0.5:
        a = "%d điểm" % left
        w = wl(R, [k, 12, left + 2, max(1, left - 2), 10 - k], left, lambda x: "%d điểm" % x)
        if not w:
            return None
        return item("Giấy phép lái xe của em có đủ 12 điểm. Em vi phạm và bị trừ %d điểm. Giấy phép còn bao nhiêu điểm?" % k, a, w,
                    "12 − %d = %d điểm. Nếu không bị trừ điểm trong 12 tháng tiếp theo, giấy phép được phục hồi đủ 12 điểm." % (k, left))
    m = R.choice([3, 6, 9, 11, 12, 13, 18])
    a = "Có, được phục hồi đủ 12 điểm" if m >= 12 else "Chưa, phải đủ 12 tháng không bị trừ điểm"
    w = [x for x in ["Có, được phục hồi đủ 12 điểm", "Chưa, phải đủ 12 tháng không bị trừ điểm", "Chưa, phải chờ 5 năm", "Không bao giờ được phục hồi"] if x != a]
    return item("Giấy phép của em bị trừ %d điểm, sau đó %d tháng em không vi phạm gì. Giấy phép đã được phục hồi đủ 12 điểm chưa?" % (k, m), a, w,
                "Giấy phép lái xe chưa bị trừ hết điểm và không bị trừ điểm trong 12 tháng kể từ lần bị trừ gần nhất thì được phục hồi đủ 12 điểm.")


def expiry(R, lv):
    y = R.choice([2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026])
    m = R.randrange(1, 13)
    a = "Tháng %d năm %d" % (m, y + 10)
    w = ["Tháng %d năm %d" % (m, y + x) for x in (5, 3, 12)]
    return item("Em được cấp giấy phép lái xe hạng B vào tháng %d năm %d. Giấy phép hết hạn vào khi nào?" % (m, y), a, w,
                "Giấy phép lái xe hạng B có thời hạn 10 năm kể từ ngày cấp: %d + 10 = %d." % (y, y + 10))


AGE = [(17, False), (18, True), (16, False), (20, True), (25, True), (17.5, False)]


def age(R, lv):
    a_, ok = R.choice(AGE)
    a = "Đủ tuổi" if ok else "Chưa đủ tuổi"
    w = [x for x in ["Đủ tuổi", "Chưa đủ tuổi", "Đủ tuổi nếu có cha mẹ đồng ý", "Đủ tuổi nếu chỉ lái xe số tự động"] if x != a]
    ys = dec(a_, 1).replace(",0", "")
    return item("Một người %s tuổi muốn thi giấy phép lái xe hạng B. Người đó đã đủ tuổi chưa?" % ys, a, w, "Phải đủ 18 tuổi trở lên mới được cấp giấy phép lái xe hạng B.")


DOCS = [("Giấy phép lái xe", "chứng minh em đủ điều kiện lái loại xe đó"), ("Chứng nhận đăng ký xe", "chứng minh xe đã được đăng ký và có biển số"),
        ("Chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường", "chứng minh xe đủ điều kiện kỹ thuật để lưu hành"),
        ("Chứng nhận bảo hiểm trách nhiệm dân sự bắt buộc", "bồi thường thiệt hại cho người khác khi xe gây tai nạn")]


def doc_purpose(R, lv):
    d, p = R.choice(DOCS)
    if R.random() < 0.5:
        w = [x[1] for x in DOCS if x[0] != d]
        return item("%s dùng để làm gì?" % d, cap(p), [cap(x) for x in w], "%s: %s." % (d, p))
    w = [x[0] for x in DOCS if x[0] != d]
    return item("Giấy tờ nào dùng để %s?" % p, d, w, "%s: %s." % (d, p))


# ================================================================ rượu bia, điện thoại, mệt mỏi
A_QA = [
    ("Pháp luật quy định thế nào về nồng độ cồn khi lái xe?", "Nghiêm cấm lái xe mà trong máu hoặc hơi thở có nồng độ cồn",
     ["Được phép dưới 50 mg/100 ml máu", "Được uống một lon bia", "Chỉ cấm khi lái ban đêm"],
     "Luật Trật tự, an toàn giao thông đường bộ năm 2024 nghiêm cấm điều khiển phương tiện mà trong máu hoặc hơi thở có nồng độ cồn."),
    ("Rượu bia ảnh hưởng đến người lái xe như thế nào?", "Làm chậm phản xạ, giảm khả năng phán đoán và gây chủ quan",
     ["Làm phản xạ nhanh hơn", "Giúp tỉnh táo khi lái đêm", "Không ảnh hưởng nếu uống ít"],
     "Dù uống ít, rượu bia cũng làm chậm phản xạ, giảm tầm nhìn và khả năng phán đoán khoảng cách, tốc độ."),
    ("Người lái ô tô có nồng độ cồn vượt quá 80 mg/100 ml máu (hoặc 0,4 mg/lít khí thở) bị xử lý thế nào?", "Phạt 30–40 triệu đồng và tước giấy phép lái xe 22–24 tháng",
     ["Phạt 200–400 nghìn đồng", "Chỉ bị nhắc nhở", "Phạt 1–2 triệu đồng"],
     "Mức cao nhất với ô tô (Nghị định 168/2024/NĐ-CP): phạt 30–40 triệu đồng và tước giấy phép lái xe từ 22 đến 24 tháng."),
    ("Người lái ô tô có nồng độ cồn chưa vượt quá 50 mg/100 ml máu (0,25 mg/lít khí thở) bị xử lý thế nào?", "Phạt 6–8 triệu đồng và trừ 4 điểm giấy phép lái xe",
     ["Không bị xử phạt", "Chỉ bị nhắc nhở", "Phạt 200 nghìn đồng"],
     "Có nồng độ cồn dù thấp vẫn vi phạm. Mức 1 với ô tô: phạt 6–8 triệu đồng, trừ 4 điểm giấy phép lái xe."),
    ("Uống rượu bia xong, cách an toàn để về nhà là gì?", "Không lái xe; đi taxi, nhờ người không uống lái hoặc gọi dịch vụ lái xe hộ",
     ["Uống cà phê rồi lái", "Lái chậm và bật đèn cảnh báo", "Rửa mặt nước lạnh rồi lái"],
     "Cà phê, nước lạnh không làm giảm nồng độ cồn. Chỉ có thời gian mới giúp cơ thể đào thải cồn."),
    ("Khi đang lái xe, việc dùng điện thoại di động cầm tay là thế nào?", "Bị cấm; chỉ được nghe gọi qua thiết bị rảnh tay khi bảo đảm an toàn",
     ["Được phép khi dừng đèn đỏ", "Được phép nhắn tin ngắn", "Được phép trên đường vắng"],
     "Người lái xe không được dùng điện thoại di động hoặc thiết bị điện tử cầm tay khi đang lái xe. Cần thì dừng xe ở nơi an toàn."),
    ("Người lái xe ô tô kinh doanh vận tải được lái liên tục tối đa bao lâu?", "4 giờ", ["6 giờ", "8 giờ", "10 giờ"],
     "Thời gian lái xe của người lái ô tô kinh doanh vận tải không quá 10 giờ trong một ngày và không được lái liên tục quá 4 giờ."),
    ("Dấu hiệu nào cho thấy người lái xe đang buồn ngủ, mệt mỏi?", "Ngáp liên tục, mắt díp lại, xe đi lệch làn",
     ["Muốn nghe nhạc", "Thấy đói bụng", "Muốn bật điều hòa"],
     "Khi có dấu hiệu buồn ngủ, phải dừng xe ở nơi an toàn để nghỉ ngơi; mở cửa sổ hay bật nhạc to không thay được giấc ngủ."),
    ("Uống thuốc có thể gây buồn ngủ thì người lái xe nên làm gì?", "Đọc kỹ hướng dẫn hoặc hỏi bác sĩ; không lái xe nếu thuốc gây buồn ngủ",
     ["Lái xe bình thường", "Uống thêm cà phê rồi lái", "Chỉ lái trên đường cao tốc"],
     "Một số thuốc cảm, thuốc dị ứng gây buồn ngủ, chậm phản xạ. Khi đó không nên lái xe."),
]
A_TF = [
    "Pháp luật nghiêm cấm lái xe khi trong máu hoặc hơi thở [có nồng độ cồn|vượt 50 mg/100 ml|vượt 80 mg/100 ml|vượt 0,5 mg/lít]",
    "Nồng độ cồn mức cao nhất, người lái ô tô bị tước giấy phép lái xe từ [22 đến 24|1 đến 3|6 đến 8|10 đến 12] tháng",
    "Người lái ô tô có nồng độ cồn chưa vượt 50 mg/100 ml máu bị trừ [4|10|2|12] điểm giấy phép lái xe",
    "Người lái ô tô kinh doanh vận tải không được lái liên tục quá [4|6|8|10] giờ",
    "Người lái ô tô kinh doanh vận tải không được lái quá [10|12|8|14] giờ trong một ngày",
    ("Cà phê không làm giảm nồng độ cồn trong máu", "Uống cà phê đặc sẽ làm hết nồng độ cồn ngay"),
    ("Khi buồn ngủ phải dừng xe ở nơi an toàn để nghỉ", "Khi buồn ngủ, mở nhạc thật to là đủ để lái an toàn"),
    ("Không được cầm điện thoại để nhắn tin khi đang lái xe", "Được nhắn tin khi đang dừng chờ đèn đỏ vì xe không chạy"),
    ("Rượu bia làm chậm phản xạ của người lái xe", "Uống một ít rượu bia giúp người lái xe tập trung hơn"),
    ("Người lái xe có nghĩa vụ chấp hành kiểm tra nồng độ cồn", "Người lái xe có quyền từ chối kiểm tra nồng độ cồn nếu không uống"),
]

LEVELS = [("chưa vượt quá 50 mg/100 ml máu", "Phạt 6–8 triệu đồng, trừ 4 điểm giấy phép lái xe"),
          ("vượt quá 50 đến 80 mg/100 ml máu", "Phạt 18–20 triệu đồng, trừ 10 điểm giấy phép lái xe"),
          ("vượt quá 80 mg/100 ml máu", "Phạt 30–40 triệu đồng, tước giấy phép lái xe 22–24 tháng")]
LEVELS_B = [("chưa vượt quá 0,25 mg/lít khí thở", 0), ("vượt quá 0,25 đến 0,4 mg/lít khí thở", 1), ("vượt quá 0,4 mg/lít khí thở", 2)]


def level(R, lv):
    if R.random() < 0.5:
        c, a = R.choice(LEVELS)
    else:
        c, i = R.choice(LEVELS_B)
        a = LEVELS[i][1]
    w = [x[1] for x in LEVELS if x[1] != a] + ["Không bị xử phạt vì chưa say"]
    return item("Người lái ô tô bị kiểm tra có nồng độ cồn %s. Mức xử lý theo Nghị định 168/2024/NĐ-CP là gì?" % c, a, w,
                "Ô tô: chưa vượt 50 mg/100 ml máu (0,25 mg/lít khí thở): 6–8 triệu đồng, trừ 4 điểm; 50–80 mg (0,25–0,4 mg/lít): 18–20 triệu đồng, trừ 10 điểm; "
                "trên 80 mg (0,4 mg/lít): 30–40 triệu đồng, tước giấy phép 22–24 tháng.")


DRINK = [("một lon bia lúc ăn trưa", "Không lái xe"), ("một ly rượu vang trong bữa tiệc", "Không lái xe"), ("rượu tối qua đến khuya, sáng nay vẫn thấy mệt", "Không lái xe khi chưa chắc cơ thể đã hết cồn"),
         ("một ly nước cam, không có cồn", "Được lái xe"), ("một chai bia không cồn ghi 0,0%", "Được lái xe"), ("hai chén rượu ở đám cưới", "Không lái xe")]


def drink(R, lv):
    d, a = R.choice(DRINK)
    pool = ["Lái xe chậm và bật đèn cảnh báo", "Uống cà phê rồi lái", "Rửa mặt nước lạnh rồi lái"]
    w = (["Không lái xe"] if a == "Được lái xe" else ["Được lái xe"]) + R.sample(pool, 2)
    return item("Em vừa uống %s. Em có được lái ô tô không?" % d, a, w,
                "Luật cấm lái xe khi trong máu hoặc hơi thở có nồng độ cồn, dù rất ít. Đồ uống không có cồn thì không vi phạm.")


def hours(R, lv):
    h = R.choice([1, 2, 3, 3.5, 4, 4.5, 5, 6])
    ok = h <= 4
    a = "Được" if ok else "Không được, phải nghỉ trước khi lái tiếp"
    w = [x for x in ["Được", "Không được, phải nghỉ trước khi lái tiếp", "Được nếu uống cà phê", "Được nếu mở cửa sổ"] if x != a]
    hs = dec(h, 1).replace(",0", "")
    return item("Em lái ô tô kinh doanh vận tải. Em đã lái liên tục %s giờ. Em có được lái tiếp mà không nghỉ không?" % hs, a, w,
                "Người lái ô tô kinh doanh vận tải không được lái liên tục quá 4 giờ và không quá 10 giờ trong một ngày.")


DIST = [("Điện thoại reo khi em đang lái xe", "Để đổ chuông hoặc dừng xe ở nơi an toàn rồi mới nghe"),
        ("Em cần xem bản đồ để tìm đường", "Đặt lộ trình trước khi đi hoặc dừng xe ở nơi an toàn để xem"),
        ("Em buồn ngủ, mắt díp lại trên đường cao tốc", "Vào trạm dừng nghỉ gần nhất để ngủ một giấc ngắn"),
        ("Con em khóc ở ghế sau", "Tìm nơi an toàn dừng xe rồi mới dỗ con"),
        ("Em muốn nhắn tin trả lời bạn", "Chờ đến khi dừng xe ở nơi an toàn"),
        ("Em vừa uống thuốc cảm có ghi gây buồn ngủ", "Không lái xe cho đến khi hết tác dụng của thuốc")]


def distract(R, lv):
    sit, a = R.choice(DIST)
    w = R.sample(["Cầm điện thoại bằng một tay và lái chậm lại", "Mở nhạc thật to để tỉnh táo", "Vừa lái vừa xem màn hình điện thoại",
                  "Quay hẳn người ra sau trong khi xe vẫn chạy", "Uống thêm cà phê rồi lái tiếp thật nhanh", "Giữ điện thoại giữa vai và tai để nói chuyện"], 3)
    return item("%s. Em nên làm gì?" % sit, a, w, "Không dùng điện thoại cầm tay khi lái xe; khi mệt, buồn ngủ hay bị phân tâm, hãy dừng xe ở nơi an toàn.")


# ================================================================ dây an toàn, trẻ em, người tham gia giao thông khác
B_QA = [
    ("Những ai trên ô tô phải thắt dây an toàn?", "Người lái xe và người ngồi trên xe ở những chỗ có trang bị dây an toàn",
     ["Chỉ người lái xe", "Chỉ người ngồi hàng ghế trước", "Không ai, nếu đi trong thành phố"],
     "Người lái xe và người được chở trên ô tô phải thắt dây an toàn tại những chỗ có trang bị dây an toàn khi xe đang chạy."),
    ("Từ ngày 1/1/2026, trẻ em như thế nào không được ngồi cùng hàng ghế với người lái ô tô?", "Trẻ dưới 10 tuổi và cao dưới 1,35 m",
     ["Trẻ dưới 16 tuổi", "Trẻ dưới 6 tuổi và cao dưới 1,20 m", "Mọi trẻ em dưới 18 tuổi"],
     "Khi chở trẻ em dưới 10 tuổi và chiều cao dưới 1,35 m, không được cho trẻ ngồi cùng hàng ghế với người lái xe (trừ ô tô chỉ có một hàng ghế) và phải dùng thiết bị an toàn phù hợp."),
    ("Trẻ nhỏ ngồi trên ô tô nên được bảo vệ thế nào?", "Ngồi ghế sau, trong thiết bị an toàn (ghế trẻ em) phù hợp với tuổi và cân nặng",
     ["Ngồi trong lòng người lớn ở ghế trước", "Đứng giữa hai ghế trước để nhìn đường", "Ngồi ghế trước không cần dây"],
     "Khi va chạm, người lớn không giữ được trẻ trong lòng. Trẻ phải ngồi ghế sau trong thiết bị an toàn phù hợp."),
    ("Người lái xe máy và người ngồi sau phải làm gì?", "Đội mũ bảo hiểm cài quai đúng quy cách", ["Chỉ người lái đội mũ", "Không cần đội mũ khi đi gần", "Chỉ đội mũ vào ban đêm"],
     "Người điều khiển và người được chở trên xe mô tô, xe gắn máy phải đội mũ bảo hiểm và cài quai đúng quy cách."),
    ("Xe máy được chở thêm tối đa bao nhiêu người trong trường hợp thông thường?", "Một người", ["Hai người", "Ba người", "Không được chở ai"],
     "Xe mô tô, xe gắn máy chỉ được chở một người; được chở tối đa hai người khi chở người bệnh đi cấp cứu, trẻ em dưới 12 tuổi hoặc áp giải người vi phạm."),
    ("Khi vượt người đi xe đạp, người lái ô tô nên làm gì?", "Giảm tốc độ và để khoảng cách ngang đủ rộng", ["Bấm còi dài rồi vượt sát", "Vượt thật nhanh và sát", "Đi theo sát phía sau"],
     "Người đi xe đạp có thể bị gió đẩy hoặc tránh ổ gà bất ngờ. Phải chừa khoảng cách rộng và vượt khi an toàn."),
    ("Ô tô có điểm mù ở đâu?", "Ở hai bên thân xe phía sau và phía trước sát đầu xe mà gương không thấy", ["Không có điểm mù nếu có gương", "Chỉ ở trên nóc xe", "Chỉ khi trời tối"],
     "Trước khi chuyển làn, rẽ hoặc lùi, phải quay đầu nhìn qua vai để kiểm tra điểm mù."),
    ("Khi gặp xe chở học sinh đang dừng cho học sinh lên xuống, người lái xe nên làm gì?", "Giảm tốc độ, quan sát và sẵn sàng dừng lại",
     ["Bấm còi và vượt nhanh", "Đi sát xe để vượt", "Không cần chú ý"],
     "Học sinh có thể chạy qua đường từ phía trước hoặc sau xe. Phải đi chậm và sẵn sàng dừng."),
]
B_TF = [
    "Trẻ em dưới 10 tuổi và cao dưới [1,35|1,20|1,50|1,00] m không được ngồi cùng hàng ghế với người lái ô tô",
    "Người lái và người ngồi trên ô tô phải thắt dây an toàn ở những chỗ [có trang bị dây an toàn|hàng ghế trước|cạnh cửa sổ|gần người lái]",
    "Xe máy thông thường chỉ được chở [một người|hai người|ba người|không ai]",
    "Người ngồi sau xe máy [phải đội mũ bảo hiểm|không cần đội mũ|chỉ đội mũ ban đêm|chỉ đội mũ khi đi xa]",
    ("Người ngồi ghế sau ô tô cũng phải thắt dây an toàn nếu ghế có dây", "Người ngồi ghế sau ô tô không cần thắt dây an toàn"),
    ("Không được bế trẻ trong lòng ở ghế trước khi xe chạy", "Bế trẻ trong lòng ở ghế trước là cách an toàn nhất cho trẻ"),
    ("Trước khi chuyển làn phải kiểm tra điểm mù", "Ô tô có gương thì không còn điểm mù"),
    ("Xe máy được chở hai người khi chở trẻ em dưới 12 tuổi", "Xe máy không bao giờ được chở hai người, kể cả trẻ em"),
    ("Khi vượt xe đạp phải chừa khoảng cách ngang đủ rộng", "Khi vượt xe đạp nên bấm còi dài và vượt sát"),
]


def front(R, lv):
    age_ = R.choice([4, 6, 8, 9, 10, 11, 13])
    h = R.choice([1.10, 1.25, 1.30, 1.34, 1.35, 1.40, 1.50])
    bad = age_ < 10 and h < 1.35
    a = "Không được" if bad else "Được, nếu thắt dây an toàn đúng cách"
    w = [x for x in ["Không được", "Được, nếu thắt dây an toàn đúng cách", "Được, nếu người lớn bế trong lòng", "Được, nếu xe chạy chậm"] if x != a]
    hs = dec(h, 2)
    return item("Em chở một bé %d tuổi, cao %s m, bằng ô tô 5 chỗ. Bé có được ngồi ghế trước, cạnh em không?" % (age_, hs), a, w,
                "Trẻ dưới 10 tuổi VÀ cao dưới 1,35 m không được ngồi cùng hàng ghế với người lái (trừ xe chỉ có một hàng ghế). Bé %d tuổi, cao %s m: %s."
                % (age_, hs, "thuộc trường hợp này" if bad else "không thuộc trường hợp này"))


BELT = [("người lái xe", True), ("người ngồi ghế trước", True), ("người ngồi ghế sau, ghế có dây an toàn", True),
        ("hành khách ngồi ghế giữa phía sau, ghế có dây an toàn", True), ("người ngồi ghế sau khi đi quãng ngắn trong phố, ghế có dây an toàn", True)]


def belt(R, lv):
    who, _ = R.choice(BELT)
    trip = R.choice(["đi chợ gần nhà", "đi trên đường cao tốc", "đi trong thành phố", "đi du lịch xa", "đi chậm trong khu dân cư"])
    a = "Có"
    w = ["Không", "Chỉ khi đi trên đường cao tốc", "Chỉ khi có cảnh sát giao thông"]
    return item("Ô tô đang chạy, em %s. %s có phải thắt dây an toàn không?" % (trip, cap(who)), a, w,
                "Người lái xe và mọi người ngồi trên ô tô ở chỗ có trang bị dây an toàn đều phải thắt dây khi xe đang chạy, kể cả quãng đường ngắn.")


VULN = [("Một người đi xe đạp đang đi sát lề phía trước", "Giảm tốc độ, vượt khi an toàn và chừa khoảng cách rộng"),
        ("Trẻ em đang chơi bên đường", "Đi chậm, sẵn sàng dừng lại"),
        ("Một người khiếm thị cầm gậy trắng đang qua đường", "Dừng lại và chờ người đó qua hết"),
        ("Một nhóm xe máy đi hàng ba phía trước", "Giữ khoảng cách và chỉ vượt khi đủ an toàn"),
        ("Người đi bộ đang đứng chờ ở vạch đi bộ", "Giảm tốc độ, dừng lại nhường đường"),
        ("Xe đưa đón học sinh đang dừng cho học sinh xuống", "Giảm tốc độ và chú ý học sinh có thể chạy qua đường")]


def vuln(R, lv):
    sit, a = R.choice(VULN)
    w = R.sample(["Bấm còi liên tục để họ tránh", "Vượt sát cho nhanh", "Giữ nguyên tốc độ vì em có quyền ưu tiên",
                  "Nháy đèn pha liên tục để họ nhường", "Tăng tốc để đi qua trước", "Lách sát mép đường để vượt"], 3)
    return item("%s. Em nên làm gì?" % sit, a, w, "Người đi bộ, người đi xe đạp, xe máy, trẻ em và người khuyết tật dễ bị tổn thương; hãy đi chậm và nhường đường.")


def moto(R, lv):
    sit = R.choice([("chở thêm một người lớn", True), ("chở thêm hai người lớn", False), ("chở thêm một người lớn và một trẻ em 8 tuổi", True),
                    ("chở thêm một người bệnh đi cấp cứu và một người lớn đi theo", True), ("chở thêm ba trẻ em", False), ("chở thêm hai người bạn đi chơi", False)])
    what, ok = sit
    a = "Được" if ok else "Không được"
    w = [x for x in ["Được", "Không được", "Được nếu đi chậm", "Được nếu đi đường vắng"] if x != a]
    return item("Một người lái xe máy muốn %s. Có được không?" % what, a, w,
                "Xe mô tô, xe gắn máy chỉ được chở một người; được chở tối đa hai người khi chở người bệnh đi cấp cứu, trẻ em dưới 12 tuổi hoặc áp giải người vi phạm.")


# ================================================================ đèn xe, thời tiết, tai nạn
W_QA = [
    ("Người lái xe phải bật đèn chiếu sáng phía trước trong thời gian nào?", "Từ 18 giờ hôm trước đến 6 giờ hôm sau, và khi sương mù, mưa, thời tiết xấu hạn chế tầm nhìn",
     ["Từ 20 giờ đến 4 giờ sáng", "Chỉ khi trời tối hẳn", "Chỉ khi đi trên đường cao tốc"],
     "Theo Luật Trật tự, an toàn giao thông đường bộ năm 2024: từ 18 giờ ngày hôm trước đến 6 giờ ngày hôm sau hoặc khi có sương mù, khói, bụi, trời mưa, thời tiết xấu hạn chế tầm nhìn."),
    ("Khi nào phải chuyển từ đèn chiếu xa sang đèn chiếu gần?", "Khi gặp xe đi ngược chiều, người đi bộ qua đường, đi qua khu đông dân cư có đèn chiếu sáng, khi chuyển hướng ở nơi giao nhau",
     ["Khi đi trên đường vắng không có đèn", "Khi muốn nhìn xa hơn", "Không bao giờ"],
     "Đèn chiếu xa làm lóa mắt người đối diện. Phải dùng đèn chiếu gần khi gặp xe ngược chiều (trừ khi có dải phân cách chống chói), gặp người đi bộ, trong khu đông dân cư có đèn đường và khi chuyển hướng ở nơi giao nhau."),
    ("Không được sử dụng còi trong khoảng thời gian nào trong khu đông dân cư (trừ xe ưu tiên)?", "Từ 22 giờ đến 5 giờ sáng hôm sau", ["Từ 6 giờ đến 18 giờ", "Từ 12 giờ đến 14 giờ", "Cả ngày"],
     "Không bấm còi từ 22 giờ đến 5 giờ sáng hôm sau trong khu đông dân cư, khu vực cơ sở khám bệnh, chữa bệnh, trừ xe ưu tiên."),
    ("Xe bị trượt nước (mất bám đường do lớp nước) thì xử lý thế nào?", "Nhả ga từ từ, giữ thẳng vô lăng, không phanh gấp",
     ["Phanh gấp hết lực", "Đánh lái mạnh sang bên", "Tăng ga để vượt qua"],
     "Khi bánh xe mất bám vì lớp nước, phanh gấp hay đánh lái mạnh dễ làm xe quay. Nhả ga từ từ cho xe chậm lại và bám đường trở lại."),
    ("Khi đi qua đoạn đường ngập nước, nên làm gì?", "Đi chậm, đều ga ở số thấp, không dừng giữa chừng; nếu nước quá sâu thì không đi",
     ["Tăng tốc thật nhanh để qua", "Dừng giữa chỗ ngập để chờ", "Tắt máy rồi để xe trôi qua"],
     "Nước vào động cơ có thể làm chết máy. Đi chậm, đều ga và không đi nếu không biết độ sâu."),
    ("Khi xảy ra tai nạn giao thông có người bị thương, người lái xe có liên quan phải làm gì?", "Dừng xe, giữ nguyên hiện trường, cấp cứu người bị nạn và báo cơ quan chức năng",
     ["Rời khỏi hiện trường", "Di chuyển xe ngay để không bị phạt", "Chỉ chụp ảnh rồi đi"],
     "Người lái xe phải dừng lại, giữ nguyên hiện trường, cấp cứu người bị nạn, báo Công an (113) và gọi cấp cứu (115)."),
    ("Số điện thoại cấp cứu y tế ở Việt Nam là số nào?", "115", ["113", "114", "112"], "113: Công an; 114: chữa cháy, cứu nạn cứu hộ; 115: cấp cứu y tế."),
    ("Khi xe bốc cháy, việc đầu tiên nên làm là gì?", "Dừng xe, tắt máy, đưa mọi người ra xa xe và gọi 114",
     ["Mở nắp ca-pô ngay để xem", "Tiếp tục lái đến trạm sửa xe", "Ngồi lại trong xe để giữ đồ"],
     "Cháy xe lan rất nhanh. Ưu tiên tính mạng: đưa mọi người ra xa, gọi 114, chỉ dùng bình chữa cháy khi an toàn."),
    ("Ép tim ngoài lồng ngực cho người lớn: tỉ lệ ép tim và thổi ngạt là bao nhiêu?", "30 lần ép tim, 2 lần thổi ngạt", ["15 lần ép, 1 lần thổi", "5 lần ép, 5 lần thổi", "50 lần ép, 10 lần thổi"],
     "Hồi sức tim phổi cho người lớn: 30 lần ép tim xen 2 lần thổi ngạt, ép với tốc độ 100–120 lần mỗi phút."),
]
W_TF = [
    "Phải bật đèn chiếu sáng từ [18 giờ hôm trước đến 6 giờ hôm sau|19 giờ hôm trước đến 5 giờ hôm sau|20 giờ hôm trước đến 4 giờ hôm sau|22 giờ hôm trước đến 5 giờ hôm sau]",
    "Không bấm còi trong khu đông dân cư từ [22 giờ đến 5 giờ|18 giờ đến 6 giờ|12 giờ đến 14 giờ|20 giờ đến 22 giờ], trừ xe ưu tiên",
    "Số điện thoại cấp cứu y tế là [115|113|114|112]",
    "Số điện thoại báo cháy, cứu nạn cứu hộ là [114|113|115|111]",
    "Hồi sức tim phổi cho người lớn: [30|15|10|50] lần ép tim xen 2 lần thổi ngạt",
    ("Gặp xe ngược chiều ban đêm phải chuyển sang đèn chiếu gần", "Gặp xe ngược chiều ban đêm nên bật đèn pha để xe kia thấy rõ"),
    ("Khi trời mưa hoặc sương mù cũng phải bật đèn chiếu sáng", "Ban ngày trời mưa không cần bật đèn"),
    ("Khi bị trượt nước không được phanh gấp", "Khi bị trượt nước nên phanh gấp hết lực"),
    ("Gây tai nạn thì phải giữ nguyên hiện trường và cấp cứu người bị nạn", "Gây tai nạn có thể rời hiện trường nếu không ai thấy"),
    ("Không nên đi qua chỗ ngập khi không biết độ sâu", "Đi qua chỗ ngập nên tăng ga thật mạnh để qua nhanh"),
]


def lights_time(R, lv):
    h = R.choice([x for x in range(24) if x != 6])
    mi = R.choice([0, 10, 30, 45])
    wx = R.choice(["trời quang", "trời quang", "trời mưa", "có sương mù"])
    need = (h >= 18 or h < 6) or wx != "trời quang"
    a = "Có" if need else "Không bắt buộc"
    w = [x for x in ["Có", "Không bắt buộc", "Chỉ khi đi trên đường cao tốc", "Chỉ khi có cảnh sát"] if x != a]
    return item("Lúc %d giờ %02d, %s. Em lái ô tô trên đường. Em có phải bật đèn chiếu sáng phía trước không?" % (h, mi, wx), a, w,
                "Phải bật đèn chiếu sáng từ 18 giờ ngày hôm trước đến 6 giờ ngày hôm sau, hoặc khi có sương mù, khói, bụi, trời mưa, thời tiết xấu hạn chế tầm nhìn.")


BEAM = [("Ban đêm trên quốc lộ vắng, không có xe nào", "Đèn chiếu xa"), ("Có xe đi ngược chiều đến gần", "Đèn chiếu gần"),
        ("Em đi qua khu đông dân cư có đèn đường đang sáng", "Đèn chiếu gần"), ("Em sắp rẽ ở nơi giao nhau ban đêm", "Đèn chiếu gần"),
        ("Có người đi bộ đang qua đường phía trước", "Đèn chiếu gần"), ("Em đi sau một xe khác ở cự ly gần", "Đèn chiếu gần")]


def beam(R, lv):
    sit, a = R.choice(BEAM)
    w = [x for x in ["Đèn chiếu xa", "Đèn chiếu gần", "Tắt hết đèn", "Chỉ bật đèn cảnh báo nguy hiểm"] if x != a]
    return item("%s. Em nên dùng loại đèn nào?" % sit, a, w,
                "Đèn chiếu xa chỉ dùng khi đường vắng, không làm lóa mắt ai. Gặp xe ngược chiều, người đi bộ, đi trong khu đông dân cư có đèn hoặc chuyển hướng thì dùng đèn chiếu gần.")


def horn(R, lv):
    h = R.choice([x for x in range(24) if x != 5])
    town = R.random() < 0.7
    banned = town and (h >= 22 or h < 5)
    a = "Không được" if banned else "Được, nhưng chỉ khi cần thiết"
    w = [x for x in ["Không được", "Được, nhưng chỉ khi cần thiết", "Được bấm thoải mái", "Chỉ được bấm liên tục"] if x != a]
    where = "trong khu đông dân cư" if town else "trên quốc lộ ngoài khu dân cư, ở khúc cua khuất"
    return item("Lúc %d giờ, em lái ô tô %s và muốn bấm còi. Có được không?" % (h, where), a, w,
                "Không được bấm còi từ 22 giờ đến 5 giờ sáng hôm sau trong khu đông dân cư, khu vực cơ sở khám bệnh, chữa bệnh (trừ xe ưu tiên). Lúc khác chỉ bấm còi khi cần.")


EMERG = [("Có người bị thương nặng sau va chạm", "115"), ("Xe bốc cháy trong hầm", "114"), ("Có người bỏ chạy sau khi gây tai nạn", "113"),
         ("Có người bất tỉnh, ngừng thở trong xe", "115"), ("Một ô tô bị lật và kẹt người bên trong cần cứu hộ", "114"), ("Em bị một nhóm người chặn xe đe dọa", "113")]


def emergency(R, lv):
    sit, a = R.choice(EMERG)
    w = [x for x in ["113", "114", "115", "1080"] if x != a]
    return item("%s. Em gọi số nào trước tiên?" % sit, a, w, "113: Công an; 114: chữa cháy, cứu nạn cứu hộ; 115: cấp cứu y tế.")


WX2 = [("Trời mưa to, mặt đường có nước", "Giảm tốc độ, bật đèn chiếu gần và tăng khoảng cách"),
       ("Sương mù dày trên đèo", "Đi chậm, bật đèn chiếu gần và đèn sương mù, không vượt xe"),
       ("Gió mạnh khi qua cầu cao", "Giảm tốc độ và giữ chặt vô lăng"),
       ("Đường ngập nước không rõ độ sâu", "Không đi vào, tìm đường khác"),
       ("Xuống đèo dài, phanh có mùi khét", "Dừng xe ở nơi an toàn cho phanh nguội, lần sau về số thấp"),
       ("Nắng chói chiếu thẳng vào mắt", "Hạ tấm che nắng, giảm tốc độ và giữ khoảng cách")]


def weather(R, lv):
    sit, a = R.choice(WX2)
    w = R.sample(["Tăng tốc để qua nhanh", "Bật đèn chiếu xa và bám sát xe trước", "Giữ nguyên tốc độ như lúc trời đẹp",
                  "Bật đèn cảnh báo nguy hiểm và chạy tiếp như bình thường", "Phanh gấp liên tục", "Tắt đèn để đỡ lóa"], 3)
    return item("%s. Em nên làm gì?" % sit, a, w, "Thời tiết xấu làm giảm tầm nhìn và độ bám đường: đi chậm, giữ khoảng cách và dùng đèn đúng cách.")


def cpr(R, lv):
    n = R.choice([1, 2, 3, 4, 5, 6])
    if R.random() < 0.5:
        a = "%d lần" % (30 * n)
        w = wl(R, [15 * n, 30 * n + 30, 10 * n, 50 * n, 30 * n - 10], 30 * n, lambda x: "%d lần" % x)
        return item("Hồi sức tim phổi cho người lớn theo tỉ lệ 30:2. Sau %d chu kỳ, em đã ép tim tổng cộng bao nhiêu lần?" % n, a, w,
                    "Mỗi chu kỳ 30 lần ép tim và 2 lần thổi ngạt: 30 × %d = %d lần ép." % (n, 30 * n))
    r = R.choice([100, 110, 120])
    t = R.choice([1, 2, 3])
    a = "Khoảng %d lần" % (r * t)
    w = wl(R, [r * t // 2, r * t + 60, 30 * t, r], r * t, lambda x: "Khoảng %d lần" % x)
    return item("Em ép tim với tốc độ %d lần mỗi phút trong %d phút (không tính lúc thổi ngạt). Em ép được khoảng bao nhiêu lần?" % (r, t), a, w,
                "%d × %d = %d lần. Tốc độ ép tim khuyến cáo là 100–120 lần mỗi phút." % (r, t, r * t))



# ---------------------------------------------------------------- thêm câu tính toán và tình huống
def birth(R, lv):
    y = R.randrange(2004, 2012)
    m = R.randrange(1, 13)
    ty = R.choice([2025, 2026, 2027])
    tm = R.randrange(1, 13)
    age_ = ty - y - (1 if tm < m else 0)
    ok = age_ >= 18
    a = "Đủ tuổi" if ok else "Chưa đủ tuổi"
    w = [x for x in ["Đủ tuổi", "Chưa đủ tuổi", "Đủ tuổi nếu có cha mẹ đồng ý", "Chỉ đủ tuổi thi hạng C"] if x != a]
    return item("Một người sinh tháng %d năm %d. Đến tháng %d năm %d, người đó đã đủ tuổi thi giấy phép lái xe hạng B chưa?" % (m, y, tm, ty), a, w,
                "Phải đủ 18 tuổi. Đến tháng %d năm %d người đó %s %d tuổi." % (tm, ty, "đã đủ" if ok else "mới", age_))


def multi_pts(R, lv):
    a1, a2 = R.choice([2, 4, 6]), R.choice([2, 4, 6, 10])
    left = 12 - a1 - a2
    if left < 0:
        left = 0
    a = "%d điểm" % left if left else "0 điểm, không được lái xe"
    opts = ["%d điểm" % x for x in sorted({12 - a1, 12 - a2, a1 + a2, left + 2}) if x >= 0 and "%d điểm" % x != a]
    w = (opts + ["12 điểm"])[:3]
    if len(set(w)) < 3 or a in w:
        return None
    return item("Giấy phép lái xe có 12 điểm. Tháng 3 em bị trừ %d điểm, tháng 7 cùng năm bị trừ thêm %d điểm. Giấy phép còn bao nhiêu điểm?" % (a1, a2), a, w,
                "12 − %d − %d còn %d điểm (không dưới 0). Bị trừ hết điểm thì không được lái xe." % (a1, a2, left))


INSP = [(1, "36 tháng"), (3, "24 tháng"), (5, "24 tháng"), (6, "24 tháng"), (8, "12 tháng"), (12, "12 tháng"), (15, "12 tháng"), (19, "12 tháng"), (21, "6 tháng"), (25, "6 tháng")]


def insp(R, lv):
    yrs, a = R.choice(INSP)
    w = [x for x in ["36 tháng", "24 tháng", "12 tháng", "6 tháng"] if x != a]
    first = "chưa kiểm định lần nào" if yrs == 1 else "đã kiểm định lần đầu"
    if yrs == 1:
        q = "Ô tô con 5 chỗ không kinh doanh vận tải, mới mua, %s. Chu kỳ kiểm định đầu tiên là bao lâu?" % first
    else:
        q = "Ô tô con 5 chỗ không kinh doanh vận tải đã sản xuất được %d năm. Chu kỳ kiểm định định kỳ là bao lâu?" % yrs
    return item(q, a, w, "Ô tô chở người đến 9 chỗ không kinh doanh vận tải: lần đầu 36 tháng; đến 7 năm: 24 tháng; trên 7 đến 20 năm: 12 tháng; trên 20 năm: 6 tháng.")


MISS = [("không mang chứng nhận đăng ký xe", "chứng nhận đăng ký xe"), ("quên giấy phép lái xe ở nhà", "giấy phép lái xe"),
        ("bảo hiểm trách nhiệm dân sự đã hết hạn", "bảo hiểm trách nhiệm dân sự bắt buộc"), ("tem kiểm định đã hết hạn", "chứng nhận kiểm định")]


def missing(R, lv):
    sit, d = R.choice(MISS)
    a = "Thiếu " + d
    w = ["Thiếu " + x[1] for x in MISS if x[1] != d]
    return item("Cảnh sát dừng xe kiểm tra. Em %s. Em đang thiếu giấy tờ hợp lệ nào?" % sit, a, w,
                "Phải mang đủ và còn hiệu lực: giấy phép lái xe, chứng nhận đăng ký xe, chứng nhận kiểm định và bảo hiểm trách nhiệm dân sự bắt buộc.")


def breath(R, lv):
    v = R.choice([0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.8])
    if R.random() < 0.5:
        i = 0 if v <= 0.25 else (1 if v <= 0.4 else 2)
        q = "Máy đo cho kết quả %s mg/lít khí thở ở người lái ô tô. Mức xử lý là gì?" % dec(v, 2)
    else:
        mg = int(round(v * 200))
        i = 0 if mg <= 50 else (1 if mg <= 80 else 2)
        q = "Xét nghiệm máu của người lái ô tô có %d mg cồn/100 ml máu. Mức xử lý là gì?" % mg
    a = LEVELS[i][1]
    w = [x[1] for x in LEVELS if x[1] != a] + ["Không bị xử phạt vì chưa say"]
    return item(q, a, w, "Mức 1: đến 50 mg/100 ml máu (0,25 mg/lít khí thở); mức 2: trên 50 đến 80 mg (0,25–0,4 mg/lít); mức 3: trên 80 mg (0,4 mg/lít).")


def drive_span(R, lv):
    h1 = R.randrange(5, 15)
    m1 = R.choice([0, 15, 30, 45])
    dur = R.choice([120, 150, 180, 210, 240, 255, 270, 300, 330])
    t2 = h1 * 60 + m1 + dur
    ok = dur <= 240
    a = "Đúng quy định" if ok else "Sai, đã lái liên tục quá 4 giờ"
    w = [x for x in ["Đúng quy định", "Sai, đã lái liên tục quá 4 giờ", "Sai, chỉ được lái liên tục 2 giờ", "Đúng nếu có uống cà phê"] if x != a]
    return item("Một tài xế xe khách lái từ %d giờ %02d đến %d giờ %02d không nghỉ. Như vậy đúng hay sai?" % (h1, m1, t2 // 60, t2 % 60), a, w,
                "Thời gian lái liên tục: %d giờ %02d phút. Không được lái liên tục quá 4 giờ." % (dur // 60, dur % 60))


def day_hours(R, lv):
    xs = [R.choice([2, 3, 3.5, 4]) for _ in range(R.choice([2, 3]))]
    t = sum(xs)
    ok = t <= 10
    a = "Đúng quy định" if ok else "Sai, quá 10 giờ một ngày"
    w = [x for x in ["Đúng quy định", "Sai, quá 10 giờ một ngày", "Sai, quá 8 giờ một ngày", "Sai, quá 12 giờ một ngày"] if x != a]
    parts = " và ".join(dec(x, 1).replace(",0", "") + " giờ" for x in xs)
    return item("Trong một ngày, tài xế xe tải kinh doanh vận tải lái %s, có nghỉ giữa các lần. Tổng thời gian lái như vậy đúng hay sai?" % parts, a, w,
                "Tổng: %s giờ. Không quá 10 giờ trong một ngày và không quá 4 giờ liên tục." % dec(t, 1).replace(",0", ""))


SEATS = [(2, 0, "ô tô 5 chỗ có hai hàng ghế"), (3, 1, "ô tô 7 chỗ có ba hàng ghế"), (1, 0, "ô tô 4 chỗ có hai hàng ghế")]


def seat_where(R, lv):
    kids = R.choice([("bé 3 tuổi", "Ghế sau, trong ghế trẻ em phù hợp"), ("bé 7 tuổi cao 1,20 m", "Ghế sau, có thiết bị an toàn phù hợp"),
                     ("em bé 8 tháng tuổi", "Ghế sau, trong ghế trẻ em quay mặt về phía sau"), ("bé 5 tuổi cao 1,10 m", "Ghế sau, có thiết bị an toàn phù hợp"),
                     ("bé 9 tuổi cao 1,30 m", "Ghế sau, có thiết bị an toàn phù hợp")])
    who, a = kids
    w = ["Ghế trước, người lớn bế trong lòng", "Ghế trước, thắt chung dây với người lớn", "Đứng giữa hai ghế trước"]
    return item("Em chở %s bằng ô tô 5 chỗ. Bé nên ngồi ở đâu?" % who, a, w,
                "Trẻ dưới 10 tuổi và cao dưới 1,35 m không được ngồi cùng hàng ghế với người lái và phải dùng thiết bị an toàn phù hợp với độ tuổi, cân nặng.")


HELM = [("Người ngồi sau xe máy không đội mũ bảo hiểm", "Vi phạm"), ("Người lái đội mũ nhưng không cài quai", "Vi phạm"),
        ("Cả hai người đội mũ và cài quai đúng quy cách", "Đúng quy định"), ("Trẻ 6 tuổi ngồi sau đội mũ bảo hiểm trẻ em có cài quai", "Đúng quy định"),
        ("Người lái đội mũ lưỡi trai thay mũ bảo hiểm", "Vi phạm"), ("Người ngồi sau ôm mũ bảo hiểm trong tay", "Vi phạm")]


def helmet(R, lv):
    sit, a = R.choice(HELM)
    w = [x for x in ["Vi phạm", "Đúng quy định", "Chỉ vi phạm khi đi ban đêm", "Chỉ vi phạm khi đi quốc lộ"] if x != a]
    return item("%s. Trường hợp này đúng quy định hay vi phạm?" % sit, a, w, "Người lái và người ngồi sau xe máy phải đội mũ bảo hiểm và cài quai đúng quy cách.")


def gap_bike(R, lv):
    v = R.choice([30, 40, 50, 60])
    sit = R.choice(["một người đi xe đạp chở hàng cồng kềnh", "một cụ già đi xe đạp", "hai em học sinh đi xe đạp", "một người đi xe đạp điện"])
    a = "Giảm tốc độ, chỉ vượt khi đủ khoảng cách ngang an toàn"
    w = ["Bấm còi liên tục rồi vượt sát", "Giữ %d km/h và vượt ngay" % v, "Đi sát phía sau và nháy đèn pha"]
    return item("Em đang đi %d km/h, phía trước có %s. Em nên làm gì?" % (v, sit), a, w,
                "Người đi xe đạp dễ loạng choạng. Giảm tốc độ và chỉ vượt khi có đủ khoảng cách ngang an toàn.")


UNITS = [
    U("giay-phep-lai-xe-va-giay-to", 1, "Giấy phép lái xe, điểm giấy phép và giấy tờ xe", "Giấy phép lái xe và giấy tờ",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về giấy phép lái xe hạng B, tuổi, thời hạn, điểm giấy phép lái xe, giấy tờ phải mang theo và bảo hiểm bắt buộc.",
      "Hạng B: 18 tuổi, 10 năm, 12 điểm", "Loại xe được lái bằng hạng B, thời hạn giấy phép, cách trừ và phục hồi điểm, giấy tờ cần mang theo.",
      "Giấy phép lái xe, điểm giấy phép lái xe và giấy tờ của xe (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["<b>Hạng B</b>: ô tô chở người đến <b>8 chỗ</b> (không kể chỗ người lái) và ô tô tải đến <b>3.500 kg</b>. Phải đủ <b>18 tuổi</b>; giấy phép có thời hạn <b>10 năm</b>.",
       "Mỗi giấy phép có <b>12 điểm</b>. Không bị trừ điểm trong 12 tháng thì được phục hồi đủ. Bị trừ hết điểm thì không được lái; sau ít nhất <b>6 tháng</b> phải kiểm tra lại kiến thức pháp luật.",
       "Mang theo: giấy phép lái xe, chứng nhận đăng ký xe, chứng nhận kiểm định và <b>bảo hiểm trách nhiệm dân sự bắt buộc</b> (có thể xuất trình qua VNeID khi đã tích hợp)."],
      [("Giấy phép có 12 điểm, em bị trừ 4 điểm. Còn bao nhiêu điểm?", ["12 − 4 = 8"], "8 điểm")],
      ["Nghĩ giấy phép hạng B lái được xe 16 chỗ.", "Nghĩ nộp phạt xong thì được lái tiếp khi đã bị trừ hết điểm.", "Không mua bảo hiểm trách nhiệm dân sự vì nghĩ là tự nguyện."],
      [("Giấy phép lái xe hạng B có thời hạn bao lâu?", "10 năm kể từ ngày cấp. Hạng A1, A và B1 thì không thời hạn."),
       ("Bị trừ điểm thì bao lâu được phục hồi?", "Nếu chưa bị trừ hết điểm và không bị trừ thêm trong 12 tháng kể từ lần gần nhất thì được phục hồi đủ 12 điểm.")],
      dict(qa=L_QA, tf=L_TF, topic="giấy phép lái xe và giấy tờ"),
      [(16, ctx(can_drive, GEN)), (16, ctx(points, GEN)), (12, ctx(expiry, GEN)), (6, ctx(age, GEN)), (10, ctx(doc_purpose, GEN)), (16, birth), (12, ctx(multi_pts, GEN)), (14, ctx(insp, GEN)), (10, ctx(missing, GEN + WX))]),
    U("ruou-bia-dien-thoai-va-met-moi", 2, "Rượu bia, điện thoại và mệt mỏi khi lái xe", "Rượu bia, điện thoại và mệt mỏi",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về nồng độ cồn, mức xử phạt, điện thoại khi lái xe, thời gian lái xe và tình trạng mệt mỏi, buồn ngủ.",
      "Đã uống rượu bia thì không lái xe", "Vì sao nồng độ cồn bị cấm tuyệt đối, các mức xử phạt, cách tránh phân tâm và khi nào phải dừng nghỉ.",
      "Nồng độ cồn, sử dụng điện thoại và thời gian lái xe (Luật Trật tự, an toàn giao thông đường bộ năm 2024 và Nghị định 168/2024/NĐ-CP)",
      ["Luật cấm lái xe khi trong máu hoặc hơi thở <b>có nồng độ cồn</b>, dù rất ít. Cà phê hay nước lạnh không làm hết cồn.",
       "Ô tô: chưa vượt 50 mg/100 ml máu phạt <b>6–8 triệu</b>, trừ 4 điểm; 50–80 mg phạt <b>18–20 triệu</b>, trừ 10 điểm; trên 80 mg phạt <b>30–40 triệu</b>, tước giấy phép <b>22–24 tháng</b>.",
       "Không dùng điện thoại cầm tay khi lái. Lái xe kinh doanh vận tải không quá <b>4 giờ liên tục</b> và <b>10 giờ một ngày</b>. Buồn ngủ thì dừng nghỉ."],
      [("Em lái xe kinh doanh vận tải từ 6 giờ đến 10 giờ 30 không nghỉ. Như vậy có đúng không?", ["Từ 6:00 đến 10:30 là 4 giờ 30 phút", "Quá 4 giờ liên tục"], "Không đúng")],
      ["Nghĩ uống một lon bia vẫn được lái.", "Nhắn tin khi đang dừng đèn đỏ.", "Cố lái tiếp khi đã buồn ngủ."],
      [("Uống một ít bia có bị phạt không?", "Có. Chỉ cần có nồng độ cồn là vi phạm; mức thấp nhất với ô tô là 6–8 triệu đồng và trừ 4 điểm."),
       ("Có được nghe điện thoại khi lái không?", "Không được dùng điện thoại cầm tay. Nếu cần, dừng xe ở nơi an toàn rồi mới nghe.")],
      dict(qa=A_QA, tf=A_TF, topic="rượu bia, điện thoại và mệt mỏi"),
      [(14, ctx(level, WX)), (12, ctx(drink, GEN)), (10, hours), (14, ctx(distract, WX)), (18, ctx(breath, WX)), (18, drive_span), (14, day_hours)]),
    U("day-an-toan-tre-em-va-nguoi-tham-gia-giao-thong", 3, "Dây an toàn, trẻ em và người tham gia giao thông dễ bị tổn thương", "Dây an toàn và trẻ em",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về dây an toàn, chở trẻ em trên ô tô, mũ bảo hiểm, xe máy chở người và cách nhường người đi bộ, người đi xe đạp.",
      "Mọi chỗ có dây đều phải thắt dây", "Ai phải thắt dây an toàn, trẻ em ngồi ở đâu, xe máy chở được mấy người và cách vượt người đi xe đạp.",
      "Dây an toàn, chở trẻ em và nhường đường cho người dễ bị tổn thương (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["Người lái và mọi người ngồi trên ô tô ở chỗ có trang bị <b>dây an toàn</b> phải thắt dây khi xe chạy, kể cả ghế sau.",
       "Từ 1/1/2026: trẻ <b>dưới 10 tuổi và cao dưới 1,35 m</b> không được ngồi cùng hàng ghế với người lái (trừ xe chỉ có một hàng ghế) và phải dùng thiết bị an toàn phù hợp.",
       "Xe máy chỉ chở <b>một người</b>; được chở hai khi chở người bệnh cấp cứu, trẻ em dưới 12 tuổi hoặc áp giải. Người đi bộ, xe đạp, trẻ em: đi chậm, nhường đường."],
      [("Bé 9 tuổi cao 1,40 m có được ngồi ghế trước không?", ["Dưới 10 tuổi nhưng cao từ 1,35 m trở lên", "Không thuộc trường hợp cấm"], "Được, nếu thắt dây an toàn đúng cách")],
      ["Không thắt dây ở ghế sau vì “đi gần”.", "Bế trẻ trong lòng ở ghế trước.", "Vượt sát người đi xe đạp."],
      [("Trẻ em ngồi ghế trước được không?", "Trẻ dưới 10 tuổi và cao dưới 1,35 m thì không được ngồi cùng hàng ghế với người lái (trừ xe chỉ có một hàng ghế)."),
       ("Người ngồi sau xe máy có phải đội mũ không?", "Có. Cả người lái và người ngồi sau đều phải đội mũ bảo hiểm và cài quai đúng quy cách.")],
      dict(qa=B_QA, tf=B_TF, topic="dây an toàn và trẻ em"),
      [(18, ctx(front, GEN)), (12, ctx(belt, WX)), (14, ctx(vuln, WX)), (12, ctx(moto, GEN + WX)), (12, ctx(seat_where, GEN + WX)), (12, ctx(helmet, GEN + WX)), (14, ctx(gap_bike, WX))]),
    U("den-xe-thoi-tiet-va-xu-ly-tai-nan", 4, "Đèn xe, còi, thời tiết xấu và xử lý tai nạn", "Đèn xe, thời tiết và tai nạn",
      "Thi lý thuyết lái xe hạng B: 1000 câu hỏi về thời gian bật đèn, đèn chiếu xa và gần, sử dụng còi, lái xe khi mưa, sương mù, ngập nước và xử lý tai nạn, sơ cứu.",
      "Bật đèn từ 18 giờ đến 6 giờ sáng", "Khi nào bật đèn và dùng đèn nào, giờ cấm bấm còi, cách lái khi thời tiết xấu và việc phải làm khi có tai nạn.",
      "Sử dụng đèn, còi, lái xe trong điều kiện thời tiết xấu và xử lý tai nạn (Luật Trật tự, an toàn giao thông đường bộ năm 2024)",
      ["Bật đèn chiếu sáng từ <b>18 giờ</b> hôm trước đến <b>6 giờ</b> hôm sau, và khi sương mù, mưa, thời tiết xấu. Gặp xe ngược chiều, người đi bộ, đi trong khu đông dân cư có đèn: dùng <b>đèn chiếu gần</b>.",
       "Không bấm còi từ <b>22 giờ đến 5 giờ</b> trong khu đông dân cư (trừ xe ưu tiên). Trời mưa, sương mù: giảm tốc độ, tăng khoảng cách.",
       "Tai nạn: dừng xe, giữ nguyên hiện trường, cấp cứu người bị nạn và báo <b>113</b> (Công an), <b>115</b> (cấp cứu), <b>114</b> (cháy, cứu nạn)."],
      [("Lúc 18 giờ 30, trời chưa tối hẳn. Em có phải bật đèn không?", ["Khung giờ bật đèn: 18 giờ đến 6 giờ", "18:30 nằm trong khung giờ"], "Có")],
      ["Không bật đèn lúc chạng vạng vì “trời còn sáng”.", "Bật đèn pha khi gặp xe ngược chiều.", "Rời hiện trường sau khi gây tai nạn."],
      [("Khung giờ bật đèn có thay đổi không?", "Có. Từ 1/1/2025 là từ 18 giờ hôm trước đến 6 giờ hôm sau (trước đây là 19 giờ đến 5 giờ)."),
       ("Gặp tai nạn có người bị thương thì gọi số nào?", "Gọi 115 để cấp cứu và 113 để báo Công an; nếu cháy hoặc cần cứu hộ thì gọi 114.")],
      dict(qa=W_QA, tf=W_TF, topic="đèn xe, thời tiết và tai nạn", w_roman=3, w_count=2),
      [(16, ctx(lights_time, GEN)), (14, ctx(beam, GEN)), (12, ctx(horn, GEN)), (12, ctx(emergency, GEN)), (14, ctx(weather, GEN)), (10, cpr)]),
]
