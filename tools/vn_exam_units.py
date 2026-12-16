# -*- coding: utf-8 -*-
"""Units of Thi tốt nghiệp THPT and Thi vào lớp 10 for vn_exam.py: U(slug, dom, title, short, kb, ks, std, what, src).
src: [(kind, grade, slug)]  m = Toán (vn_lN, grade int), s = Khoa học (vn_sci, "lop-10"), i = Tin học (vn_inf, "lop-11"),
e = Tiếng Anh (en_vi_lop_N, grade int)."""


def U(slug, dom, title, short, kb, ks, std, what, src):
    return dict(slug=slug, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, what=what, src=src)


def m(g, *slugs):
    return [("m", g, s) for s in slugs]


def s(g, *slugs):
    return [("s", "lop-%d" % g, x) for x in slugs]


def i(g, *slugs):
    return [("i", "lop-%d" % g, x) for x in slugs]


def e(g, *slugs):
    return [("e", g, x) for x in slugs]


def x(w, *names):
    """own calculations (vn_exam_calc), weight w"""
    return [("x", w, n) for n in names]


DS, HH, TK = "Đại số và Giải tích", "Hình học và Đo lường", "Thống kê và Xác suất"

THPT_TOAN = [
    U("menh-de-tap-hop-va-bat-phuong-trinh", DS, "Mệnh đề, tập hợp và bất phương trình", "Mệnh đề và tập hợp",
      "Vẽ trục số để tìm giao, hợp, hiệu", "Xác định tính đúng sai của mệnh đề; tìm giao, hợp, hiệu của các khoảng; biểu diễn miền nghiệm của bất phương trình hai ẩn.",
      "Mệnh đề, tập hợp và các phép toán trên tập hợp, bất phương trình và hệ bất phương trình bậc nhất hai ẩn.",
      "mệnh đề, tập hợp, khoảng và đoạn, miền nghiệm của bất phương trình bậc nhất hai ẩn",
      m(10, "menh-de", "tap-hop-va-cac-phep-toan-tren-tap-hop", "bat-phuong-trinh-bac-nhat-hai-an")),
    U("ham-so-bac-hai-va-dau-tam-thuc", DS, "Hàm số bậc hai và dấu của tam thức bậc hai", "Hàm số bậc hai",
      "Đỉnh parabol: x = −b/(2a)", "Tìm đỉnh, trục đối xứng, chiều biến thiên của parabol; xét dấu tam thức bậc hai để giải bất phương trình bậc hai.",
      "Hàm số bậc hai, đồ thị và ứng dụng; dấu của tam thức bậc hai, bất phương trình bậc hai một ẩn.",
      "đỉnh và trục đối xứng của parabol, chiều biến thiên, dấu tam thức bậc hai, bất phương trình bậc hai",
      m(10, "ham-so-bac-hai-va-do-thi", "dau-tam-thuc-bac-hai-bat-phuong-trinh-bac-hai")),
    U("he-thuc-luong-va-vecto", HH, "Hệ thức lượng trong tam giác và vectơ", "Hệ thức lượng và vectơ",
      "a² = b² + c² − 2bc·cosA", "Dùng định lí côsin, sin và công thức diện tích; cộng, trừ, nhân vectơ với một số và tính tích vô hướng.",
      "Hệ thức lượng trong tam giác, vectơ và các phép toán, tích vô hướng của hai vectơ.",
      "định lí côsin, định lí sin, diện tích tam giác, tổng và hiệu vectơ, tích vô hướng",
      m(10, "he-thuc-luong-trong-tam-giac", "vecto-tong-hieu-tich-voi-mot-so", "tich-vo-huong-cua-hai-vecto")),
    U("toa-do-trong-mat-phang", HH, "Phương pháp tọa độ trong mặt phẳng", "Tọa độ trong mặt phẳng",
      "Đường thẳng: ax + by + c = 0", "Viết phương trình đường thẳng, tính khoảng cách và góc; nhận biết phương trình đường tròn, elip, hypebol, parabol.",
      "Tọa độ của vectơ, phương trình đường thẳng, đường tròn và ba đường conic.",
      "phương trình đường thẳng, khoảng cách, góc giữa hai đường thẳng, đường tròn, elip, hypebol, parabol",
      m(10, "toa-do-va-phuong-trinh-duong-thang", "duong-tron-va-ba-duong-conic")),
    U("to-hop-va-nhi-thuc-newton", DS, "Quy tắc đếm, tổ hợp và nhị thức Newton", "Tổ hợp",
      "Có thứ tự: chỉnh hợp; không thứ tự: tổ hợp", "Dùng quy tắc cộng, quy tắc nhân, hoán vị, chỉnh hợp, tổ hợp; khai triển nhị thức Newton và tìm hệ số.",
      "Quy tắc cộng, quy tắc nhân, hoán vị, chỉnh hợp, tổ hợp và nhị thức Newton.",
      "quy tắc đếm, hoán vị, chỉnh hợp, tổ hợp, khai triển (a + b)ⁿ và hệ số",
      m(10, "quy-tac-dem-hoan-vi-chinh-hop-to-hop", "nhi-thuc-newton") + x(40, "t_count")),
    U("luong-giac", DS, "Lượng giác", "Lượng giác",
      "sin²x + cos²x = 1", "Đổi độ sang radian, tính giá trị lượng giác, dùng công thức cộng và nhân đôi, giải phương trình lượng giác cơ bản.",
      "Góc lượng giác, giá trị lượng giác, công thức lượng giác, hàm số lượng giác và phương trình lượng giác cơ bản.",
      "radian, giá trị lượng giác, công thức cộng và nhân đôi, chu kì, phương trình lượng giác cơ bản",
      m(11, "goc-luong-giac-va-gia-tri-luong-giac", "cong-thuc-luong-giac", "ham-so-luong-giac-va-phuong-trinh-luong-giac") + x(30, "t_trig", "t_pyth")),
    U("day-so-cap-so-cong-cap-so-nhan", DS, "Dãy số, cấp số cộng và cấp số nhân", "Cấp số cộng và cấp số nhân",
      "uₙ = u₁ + (n − 1)d và uₙ = u₁qⁿ⁻¹", "Dùng công thức số hạng tổng quát và tổng n số hạng đầu của cấp số cộng, cấp số nhân để giải bài toán.",
      "Dãy số, cấp số cộng, cấp số nhân và tổng n số hạng đầu.",
      "số hạng tổng quát, công sai, công bội, tổng n số hạng đầu, bài toán thực tế",
      m(11, "day-so-cap-so-cong", "cap-so-nhan")),
    U("gioi-han-lien-tuc-va-dao-ham", DS, "Giới hạn, hàm số liên tục và đạo hàm", "Giới hạn và đạo hàm",
      "(xⁿ)′ = n·xⁿ⁻¹", "Tính giới hạn của dãy số và hàm số, xét tính liên tục, tính đạo hàm bằng quy tắc và viết phương trình tiếp tuyến.",
      "Giới hạn của dãy số và hàm số, hàm số liên tục, đạo hàm và ý nghĩa của đạo hàm.",
      "giới hạn dãy số và hàm số, hàm số liên tục, quy tắc tính đạo hàm, tiếp tuyến",
      m(11, "gioi-han-cua-day-so-va-ham-so", "ham-so-lien-tuc", "dao-ham")),
    U("mu-va-logarit", DS, "Lũy thừa, mũ và lôgarit", "Mũ và lôgarit",
      "log_a(xy) = log_a x + log_a y", "Dùng tính chất lũy thừa và lôgarit; giải phương trình, bất phương trình mũ và lôgarit cơ bản.",
      "Lũy thừa với số mũ thực, lôgarit, hàm số mũ, hàm số lôgarit, phương trình và bất phương trình mũ, lôgarit.",
      "tính chất lũy thừa, lôgarit, hàm số mũ và lôgarit, phương trình mũ và lôgarit",
      m(11, "luy-thua-va-logarit", "ham-so-mu-ham-so-logarit-phuong-trinh-mu") + x(30, "t_log")),
    U("quan-he-song-song-va-vuong-goc-trong-khong-gian", HH, "Quan hệ song song và vuông góc trong không gian", "Hình học không gian",
      "Đường vuông góc với hai đường cắt nhau trong mặt phẳng", "Xác định quan hệ song song, vuông góc của đường thẳng và mặt phẳng; tính góc, khoảng cách và thể tích khối chóp, khối lăng trụ.",
      "Đường thẳng và mặt phẳng song song, vuông góc; góc, khoảng cách; thể tích khối chóp và khối lăng trụ.",
      "quan hệ song song, quan hệ vuông góc, góc và khoảng cách, thể tích khối đa diện",
      m(11, "quan-he-song-song-trong-khong-gian", "quan-he-vuong-goc-trong-khong-gian") + x(30, "t_space")),
    U("ung-dung-dao-ham-de-khao-sat-ham-so", DS, "Ứng dụng đạo hàm để khảo sát hàm số", "Khảo sát hàm số",
      "f′(x) > 0 thì hàm số đồng biến", "Xét dấu đạo hàm để tìm khoảng đơn điệu, cực trị, giá trị lớn nhất, nhỏ nhất; tìm tiệm cận và đọc đồ thị.",
      "Tính đơn điệu và cực trị, giá trị lớn nhất và nhỏ nhất, đường tiệm cận, khảo sát và vẽ đồ thị hàm số.",
      "tính đơn điệu, cực trị, giá trị lớn nhất và nhỏ nhất, tiệm cận, đọc đồ thị hàm số",
      m(12, "tinh-don-dieu-va-cuc-tri-cua-ham-so", "gia-tri-lon-nhat-gia-tri-nho-nhat-cua-ham-so", "duong-tiem-can-cua-do-thi-ham-so",
        "khao-sat-su-bien-thien-va-ve-do-thi-ham-so")),
    U("nguyen-ham-va-tich-phan", DS, "Nguyên hàm, tích phân và ứng dụng", "Nguyên hàm và tích phân",
      "∫ₐᵇ f(x)dx = F(b) − F(a)", "Tìm nguyên hàm bằng bảng nguyên hàm, tính tích phân bằng công thức Newton – Leibniz, tính diện tích hình phẳng và thể tích.",
      "Nguyên hàm, tích phân và ứng dụng hình học của tích phân.",
      "bảng nguyên hàm, tính chất của tích phân, công thức Newton – Leibniz, diện tích hình phẳng, thể tích khối tròn xoay",
      m(12, "nguyen-ham", "tich-phan", "ung-dung-hinh-hoc-cua-tich-phan")),
    U("toa-do-trong-khong-gian", HH, "Vectơ và phương pháp tọa độ trong không gian", "Tọa độ trong không gian",
      "Mặt phẳng: ax + by + cz + d = 0", "Tính tọa độ vectơ, tích vô hướng; viết phương trình mặt phẳng, đường thẳng, mặt cầu và tính khoảng cách, góc.",
      "Vectơ trong không gian, hệ trục tọa độ Oxyz, phương trình mặt phẳng, đường thẳng và mặt cầu.",
      "tọa độ vectơ, tích vô hướng, phương trình mặt phẳng, đường thẳng, mặt cầu, khoảng cách và góc",
      m(12, "vecto-va-cac-phep-toan-trong-khong-gian", "he-truc-toa-do-trong-khong-gian", "phuong-trinh-mat-phang", "phuong-trinh-duong-thang-va-mat-cau")),
    U("thong-ke", TK, "Thống kê: số đặc trưng và mẫu số liệu ghép nhóm", "Thống kê",
      "Khoảng tứ phân vị = Q₃ − Q₁", "Tính số trung bình, trung vị, mốt, khoảng biến thiên, khoảng tứ phân vị, phương sai và độ lệch chuẩn của mẫu số liệu, kể cả ghép nhóm.",
      "Các số đặc trưng đo xu thế trung tâm và độ phân tán của mẫu số liệu không ghép nhóm và ghép nhóm.",
      "số trung bình, trung vị, mốt, khoảng biến thiên, tứ phân vị, phương sai, độ lệch chuẩn",
      m(10, "cac-so-dac-trung-cua-mau-so-lieu") + m(11, "mau-so-lieu-ghep-nhom") + m(12, "khoang-bien-thien-khoang-tu-phan-vi-do-lech-chuan") + x(60, "t_stat")),
    U("xac-suat", TK, "Xác suất", "Xác suất",
      "P(A | B) = P(AB) : P(B)", "Tính xác suất cổ điển, dùng quy tắc cộng và nhân xác suất, xác suất có điều kiện, công thức xác suất toàn phần và Bayes.",
      "Xác suất cổ điển, quy tắc cộng và nhân xác suất, xác suất có điều kiện, công thức xác suất toàn phần và công thức Bayes.",
      "xác suất cổ điển, biến cố hợp và giao, biến cố độc lập, xác suất có điều kiện, công thức Bayes",
      m(10, "xac-suat-co-dien") + m(11, "quy-tac-cong-va-quy-tac-nhan-xac-suat") + m(12, "xac-suat-co-dieu-kien", "cong-thuc-xac-suat-toan-phan-va-bayes")),
]

NP, TV, DH, GT = "Ngữ pháp", "Từ vựng", "Đọc hiểu", "Giao tiếp và viết"

THPT_ANH = [
    U("thi-cua-dong-tu", NP, "Thì của động từ", "Thì của động từ",
      "Dấu hiệu thời gian quyết định thì", "Tìm dấu hiệu thời gian (since, for, by the time, already, yesterday) rồi chọn thì: hiện tại hoàn thành, quá khứ hoàn thành, tương lai hoàn thành…",
      "Các thì hiện tại, quá khứ và tương lai, đơn, tiếp diễn và hoàn thành.",
      "thì hiện tại hoàn thành tiếp diễn, quá khứ hoàn thành, tương lai hoàn thành và tiếp diễn, ôn tập các thì",
      e(10, "present-perfect-continuous", "past-perfect") + e(11, "review-of-tenses", "future-perfect-and-future-continuous") + e(12, "tenses-and-conditionals-for-the-exam")),
    U("bi-dong-va-cau-tuong-thuat", NP, "Câu bị động và câu tường thuật", "Bị động và tường thuật",
      "Bị động: be + V3; tường thuật: lùi thì", "Đổi câu chủ động sang bị động ở mọi thì; đổi lời nói trực tiếp sang gián tiếp, lùi thì và đổi đại từ, trạng từ.",
      "Câu bị động ở các thì và với động từ tường thuật; câu tường thuật với câu kể, câu hỏi và mệnh lệnh.",
      "bị động ở mọi thì, bị động với động từ tường thuật, câu tường thuật, động từ tường thuật",
      e(10, "reported-speech", "the-passive-in-all-tenses", "reported-questions-and-commands") + e(11, "reporting-verbs")
      + e(12, "passive-with-reporting-verbs", "reported-speech-and-passive-for-the-exam")),
    U("dong-tu-nguyen-mau-danh-dong-tu-va-dong-tu-khuyet-thieu", NP, "Danh động từ, động từ nguyên mẫu và động từ khuyết thiếu", "To V, V-ing và modal",
      "enjoy + V-ing, decide + to V", "Nhớ động từ đi với to V hay V-ing; dùng must, should, can và modal + have + V3 cho quá khứ.",
      "Danh động từ và động từ nguyên mẫu; động từ khuyết thiếu ở hiện tại và quá khứ; câu hỏi đuôi.",
      "to V và V-ing, động từ khuyết thiếu, must have, should have, câu hỏi đuôi",
      e(10, "gerunds-and-infinitives", "question-tags") + e(11, "modal-perfects") + e(9, "modal-verbs")),
    U("cau-dieu-kien-cau-uoc-va-cau-truc-cau", NP, "Câu điều kiện, câu ước và cấu trúc câu", "Câu điều kiện và cấu trúc câu",
      "Loại 2: If + quá khứ, would + V", "Chia động từ trong câu điều kiện và câu ước; chọn đại từ quan hệ, rút gọn mệnh đề, dùng đảo ngữ và câu chẻ.",
      "Câu điều kiện loại 1, 2, 3 và hỗn hợp; câu ước; mệnh đề quan hệ và rút gọn; đảo ngữ và câu chẻ.",
      "câu điều kiện, I wish, If only, mệnh đề quan hệ, đảo ngữ, câu chẻ",
      e(10, "second-conditional", "third-conditional") + e(11, "conditionals-review", "i-wish-and-if-only", "mixed-conditionals", "its-time-id-rather-and-had-better")
      + e(10, "participles-and-relative-clauses") + e(12, "inversion", "cleft-sentences", "sentence-structure-and-style", "tenses-and-conditionals-for-the-exam") + e(9, "relative-clauses", "first-conditional")),
    U("tu-noi-loi-sai-va-giao-tiep", GT, "Từ nối, lỗi sai thường gặp và giao tiếp", "Từ nối và giao tiếp",
      "although + mệnh đề, despite + danh từ", "Chọn từ nối theo quan hệ ý, tìm và sửa lỗi sai; chọn câu đáp phù hợp và phân biệt văn phong trang trọng, thân mật.",
      "Liên từ và từ nối, lỗi sai ngữ pháp thường gặp, tình huống giao tiếp, thư và email trang trọng, văn phong.",
      "although, despite, however, lỗi sai thường gặp, tình huống giao tiếp, văn phong trang trọng",
      e(10, "linking-words") + e(11, "linking-words-in-essays", "common-mistakes") + e(12, "mistakes-to-avoid-in-the-exam")
      + e(10, "mediation-what-would-you-say", "formal-letters-and-emails", "confusing-words") + e(11, "formal-and-informal-english") + e(12, "formal-letters-and-argument", "writing-for-the-exam")
      + e(8, "dialogues-shopping-cafe-and-travel") + e(9, "dialogues-directions-phone-and-invitations")),
    U("tu-vung-cau-tao-tu-va-chu-de", TV, "Từ vựng, cấu tạo từ và từ vựng theo chủ đề", "Từ vựng",
      "Vị trí trong câu quyết định loại từ", "Chọn loại từ và hậu tố đúng; phân biệt từ dễ nhầm, cụm động từ; ôn từ vựng các chủ đề môi trường, công việc, khoa học, kinh tế.",
      "Cấu tạo từ, cụm động từ, kết hợp từ, từ dễ nhầm và từ vựng theo chủ đề.",
      "cấu tạo từ, cụm động từ, kết hợp từ, môi trường, công việc, khoa học công nghệ, kinh tế",
      e(10, "word-formation", "phrasal-verbs", "confusing-words") + e(11, "collocations-and-phrasal-verbs")
      + e(10, "vocabulary-environment-and-nature", "vocabulary-work-and-society") + e(11, "vocabulary-science-technology-and-society", "vocabulary-globalisation-and-migration")
      + e(12, "vocabulary-economy-and-work", "vocabulary-for-the-exam")),
    U("doc-hieu", DH, "Đọc hiểu", "Đọc hiểu",
      "Câu trả lời phải có trong bài đọc", "Đọc lướt để nắm ý chính, rồi tìm đoạn chứa câu trả lời; đoán nghĩa từ theo ngữ cảnh; chú ý NOT, EXCEPT.",
      "Đọc hiểu bài báo, câu chuyện, văn bản thông tin và văn bản nghị luận: ý chính, chi tiết, suy luận, nghĩa của từ.",
      "ý chính, chi tiết, suy luận, từ đồng nghĩa trong ngữ cảnh, mục đích của tác giả",
      e(10, "reading-articles-and-stories", "reading-informative-texts") + e(11, "reading-argumentative-texts") + e(12, "reading-complex-texts")),
]

VL, HHOC, SH = "Vật lí", "Hóa học", "Sinh học"

THPT_LI = [
    U("dong-hoc-va-dong-luc-hoc", VL, "Động học và động lực học", "Động học và động lực học",
      "v = v₀ + at; F = ma", "Dùng các phương trình chuyển động thẳng biến đổi đều, ném ngang, ném xiên và ba định luật Newton để tính vận tốc, gia tốc, lực.",
      "Mô tả chuyển động, chuyển động thẳng biến đổi đều, ném ngang và ném xiên; ba định luật Newton và các lực cơ học.",
      "vận tốc, gia tốc, chuyển động thẳng biến đổi đều, ném xiên, định luật Newton, lực ma sát",
      s(10, "mo-dau-va-sai-so-phep-do", "dong-hoc", "dong-luc-hoc-va-ba-dinh-luat-newton") + s(7, "toc-do-chuyen-dong") + x(15, "p_kinematics", "p_newton")),
    U("nang-luong-dong-luong-va-chuyen-dong-tron", VL, "Năng lượng, động lượng và chuyển động tròn", "Năng lượng và động lượng",
      "p = mv; W = Fs·cosα", "Tính công, công suất, động năng, thế năng, cơ năng; áp dụng định luật bảo toàn động lượng và công thức chuyển động tròn.",
      "Công, công suất, năng lượng và bảo toàn cơ năng; động lượng và va chạm; chuyển động tròn đều và biến dạng của vật rắn.",
      "công, công suất, cơ năng, động lượng, va chạm, gia tốc hướng tâm, định luật Hooke",
      s(10, "nang-luong-cong-va-cong-suat", "dong-luong-va-va-cham", "chuyen-dong-tron-va-bien-dang") + s(9, "nang-luong-co-hoc") + x(20, "p_energy")),
    U("dao-dong-va-song", VL, "Dao động và sóng", "Dao động và sóng",
      "v = λf; T = 1/f", "Viết phương trình dao động điều hòa, tính chu kì, tần số, năng lượng; dùng v = λf cho sóng, giao thoa và sóng dừng.",
      "Dao động điều hòa, dao động tắt dần và cộng hưởng; sóng, giao thoa, sóng dừng, sóng điện từ.",
      "dao động điều hòa, chu kì, năng lượng dao động, bước sóng, giao thoa, sóng dừng",
      s(11, "dao-dong", "song") + s(7, "am-thanh") + s(9, "khuc-xa-anh-sang-va-thau-kinh") + x(25, "p_osc")),
    U("dien-truong-va-dong-dien", VL, "Điện trường và dòng điện", "Điện trường và dòng điện",
      "U = IR; F = k|q₁q₂|/r²", "Áp dụng định luật Coulomb, cường độ điện trường, điện thế, tụ điện; dùng định luật Ohm cho đoạn mạch và toàn mạch.",
      "Lực Coulomb, điện trường, điện thế và tụ điện; dòng điện, điện trở, định luật Ohm, nguồn điện, năng lượng và công suất điện.",
      "định luật Coulomb, điện trường, tụ điện, định luật Ohm, suất điện động, công suất điện",
      s(11, "truong-dien-va-tu-dien", "dong-dien-va-mach-dien") + s(9, "dinh-luat-ohm-va-doan-mach", "nang-luong-dien-va-cong-suat-dien") + x(25, "p_elec")),
    U("vat-li-nhiet-va-khi-li-tuong", VL, "Vật lí nhiệt và khí lí tưởng", "Nhiệt và khí lí tưởng",
      "pV = nRT; Q = mcΔt", "Dùng nhiệt dung riêng, nhiệt nóng chảy, nhiệt hóa hơi, định luật I nhiệt động lực học và phương trình trạng thái khí lí tưởng.",
      "Cấu trúc của chất, nội năng, nhiệt dung riêng, nhiệt nóng chảy riêng, nhiệt hóa hơi riêng; mô hình động học phân tử và khí lí tưởng.",
      "nhiệt dung riêng, nhiệt nóng chảy, định luật I nhiệt động lực học, định luật Boyle, Charles, phương trình trạng thái",
      s(12, "vat-li-nhiet", "khi-li-tuong") + s(8, "nhiet-nang-va-truyen-nhiet") + x(25, "p_heat")),
    U("tu-truong-va-cam-ung-dien-tu", VL, "Từ trường và cảm ứng điện từ", "Từ trường và cảm ứng điện từ",
      "F = BIl·sinα; e = −ΔΦ/Δt", "Xác định lực từ lên dòng điện, từ thông, suất điện động cảm ứng và định luật Lenz; hiểu máy biến áp và dòng điện xoay chiều.",
      "Từ trường, lực từ, từ thông, cảm ứng điện từ, định luật Faraday và Lenz, dòng điện xoay chiều, máy phát điện và máy biến áp.",
      "lực từ, cảm ứng từ, từ thông, định luật Faraday, định luật Lenz, máy biến áp",
      s(12, "tu-truong-va-cam-ung-dien-tu") + s(9, "cam-ung-dien-tu-va-dong-dien-xoay-chieu") + s(7, "tu-truong") + x(25, "p_magnet")),
    U("vat-li-hat-nhan-va-phong-xa", VL, "Vật lí hạt nhân và phóng xạ", "Hạt nhân và phóng xạ",
      "N = N₀·2^(−t/T)", "Xác định cấu tạo hạt nhân, năng lượng liên kết, viết phương trình phản ứng hạt nhân và tính lượng chất phóng xạ còn lại theo chu kì bán rã.",
      "Cấu trúc hạt nhân, năng lượng liên kết, phản ứng phân hạch và nhiệt hạch, hiện tượng phóng xạ và chu kì bán rã.",
      "cấu tạo hạt nhân, độ hụt khối, năng lượng liên kết, phóng xạ, chu kì bán rã",
      s(12, "vat-li-hat-nhan-va-phong-xa") + s(10, "cau-tao-nguyen-tu") + x(35, "p_nuc")),
]

THPT_HOA = [
    U("cau-tao-nguyen-tu-bang-tuan-hoan-va-lien-ket", HHOC, "Cấu tạo nguyên tử, bảng tuần hoàn và liên kết hóa học", "Nguyên tử và liên kết",
      "Số proton quyết định nguyên tố", "Viết cấu hình electron, xác định vị trí trong bảng tuần hoàn, xu hướng biến đổi tính chất và loại liên kết.",
      "Cấu tạo nguyên tử, cấu hình electron, bảng tuần hoàn và định luật tuần hoàn, liên kết ion, cộng hóa trị, liên kết hydrogen.",
      "proton, neutron, electron, cấu hình electron, chu kì và nhóm, độ âm điện, liên kết ion và cộng hóa trị",
      s(10, "cau-tao-nguyen-tu", "bang-tuan-hoan-va-dinh-luat-tuan-hoan", "lien-ket-hoa-hoc") + s(7, "nguyen-tu-va-nguyen-to-hoa-hoc", "bang-tuan-hoan-cac-nguyen-to", "phan-tu-va-lien-ket-hoa-hoc", "hoa-tri-va-cong-thuc-hoa-hoc") + x(5, "c_atom") + x(12, "c_mol")),
    U("phan-ung-oxi-hoa-khu-nang-luong-va-toc-do", HHOC, "Phản ứng oxi hóa – khử, năng lượng và tốc độ phản ứng", "Oxi hóa – khử và tốc độ phản ứng",
      "Chất khử nhường electron", "Xác định số oxi hóa, chất oxi hóa, chất khử; tính biến thiên enthalpy; giải thích các yếu tố ảnh hưởng đến tốc độ phản ứng.",
      "Phản ứng oxi hóa – khử, năng lượng hóa học và enthalpy, tốc độ phản ứng và các yếu tố ảnh hưởng.",
      "số oxi hóa, cân bằng phản ứng oxi hóa – khử, enthalpy, tốc độ phản ứng, chất xúc tác",
      s(10, "phan-ung-oxi-hoa-khu", "nang-luong-hoa-hoc", "toc-do-phan-ung-hoa-hoc") + s(8, "toc-do-phan-ung-va-chat-xuc-tac") + x(25, "c_rate")),
    U("can-bang-hoa-hoc-va-phi-kim", HHOC, "Cân bằng hóa học, pH và các phi kim", "Cân bằng hóa học và phi kim",
      "Le Chatelier: cân bằng chống lại thay đổi", "Viết biểu thức hằng số cân bằng, dự đoán chiều chuyển dịch, tính pH; nêu tính chất của halogen, nitrogen, sulfur và hợp chất.",
      "Cân bằng hóa học, cân bằng trong dung dịch nước và pH; nhóm halogen, nitrogen, sulfur và hợp chất.",
      "hằng số cân bằng, nguyên lí Le Chatelier, pH, halogen, ammonia, nitric acid, sulfuric acid",
      s(11, "can-bang-hoa-hoc-va-ph", "nitrogen-va-sulfur") + s(10, "nguyen-to-nhom-halogen") + s(8, "acid-base-va-thang-ph") + x(20, "c_mol")),
    U("dai-cuong-huu-co-va-hydrocarbon", HHOC, "Đại cương hóa hữu cơ và hydrocarbon", "Hydrocarbon",
      "Alkane CₙH₂ₙ₊₂, alkene CₙH₂ₙ", "Gọi tên, viết công thức, xác định đồng phân; nêu tính chất và phản ứng đặc trưng của alkane, alkene, alkyne, arene.",
      "Hợp chất hữu cơ, công thức phân tử và cấu tạo, đồng phân; alkane, alkene, alkyne và arene.",
      "công thức phân tử, đồng phân, danh pháp, alkane, alkene, alkyne, benzene",
      s(11, "dai-cuong-hoa-hoc-huu-co", "hydrocarbon") + s(9, "hydrocarbon-va-nhien-lieu") + x(25, "c_stoich") + x(12, "c_mol")),
    U("dan-xuat-halogen-alcohol-phenol-carbonyl", HHOC, "Dẫn xuất halogen, alcohol, phenol và hợp chất carbonyl", "Dẫn xuất hydrocarbon",
      "Nhóm chức quyết định tính chất", "Nhận biết nhóm chức, gọi tên và nêu phản ứng đặc trưng của dẫn xuất halogen, alcohol, phenol, aldehyde, ketone và acid.",
      "Dẫn xuất halogen, alcohol, phenol, hợp chất carbonyl và carboxylic acid.",
      "nhóm chức, alcohol, phenol, aldehyde, ketone, carboxylic acid, phản ứng tráng bạc",
      s(11, "dan-xuat-halogen-alcohol-phenol", "hop-chat-carbonyl-va-carboxylic-acid") + s(9, "ethylic-alcohol-va-acetic-acid") + x(20, "c_mol")),
    U("ester-carbohydrate-va-hop-chat-chua-nitrogen", HHOC, "Ester, lipid, carbohydrate và hợp chất chứa nitrogen", "Ester, carbohydrate, amine",
      "Ester + nước ⇌ acid + alcohol", "Nêu tính chất của ester, chất béo, xà phòng, glucose, saccharose, tinh bột, cellulose, amine, amino acid, protein.",
      "Ester và lipid, xà phòng và chất giặt rửa; carbohydrate; amine, amino acid, peptide và protein.",
      "ester, chất béo, xà phòng, glucose, tinh bột, amine, amino acid, protein",
      s(12, "ester-lipid-va-xa-phong", "carbohydrate", "hop-chat-chua-nitrogen") + s(9, "lipid-carbohydrate-protein-va-polymer") + x(15, "c_mol", "c_stoich")),
    U("polymer-pin-dien-va-kim-loai", HHOC, "Polymer, pin điện, điện phân và kim loại", "Polymer và kim loại",
      "Ở anode xảy ra sự oxi hóa", "Phân loại polymer; viết phản ứng ở các điện cực của pin điện và bình điện phân; nêu tính chất, điều chế kim loại và kim loại chuyển tiếp.",
      "Polymer và vật liệu polymer; pin điện và điện phân; kim loại, dãy hoạt động hóa học, kim loại chuyển tiếp.",
      "polymer, chất dẻo, pin điện, điện phân, thế điện cực, tính chất và điều chế kim loại",
      s(12, "polymer-va-vat-lieu", "pin-dien-va-dien-phan", "kim-loai-va-nguyen-to-chuyen-tiep") + s(9, "kim-loai-va-day-hoat-dong-hoa-hoc") + x(20, "c_stoich")),
]

THPT_SINH = [
    U("te-bao-chuyen-hoa-va-phan-bao", SH, "Tế bào, chuyển hóa năng lượng và phân bào", "Tế bào và phân bào",
      "Nguyên phân: 1 tế bào → 2 tế bào con", "Nêu chức năng của bào quan, cách vận chuyển qua màng, vai trò của enzyme và ATP; tính số tế bào và nhiễm sắc thể trong phân bào.",
      "Thành phần hóa học và cấu trúc tế bào, trao đổi chất qua màng, chuyển hóa năng lượng và enzyme, chu kì tế bào, nguyên phân, giảm phân, vi sinh vật.",
      "bào quan, vận chuyển qua màng, enzyme, ATP, nguyên phân, giảm phân, số nhiễm sắc thể",
      s(10, "thanh-phan-hoa-hoc-cua-te-bao", "cau-truc-te-bao", "trao-doi-chat-qua-mang", "chuyen-hoa-nang-luong-va-enzyme", "chu-ki-te-bao-nguyen-phan-va-giam-phan",
        "cong-nghe-te-bao-va-vi-sinh-vat") + x(25, "b_cell")),
    U("sinh-hoc-co-the-thuc-vat-va-dong-vat", SH, "Sinh học cơ thể thực vật và động vật", "Sinh học cơ thể",
      "Quang hợp: CO₂ + H₂O → chất hữu cơ + O₂", "Giải thích trao đổi nước, khoáng, quang hợp, hô hấp ở thực vật; tiêu hóa, hô hấp, tuần hoàn, bài tiết ở động vật; cảm ứng, sinh trưởng và sinh sản.",
      "Trao đổi chất và chuyển hóa năng lượng ở thực vật và động vật; cảm ứng; sinh trưởng, phát triển và sinh sản; cơ thể là một hệ thống mở.",
      "quang hợp, hô hấp, tiêu hóa, tuần hoàn, bài tiết, cảm ứng, hormone, sinh sản",
      s(11, "trao-doi-chat-o-thuc-vat", "trao-doi-chat-o-dong-vat", "cam-ung-o-sinh-vat-11", "sinh-truong-phat-trien-va-sinh-san", "co-the-la-he-thong-mo")
      + s(8, "he-tuan-hoan-ho-hap-va-bai-tiet", "than-kinh-noi-tiet-va-sinh-san") + s(7, "quang-hop-o-thuc-vat")),
    U("di-truyen-phan-tu-va-quy-luat-di-truyen", SH, "Di truyền phân tử và các quy luật di truyền", "Di truyền",
      "Phép lai một tính: tỉ lệ 3 : 1", "Mô tả nhân đôi DNA, phiên mã, dịch mã, đột biến; tính số nucleotide, liên kết hydrogen; giải bài tập lai theo quy luật Mendel.",
      "Cơ sở phân tử của di truyền, đột biến gene và nhiễm sắc thể, quy luật di truyền Mendel và mở rộng.",
      "nhân đôi DNA, phiên mã, dịch mã, đột biến, lai một tính và nhiều tính, số loại giao tử",
      s(12, "di-truyen-phan-tu", "quy-luat-di-truyen") + s(9, "di-truyen-va-nhiem-sac-the", "dot-bien-va-ung-dung-di-truyen") + x(20, "b_dna", "b_multi", "b_gen")),
    U("tien-hoa-quan-the-va-sinh-thai", SH, "Di truyền quần thể, tiến hóa và sinh thái học", "Tiến hóa và sinh thái",
      "Hardy – Weinberg: p² + 2pq + q² = 1", "Tính tần số allele, mật độ và kích thước quần thể; nêu nhân tố tiến hóa; phân tích quan hệ trong quần xã, chuỗi thức ăn và hiệu suất sinh thái.",
      "Di truyền quần thể, bằng chứng và cơ chế tiến hóa, sinh thái học quần thể, quần xã, hệ sinh thái và sinh quyển.",
      "cân bằng Hardy – Weinberg, chọn lọc tự nhiên, mật độ quần thể, chuỗi thức ăn, hiệu suất sinh thái",
      s(12, "di-truyen-quan-the-va-ung-dung", "co-che-tien-hoa-va-phat-sinh-su-song", "sinh-thai-hoc-quan-the", "quan-xa-he-sinh-thai-va-sinh-quyen")
      + s(9, "tien-hoa") + s(8, "he-sinh-thai-va-moi-truong") + x(35, "b_eco")),
]

MT, MM, CSDL, GQ, XH = "Máy tính và xã hội tri thức", "Mạng máy tính và Internet", "Ứng dụng tin học", "Giải quyết vấn đề với sự trợ giúp của máy tính", "Đạo đức, pháp luật và văn hóa trong môi trường số"

THPT_TIN = [
    U("lap-trinh-python", GQ, "Lập trình Python", "Lập trình Python",
      "Thụt lề quyết định khối lệnh", "Đọc và dự đoán kết quả chương trình Python: biến, kiểu dữ liệu, if, for, while, danh sách, xâu, hàm; tìm và sửa lỗi.",
      "Biến, kiểu dữ liệu và phép toán; cấu trúc rẽ nhánh và lặp; danh sách, xâu kí tự và hàm; kiểm thử và gỡ lỗi chương trình.",
      "biến và kiểu dữ liệu, if, for, while, danh sách, xâu, hàm, gỡ lỗi",
      i(10, "python-bien-kieu-du-lieu-va-phep-toan", "python-re-nhanh-va-vong-lap", "python-danh-sach-xau-va-ham", "kiem-thu-va-go-loi-chuong-trinh")),
    U("thuat-toan-tim-kiem-va-sap-xep", GQ, "Thuật toán tìm kiếm, sắp xếp và độ phức tạp", "Thuật toán",
      "Tìm kiếm nhị phân cần dãy đã sắp xếp", "Mô phỏng tìm kiếm tuần tự, nhị phân và các thuật toán sắp xếp; so sánh độ phức tạp thời gian.",
      "Danh sách và thuật toán tìm kiếm, thuật toán sắp xếp, độ phức tạp thời gian của thuật toán.",
      "tìm kiếm tuần tự, tìm kiếm nhị phân, sắp xếp nổi bọt, chèn, chọn, độ phức tạp",
      i(11, "danh-sach-va-tim-kiem", "sap-xep-va-do-phuc-tap-thuat-toan") + i(10, "python-danh-sach-xau-va-ham")),
    U("co-so-du-lieu-va-sql", CSDL, "Cơ sở dữ liệu và SQL", "Cơ sở dữ liệu",
      "Khóa chính không được trùng lặp", "Nhận biết bảng, bản ghi, trường, khóa chính, khóa ngoài; đọc kết quả câu truy vấn SELECT, WHERE, ORDER BY.",
      "Cơ sở dữ liệu quan hệ, khóa chính và khóa ngoài, truy vấn dữ liệu với SQL.",
      "bảng, bản ghi, trường, khóa chính, khóa ngoài, SELECT, WHERE, ORDER BY",
      i(11, "co-so-du-lieu-quan-he", "truy-van-du-lieu-voi-sql") + i(12, "khoa-hoc-du-lieu")),
    U("may-tinh-mang-va-trang-web", MT, "Máy tính, mạng máy tính và trang web", "Máy tính, mạng và web",
      "1 byte = 8 bit", "Đổi hệ nhị phân, phép toán logic; chức năng của hệ điều hành, thiết bị mạng, địa chỉ IP, giao thức; đọc mã HTML và CSS.",
      "Hệ nhị phân và phép toán logic, bên trong máy tính, hệ điều hành, thiết bị mạng, địa chỉ IP và giao thức, thiết kế trang web với HTML và CSS, lưu trữ trực tuyến.",
      "hệ nhị phân, mạch logic, hệ điều hành, địa chỉ IP, giao thức, thẻ HTML, CSS, lưu trữ đám mây",
      i(10, "he-nhi-phan-va-phep-toan-logic", "mang-dia-chi-ip-va-giao-thuc") + i(11, "he-dieu-hanh-va-phan-mem-nguon-mo", "ben-trong-may-tinh-va-mach-logic")
      + i(12, "thiet-bi-mang-va-giao-thuc", "tao-trang-web-voi-css") + i(10, "thiet-ke-trang-web-voi-html") + i(11, "luu-tru-va-trao-doi-thong-tin-tren-mang")),
    U("tri-tue-nhan-tao-va-xa-hoi-so", XH, "Trí tuệ nhân tạo, pháp luật và đạo đức trong môi trường số", "AI và xã hội số",
      "Tôn trọng bản quyền và dữ liệu cá nhân", "Nêu ứng dụng và giới hạn của trí tuệ nhân tạo, học máy; ứng xử văn minh, tuân thủ pháp luật trên mạng; định hướng nghề nghiệp tin học.",
      "Trí tuệ nhân tạo và học máy, pháp luật và đạo đức trong môi trường số, giao tiếp trên mạng, nghề nghiệp trong lĩnh vực tin học.",
      "trí tuệ nhân tạo, học máy, bản quyền, dữ liệu cá nhân, ứng xử trên mạng, nghề nghiệp tin học",
      i(12, "tri-tue-nhan-tao", "mo-phong-va-hoc-may", "giao-tiep-va-ung-xu-tren-mang", "nghe-nghiep-trong-linh-vuc-tin-hoc") + i(11, "phap-luat-va-dao-duc-trong-moi-truong-so")),
]

DS9 = "Số và Đại số"

L10_TOAN = [
    U("can-thuc-va-bieu-thuc-chua-can", DS9, "Căn thức và biến đổi biểu thức chứa căn", "Căn thức",
      "√(a²) = |a|", "Tìm điều kiện xác định, đưa thừa số ra ngoài dấu căn, khử mẫu, trục căn thức và rút gọn biểu thức.",
      "Căn bậc hai, căn bậc ba và các phép biến đổi đơn giản biểu thức chứa căn.",
      "căn bậc hai, căn bậc ba, điều kiện xác định, trục căn thức, rút gọn biểu thức",
      m(9, "can-bac-hai-va-can-bac-ba", "bien-doi-don-gian-bieu-thuc-chua-can") + m(8, "hang-dang-thuc-dang-nho")),
    U("he-phuong-trinh", DS9, "Hệ phương trình và giải bài toán bằng cách lập hệ", "Hệ phương trình",
      "Thế hoặc cộng để khử một ẩn", "Giải hệ hai phương trình bậc nhất hai ẩn bằng phương pháp thế, cộng đại số; lập hệ để giải bài toán thực tế.",
      "Hệ hai phương trình bậc nhất hai ẩn và giải bài toán bằng cách lập hệ phương trình.",
      "nghiệm của hệ, phương pháp thế, cộng đại số, bài toán chuyển động, mua hàng, năng suất",
      m(9, "he-hai-phuong-trinh-bac-nhat-hai-an", "giai-bai-toan-bang-cach-lap-he-phuong-trinh")),
    U("phuong-trinh-va-bat-phuong-trinh", DS9, "Phương trình và bất phương trình bậc nhất", "Phương trình bậc nhất",
      "Nhân với số âm thì đổi chiều bất đẳng thức", "Giải phương trình tích, phương trình chứa ẩn ở mẫu, bất phương trình bậc nhất một ẩn và biểu diễn nghiệm.",
      "Phương trình bậc nhất một ẩn, phương trình quy về bậc nhất và bất phương trình bậc nhất một ẩn.",
      "phương trình tích, phương trình chứa ẩn ở mẫu, bất phương trình bậc nhất",
      m(9, "phuong-trinh-quy-ve-phuong-trinh-bac-nhat", "bat-phuong-trinh-bac-nhat-mot-an") + m(8, "phuong-trinh-bac-nhat-mot-an")),
    U("ham-so-va-phuong-trinh-bac-hai", DS9, "Hàm số y = ax², phương trình bậc hai và định lí Viète", "Phương trình bậc hai",
      "Δ = b² − 4ac; x₁ + x₂ = −b/a", "Vẽ và đọc đồ thị y = ax², giải phương trình bậc hai bằng công thức nghiệm, dùng định lí Viète; xét giao của parabol và đường thẳng.",
      "Hàm số y = ax², phương trình bậc hai một ẩn, định lí Viète và ứng dụng; hàm số bậc nhất.",
      "đồ thị y = ax², biệt thức, công thức nghiệm, định lí Viète, giao điểm parabol và đường thẳng",
      m(9, "ham-so-y-ax2", "phuong-trinh-bac-hai-dinh-li-viete") + m(8, "ham-so-bac-nhat-va-do-thi")),
    U("duong-tron-va-goc-noi-tiep", "Hình học và Đo lường", "Đường tròn, tiếp tuyến và góc nội tiếp", "Đường tròn",
      "Góc nội tiếp = nửa số đo cung bị chắn", "Dùng vị trí tương đối, tính chất tiếp tuyến, góc nội tiếp, tứ giác nội tiếp; tính độ dài cung và diện tích hình quạt.",
      "Đường tròn, vị trí tương đối, tiếp tuyến, góc ở tâm, góc nội tiếp, tứ giác nội tiếp, độ dài cung, diện tích hình quạt.",
      "tiếp tuyến, góc nội tiếp, tứ giác nội tiếp, độ dài cung tròn, diện tích hình quạt",
      m(9, "duong-tron-vi-tri-tuong-doi-tiep-tuyen", "goc-noi-tiep-tu-giac-noi-tiep", "do-dai-cung-tron-dien-tich-hinh-quat")),
    U("tam-giac-dong-dang-va-tam-giac-vuong", "Hình học và Đo lường", "Tam giác đồng dạng, tam giác vuông và tỉ số lượng giác", "Tam giác",
      "sin = đối/huyền, cos = kề/huyền", "Dùng tam giác đồng dạng, định lí Thales, định lí Pythagore và tỉ số lượng giác của góc nhọn để tính độ dài, góc và chiều cao.",
      "Tứ giác, định lí Thales, đường trung bình, tam giác đồng dạng, định lí Pythagore, tỉ số lượng giác của góc nhọn, hệ thức giữa cạnh và góc của tam giác vuông.",
      "định lí Thales, tam giác đồng dạng, định lí Pythagore, sin, cos, tan, giải tam giác vuông",
      m(8, "tam-giac-dong-dang", "dinh-li-thales-duong-trung-binh", "tu-giac", "dinh-li-pythagore") + m(9, "ti-so-luong-giac-cua-goc-nhon", "he-thuc-giua-canh-va-goc-cua-tam-giac-vuong")),
    U("hinh-khoi-va-thong-ke-xac-suat", "Thống kê và Xác suất", "Hình khối trong thực tiễn, thống kê và xác suất", "Hình khối, thống kê, xác suất",
      "V nón = 1/3 · πr²h", "Tính diện tích, thể tích hình trụ, nón, cầu; lập bảng tần số và tần số tương đối; tính xác suất trong các mô hình đơn giản.",
      "Hình trụ, hình nón, hình cầu; tần số và tần số tương đối; xác suất của biến cố trong một số mô hình xác suất đơn giản.",
      "thể tích hình trụ, nón, cầu, tần số tương đối, xác suất",
      m(9, "hinh-tru-hinh-non-hinh-cau", "tan-so-va-tan-so-tuong-doi", "xac-suat-cua-bien-co-trong-mot-so-mo-hinh") + x(40, "t_prob9", "t_solid9")),
]

L10_ANH = [
    U("thi-hien-tai-va-qua-khu", NP, "Thì hiện tại, quá khứ và hiện tại hoàn thành", "Các thì",
      "since + mốc, for + khoảng", "Chọn thì theo dấu hiệu: hiện tại đơn, tiếp diễn, quá khứ đơn, quá khứ tiếp diễn, hiện tại hoàn thành.",
      "Hiện tại đơn và tiếp diễn, quá khứ đơn và tiếp diễn, hiện tại hoàn thành với since, for.",
      "hiện tại đơn, hiện tại tiếp diễn, quá khứ đơn, quá khứ tiếp diễn, hiện tại hoàn thành",
      e(8, "present-simple-or-continuous", "past-simple-irregular-verbs", "past-simple-questions-and-negatives")
      + e(9, "present-perfect", "present-perfect-since-and-for", "present-perfect-or-past-simple", "past-continuous")),
    U("tuong-lai-so-sanh-va-luong-tu", NP, "Thì tương lai, so sánh và lượng từ", "Tương lai và so sánh",
      "So sánh hơn: -er/more + than", "Phân biệt will và be going to; dùng so sánh hơn, so sánh nhất; chọn some, any, much, many.",
      "Tương lai với will và be going to, so sánh hơn và so sánh nhất, lượng từ, đại từ.",
      "will, be going to, so sánh hơn, so sánh nhất, some, any, much, many",
      e(8, "future-will-and-going-to", "comparatives-and-superlatives", "some-any-much-many", "object-and-possessive-pronouns")),
    U("cau-dieu-kien-bi-dong-va-menh-de-quan-he", NP, "Câu điều kiện loại 1, câu bị động và mệnh đề quan hệ", "Điều kiện, bị động, quan hệ",
      "If + hiện tại đơn, will + V", "Chia động từ trong câu điều kiện loại 1, đổi câu sang bị động, chọn who, which, that, whose.",
      "Câu điều kiện loại 1, câu bị động, mệnh đề quan hệ, động từ khuyết thiếu, trạng từ chỉ cách thức.",
      "câu điều kiện loại 1, bị động, who, which, that, động từ khuyết thiếu",
      e(9, "first-conditional", "the-passive", "relative-clauses", "modal-verbs", "adverbs-of-manner", "reflexive-and-other-pronouns")),
    U("tu-vung-theo-chu-de", TV, "Từ vựng theo chủ đề", "Từ vựng",
      "Học từ theo cụm và theo chủ đề", "Ôn từ vựng các chủ đề quen thuộc: đồ ăn, quần áo, mua sắm, thành phố, giao thông, du lịch, sức khỏe, truyền thông, nghề nghiệp.",
      "Từ vựng các chủ đề đời sống hằng ngày, du lịch, sức khỏe, truyền thông và nghề nghiệp.",
      "đồ ăn, mua sắm, giao thông, du lịch, sức khỏe, truyền thông, nghề nghiệp",
      e(8, "vocabulary-food-clothes-and-shopping", "vocabulary-town-and-transport") + e(9, "vocabulary-travel-health-and-feelings", "vocabulary-media-and-jobs")),
    U("doc-hieu-va-giao-tiep", DH, "Đọc hiểu và giao tiếp", "Đọc hiểu và giao tiếp",
      "Đọc câu hỏi trước rồi tìm trong bài", "Đọc đoạn văn ngắn để tìm ý chính và chi tiết; chọn câu đáp phù hợp trong các tình huống hỏi đường, gọi điện, mời, mua sắm.",
      "Đọc hiểu đoạn văn ngắn và hội thoại trong các tình huống giao tiếp quen thuộc.",
      "ý chính, chi tiết, hỏi đường, gọi điện, lời mời, mua sắm",
      e(8, "reading-holidays-and-free-time", "dialogues-shopping-cafe-and-travel") + e(9, "reading-stories-and-articles", "dialogues-directions-phone-and-invitations")),
]

UNITS = {
    "thpt": {"toan": THPT_TOAN, "tieng-anh": THPT_ANH, "vat-li": THPT_LI, "hoa-hoc": THPT_HOA, "sinh-hoc": THPT_SINH, "tin-hoc": THPT_TIN},
    "vao-lop-10": {"toan": L10_TOAN, "tieng-anh": L10_ANH},
}
