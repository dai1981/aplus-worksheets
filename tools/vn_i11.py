# -*- coding: utf-8 -*-
"""Việt Nam / Tin học: lớp 11–12 (Chương trình GDPT 2018, phần chung và hai định hướng Tin học ứng dụng, Khoa học máy tính; SGK Kết nối tri thức)"""
import math
import vn_inf_gen as D
from vn_inf_gen import sq, nq, mil
from vn_i3 import U, FQ, BQ

# --------------------------------------------------------------------------- bài tập sinh tự động
HS = [("An", "11A1", 8.5), ("Bình", "11A2", 6.0), ("Chi", "11A1", 9.0), ("Dũng", "11A3", 5.5), ("Hà", "11A2", 7.5), ("Khoa", "11A3", 8.0), ("Lan", "11A1", 6.5)]


def d(v):
    return ("%.1f" % v).replace(".", ",")


def sql(R):
    rows = R.sample(HS, 5)
    tab = "<table class='sn-table'><tr><th>HoTen</th><th>Lop</th><th>Diem</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (a, b, d(c)) for a, b, c in rows) + "</table>"
    k = R.randrange(4)
    if k == 0:
        v = R.choice([6, 7, 8])
        c = sum(1 for r in rows if r[2] >= v)
        return nq(tab + "Câu truy vấn <b>SELECT COUNT(*) FROM HocSinh WHERE Diem &gt;= %d</b> cho kết quả nào?" % v, c, [c + 1, 5 - c, 5, c - 1 if c else 3], "",
                  "Đếm các bản ghi có Diem ≥ %d: %d bản ghi." % (v, c))
    if k == 1:
        m = max(rows, key=lambda r: r[2])
        return sq(tab + "Câu truy vấn <b>SELECT HoTen FROM HocSinh ORDER BY Diem DESC</b> cho tên nào ở dòng đầu?", m[0], [r[0] for r in rows if r != m],
                  "DESC sắp xếp giảm dần nên điểm cao nhất (%s) đứng đầu: %s." % (d(m[2]), m[0]))
    if k == 2:
        lop = R.choice(sorted({r[1] for r in rows}))
        names = [r[0] for r in rows if r[1] == lop]
        others = [r[0] for r in rows if r[1] != lop]
        if not others:
            return None
        return sq(tab + "Câu truy vấn <b>SELECT HoTen FROM HocSinh WHERE Lop = &#39;%s&#39;</b> cho kết quả nào?" % lop, ", ".join(names),
                  [", ".join(others[:2]), ", ".join(r[0] for r in rows), others[0]], "Chỉ chọn các bản ghi có Lop là %s." % lop)
    mx = max(r[2] for r in rows)
    return sq(tab + "Câu truy vấn <b>SELECT MAX(Diem) FROM HocSinh</b> cho kết quả nào?", d(mx),
              [d(min(r[2] for r in rows)), d(sum(r[2] for r in rows)), d(mx - 0.5), "10,0"], "MAX trả về giá trị lớn nhất của trường Diem: %s." % d(mx))


def buoc(R):
    k = R.randrange(4)
    n = R.choice([100, 1000, 10000, 1000000])
    if k == 0:
        return nq("Tìm kiếm tuần tự trên dãy %s phần tử, trường hợp xấu nhất cần bao nhiêu lần so sánh?" % mil(n), n, [n // 2, n * 2, n - 1, 20], "lần",
                  "Trường hợp xấu nhất phải xét hết %s phần tử." % mil(n))
    if k == 1:
        c = math.ceil(math.log2(n + 1))
        return nq("Tìm kiếm nhị phân trên dãy đã sắp xếp gồm %s phần tử, trường hợp xấu nhất cần khoảng bao nhiêu lần so sánh?" % mil(n), c, [n // 2, c * 2, n, c + 10], "lần",
                  "Mỗi lần so sánh loại một nửa dãy; 2 mũ %d lớn hơn %s nên cần khoảng %d lần." % (c, mil(n), c))
    m = R.choice([10, 20, 50, 100])
    if k == 2:
        return nq("Hai vòng lặp lồng nhau, mỗi vòng lặp %d lần. Lệnh trong vòng lặp trong được thực hiện bao nhiêu lần?" % m, m * m, [2 * m, m, m * m + m, m * 10], "lần",
                  "%d × %d = %s." % (m, m, mil(m * m)))
    t = R.choice([1, 2, 5])
    return nq("Một thuật toán có độ phức tạp O(n) chạy hết %d giây với %s phần tử. Nếu số phần tử tăng 10 lần thì cần khoảng bao nhiêu giây?" % (t, mil(m * 100)), t * 10,
              [t * 100, t, t * 2, t * 20], "giây", "Với O(n), thời gian tăng theo số phần tử: %d × 10 = %d giây." % (t, t * 10))


CSS = [("color", "màu chữ"), ("background-color", "màu nền"), ("font-size", "cỡ chữ"), ("font-family", "phông chữ"), ("text-align", "căn lề văn bản"),
       ("margin", "lề ngoài của phần tử"), ("padding", "khoảng cách từ nội dung đến viền"), ("border", "đường viền"), ("width", "chiều rộng"), ("font-weight", "độ đậm của chữ")]


def css(R):
    k = R.randrange(3)
    if k == 0:
        p, v = R.choice(CSS)
        return sq("Thuộc tính CSS <b>%s</b> dùng để định dạng gì?" % p, v, [y for x, y in CSS if x != p][:9], "%s quy định %s." % (p, v))
    if k == 1:
        sel = R.choice([("p", "mọi đoạn văn (thẻ p)"), (".note", "các phần tử có class=&quot;note&quot;"), ("#menu", "phần tử có id=&quot;menu&quot;"), ("h1", "mọi tiêu đề cấp 1 (thẻ h1)")])
        wr = [w for s2, w in [("p", "mọi đoạn văn (thẻ p)"), (".note", "các phần tử có class=&quot;note&quot;"), ("#menu", "phần tử có id=&quot;menu&quot;"), ("h1", "mọi tiêu đề cấp 1 (thẻ h1)")] if s2 != sel[0]]
        return sq("<span class='code'>%s { color: red; }</span>Bộ chọn CSS này áp dụng cho phần tử nào?" % sel[0], sel[1], wr, "Bộ chọn %s chọn %s." % ({"p": "p", ".note": "dấu chấm với note", "#menu": "dấu thăng với menu", "h1": "h1"}[sel[0]], sel[1]))
    p, v = R.choice(CSS[:5])
    return sq("Muốn đổi <b>%s</b> của đoạn văn, dùng thuộc tính CSS nào?" % v, p, [x for x, _ in CSS if x != p][:9], "%s quy định %s." % (p, v))


# --------------------------------------------------------------------------- bảng: lớp 11
OS = [("hệ điều hành", "phần mềm quản lí phần cứng, tệp và chạy các phần mềm khác"), ("phần mềm nguồn mở", "phần mềm công bố mã nguồn, cho phép xem, sửa và phân phối lại"),
      ("phần mềm thương mại", "phần mềm phải mua giấy phép, thường không công bố mã nguồn"), ("phần mềm miễn phí", "phần mềm dùng không mất tiền nhưng có thể không mở mã nguồn"),
      ("giấy phép GPL", "giấy phép nguồn mở yêu cầu bản sửa đổi cũng phải mở mã nguồn"), ("Linux", "hệ điều hành nguồn mở phổ biến trên máy chủ"),
      ("Android", "hệ điều hành cho điện thoại thông minh dựa trên nhân Linux"), ("giao diện đồ họa", "cách giao tiếp với máy tính qua cửa sổ, biểu tượng và chuột"),
      ("giao diện dòng lệnh", "cách giao tiếp với máy tính bằng cách gõ lệnh"), ("trình điều khiển thiết bị", "phần mềm giúp hệ điều hành điều khiển một thiết bị phần cứng")]
OS_G = {"hệ điều hành": ["Windows", "Linux", "macOS", "Android", "iOS"],
        "phần mềm ứng dụng": ["trình duyệt web", "phần mềm soạn thảo văn bản", "phần mềm bảng tính", "phần mềm chỉnh sửa ảnh", "phần mềm học tiếng Anh"],
        "phần mềm nguồn mở": ["LibreOffice", "Firefox", "GIMP", "VLC", "Python"]}
OS_T = ["Hệ điều hành quản lí bộ nhớ và tệp.", "Phần mềm nguồn mở cho phép xem mã nguồn.", "Android là hệ điều hành cho thiết bị di động.", "Có thể dùng phần mềm nguồn mở cho mục đích thương mại tùy giấy phép.",
        "Trình điều khiển giúp hệ điều hành làm việc với thiết bị.", "Linux được dùng nhiều trên máy chủ."]
OS_F = [("Phần mềm miễn phí luôn là phần mềm nguồn mở.", "Có phần mềm miễn phí nhưng không mở mã nguồn."), ("Trình duyệt web là hệ điều hành.", "Trình duyệt web là phần mềm ứng dụng."),
        ("Phần mềm nguồn mở không được sửa đổi.", "Giấy phép nguồn mở cho phép sửa đổi."), ("Máy tính chạy được mà không cần hệ điều hành để dùng các ứng dụng thông thường.", "Các ứng dụng cần hệ điều hành để chạy.")]

HW = [("CPU", "bộ xử lí trung tâm, thực hiện các lệnh của chương trình"), ("ALU", "bộ phận thực hiện phép toán số học và lôgic trong CPU"), ("thanh ghi", "bộ nhớ rất nhỏ và rất nhanh bên trong CPU"),
      ("RAM", "bộ nhớ trong, mất dữ liệu khi tắt máy"), ("ROM", "bộ nhớ chỉ đọc, giữ dữ liệu khi tắt máy"), ("bộ nhớ đệm (cache)", "bộ nhớ nhanh giữa CPU và RAM"),
      ("SSD", "thiết bị lưu trữ không có bộ phận chuyển động, nhanh hơn ổ đĩa cứng"), ("bo mạch chủ", "bảng mạch kết nối các linh kiện của máy tính"),
      ("xung nhịp", "số chu kì mỗi giây của CPU, đo bằng GHz"), ("mạch lôgic", "mạch điện tử thực hiện các phép toán AND, OR, NOT")]
HW_T = ["RAM mất dữ liệu khi tắt máy.", "ALU nằm trong CPU.", "Cache nhanh hơn RAM.", "SSD nhanh hơn ổ đĩa cứng HDD.", "Mạch lôgic xây dựng từ các cổng AND, OR, NOT.", "Xung nhịp đo bằng GHz."]
HW_F = [("ROM mất dữ liệu khi tắt máy.", "ROM giữ dữ liệu khi tắt máy."), ("Ổ cứng nhanh hơn RAM.", "RAM nhanh hơn ổ cứng."),
        ("ALU dùng để lưu trữ lâu dài.", "ALU thực hiện phép toán."), ("Thanh ghi nằm trên ổ cứng.", "Thanh ghi nằm trong CPU.")]
HW_G = {"bộ nhớ trong": ["RAM", "ROM", "cache", "thanh ghi", "bộ nhớ đệm của CPU", "RAM của điện thoại"], "bộ nhớ ngoài": ["ổ đĩa cứng", "SSD", "thẻ nhớ", "USB", "đĩa quang", "ổ cứng gắn ngoài"]}

ON = [("lưu trữ trực tuyến", "lưu tệp trên máy chủ qua Internet như Google Drive, OneDrive"), ("chia sẻ tệp", "cho người khác xem hoặc sửa tệp qua đường liên kết"),
      ("quyền truy cập", "quy định ai được xem, nhận xét hoặc chỉnh sửa"), ("đồng bộ", "giữ cho tệp trên máy và trên mạng giống nhau"),
      ("lịch sử phiên bản", "bản ghi các lần sửa, cho phép khôi phục bản cũ"), ("máy tìm kiếm", "công cụ tìm trang web theo từ khóa"),
      ("từ khóa", "từ hoặc cụm từ nhập vào máy tìm kiếm"), ("toán tử tìm kiếm", "kí hiệu giúp tìm chính xác hơn, như dấu ngoặc kép"),
      ("thư điện tử", "thư gửi qua Internet đến địa chỉ email"), ("CC", "gửi bản sao thư cho người khác, mọi người đều thấy địa chỉ")]
ON_T = ["Có thể khôi phục bản cũ nhờ lịch sử phiên bản.", "Nên cấp quyền vừa đủ khi chia sẻ tệp.", "Đặt cụm từ trong ngoặc kép giúp tìm chính xác cụm từ đó.", "Lưu trữ trực tuyến cần kết nối Internet.",
        "BCC giấu địa chỉ người nhận với những người khác.", "Đồng bộ giúp truy cập tệp từ nhiều thiết bị."]
ON_F = [("Chia sẻ quyền chỉnh sửa cho mọi người là an toàn nhất.", "Nên cấp quyền vừa đủ."), ("Lưu trữ trực tuyến không bao giờ mất dữ liệu.", "Vẫn nên sao lưu ở nhiều nơi."),
        ("Mọi kết quả tìm kiếm đều đáng tin.", "Cần kiểm tra nguồn."), ("CC giấu địa chỉ người nhận.", "BCC mới giấu địa chỉ.")]
ON_G = {"dịch vụ lưu trữ trực tuyến": ["Google Drive", "OneDrive", "Dropbox", "iCloud Drive"], "máy tìm kiếm": ["Google", "Bing", "Cốc Cốc", "DuckDuckGo"],
        "dịch vụ thư điện tử": ["Gmail", "Outlook.com", "Yahoo Mail", "Zoho Mail"]}

LAW = [("Luật An ninh mạng 2018", "luật quy định bảo vệ an ninh quốc gia và trật tự trên không gian mạng"), ("Nghị định 13/2023/NĐ-CP", "quy định về bảo vệ dữ liệu cá nhân"),
       ("Luật Sở hữu trí tuệ", "luật bảo hộ quyền tác giả, sáng chế và nhãn hiệu"), ("dữ liệu cá nhân", "thông tin gắn với một người cụ thể như họ tên, số định danh"),
       ("dữ liệu cá nhân nhạy cảm", "dữ liệu về sức khỏe, tôn giáo, sinh trắc học cần bảo vệ đặc biệt"), ("sự đồng ý", "việc chủ thể dữ liệu cho phép xử lí dữ liệu của mình"),
       ("quyền tác giả", "quyền của người tạo ra tác phẩm"), ("vi phạm bản quyền", "sao chép, phân phối tác phẩm khi không được phép"),
       ("tin giả", "thông tin sai sự thật được lan truyền như tin thật"), ("lừa đảo trực tuyến", "lợi dụng mạng để chiếm đoạt tiền hoặc thông tin")]
LAW_T = ["Họ tên và số định danh là dữ liệu cá nhân.", "Phải được đồng ý trước khi đăng ảnh người khác.", "Phần mềm được bảo hộ quyền tác giả.", "Chia sẻ tin giả có thể bị xử phạt.",
         "Dữ liệu sức khỏe là dữ liệu nhạy cảm.", "Có thể báo cáo lừa đảo trực tuyến cho cơ quan chức năng."]
LAW_F = [("Mọi nội dung trên mạng đều được sao chép tự do.", "Phần lớn được bảo hộ bản quyền."), ("Dữ liệu cá nhân chỉ được bảo vệ khi ở trên giấy.", "Dữ liệu số cũng được bảo vệ."),
         ("Chỉ chia sẻ lại tin giả thì không có lỗi.", "Chia sẻ tin giả cũng có thể bị xử phạt."), ("Đã đồng ý thì không thể rút lại sự đồng ý.", "Chủ thể dữ liệu có quyền rút lại sự đồng ý.")]
LAW_G = {"hành vi đúng": ["ghi nguồn khi dùng ảnh của người khác", "dùng phần mềm có bản quyền", "kiểm tra tin trước khi chia sẻ", "hỏi ý kiến bạn trước khi đăng ảnh",
                         "dùng hình ảnh có giấy phép Creative Commons đúng điều kiện", "báo cáo trang web lừa đảo"],
         "hành vi vi phạm": ["bẻ khóa phần mềm để dùng", "đăng thông tin cá nhân của bạn khi chưa được phép", "chia sẻ tin đồn chưa kiểm chứng", "sao chép bài viết mà không ghi nguồn",
                             "tải phim có bản quyền từ trang lậu rồi chia sẻ lại", "đăng nhập vào tài khoản của người khác khi chưa được phép"]}

DB = [("cơ sở dữ liệu", "tập hợp dữ liệu có liên quan, được lưu trữ có tổ chức"), ("hệ quản trị cơ sở dữ liệu", "phần mềm để tạo, cập nhật và khai thác cơ sở dữ liệu"),
      ("bảng", "nơi lưu dữ liệu theo hàng và cột"), ("bản ghi", "một hàng của bảng, ứng với một đối tượng"), ("trường", "một cột của bảng, ứng với một thuộc tính"),
      ("khóa chính", "trường có giá trị không trùng nhau, dùng để phân biệt các bản ghi"), ("khóa ngoài", "trường dùng để liên kết với khóa chính của bảng khác"),
      ("SQL", "ngôn ngữ truy vấn dữ liệu có cấu trúc"), ("truy vấn", "yêu cầu lấy dữ liệu thỏa mãn điều kiện"), ("cơ sở dữ liệu quan hệ", "cơ sở dữ liệu gồm các bảng có liên kết với nhau")]
DB_G = {"thích hợp làm khóa chính": ["mã học sinh", "số căn cước", "mã sản phẩm", "số hóa đơn", "mã nhân viên", "mã sách trong thư viện", "số thứ tự đơn hàng"],
        "không thích hợp làm khóa chính": ["họ tên", "lớp", "điểm", "quê quán", "ngày sinh", "giá sản phẩm", "giới tính"]}
DB_T = ["Khóa chính không được trùng nhau.", "Một hàng của bảng là một bản ghi.", "SELECT dùng để lấy dữ liệu.", "Cơ sở dữ liệu giúp giảm dư thừa dữ liệu.",
        "WHERE dùng để đặt điều kiện.", "ORDER BY … DESC sắp xếp giảm dần."]
DB_F = [("Họ tên luôn thích hợp làm khóa chính.", "Họ tên có thể trùng."), ("Một cột của bảng là một bản ghi.", "Một cột là một trường."),
        ("SQL chỉ dùng để sắp xếp.", "SQL dùng để lấy, thêm, sửa, xóa dữ liệu."), ("ORDER BY … DESC sắp xếp tăng dần.", "DESC sắp xếp giảm dần.")]

ALG = [("độ phức tạp thời gian", "mức tăng thời gian chạy khi kích thước dữ liệu tăng"), ("O(1)", "thời gian không đổi, không phụ thuộc kích thước dữ liệu"),
       ("O(log n)", "thời gian tăng rất chậm, như tìm kiếm nhị phân"), ("O(n)", "thời gian tăng tỉ lệ với kích thước dữ liệu"), ("O(n²)", "thời gian tăng theo bình phương, như hai vòng lặp lồng nhau"),
       ("trường hợp xấu nhất", "bộ dữ liệu làm thuật toán chạy lâu nhất"), ("kiểm thử", "chạy chương trình với nhiều bộ dữ liệu để tìm lỗi"), ("giá trị biên", "dữ liệu nằm ở ranh giới của điều kiện")]
ALG_T = ["Tìm kiếm nhị phân cần dãy đã sắp xếp.", "Hai vòng lặp lồng nhau thường có độ phức tạp O(n²).", "Với dữ liệu lớn, O(log n) nhanh hơn O(n).", "Nên kiểm thử với giá trị biên."]
ALG_F = [("Tìm kiếm nhị phân dùng được với dãy chưa sắp xếp.", "Cần sắp xếp trước."), ("O(n²) luôn nhanh hơn O(n).", "Với dữ liệu lớn, O(n²) chậm hơn nhiều."),
         ("O(1) nghĩa là chạy trong 1 giây.", "O(1) là thời gian không đổi."), ("Kiểm thử một lần là đủ.", "Cần nhiều bộ dữ liệu.")]

# --------------------------------------------------------------------------- bảng: lớp 12
AI = [("trí tuệ nhân tạo (AI)", "khả năng của máy tính thực hiện những việc cần trí thông minh như con người"), ("học máy", "máy tính tự học quy luật từ dữ liệu"),
      ("dữ liệu huấn luyện", "dữ liệu dùng để dạy mô hình"), ("dữ liệu kiểm tra", "dữ liệu mới dùng để đánh giá mô hình"), ("mô hình", "kết quả học được, dùng để dự đoán dữ liệu mới"),
      ("độ chính xác", "tỉ lệ dự đoán đúng"), ("thiên lệch dữ liệu", "dữ liệu huấn luyện không đại diện cho mọi nhóm, gây kết quả không công bằng"),
      ("phân loại", "dự đoán dữ liệu thuộc nhóm nào"), ("AI tạo sinh", "AI tạo ra văn bản, hình ảnh hoặc âm thanh mới"), ("xử lí ngôn ngữ tự nhiên", "giúp máy tính hiểu và tạo ra ngôn ngữ của con người")]
AI_G = {"ứng dụng AI": ["gợi ý video", "dịch máy", "nhận dạng khuôn mặt", "lọc thư rác", "trợ lí ảo bằng giọng nói", "nhận dạng chữ viết tay"],
        "không cần AI": ["máy tính bỏ túi cộng hai số", "đồng hồ báo thức theo giờ đặt", "công tắc bật tắt đèn", "quạt quay theo nút bấm", "bộ đếm ngược thời gian", "máy in in đúng tệp được gửi"]}
AI_T = ["AI học từ dữ liệu huấn luyện.", "Dữ liệu thiên lệch làm kết quả không công bằng.", "Cần đánh giá mô hình bằng dữ liệu kiểm tra.", "Nội dung do AI tạo sinh cần được kiểm chứng.",
        "Con người chịu trách nhiệm về quyết định có dùng AI.", "AI có thể lọc thư rác."]
AI_F = [("AI không bao giờ sai.", "AI có thể sai, nhất là khi dữ liệu kém."), ("Dữ liệu huấn luyện không ảnh hưởng đến sự công bằng.", "Dữ liệu thiên lệch gây kết quả không công bằng."),
        ("Đánh giá bằng dữ liệu huấn luyện là đủ.", "Cần dữ liệu kiểm tra chưa thấy."), ("Câu trả lời của AI tạo sinh luôn đúng.", "Cần kiểm chứng thông tin.")]

NETD = [("switch", "thiết bị nối các máy trong mạng LAN và chuyển dữ liệu đúng máy nhận"), ("router", "thiết bị định tuyến, chuyển gói tin giữa các mạng"),
        ("access point", "điểm truy cập không dây cho mạng Wi-Fi"), ("modem", "thiết bị chuyển đổi tín hiệu để kết nối với nhà cung cấp Internet"),
        ("cáp xoắn đôi", "loại cáp mạng phổ biến trong mạng LAN"), ("cáp quang", "cáp truyền dữ liệu bằng ánh sáng, tốc độ cao"),
        ("TCP/IP", "bộ giao thức nền tảng của Internet"), ("DHCP", "giao thức tự động cấp địa chỉ IP cho thiết bị"), ("DNS", "hệ thống đổi tên miền thành địa chỉ IP"),
        ("ISP", "nhà cung cấp dịch vụ Internet")]
NETD_G = {"thiết bị mạng": ["switch", "router", "access point", "modem"], "đường truyền": ["cáp xoắn đôi", "cáp quang", "sóng Wi-Fi", "sóng di động 4G"],
          "giao thức": ["TCP", "IP", "HTTP", "DHCP", "DNS"]}
NETD_T = ["Router chuyển gói tin giữa các mạng.", "Cáp quang truyền dữ liệu bằng ánh sáng.", "DHCP cấp địa chỉ IP tự động.", "Switch kết nối các máy trong mạng LAN.",
          "Access point cho phép kết nối Wi-Fi.", "ISP cung cấp đường truyền Internet."]
NETD_F = [("Switch dùng để kết nối các mạng khác nhau trên toàn cầu.", "Đó là việc của router."), ("Cáp quang truyền bằng âm thanh.", "Cáp quang truyền bằng ánh sáng."),
          ("DNS cấp địa chỉ IP cho máy tính.", "DHCP cấp địa chỉ IP; DNS đổi tên miền."), ("Wi-Fi không cần thiết bị nào.", "Cần access point hoặc router không dây.")]

ETQ = [("văn hóa giao tiếp trên mạng", "cách ứng xử lịch sự, tôn trọng khi trao đổi trên mạng"), ("bắt nạt trực tuyến", "hành vi chế giễu, đe dọa người khác lặp đi lặp lại qua mạng"),
       ("dấu chân số", "dấu vết dữ liệu ta để lại khi dùng Internet"), ("tin giả", "thông tin sai được trình bày như tin thật"), ("deepfake", "ảnh, video giả do AI tạo ra trông như thật"),
       ("lừa đảo trực tuyến", "lợi dụng mạng để chiếm đoạt tiền hoặc thông tin"), ("cài đặt quyền riêng tư", "chọn ai được xem bài đăng và thông tin của mình"),
       ("xác thực hai lớp", "đăng nhập cần thêm một bước như mã OTP"), ("mã OTP", "mã dùng một lần để xác nhận giao dịch hoặc đăng nhập"), ("phishing", "trang web hoặc tin nhắn giả để lừa lấy mật khẩu")]
ETQ_G = {"ứng xử phù hợp": ["góp ý lịch sự", "kiểm tra tin trước khi chia sẻ", "hỏi ý kiến trước khi đăng ảnh bạn", "báo cáo nội dung bắt nạt", "bảo mật mã OTP", "bật xác thực hai lớp", "đăng xuất khỏi máy dùng chung"],
         "ứng xử không phù hợp": ["bình luận xúc phạm người khác", "chia sẻ tin chưa kiểm chứng", "đăng ảnh bạn khi chưa được phép", "cho người lạ biết mã OTP", "nhấp liên kết lạ để nhận quà", "dùng một mật khẩu cho mọi tài khoản", "công khai số điện thoại của bạn"]}
ETQ_T = ["Ngân hàng không bao giờ hỏi mã OTP qua điện thoại.", "Những gì đăng lên mạng có thể tồn tại lâu dài.", "Nên kiểm tra tin từ nhiều nguồn.", "Bị bắt nạt trên mạng nên lưu bằng chứng và báo người lớn.",
         "Deepfake có thể trông rất thật.", "Xác thực hai lớp giúp bảo vệ tài khoản."]
ETQ_F = [("Xóa bài đăng thì không ai còn thấy.", "Có thể đã bị chụp màn hình."), ("Tin được chia sẻ nhiều là tin thật.", "Tin giả cũng có thể được chia sẻ nhiều."),
         ("Cho bạn thân biết mật khẩu là an toàn.", "Mật khẩu là của riêng mình."), ("Deepfake luôn dễ nhận ra bằng mắt thường.", "Nhiều deepfake rất khó nhận ra.")]

WEB = [("CSS", "ngôn ngữ định dạng màu sắc, phông chữ và bố cục trang web"), ("bộ chọn", "phần chỉ ra phần tử được định dạng, ví dụ tên thẻ p"),
       ("class", "thuộc tính đặt tên nhóm cho nhiều phần tử, chọn bằng dấu chấm"), ("id", "thuộc tính đặt tên duy nhất cho một phần tử, chọn bằng dấu #"),
       ("tệp CSS ngoài", "tệp riêng chứa CSS, liên kết vào trang bằng thẻ link"), ("thẻ form", "thẻ tạo biểu mẫu nhập dữ liệu"), ("thẻ input", "thẻ tạo ô nhập liệu trong biểu mẫu"),
       ("thiết kế đáp ứng", "trang web tự thay đổi bố cục cho vừa màn hình điện thoại hoặc máy tính"), ("tên miền", "địa chỉ dễ nhớ của website"), ("lưu trữ web (hosting)", "dịch vụ đặt website trên máy chủ")]
WEB_T = ["CSS tách phần trình bày khỏi nội dung.", "Bộ chọn bắt đầu bằng dấu chấm chọn theo class.", "Một tệp CSS ngoài có thể dùng cho nhiều trang.", "Thiết kế đáp ứng giúp xem tốt trên điện thoại.",
         "Thẻ input dùng trong biểu mẫu.", "Mỗi id chỉ nên dùng cho một phần tử."]
WEB_F = [("CSS dùng để viết nội dung trang web.", "HTML viết nội dung, CSS định dạng."), ("Bộ chọn #menu chọn các phần tử có class menu.", "# chọn theo id."),
         ("Mỗi trang phải có tệp CSS riêng.", "Nhiều trang dùng chung một tệp CSS."), ("Thuộc tính color đổi màu nền.", "color đổi màu chữ; background-color đổi màu nền.")]

DS = [("khoa học dữ liệu", "lĩnh vực thu thập, xử lí và phân tích dữ liệu để rút ra tri thức"), ("làm sạch dữ liệu", "sửa hoặc loại bỏ dữ liệu sai, trùng, thiếu"),
      ("trực quan hóa dữ liệu", "trình bày dữ liệu bằng biểu đồ để dễ hiểu"), ("dữ liệu lớn", "dữ liệu rất nhiều, đa dạng, tạo ra nhanh"), ("giá trị ngoại lai", "giá trị khác biệt nhiều so với phần lớn dữ liệu"),
      ("trung bình", "tổng các giá trị chia cho số giá trị"), ("trung vị", "giá trị ở giữa khi sắp xếp dữ liệu"), ("tương quan", "mối liên hệ giữa hai đại lượng"),
      ("mẫu", "một phần của tổng thể được chọn ra để nghiên cứu"), ("mô phỏng", "dùng chương trình để bắt chước một quá trình thực tế")]
DS_T = ["Giá trị ngoại lai ảnh hưởng đến trung bình nhiều hơn trung vị.", "Tương quan không có nghĩa là quan hệ nhân quả.", "Mẫu cần đại diện cho tổng thể.", "Cần làm sạch dữ liệu trước khi phân tích.",
        "Biểu đồ đường phù hợp với dữ liệu theo thời gian.", "Mô phỏng giúp thử nghiệm những việc nguy hiểm hoặc tốn kém."]
DS_F = [("Trung vị là giá trị xuất hiện nhiều nhất.", "Đó là mốt."), ("Hai đại lượng tương quan thì cái này là nguyên nhân của cái kia.", "Có thể có yếu tố khác."),
        ("Dữ liệu trùng không ảnh hưởng đến kết quả.", "Dữ liệu trùng làm lệch kết quả."), ("Kết quả mô phỏng luôn đúng tuyệt đối.", "Cần so sánh với thực tế.")]

JOB = [("lập trình viên", "viết và kiểm thử phần mềm"), ("kĩ sư dữ liệu", "xây dựng hệ thống thu thập và lưu trữ dữ liệu"), ("nhà khoa học dữ liệu", "phân tích dữ liệu để hỗ trợ ra quyết định"),
       ("kĩ sư an ninh mạng", "bảo vệ hệ thống trước các cuộc tấn công"), ("quản trị mạng", "lắp đặt và vận hành mạng máy tính của cơ quan"), ("thiết kế UI/UX", "thiết kế giao diện và trải nghiệm người dùng"),
       ("kĩ sư AI", "xây dựng và huấn luyện mô hình trí tuệ nhân tạo"), ("kiểm thử phần mềm", "tìm lỗi trong phần mềm trước khi phát hành"), ("quản trị cơ sở dữ liệu", "vận hành và bảo vệ cơ sở dữ liệu"),
       ("kĩ thuật viên phần cứng", "lắp ráp, sửa chữa máy tính và thiết bị")]
JOB_T = ["Ngành tin học có nhiều nghề khác nhau.", "Kĩ sư an ninh mạng bảo vệ hệ thống.", "Nhiều nghề cần kĩ năng làm việc nhóm.", "Học suốt đời là cần thiết trong ngành tin học.",
         "Thiết kế UI/UX quan tâm đến người dùng.", "Kiểm thử phần mềm giúp giảm lỗi khi phát hành."]
JOB_F = [("Ngành tin học chỉ có nghề lập trình viên.", "Có nhiều nghề như dữ liệu, an ninh mạng, thiết kế."), ("Người làm tin học không cần kĩ năng giao tiếp.", "Cần làm việc nhóm và giao tiếp."),
         ("Học xong đại học thì không cần học thêm.", "Công nghệ thay đổi nhanh nên phải học liên tục."), ("Kiểm thử phần mềm là việc không quan trọng.", "Kiểm thử giúp phát hiện lỗi sớm.")]


def UNITS(grade):
    if grade == "lop-11":
        return [
            U("A", "he-dieu-hanh-va-phan-mem-nguon-mo", "Hệ điều hành, phần mềm nguồn mở và phần mềm thương mại", "Hệ điều hành và phần mềm",
              "Nêu được chức năng của hệ điều hành; phân biệt phần mềm nguồn mở, phần mềm miễn phí và phần mềm thương mại.",
              "hệ điều hành, giao diện, trình điều khiển, phần mềm nguồn mở, giấy phép phần mềm",
              "Hệ điều hành nối người dùng, phần mềm và phần cứng.", "Phần mềm nguồn mở cho xem và sửa mã nguồn; miễn phí chưa chắc đã mở mã nguồn.",
              ["Xác định phần mềm đó quản lí máy tính (hệ điều hành) hay giúp làm một việc cụ thể (ứng dụng).", "Xem giấy phép để biết có được xem, sửa, phân phối lại hay không."],
              [("LibreOffice thuộc loại phần mềm nào?", ["Công bố mã nguồn.", "Ai cũng được dùng và sửa."], "Phần mềm nguồn mở.")],
              [("Đồng nhất miễn phí với nguồn mở.", "Miễn phí chỉ là không mất tiền."), ("Coi trình duyệt là hệ điều hành.", "Trình duyệt là ứng dụng.")],
              [("Vì sao máy chủ hay dùng Linux?", "Vì Linux ổn định, miễn phí, mã nguồn mở và tùy biến được."), ("Phần mềm thương mại có lợi gì?", "Thường có hỗ trợ kĩ thuật và bảo hành từ nhà sản xuất.")],
              (lambda K: K.P(OS, FQ, BQ), lambda K: K.G(OS_G), lambda K: K.P(OS, "Chức năng của ‘{k}’ là gì?")),
              ((OS_T, OS_F, "hệ điều hành"), (OS_T, OS_F, "phần mềm nguồn mở")), lambda K: [(K.G(OS_G), 6), (K.P(OS, FQ, BQ), 14)],
              ["Khái niệm", "Phân loại phần mềm", "Chức năng", "Luyện tập"]),
            U("A", "ben-trong-may-tinh-va-mach-logic", "Bên trong máy tính và mạch lôgic", "Bên trong máy tính",
              "Nhận biết các thành phần chính bên trong máy tính; biết vai trò của CPU, bộ nhớ và mạch lôgic.",
              "CPU, ALU, thanh ghi, RAM, ROM, cache, SSD và cổng lôgic AND, OR, NOT, XOR",
              "CPU xử lí, bộ nhớ lưu trữ, mạch lôgic tính toán.", "RAM nhanh nhưng mất dữ liệu khi tắt máy; mọi phép tính đều dựa trên các cổng lôgic.",
              ["Phân biệt bộ nhớ trong (RAM, ROM, cache) và bộ nhớ ngoài (ổ cứng, SSD, USB).", "Với cổng lôgic, xét từng tổ hợp đầu vào 0 và 1."],
              [("Cổng AND với đầu vào 1 và 0 cho kết quả gì?", ["AND cho 1 khi cả hai là 1."], "0")],
              [("Cho rằng ổ cứng là RAM.", "Ổ cứng là bộ nhớ ngoài."), ("Nhầm OR với XOR.", "XOR cho 0 khi hai đầu vào giống nhau.")],
              [("Vì sao cần cache?", "Vì CPU rất nhanh còn RAM chậm hơn; cache giữ dữ liệu hay dùng ở gần CPU."), ("Xung nhịp cao có luôn nhanh hơn?", "Không hẳn, còn phụ thuộc số nhân và kiến trúc CPU.")],
              (lambda K: K.P(HW, FQ, BQ), lambda K: [(K.F(D.gate), 10), (K.F(D.booleano), 10)], lambda K: K.G(HW_G)),
              ((HW_T, HW_F, "phần cứng"), (HW_T, HW_F, "bộ nhớ")), lambda K: [(K.F(D.booleano), 10), (K.P(HW, "Vai trò của ‘{k}’ là gì?"), 10)],
              ["Khái niệm", "Cổng lôgic", "Bộ nhớ trong và ngoài", "Biểu thức lôgic"]),
            U("C", "luu-tru-va-trao-doi-thong-tin-tren-mang", "Lưu trữ trực tuyến, tìm kiếm và trao đổi thông tin", "Lưu trữ và tìm kiếm",
              "Sử dụng được dịch vụ lưu trữ trực tuyến, chia sẻ tệp an toàn; tìm kiếm thông tin hiệu quả và dùng thư điện tử đúng cách.",
              "lưu trữ trực tuyến, quyền truy cập, đồng bộ, máy tìm kiếm, từ khóa, CC và BCC",
              "Chia sẻ vừa đủ, tìm kiếm có chọn lọc.", "Cấp quyền xem hoặc sửa tùy người nhận; dùng ngoặc kép và từ khóa cụ thể để tìm chính xác.",
              ["Khi chia sẻ, chọn quyền xem, nhận xét hay chỉnh sửa.", "Khi tìm kiếm, chọn từ khóa ngắn, cụ thể và kiểm tra nguồn tin."],
              [("Gửi thư cho cả lớp mà không lộ địa chỉ của nhau, dùng gì?", ["CC để lộ địa chỉ.", "BCC giấu địa chỉ."], "BCC.")],
              [("Chia sẻ quyền sửa cho mọi người.", "Cấp quyền vừa đủ."), ("Chỉ đọc kết quả đầu tiên.", "So sánh nhiều nguồn.")],
              [("Lịch sử phiên bản có ích gì?", "Giúp khôi phục tệp về bản trước khi lỡ sửa sai hoặc xóa."), ("Làm sao tìm đúng một cụm từ?", "Đặt cụm từ trong dấu ngoặc kép.")],
              (lambda K: K.P(ON, FQ, BQ), lambda K: K.G(ON_G), lambda K: K.P(ON, "Tác dụng của ‘{k}’ là gì?")),
              ((ON_T, ON_F, "lưu trữ trực tuyến"), (ON_T, ON_F, "tìm kiếm thông tin")), lambda K: [(K.G(ON_G), 4), (K.F(D.speed), 16)],
              ["Khái niệm", "Dịch vụ trên mạng", "Sử dụng dịch vụ", "Luyện tập"]),
            U("D", "phap-luat-va-dao-duc-trong-moi-truong-so", "Pháp luật và đạo đức trong môi trường số", "Pháp luật trong môi trường số",
              "Nêu được một số quy định của pháp luật về an ninh mạng, bảo vệ dữ liệu cá nhân và bản quyền; ứng xử có đạo đức trên mạng.",
              "Luật An ninh mạng, Nghị định 13/2023 về bảo vệ dữ liệu cá nhân, Luật Sở hữu trí tuệ, tin giả và lừa đảo trực tuyến",
              "Trên mạng cũng phải tuân thủ pháp luật như ngoài đời.", "Dữ liệu cá nhân phải được bảo vệ; dùng tác phẩm của người khác phải xin phép hoặc ghi nguồn đúng quy định.",
              ["Xác định thông tin đó có phải dữ liệu cá nhân hay tác phẩm có bản quyền không.", "Trước khi đăng hay chia sẻ, kiểm tra đã được phép và thông tin là đúng."],
              [("Đăng ảnh bạn lên mạng khi chưa hỏi có đúng không?", ["Ảnh là dữ liệu cá nhân.", "Cần sự đồng ý."], "Không, phải xin phép trước.")],
              [("Nghĩ rằng chỉ chia sẻ lại tin giả thì không sao.", "Chia sẻ tin giả cũng có thể bị xử phạt."), ("Bẻ khóa phần mềm để dùng.", "Vi phạm bản quyền.")],
              [("Dữ liệu cá nhân nhạy cảm gồm gì?", "Ví dụ thông tin sức khỏe, tôn giáo, dữ liệu sinh trắc học như vân tay, khuôn mặt."),
               ("Bị lừa đảo trực tuyến thì làm gì?", "Báo ngay cho ngân hàng, lưu bằng chứng và trình báo cơ quan công an.")],
              (lambda K: K.P(LAW, FQ, BQ), lambda K: K.G(LAW_G), lambda K: K.P(LAW, "‘{k}’ nói về điều gì?")),
              ((LAW_T, LAW_F, "pháp luật"), (ETQ_T, ETQ_F, "ứng xử trên mạng")), lambda K: [(K.G(LAW_G), 4), (K.P(LAW, FQ, BQ), 16)],
              ["Khái niệm", "Đúng hay vi phạm", "Quy định pháp luật", "Luyện tập"]),
            U("E", "co-so-du-lieu-quan-he", "Cơ sở dữ liệu quan hệ", "Cơ sở dữ liệu",
              "Trình bày được khái niệm cơ sở dữ liệu, hệ quản trị cơ sở dữ liệu, bảng, bản ghi, trường, khóa chính và khóa ngoài.",
              "bài toán quản lí, cơ sở dữ liệu, hệ quản trị, bảng, bản ghi, trường, khóa chính, khóa ngoài",
              "Khóa chính phân biệt bản ghi, khóa ngoài nối bảng.", "Mỗi hàng là một bản ghi, mỗi cột là một trường; khóa chính không được trùng.",
              ["Xác định đối tượng cần quản lí và thuộc tính của nó (các trường).", "Chọn trường có giá trị không trùng làm khóa chính."],
              [("Bảng HocSinh nên dùng trường nào làm khóa chính?", ["Họ tên có thể trùng.", "Mã học sinh không trùng."], "Mã học sinh.")],
              [("Chọn họ tên làm khóa chính.", "Họ tên có thể trùng."), ("Nhầm bản ghi với trường.", "Bản ghi là hàng, trường là cột.")],
              [("Vì sao không lưu dữ liệu trong nhiều tệp rời?", "Dễ trùng lặp, sai lệch và khó tìm kiếm; cơ sở dữ liệu quản lí tập trung và nhất quán."),
               ("Khóa ngoài dùng để làm gì?", "Để liên kết hai bảng, ví dụ bảng Diem có MaHS liên kết với bảng HocSinh.")],
              (lambda K: K.P(DB, FQ, BQ), lambda K: K.G(DB_G), lambda K: K.P(DB, "Trong cơ sở dữ liệu, ‘{k}’ là gì?")),
              ((DB_T, DB_F, "cơ sở dữ liệu"), (DB_T, DB_F, "bảng và khóa")), lambda K: [(K.G(DB_G), 6), (K.F(sql), 14)],
              ["Khái niệm", "Khóa chính", "Bảng và bản ghi", "Luyện tập"]),
            U("E", "truy-van-du-lieu-voi-sql", "Truy vấn dữ liệu với SQL", "Truy vấn SQL",
              "Viết và đọc được câu truy vấn SQL đơn giản với SELECT, WHERE, ORDER BY và các hàm COUNT, MAX.",
              "câu lệnh SELECT, điều kiện WHERE, sắp xếp ORDER BY, hàm COUNT và MAX",
              "SELECT chọn cột, WHERE lọc hàng, ORDER BY sắp xếp.", "Đọc câu truy vấn theo thứ tự: bảng nào (FROM), điều kiện gì (WHERE), lấy cột nào (SELECT).",
              ["Tìm bảng sau FROM và điều kiện sau WHERE.", "Áp điều kiện lên từng bản ghi rồi lấy các cột sau SELECT."],
              [("SELECT HoTen FROM HocSinh WHERE Diem &gt;= 8 cho gì?", ["Lọc bản ghi có điểm từ 8.", "Lấy cột HoTen."], "Tên các học sinh có điểm từ 8 trở lên.")],
              [("Nhầm ASC với DESC.", "ASC tăng dần, DESC giảm dần."), ("Quên dấu nháy quanh chuỗi.", "Viết Lop = &#39;11A1&#39;.")],
              [("SQL có dùng để thêm dữ liệu không?", "Có, dùng INSERT để thêm, UPDATE để sửa và DELETE để xóa."), ("COUNT(*) đếm gì?", "Đếm số bản ghi thỏa mãn điều kiện.")],
              (lambda K: K.F(sql), lambda K: K.P(DB, FQ, BQ), lambda K: K.F(sql)),
              ((DB_T, DB_F, "SQL"), (DB_T, DB_F, "truy vấn")), lambda K: [(K.F(sql), 10), (K.G(DB_G), 10)],
              ["Đọc câu truy vấn", "Khái niệm", "Kết quả truy vấn", "Luyện tập"]),
            U("F", "danh-sach-va-tim-kiem", "Kiểu danh sách và thuật toán tìm kiếm", "Danh sách và tìm kiếm",
              "Sử dụng kiểu danh sách trong Python; cài đặt và so sánh thuật toán tìm kiếm tuần tự và tìm kiếm nhị phân.",
              "danh sách, chỉ số, duyệt danh sách, tìm kiếm tuần tự, tìm kiếm nhị phân",
              "Tìm kiếm nhị phân nhanh nhưng cần dãy đã sắp xếp.", "Tìm kiếm tuần tự xét từng phần tử; tìm kiếm nhị phân so sánh với phần tử giữa và loại một nửa mỗi lần.",
              ["Chỉ số trong Python bắt đầu từ 0.", "Với tìm kiếm nhị phân, giữa = (trái + phải) // 2."],
              [("Tìm kiếm nhị phân trên 1 000 phần tử cần khoảng bao nhiêu lần so sánh?", ["2 mũ 10 = 1 024."], "Khoảng 10 lần.")],
              [("Đếm chỉ số từ 1.", "Python đếm từ 0."), ("Dùng tìm kiếm nhị phân cho dãy chưa sắp xếp.", "Phải sắp xếp trước.")],
              [("Khi nào dùng tìm kiếm tuần tự?", "Khi dãy ngắn hoặc chưa sắp xếp."), ("len() cho biết gì?", "Số phần tử của danh sách.")],
              (lambda K: K.F(D.lista), lambda K: K.F(D.search), lambda K: K.F(buoc)),
              ((ALG_T, ALG_F, "tìm kiếm"), (ALG_T, ALG_F, "độ phức tạp")), lambda K: [(K.F(D.lista), 10), (K.F(D.search), 10)],
              ["Danh sách trong Python", "Tìm kiếm", "Số lần so sánh", "Luyện tập"]),
            U("F", "sap-xep-va-do-phuc-tap-thuat-toan", "Sắp xếp và độ phức tạp thuật toán", "Sắp xếp và độ phức tạp",
              "Mô tả và cài đặt các thuật toán sắp xếp nổi bọt, chọn, chèn; ước lượng độ phức tạp thời gian; kiểm thử chương trình.",
              "sắp xếp nổi bọt, chọn, chèn, độ phức tạp O(n), O(n²), O(log n) và kiểm thử",
              "Sắp xếp đơn giản có độ phức tạp O(n²).", "Đếm số lần thực hiện lệnh khi n lớn để so sánh thuật toán; kiểm thử với nhiều bộ dữ liệu và giá trị biên.",
              ["Chạy tay từng lượt sắp xếp trên dãy nhỏ.", "Vòng lặp đơn thường O(n), hai vòng lồng nhau thường O(n²)."],
              [("Hai vòng lặp lồng nhau, mỗi vòng 100 lần, chạy lệnh trong bao nhiêu lần?", ["100 × 100."], "10 000 lần.")],
              [("Nghĩ O(1) là 1 giây.", "O(1) là thời gian không đổi."), ("Chỉ thử một bộ dữ liệu.", "Thử nhiều bộ và giá trị biên.")],
              [("Vì sao không dùng sắp xếp nổi bọt cho triệu phần tử?", "Vì O(n²) quá chậm; nên dùng thuật toán O(n log n) như sắp xếp trộn."),
               ("Thuật toán hiệu quả có tiết kiệm năng lượng không?", "Có, chạy ít bước hơn thì máy tiêu thụ ít điện hơn.")],
              (lambda K: K.F(D.bubble), lambda K: K.F(D.insertion), lambda K: K.F(buoc)),
              ((ALG_T, ALG_F, "độ phức tạp"), (ALG_T, ALG_F, "sắp xếp")), lambda K: [(K.F(D.selection), 10), (K.P(ALG, FQ, BQ), 10)],
              ["Sắp xếp nổi bọt", "Sắp xếp chèn", "Đếm số bước", "Sắp xếp chọn và khái niệm"]),
        ]
    return [
        U("A", "tri-tue-nhan-tao", "Giới thiệu trí tuệ nhân tạo", "Trí tuệ nhân tạo",
          "Nêu được khái niệm trí tuệ nhân tạo, một số ứng dụng và cảnh báo về sự phát triển của AI; hiểu cách đánh giá một mô hình.",
          "trí tuệ nhân tạo, học máy, dữ liệu huấn luyện và kiểm tra, độ chính xác, thiên lệch dữ liệu, AI tạo sinh",
          "AI học từ dữ liệu, nên dữ liệu quyết định chất lượng.", "Đánh giá mô hình bằng dữ liệu kiểm tra chưa thấy; dữ liệu thiên lệch gây kết quả không công bằng.",
          ["Xác định dữ liệu vào, kết quả ra và dữ liệu dùng để học.", "Tính độ chính xác = số dự đoán đúng : tổng số dự đoán."],
          [("Mô hình đoán đúng 90 trong 100 ảnh, độ chính xác là bao nhiêu?", ["90 : 100."], "90%.")],
          [("Tin hoàn toàn vào câu trả lời của AI.", "Phải kiểm chứng."), ("Đánh giá bằng dữ liệu huấn luyện.", "Dùng dữ liệu kiểm tra.")],
          [("AI có thay thế con người không?", "AI thay đổi nhiều công việc nhưng con người vẫn cần giám sát và chịu trách nhiệm."),
           ("AI tạo sinh là gì?", "Là AI tạo ra nội dung mới như văn bản, hình ảnh, âm thanh từ yêu cầu của người dùng.")],
          (lambda K: K.P(AI, FQ, BQ), lambda K: K.G(AI_G), lambda K: K.F(D.accuracy)),
          ((AI_T, AI_F, "trí tuệ nhân tạo"), (AI_T, AI_F, "học máy")), lambda K: [(K.F(D.knn), 10), (K.F(D.accuracy), 10)],
          ["Khái niệm", "Ứng dụng AI", "Độ chính xác", "Phân loại bằng láng giềng gần nhất"]),
        U("B", "thiet-bi-mang-va-giao-thuc", "Thiết bị mạng, đường truyền và giao thức", "Thiết bị mạng",
          "Nhận biết chức năng của switch, router, access point, modem; phân biệt các đường truyền; biết vai trò của giao thức TCP/IP, DHCP, DNS.",
          "switch, router, access point, modem, cáp xoắn đôi, cáp quang, TCP/IP, DHCP, DNS, ISP",
          "Switch nối trong mạng, router nối giữa các mạng.", "DHCP cấp địa chỉ IP tự động, DNS đổi tên miền thành địa chỉ IP; cáp quang truyền bằng ánh sáng.",
          ["Xác định thiết bị đó kết nối trong một mạng hay giữa các mạng.", "Với giao thức, hỏi: nó quy định việc gì khi truyền dữ liệu?"],
          [("Muốn có Wi-Fi trong lớp học cần thêm thiết bị nào?", ["Cần phát sóng không dây."], "Access point.")],
          [("Nhầm switch với router.", "Switch trong LAN, router giữa các mạng."), ("Nhầm DNS với DHCP.", "DHCP cấp IP; DNS đổi tên miền.")],
          [("Cáp quang có ưu điểm gì?", "Tốc độ rất cao, truyền xa và ít bị nhiễu điện từ."), ("ISP là ai?", "Là nhà cung cấp dịch vụ Internet cho gia đình và cơ quan.")],
          (lambda K: K.P(NETD, FQ, BQ), lambda K: K.G(NETD_G), lambda K: K.F(D.packet)),
          ((NETD_T, NETD_F, "thiết bị mạng"), (NETD_T, NETD_F, "giao thức mạng")), lambda K: [(K.F(D.ip), 10), (K.F(D.speed), 10)],
          ["Khái niệm", "Phân loại", "Gói tin", "Địa chỉ IP và tốc độ"]),
        U("D", "giao-tiep-va-ung-xu-tren-mang", "Giao tiếp và ứng xử an toàn trên mạng", "Ứng xử trên mạng",
          "Giao tiếp văn minh trên mạng; nhận biết và phòng tránh lừa đảo, tin giả, deepfake và bắt nạt trực tuyến; quản lí dấu chân số.",
          "văn hóa giao tiếp, dấu chân số, tin giả, deepfake, lừa đảo trực tuyến, mã OTP và xác thực hai lớp",
          "Nghĩ trước khi đăng, kiểm tra trước khi chia sẻ.", "Không ai chính đáng hỏi mã OTP; tin càng gây sốc càng cần kiểm chứng.",
          ["Trước khi đăng, tự hỏi: có tôn trọng người khác và có được phép không?", "Trước khi chia sẻ, kiểm tra nguồn, thời gian và đối chiếu nhiều nơi."],
          [("Có người gọi xưng là ngân hàng và xin mã OTP, làm gì?", ["Ngân hàng không hỏi OTP."], "Không đưa mã, cúp máy và báo ngân hàng.")],
          [("Nghĩ xóa bài là hết.", "Bài có thể đã bị chụp lại."), ("Chia sẻ ngay tin gây sốc.", "Kiểm chứng trước.")],
          [("Bị bắt nạt trên mạng thì làm gì?", "Không đáp trả, lưu bằng chứng, chặn và báo cáo, rồi nói với người lớn tin cậy."),
           ("Làm sao nhận ra deepfake?", "Chú ý chi tiết bất thường, kiểm tra nguồn gốc và tìm xem báo chí chính thống có đưa tin không.")],
          (lambda K: K.P(ETQ, FQ, BQ), lambda K: K.G(ETQ_G), lambda K: K.F(D.password)),
          ((ETQ_T, ETQ_F, "ứng xử trên mạng"), (LAW_T, LAW_F, "pháp luật")), lambda K: [(K.G(ETQ_G), 6), (K.F(D.caesar), 14)],
          ["Khái niệm", "Ứng xử phù hợp", "Mật khẩu an toàn", "Luyện tập"]),
        U("E", "tao-trang-web-voi-css", "Tạo trang web với HTML và CSS", "HTML và CSS",
          "Tạo được trang web có định dạng bằng CSS: bộ chọn, thuộc tính màu sắc, phông chữ, khoảng cách; biết biểu mẫu và cách đưa website lên mạng.",
          "bộ chọn CSS, class và id, thuộc tính định dạng, biểu mẫu, thiết kế đáp ứng, tên miền và lưu trữ web",
          "HTML cho nội dung, CSS cho trình bày.", "Bộ chọn tên thẻ chọn thẻ, dấu chấm chọn class, dấu thăng chọn id; một tệp CSS dùng chung cho cả website.",
          ["Xác định phần tử cần định dạng và chọn bộ chọn phù hợp.", "Chọn thuộc tính: color cho màu chữ, background-color cho màu nền, font-size cho cỡ chữ."],
          [("Đổi màu chữ mọi đoạn văn thành xanh, viết CSS thế nào?", ["Bộ chọn p.", "Thuộc tính color."], "p { color: blue; }")],
          [("Nhầm dấu chấm với dấu thăng.", "Dấu chấm chọn class, dấu thăng chọn id."), ("Dùng color để đổi màu nền.", "Dùng background-color.")],
          [("Vì sao nên dùng tệp CSS ngoài?", "Sửa một tệp là đổi giao diện cho cả website."), ("Đưa website lên mạng cần gì?", "Cần tên miền và dịch vụ lưu trữ web (hosting).")],
          (lambda K: [(K.F(css), 14), (K.P(WEB, "Vai trò của ‘{k}’ là gì?"), 6)], lambda K: K.P(WEB, FQ, BQ), lambda K: K.F(D.html)),
          ((WEB_T, WEB_F, "CSS"), (WEB_T, WEB_F, "thiết kế web")), lambda K: [(K.F(css), 4), (K.P(WEB, "Trong thiết kế web, ‘{k}’ dùng để làm gì?"), 16)],
          ["Thuộc tính và bộ chọn CSS", "Khái niệm", "Thẻ HTML", "Luyện tập"]),
        U("F", "khoa-hoc-du-lieu", "Khoa học dữ liệu", "Khoa học dữ liệu",
          "Biết các bước của khoa học dữ liệu: thu thập, làm sạch, phân tích và trực quan hóa; tính được các số đặc trưng đơn giản.",
          "thu thập và làm sạch dữ liệu, trung bình, trung vị, giá trị ngoại lai, tương quan, trực quan hóa",
          "Dữ liệu sạch mới cho kết luận đúng.", "Có giá trị ngoại lai thì trung vị tốt hơn trung bình; tương quan chưa phải nhân quả.",
          ["Làm sạch: bỏ bản ghi trùng, xử lí ô trống, kiểm tra giá trị bất thường.", "Chọn số đặc trưng và biểu đồ phù hợp với câu hỏi."],
          [("Dữ liệu 2, 3, 3, 4, 40 nên dùng số đặc trưng nào?", ["40 là ngoại lai.", "Trung vị ít bị ảnh hưởng."], "Trung vị = 3.")],
          [("Kết luận nhân quả từ tương quan.", "Có thể có yếu tố khác."), ("Bỏ qua dữ liệu trùng.", "Phải xử lí trước khi phân tích.")],
          [("Khoa học dữ liệu dùng ở đâu?", "Dự báo thời tiết, gợi ý sản phẩm, y tế, giao thông và nhiều lĩnh vực khác."), ("Dùng công cụ gì để phân tích?", "Bảng tính hoặc Python với các thư viện xử lí dữ liệu.")],
          (lambda K: K.P(DS, FQ, BQ), lambda K: K.F(D.stats), lambda K: K.F(D.chart)),
          ((DS_T, DS_F, "khoa học dữ liệu"), (DS_T, DS_F, "phân tích dữ liệu")), lambda K: [(K.F(D.stats), 10), (K.F(D.sheet), 10)],
          ["Khái niệm", "Tính số đặc trưng", "Đọc bảng dữ liệu", "Luyện tập"]),
        U("F", "mo-phong-va-hoc-may", "Mô phỏng và học máy trong giải quyết vấn đề", "Mô phỏng và học máy",
          "Biết vai trò của mô phỏng và học máy trong giải quyết vấn đề; thực hiện được tính toán mô phỏng và phân loại đơn giản.",
          "mô phỏng, mô hình, giá trị ban đầu, học máy, phân loại, láng giềng gần nhất và độ chính xác",
          "Mô phỏng thử trên máy trước khi làm thật.", "Mỗi bước mô phỏng tính trạng thái mới từ trạng thái cũ; học máy rút quy luật từ dữ liệu.",
          ["Xác định trạng thái ban đầu và quy tắc thay đổi sau mỗi bước.", "Với học máy, xác định dữ liệu vào, nhãn cần dự đoán và cách đánh giá."],
          [("Đàn vi khuẩn 100 con, mỗi giờ gấp đôi. Sau 3 giờ có bao nhiêu?", ["100 → 200 → 400 → 800."], "800 con.")],
          [("Coi kết quả mô phỏng là chắc chắn đúng.", "Phải so với thực tế."), ("Quên giá trị ban đầu.", "Giá trị ban đầu ảnh hưởng đến kết quả.")],
          [("Mô phỏng dùng ở đâu?", "Dự báo thời tiết, thử nghiệm giao thông, huấn luyện lái máy bay."), ("Học máy khác lập trình thông thường thế nào?", "Lập trình thông thường viết sẵn quy tắc; học máy tự tìm quy tắc từ dữ liệu.")],
          (lambda K: K.F(D.simulate), lambda K: K.F(D.knn), lambda K: K.P(AI, FQ, BQ)),
          ((DS_T, DS_F, "mô phỏng"), (AI_T, AI_F, "học máy")), lambda K: [(K.F(D.simulate), 10), (K.F(D.accuracy), 10)],
          ["Tính toán mô phỏng", "Láng giềng gần nhất", "Khái niệm học máy", "Luyện tập"]),
        U("G", "nghe-nghiep-trong-linh-vuc-tin-hoc", "Nghề nghiệp trong lĩnh vực tin học", "Nghề nghiệp tin học",
          "Nêu được một số nghề trong lĩnh vực tin học, công việc và kĩ năng cần có; định hướng học tập phù hợp.",
          "lập trình viên, kĩ sư dữ liệu, an ninh mạng, quản trị mạng, thiết kế UI/UX, kĩ sư AI, kiểm thử phần mềm",
          "Tin học có rất nhiều nghề, không chỉ lập trình.", "Mỗi nghề cần kiến thức chuyên môn, kĩ năng làm việc nhóm và tinh thần học suốt đời.",
          ["Tìm hiểu công việc hằng ngày của nghề đó.", "So sánh với sở thích và thế mạnh của bản thân."],
          [("Thích thiết kế giao diện đẹp, dễ dùng thì hợp nghề nào?", ["Quan tâm đến người dùng và giao diện."], "Thiết kế UI/UX.")],
          [("Nghĩ tin học chỉ có lập trình.", "Có nhiều nghề khác."), ("Bỏ qua kĩ năng mềm.", "Giao tiếp và làm việc nhóm rất quan trọng.")],
          [("Học ngành tin học ở đâu?", "Ở các trường đại học, cao đẳng về công nghệ thông tin, khoa học máy tính, an toàn thông tin."),
           ("Nghề nào đang cần nhiều người?", "An ninh mạng, dữ liệu và trí tuệ nhân tạo đang có nhu cầu tăng nhanh.")],
          (lambda K: K.P(JOB, FQ, BQ), lambda K: K.P(JOB, "Công việc của ‘{k}’ là gì?"), lambda K: K.P(JOB, "Người làm nghề ‘{k}’ làm gì?", "Nghề nào có công việc: {v}?")),
          ((JOB_T, JOB_F, "nghề tin học"), (AI_T, AI_F, "AI")), lambda K: [(K.P(JOB, FQ, BQ), 20)],
          ["Khái niệm", "Công việc của từng nghề", "Chọn nghề", "Luyện tập"]),
    ]
