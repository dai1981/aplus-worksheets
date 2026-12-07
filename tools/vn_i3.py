# -*- coding: utf-8 -*-
"""Việt Nam / Tin học: lớp 3–5"""
from vn_inf import I, std_sets
import vn_inf_gen as D

FQ = "‘{k}’ là gì?"
BQ = "Khái niệm nào ứng với mô tả sau: {v}?"


def U(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, parts, tf, mix, names):
    p1, p2, p3 = parts
    return I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq,
             lambda K: std_sets(K, p1(K), p2(K), p3(K), tf[0], tf[1], mix(K), names))


# --------------------------------------------------------------------------- lớp 3
INF3 = [("thông tin", "những gì đem lại hiểu biết cho con người"), ("xử lí thông tin", "việc biến đổi thông tin nhận được thành hiểu biết hay quyết định"),
        ("thông tin dạng chữ", "thông tin thể hiện bằng các con chữ, con số"), ("thông tin dạng âm thanh", "thông tin nghe được bằng tai"),
        ("thông tin dạng hình ảnh", "thông tin nhìn thấy được như tranh, ảnh"), ("tiếp nhận thông tin", "việc nghe, nhìn, đọc để biết thông tin"),
        ("lưu trữ thông tin", "việc ghi lại thông tin để dùng về sau"), ("truyền thông tin", "việc gửi thông tin cho người khác"), ("quyết định", "việc chọn cách làm sau khi xử lí thông tin"),
        ("máy tính", "thiết bị giúp con người xử lí thông tin nhanh và chính xác")]
INF3_G = {"thông tin dạng chữ": ["bảng tên lớp học", "trang sách giáo khoa", "biển tên đường", "tin nhắn văn bản", "thời khóa biểu"],
          "thông tin dạng âm thanh": ["tiếng trống trường", "tiếng còi xe", "tiếng chuông điện thoại", "bài hát trên đài", "tiếng chim hót"],
          "thông tin dạng hình ảnh": ["đèn giao thông màu đỏ", "bức ảnh chụp lớp", "biển báo hình người đi bộ", "bản đồ", "tranh vẽ con mèo"]}
INF3_T = ["Nghe tiếng trống trường là tiếp nhận thông tin dạng âm thanh.", "Thấy đèn đỏ rồi dừng lại là xử lí thông tin và ra quyết định.", "Máy tính giúp xử lí thông tin nhanh hơn.",
          "Ghi bài vào vở là lưu trữ thông tin.", "Thông tin có thể ở dạng chữ, âm thanh hoặc hình ảnh.", "Gửi tin nhắn cho bạn là truyền thông tin."]
INF3_F = [("Bức ảnh là thông tin dạng âm thanh.", "Bức ảnh là thông tin dạng hình ảnh."), ("Máy tính chỉ dùng để chơi trò chơi.", "Máy tính giúp học tập, làm việc và xử lí thông tin."),
          ("Tiếng còi xe không phải là thông tin.", "Tiếng còi xe là thông tin dạng âm thanh."), ("Đọc sách không phải là tiếp nhận thông tin.", "Đọc sách là tiếp nhận thông tin dạng chữ.")]

HW3 = [("màn hình", "nơi hiện ra chữ và hình ảnh"), ("bàn phím", "thiết bị dùng để gõ chữ và số"), ("chuột", "thiết bị dùng để di chuyển con trỏ và nháy chọn"),
       ("thân máy", "hộp chứa các bộ phận xử lí của máy tính"), ("loa", "thiết bị phát ra âm thanh"), ("máy in", "thiết bị in nội dung ra giấy"),
       ("nháy chuột", "nhấn nút trái chuột một lần rồi thả ra"), ("nháy đúp chuột", "nhấn nhanh nút trái chuột hai lần"), ("kéo thả chuột", "nhấn giữ nút trái chuột, di chuyển rồi thả ra"),
       ("hàng phím cơ sở", "hàng phím có hai phím F và J có gai"), ("phím cách", "phím dài nhất trên bàn phím")]
HW3_G = {"thiết bị vào": ["bàn phím", "chuột", "micrô", "máy quét", "webcam"], "thiết bị ra": ["màn hình", "loa", "máy in", "tai nghe", "máy chiếu"]}
HW3_T = ["Ngồi thẳng lưng khi dùng máy tính giúp bảo vệ sức khỏe.", "Mắt nên cách màn hình khoảng 50 cm đến 80 cm.", "Hai phím F và J có gai giúp đặt ngón tay đúng vị trí.",
         "Bàn phím và chuột là thiết bị vào.", "Màn hình và loa là thiết bị ra.", "Không nên ăn uống gần máy tính."]
HW3_F = [("Màn hình là thiết bị vào.", "Màn hình là thiết bị ra."), ("Nên ngồi thật gần màn hình cho dễ nhìn.", "Nên ngồi cách màn hình khoảng 50 cm đến 80 cm."),
         ("Có thể tắt máy tính bằng cách rút dây điện.", "Phải tắt máy đúng cách bằng lệnh Shut down."), ("Phím cách là phím ngắn nhất.", "Phím cách là phím dài nhất.")]

SAFE3 = [("thông tin cá nhân", "những thông tin về bản thân như họ tên, địa chỉ, số điện thoại"), ("mật khẩu", "dãy kí tự bí mật để đăng nhập"),
         ("người lạ trên mạng", "người chỉ quen qua Internet"), ("bắt nạt trên mạng", "trêu chọc, đe dọa người khác qua Internet"), ("thông tin xấu", "nội dung không phù hợp với lứa tuổi"),
         ("người lớn tin cậy", "người em nên báo khi gặp điều không an toàn"), ("đăng xuất", "thoát tài khoản sau khi dùng xong"), ("thời gian sử dụng", "lượng thời gian ngồi trước màn hình"),
         ("quảng cáo lừa đảo", "lời mời bấm vào để nhận quà không có thật"), ("nghỉ mắt", "việc nhìn ra xa sau một thời gian dùng máy tính")]
SAFE3_G = {"việc làm an toàn": ["báo bố mẹ khi có người lạ nhắn tin", "giữ bí mật mật khẩu", "đăng xuất khi dùng máy tính ở trường", "nghỉ mắt sau khi dùng máy tính lâu", "hỏi bố mẹ trước khi tải trò chơi"],
           "việc làm không an toàn": ["cho bạn biết mật khẩu", "hẹn gặp người lạ quen trên mạng", "bấm vào đường liên kết nhận quà lạ", "đăng địa chỉ nhà lên mạng", "gửi ảnh của bạn khi chưa xin phép"]}
SAFE3_T = ["Không nên cho người khác biết mật khẩu.", "Khi bị bắt nạt trên mạng, em nên báo người lớn tin cậy.", "Không đăng địa chỉ nhà lên mạng.", "Nên dùng lời lẽ lịch sự khi nhắn tin.",
           "Nên nghỉ mắt khi dùng máy tính lâu.", "Tin nhắn báo trúng thưởng bất ngờ có thể là lừa đảo."]
SAFE3_F = [("Có thể cho bạn thân biết mật khẩu.", "Mật khẩu phải giữ bí mật."), ("Có thể một mình đi gặp người quen trên mạng.", "Phải báo bố mẹ và không đi gặp một mình."),
           ("Nên đáp trả người bắt nạt bằng lời lẽ xấu.", "Không đáp trả, giữ bằng chứng và báo người lớn."), ("Đăng ảnh của bạn không cần xin phép.", "Phải xin phép bạn trước.")]

ORG3 = [("thư mục", "nơi chứa và sắp xếp các tệp"), ("tệp", "nơi lưu một bài viết, bức ảnh hay bài hát trên máy tính"), ("tên tệp", "tên đặt cho tệp để dễ tìm"),
        ("sắp xếp", "xếp các đồ vật hay thông tin theo một thứ tự"), ("tìm kiếm", "việc tìm ra thứ mình cần"), ("thứ tự bảng chữ cái", "cách xếp theo A, B, C"),
        ("phân loại", "chia đồ vật thành nhóm giống nhau"), ("thư mục con", "thư mục nằm bên trong thư mục khác"), ("mở tệp", "nháy đúp vào tệp để xem nội dung"), ("xóa tệp", "bỏ tệp không cần dùng nữa")]
ORG3_T = ["Sắp xếp gọn gàng giúp tìm kiếm nhanh hơn.", "Sách trong thư viện được xếp theo chủ đề để dễ tìm.", "Một thư mục có thể chứa các thư mục con.",
          "Đặt tên tệp rõ ràng giúp dễ tìm lại.", "Từ điển xếp các từ theo thứ tự bảng chữ cái.", "Có thể sắp xếp các tệp ảnh vào một thư mục riêng."]
ORG3_F = [("Đồ vật để lộn xộn thì tìm nhanh hơn.", "Sắp xếp gọn gàng giúp tìm nhanh hơn."), ("Thư mục không thể chứa thư mục khác.", "Thư mục có thể chứa thư mục con."),
          ("Tên tệp nên đặt thật ngắn như a1, a2.", "Tên tệp nên rõ nghĩa."), ("Từ điển xếp các từ ngẫu nhiên.", "Từ điển xếp theo thứ tự bảng chữ cái.")]
ORG3_G = {"đồ dùng học tập": ["bút chì", "thước kẻ", "tẩy", "vở", "hộp bút"], "đồ chơi": ["quả bóng", "búp bê", "ô tô đồ chơi", "con quay", "xếp hình"], "trái cây": ["quả cam", "quả chuối", "quả xoài", "quả táo", "quả nho"]}

STEP3 = [("các bước", "những việc làm theo thứ tự để hoàn thành công việc"), ("thứ tự", "việc nào làm trước, việc nào làm sau"), ("nhiệm vụ", "công việc cần làm"),
         ("kết quả", "điều nhận được khi làm xong"), ("lặp lại", "làm cùng một việc nhiều lần"), ("điều kiện", "điều cần xét để chọn việc làm tiếp theo"),
         ("rô-bốt", "máy làm việc theo lệnh"), ("lệnh", "lời yêu cầu máy làm một việc"), ("kiểm tra", "xem lại kết quả có đúng không"), ("sửa lỗi", "tìm chỗ sai và làm lại cho đúng")]
STEP3_T = ["Làm theo đúng thứ tự các bước thì được kết quả đúng.", "Máy tính làm việc theo từng lệnh.", "Có thể chia một việc lớn thành nhiều bước nhỏ.",
           "Một số việc cần lặp lại nhiều lần.", "Nếu làm sai thứ tự, kết quả có thể sai.", "Pha mì ăn liền cần làm theo các bước."]
STEP3_F = [("Làm các bước theo thứ tự nào cũng được.", "Phải làm đúng thứ tự."), ("Máy tính tự hiểu khi ta nói không rõ.", "Máy tính cần lệnh rõ ràng."),
           ("Một việc chỉ có một bước.", "Nhiều việc gồm nhiều bước."), ("Không cần kiểm tra kết quả.", "Cần kiểm tra để phát hiện lỗi.")]

# --------------------------------------------------------------------------- lớp 4
HS4 = [("phần cứng", "các bộ phận của máy tính mà ta chạm vào được"), ("phần mềm", "các chương trình giúp máy tính làm việc"), ("hệ điều hành", "phần mềm quản lí máy tính như Windows"),
       ("phần mềm ứng dụng", "phần mềm làm việc cụ thể như soạn thảo văn bản"), ("bộ xử lí", "bộ phận xử lí thông tin trong thân máy"), ("bộ nhớ", "nơi lưu dữ liệu trong máy tính"),
       ("cài đặt", "đưa phần mềm vào máy tính để dùng"), ("biểu tượng", "hình nhỏ trên màn hình để mở phần mềm"), ("cửa sổ", "khung làm việc của một phần mềm"), ("cập nhật", "cài phiên bản mới của phần mềm")]
HS4_G = {"phần cứng": ["bàn phím", "chuột", "màn hình", "loa", "ổ cứng"], "phần mềm": ["Windows", "phần mềm soạn thảo văn bản", "trình duyệt web", "phần mềm vẽ", "phần mềm luyện gõ phím"]}
HS4_T = ["Máy tính cần cả phần cứng và phần mềm mới làm việc được.", "Windows là hệ điều hành.", "Trình duyệt web là phần mềm.", "Ta chạm vào được phần cứng.",
         "Phần mềm cần được cài đặt trước khi dùng.", "Không nên cài phần mềm lạ khi chưa hỏi người lớn."]
HS4_F = [("Bàn phím là phần mềm.", "Bàn phím là phần cứng."), ("Máy tính chỉ cần phần cứng là chạy được.", "Cần cả phần mềm."),
         ("Có thể chạm vào phần mềm.", "Phần mềm không chạm vào được."), ("Phần mềm nào tải trên mạng cũng an toàn.", "Cần hỏi người lớn và tải từ nguồn tin cậy.")]

WEB4 = [("Internet", "mạng nối các máy tính trên khắp thế giới"), ("trình duyệt web", "phần mềm để xem trang web"), ("máy tìm kiếm", "dịch vụ tìm thông tin trên web bằng từ khóa"),
        ("từ khóa", "từ gõ vào để tìm kiếm"), ("trang web", "trang thông tin xem được bằng trình duyệt"), ("siêu liên kết", "chữ hoặc hình nháy vào để chuyển sang trang khác"),
        ("địa chỉ trang web", "dòng chữ chỉ nơi của trang web, ví dụ www.example.com"), ("tải về", "chép tệp từ Internet về máy tính"), ("nguồn thông tin", "nơi lấy thông tin"), ("kết quả tìm kiếm", "danh sách trang web máy tìm kiếm đưa ra")]
WEB4_G = {"từ khóa tốt": ["cách trồng rau muống", "động vật quý hiếm của Việt Nam", "lịch sử Tết Trung thu", "các tỉnh miền Tây", "cách gấp thuyền giấy"],
          "từ khóa quá chung": ["rau", "động vật", "lễ hội", "tỉnh", "giấy"]}
WEB4_T = ["Từ khóa cụ thể giúp tìm thông tin chính xác hơn.", "Nên xem thông tin ở nhiều trang để so sánh.", "Nên ghi lại nguồn của thông tin.", "Không phải thông tin nào trên mạng cũng đúng.",
          "Trình duyệt web dùng để xem trang web.", "Nháy vào siêu liên kết để chuyển sang trang khác."]
WEB4_F = [("Mọi thông tin trên mạng đều đúng.", "Cần kiểm tra ở nhiều nguồn."), ("Từ khóa càng ngắn càng tìm đúng.", "Từ khóa cụ thể tìm đúng hơn."),
          ("Kết quả đầu tiên luôn đúng nhất.", "Cần đọc và so sánh nhiều kết quả."), ("Lấy thông tin trên mạng không cần ghi nguồn.", "Nên ghi nguồn thông tin.")]

CR4 = [("bản quyền", "quyền của tác giả đối với sản phẩm mình làm ra"), ("phần mềm có bản quyền", "phần mềm được phép sử dụng hợp pháp"), ("phần mềm miễn phí", "phần mềm tác giả cho dùng không mất tiền"),
       ("sao chép trái phép", "chép sản phẩm của người khác khi không được phép"), ("tác giả", "người làm ra sản phẩm"), ("ghi nguồn", "ghi rõ lấy thông tin, hình ảnh từ đâu"),
       ("phần mềm độc hại", "phần mềm gây hại cho máy tính"), ("xin phép", "hỏi chủ sở hữu trước khi dùng"), ("tôn trọng", "cư xử đúng mực với sản phẩm và ý kiến của người khác"), ("chia sẻ", "đưa sản phẩm cho người khác cùng dùng")]
CR4_G = {"việc làm đúng": ["ghi nguồn khi dùng ảnh trên mạng", "dùng phần mềm có bản quyền", "xin phép trước khi dùng bài vẽ của bạn", "tự viết bài bằng lời của mình", "dùng ảnh tác giả cho phép"],
         "việc làm sai": ["chép bài trên mạng rồi nói là của mình", "cài phần mềm bẻ khóa", "xóa tên tác giả trên bức ảnh", "bán bản sao trò chơi có bản quyền", "dùng bài vẽ của bạn không xin phép"]}
CR4_T = ["Phần mềm và hình ảnh trên mạng thường có bản quyền.", "Cần ghi nguồn khi dùng thông tin của người khác.", "Phần mềm bẻ khóa có thể chứa phần mềm độc hại.",
         "Tôn trọng bản quyền là tôn trọng công sức của tác giả.", "Có thể dùng phần mềm miễn phí theo điều kiện tác giả cho phép.", "Chép bài của bạn rồi nói là của mình là sai."]
CR4_F = [("Ảnh trên mạng ai cũng được dùng tùy ý.", "Cần xem điều kiện sử dụng."), ("Phần mềm bẻ khóa an toàn và hợp pháp.", "Phần mềm bẻ khóa là vi phạm bản quyền."),
         ("Ghi nguồn rồi thì được bán sản phẩm của người khác.", "Phải được tác giả cho phép."), ("Bản quyền chỉ áp dụng cho sách in.", "Bản quyền áp dụng cho cả phần mềm, ảnh, nhạc.")]

SCR = [("Scratch", "môi trường lập trình bằng cách ghép các khối lệnh"), ("nhân vật", "đối tượng di chuyển và làm việc theo khối lệnh"), ("sân khấu", "nơi nhân vật hoạt động"),
       ("khối lệnh", "mảnh lệnh ghép với nhau thành chương trình"), ("lá cờ xanh", "nút nháy để chạy chương trình"), ("khối lặp", "khối thực hiện các lệnh bên trong nhiều lần"),
       ("chạy chương trình", "ra lệnh cho chương trình hoạt động"), ("gỡ lỗi", "tìm và sửa lỗi trong chương trình"), ("khối di chuyển", "khối làm nhân vật đi"), ("khối nói", "khối làm nhân vật hiện lời thoại")]
SCR_G = {"khối chuyển động": ["di chuyển 10 bước", "xoay phải 15 độ", "đi tới vị trí x: 0 y: 0", "hướng về 90 độ", "thay đổi x một lượng 10"],
         "khối hiển thị": ["nói Xin chào trong 2 giây", "đổi sang trang phục tiếp theo", "ẩn", "hiện", "thay đổi kích thước một lượng 10"],
         "khối điều khiển": ["đợi 1 giây", "lặp lại 10 lần", "liên tục", "nếu thì", "dừng tất cả"]}
SCR_T = ["Khối lặp giúp chương trình ngắn gọn hơn.", "Chương trình chạy theo thứ tự các khối từ trên xuống.", "Gỡ lỗi là tìm và sửa lỗi.", "Nếu sắp xếp khối sai thứ tự, kết quả sẽ sai.",
         "Chạy thử chương trình giúp phát hiện lỗi.", "Xoay phải 90 độ bốn lần thì nhân vật quay về hướng cũ."]
SCR_F = [("Khối lặp chỉ thực hiện lệnh bên trong một lần.", "Khối lặp thực hiện nhiều lần."), ("Chương trình chạy từ dưới lên.", "Chương trình chạy từ trên xuống."),
         ("Chương trình có lỗi thì phải xóa hết làm lại.", "Chỉ cần tìm và sửa khối bị sai."), ("Vẽ hình vuông cần xoay 60 độ.", "Vẽ hình vuông cần xoay 90 độ bốn lần.")]

# --------------------------------------------------------------------------- lớp 5
EVA5 = [("độ tin cậy", "mức độ có thể tin vào thông tin"), ("tác giả", "người hoặc tổ chức viết ra thông tin"), ("ngày đăng", "thời điểm thông tin được đăng, cho biết tin mới hay cũ"),
        ("tin giả", "thông tin sai được làm giống như tin thật"), ("nguồn dẫn", "nơi được trích để chứng minh thông tin"), ("so sánh nguồn", "xem nhiều nguồn có nói giống nhau không"),
        ("ý kiến", "điều một người nghĩ hoặc cảm thấy"), ("sự thật", "điều kiểm chứng được là đúng"), ("tiêu đề giật gân", "tiêu đề viết quá mức để người khác bấm vào"), ("quảng cáo", "nội dung làm ra để bán hàng")]
EVA5_G = {"sự thật": ["nước sôi ở 100 độ C ở mực nước biển", "Hà Nội là thủ đô của Việt Nam", "một tuần có 7 ngày", "Việt Nam có 34 tỉnh, thành phố", "mèo là động vật có vú"],
          "ý kiến": ["sầu riêng là quả ngon nhất", "môn Toán vui nhất", "mùa mưa thật buồn", "màu xanh đẹp hơn màu đỏ", "bộ phim này rất hay"]}
EVA5_T = ["Nên kiểm tra thông tin ở nhiều nguồn.", "Tin có tiêu đề giật gân có thể là tin giả.", "Nên xem ai là tác giả của thông tin.", "Thông tin quá cũ có thể không còn đúng.",
          "Ý kiến không phải là sự thật.", "Không nên chia sẻ tin chưa được kiểm chứng."]
EVA5_F = [("Tin được nhiều người chia sẻ thì chắc chắn đúng.", "Số lượt chia sẻ không chứng minh tin đúng."), ("Mọi trang web đều đáng tin như nhau.", "Cần xem tác giả và nguồn dẫn."),
          ("Ý kiến luôn là sự thật.", "Ý kiến có thể không phải sự thật."), ("Tin giả không gây hại cho ai.", "Tin giả làm người khác hiểu sai và bị thiệt hại.")]

NET5 = [("văn hóa ứng xử trên mạng", "cách cư xử lịch sự, tôn trọng người khác trên mạng"), ("dấu chân số", "dấu vết em để lại khi dùng Internet"),
        ("cài đặt quyền riêng tư", "chọn ai được xem bài đăng của em"), ("bình luận", "lời nhận xét viết dưới bài đăng"), ("báo cáo", "thông báo cho quản trị khi gặp nội dung xấu"),
        ("chặn", "không cho một người liên lạc với em nữa"), ("tài khoản", "tên và mật khẩu để dùng một dịch vụ"), ("mật khẩu mạnh", "mật khẩu dài, có chữ, số và kí hiệu"),
        ("lừa đảo trực tuyến", "lừa lấy tiền hoặc thông tin qua mạng"), ("thời gian trực tuyến", "lượng thời gian em dùng Internet mỗi ngày")]
NET5_G = {"cách ứng xử tốt": ["dùng lời lẽ lịch sự khi bình luận", "xin phép trước khi đăng ảnh của bạn", "báo cáo nội dung xấu", "khen ngợi bài làm của bạn", "giữ bí mật mật khẩu"],
          "cách ứng xử chưa tốt": ["bình luận chế giễu bạn", "chia sẻ tin đồn", "đăng ảnh bạn khi chưa xin phép", "nhắn tin đe dọa", "giả danh người khác"]}
NET5_T = ["Những gì đăng lên mạng có thể khó xóa hết.", "Nên suy nghĩ trước khi đăng bài.", "Nên cài đặt quyền riêng tư cho tài khoản.", "Có thể chặn người làm phiền em trên mạng.",
          "Mật khẩu mạnh khó đoán hơn.", "Cần dùng lời lẽ lịch sự khi trò chuyện trên mạng."]
NET5_F = [("Xóa bài đăng là mất hoàn toàn.", "Người khác có thể đã lưu hoặc chia sẻ."), ("Trên mạng không cần lịch sự.", "Cần cư xử lịch sự như ngoài đời."),
          ("Mật khẩu 123456 là mật khẩu mạnh.", "123456 rất dễ đoán."), ("Dấu chân số không ảnh hưởng gì về sau.", "Dấu chân số có thể ảnh hưởng đến em sau này.")]

OFF5 = [("phần mềm soạn thảo văn bản", "phần mềm để gõ và trình bày văn bản"), ("phần mềm trình chiếu", "phần mềm để làm các trang chiếu"), ("trang chiếu", "một trang trong bài trình chiếu"),
        ("định dạng chữ", "đổi phông, cỡ, màu, kiểu chữ"), ("căn lề", "đặt đoạn văn sát trái, giữa, sát phải hoặc đều hai bên"), ("chèn hình ảnh", "đưa ảnh vào văn bản hoặc trang chiếu"),
        ("bảng", "cách trình bày thông tin theo hàng và cột"), ("hiệu ứng chuyển trang", "cách trang chiếu xuất hiện khi chuyển"), ("lưu tệp", "ghi lại văn bản để dùng về sau"), ("sao chép và dán", "nhân bản một đoạn sang chỗ khác")]
OFF5_G = {"việc dùng phần mềm soạn thảo văn bản": ["viết thư mời họp phụ huynh", "gõ bài văn", "làm thời khóa biểu", "viết báo cáo thí nghiệm", "làm thiệp chúc mừng"],
          "việc dùng phần mềm trình chiếu": ["làm bài giới thiệu về trường", "trình bày kết quả dự án", "làm trang chiếu ôn bài", "giới thiệu chuyến tham quan", "trình bày trước lớp"]}
OFF5_T = ["Nên lưu tệp thường xuyên khi soạn thảo.", "Mỗi trang chiếu nên có ít chữ và ý chính.", "Bảng giúp trình bày thông tin gọn gàng.", "Có thể chèn ảnh vào văn bản.",
          "Căn giữa thường dùng cho tiêu đề.", "Sao chép và dán giúp không phải gõ lại."]
OFF5_F = [("Trang chiếu nên có thật nhiều chữ.", "Nên ngắn gọn, chỉ ghi ý chính."), ("Không cần lưu tệp khi soạn thảo.", "Cần lưu để không mất bài."),
          ("Phần mềm trình chiếu dùng để tính toán.", "Phần mềm trình chiếu dùng để làm trang chiếu."), ("Hiệu ứng càng nhiều thì bài trình chiếu càng tốt.", "Nên dùng hiệu ứng vừa phải.")]

VAR5 = [("biến", "nơi lưu dữ liệu có thể thay đổi khi chương trình chạy"), ("đặt giá trị", "gán một giá trị cho biến"), ("thay đổi biến", "tăng hoặc giảm giá trị của biến"),
        ("phép so sánh", "dấu &gt; &lt; = để so sánh hai giá trị"), ("phép tính", "dấu + − × : để tính toán"), ("khối nếu…thì", "khối làm việc khi điều kiện đúng"),
        ("khối nếu…thì…nếu không thì", "khối chọn một trong hai việc theo điều kiện"), ("khối lặp lại cho đến khi", "khối lặp đến khi điều kiện đúng"), ("khối liên tục", "khối lặp không tự dừng"), ("cảm biến", "thiết bị đo như ánh sáng, nhiệt độ")]
VAR5_T = ["Biến lưu giá trị có thể thay đổi.", "Nên đặt giá trị ban đầu cho biến trước khi dùng.", "Khối lặp lại cho đến khi dừng lại khi điều kiện đúng.",
          "Điều kiện chỉ có giá trị đúng hoặc sai.", "Khối nếu…thì…nếu không thì chỉ thực hiện một nhánh.", "Biến điểm trong trò chơi tăng khi nhặt được vật phẩm."]
VAR5_F = [("Biến chỉ có một giá trị suốt chương trình.", "Giá trị của biến có thể thay đổi."), ("Khối liên tục tự dừng sau 10 lần.", "Khối liên tục không tự dừng."),
          ("Khối nếu…thì…nếu không thì làm cả hai nhánh.", "Chỉ làm một nhánh."), ("Điều kiện có thể có nhiều đáp án khác nhau.", "Điều kiện chỉ đúng hoặc sai.")]
VAR5_G = {"việc dùng biến": ["đếm điểm trong trò chơi", "đếm số mạng còn lại", "lưu thời gian còn lại", "lưu tên người chơi", "đếm số lần bấm phím"],
          "việc dùng điều kiện": ["kiểm tra nhân vật chạm tường chưa", "kiểm tra điểm đủ 100 chưa", "kiểm tra hết giờ chưa", "kiểm tra câu trả lời đúng hay sai", "kiểm tra có bấm phím mũi tên phải không"]}


def UNITS(grade):
    if grade == "lop-3":
        return [
            U("A", "thong-tin-va-xu-li-thong-tin", "Thông tin và xử lí thông tin", "Thông tin và xử lí thông tin",
              "Nhận biết được thông tin dạng chữ, âm thanh, hình ảnh; nêu được ví dụ về tiếp nhận, xử lí và ra quyết định từ thông tin.",
              "thông tin dạng chữ, âm thanh, hình ảnh và việc xử lí thông tin",
              "Thông tin có ba dạng: chữ, âm thanh và hình ảnh.", "Con người tiếp nhận thông tin, xử lí rồi ra quyết định. Máy tính giúp xử lí thông tin nhanh hơn.",
              ["Hỏi xem em nhận thông tin bằng mắt hay bằng tai, đọc hay nghe.", "Sau đó nghĩ xem em dùng thông tin đó để quyết định làm gì."],
              [("Thấy đèn giao thông màu đỏ, em dừng lại. Đó là thông tin dạng gì?", ["Em nhìn thấy màu đèn.", "Nhìn thấy là thông tin dạng hình ảnh."], "Thông tin dạng hình ảnh.")],
              [("Cho rằng tiếng chuông không phải là thông tin.", "Tiếng chuông là thông tin dạng âm thanh."), ("Nhầm dạng chữ với dạng hình ảnh.", "Chữ viết là dạng chữ, tranh ảnh là dạng hình ảnh.")],
              [("Thông tin là gì?", "Thông tin là những gì đem lại hiểu biết cho con người, ví dụ thời khóa biểu cho biết hôm nay học môn gì."),
               ("Máy tính giúp gì cho việc xử lí thông tin?", "Máy tính giúp lưu trữ, tính toán và tìm kiếm thông tin nhanh và chính xác.")],
              (lambda K: K.P(INF3, FQ, BQ), lambda K: K.G(INF3_G), lambda K: K.G(INF3_G, pos="Ví dụ nào là {g}?", neg="Ví dụ nào không phải là {g}?")),
              ((INF3_T, INF3_F, "thông tin"), (INF3_T, INF3_F, "xử lí thông tin")),
              lambda K: [(K.F(D.seq_order), 10), (K.P(INF3, FQ, BQ), 10)],
              ["Khái niệm về thông tin", "Các dạng thông tin", "Ví dụ về thông tin", "Ôn tập"]),
            U("A", "may-tinh-va-cach-su-dung", "Máy tính và cách sử dụng đúng cách", "Máy tính và cách sử dụng",
              "Nhận biết các bộ phận chính của máy tính; sử dụng chuột, bàn phím đúng cách; biết tư thế ngồi đúng khi dùng máy tính.",
              "màn hình, bàn phím, chuột, thiết bị vào và ra, tư thế ngồi đúng",
              "Máy tính có màn hình, thân máy, bàn phím và chuột.", "Bàn phím và chuột là thiết bị vào, màn hình và loa là thiết bị ra. Ngồi thẳng lưng, mắt cách màn hình 50 cm đến 80 cm.",
              ["Hỏi xem thiết bị dùng để đưa thông tin vào máy hay đưa kết quả ra.", "Nhớ các thao tác chuột: nháy, nháy đúp, kéo thả."],
              [("Loa là thiết bị vào hay thiết bị ra?", ["Loa phát âm thanh từ máy tính ra ngoài.", "Đưa kết quả ra là thiết bị ra."], "Thiết bị ra.")],
              [("Ngồi quá gần màn hình.", "Ngồi cách màn hình khoảng 50 cm đến 80 cm."), ("Nhầm màn hình là thiết bị vào.", "Màn hình là thiết bị ra.")],
              [("Vì sao hai phím F và J có gai?", "Để em đặt ngón trỏ đúng vị trí trên hàng phím cơ sở mà không cần nhìn bàn phím."),
               ("Tắt máy tính thế nào cho đúng?", "Dùng lệnh Shut down trong bảng chọn Start, không rút dây điện.")],
              (lambda K: K.P(HW3, FQ, BQ), lambda K: K.G(HW3_G), lambda K: K.G(HW3_G, pos="Thiết bị nào là {g}?", neg="Thiết bị nào không phải là {g}?")),
              ((HW3_T, HW3_F, "máy tính"), (HW3_T, HW3_F, "cách sử dụng máy tính")),
              lambda K: [(K.P(HW3, FQ, BQ), 10), (K.G(HW3_G), 10)],
              ["Các bộ phận của máy tính", "Thiết bị vào và thiết bị ra", "Phân loại thiết bị", "Ôn tập"]),
            U("C", "sap-xep-de-tim-kiem-va-thu-muc", "Sắp xếp để dễ tìm kiếm và thư mục", "Sắp xếp và thư mục",
              "Nêu được ví dụ cho thấy sắp xếp giúp tìm kiếm nhanh hơn; biết thư mục dùng để chứa và sắp xếp các tệp.",
              "sắp xếp, phân loại, thư mục và tệp",
              "Sắp xếp gọn gàng giúp tìm kiếm nhanh hơn.", "Trên máy tính, ta dùng thư mục để chứa và sắp xếp các tệp. Thư mục có thể chứa thư mục con.",
              ["Chia đồ vật thành các nhóm giống nhau rồi xếp theo thứ tự.", "Trên máy tính, đặt các tệp cùng loại vào cùng một thư mục, đặt tên rõ nghĩa."],
              [("Bút chì nên xếp vào nhóm nào: đồ dùng học tập, đồ chơi hay trái cây?", ["Bút chì dùng để viết bài.", "Thuộc nhóm đồ dùng học tập."], "Đồ dùng học tập.")],
              [("Để lẫn tất cả tệp ở một chỗ.", "Xếp vào các thư mục theo chủ đề."), ("Đặt tên tệp không rõ nghĩa.", "Đặt tên nói rõ nội dung.")],
              [("Thư mục là gì?", "Thư mục là nơi chứa và sắp xếp các tệp trên máy tính, giống như ngăn tủ chứa sách vở."),
               ("Vì sao từ điển xếp theo thứ tự bảng chữ cái?", "Để tìm một từ nhanh chóng, không phải đọc hết từ đầu.")],
              (lambda K: K.P(ORG3, FQ, BQ), lambda K: K.G(ORG3_G), lambda K: K.G(ORG3_G, pos="Đồ vật nào thuộc nhóm {g}?", neg="Đồ vật nào không thuộc nhóm {g}?")),
              ((ORG3_T, ORG3_F, "sắp xếp"), (ORG3_T, ORG3_F, "thư mục")),
              lambda K: [(K.P(ORG3, FQ, BQ), 10), (K.F(D.chart), 10)],
              ["Khái niệm", "Phân loại đồ vật", "Xếp vào nhóm", "Ôn tập và đọc bảng"]),
            U("D", "an-toan-khi-dung-may-tinh-va-internet", "An toàn khi dùng máy tính và Internet", "An toàn trên Internet",
              "Biết giữ bí mật thông tin cá nhân; biết nhờ người lớn giúp đỡ khi gặp thông tin xấu hoặc bị bắt nạt trên mạng.",
              "thông tin cá nhân, mật khẩu, người lạ và cách nhờ giúp đỡ",
              "Giữ bí mật mật khẩu và thông tin cá nhân.", "Khi gặp điều không an toàn trên mạng, hãy dừng lại, không đáp trả và báo người lớn tin cậy.",
              ["Trước khi làm gì trên mạng, hãy hỏi: có an toàn không, có lịch sự không, có phải thông tin cá nhân không.", "Nếu không chắc chắn, hãy hỏi bố mẹ hoặc thầy cô."],
              [("Có tin nhắn “Em đã trúng thưởng, bấm vào đây”. Em làm gì?", ["Tin nhắn lạ mời bấm vào có thể là lừa đảo.", "Không bấm và báo người lớn."], "Không bấm, báo bố mẹ hoặc thầy cô.")],
              [("Cho bạn thân biết mật khẩu.", "Giữ bí mật mật khẩu."), ("Đáp trả người bắt nạt bằng lời xấu.", "Không đáp trả, báo người lớn.")],
              [("Thông tin cá nhân gồm những gì?", "Họ tên, địa chỉ nhà, số điện thoại, tên trường và ảnh cho biết nơi em ở."),
               ("Bị bắt nạt trên mạng thì làm gì?", "Không đáp trả, giữ lại bằng chứng, chặn người đó và báo người lớn tin cậy.")],
              (lambda K: K.P(SAFE3, FQ, BQ), lambda K: K.G(SAFE3_G), lambda K: K.G(SAFE3_G, pos="Việc nào là {g}?", neg="Việc nào không phải là {g}?")),
              ((SAFE3_T, SAFE3_F, "an toàn trên Internet"), (SAFE3_T, SAFE3_F, "thông tin cá nhân")),
              lambda K: [(K.P(SAFE3, FQ, BQ), 10), (K.G(SAFE3_G, pos="Hành động nào thuộc nhóm {g}?", neg="Hành động nào không thuộc nhóm {g}?"), 10)],
              ["Khái niệm an toàn", "An toàn hay không an toàn", "Chọn việc nên làm", "Ôn tập"]),
            U("F", "thuc-hien-cong-viec-theo-cac-buoc", "Thực hiện công việc theo các bước", "Làm việc theo các bước",
              "Nêu được các bước để hoàn thành một công việc đơn giản; biết làm đúng thứ tự thì được kết quả đúng.",
              "các bước, thứ tự, lặp lại và lệnh cho rô-bốt",
              "Làm đúng thứ tự các bước thì được kết quả đúng.", "Một công việc thường gồm nhiều bước. Máy tính và rô-bốt cũng làm việc theo từng lệnh theo thứ tự.",
              ["Hỏi: việc nào phải làm đầu tiên, việc nào làm sau cùng.", "Làm thử theo các bước để kiểm tra kết quả."],
              [("Nấu cơm gồm: bấm nút nấu, vo gạo, chờ cơm chín, cho gạo và nước vào nồi. Bước đầu tiên là gì?", ["Phải có gạo sạch trước.", "Vo gạo làm đầu tiên."], "Vo gạo.")],
              [("Làm sai thứ tự các bước.", "Xem việc nào phải làm trước."), ("Không kiểm tra kết quả.", "Làm thử để kiểm tra.")],
              [("Vì sao phải làm đúng thứ tự?", "Vì làm sai thứ tự có thể cho kết quả sai, ví dụ rót nước sôi trước khi mở nắp cốc mì."),
               ("Rô-bốt hiểu lệnh như thế nào?", "Rô-bốt làm đúng từng lệnh theo thứ tự, nên lệnh phải rõ ràng.")],
              (lambda K: K.P(STEP3, FQ, BQ), lambda K: K.F(D.seq_order), lambda K: K.F(D.robot)),
              ((STEP3_T, STEP3_F, "các bước làm việc"), (STEP3_T, STEP3_F, "thứ tự thực hiện")),
              lambda K: [(K.F(D.seq_order), 10), (K.F(D.robot), 10)],
              ["Khái niệm", "Sắp xếp các bước", "Lệnh cho rô-bốt", "Luyện tập"]),
        ]
    if grade == "lop-4":
        return [
            U("A", "phan-cung-va-phan-mem", "Phần cứng và phần mềm", "Phần cứng và phần mềm",
              "Nhận biết phần cứng và phần mềm của máy tính, nêu ví dụ; biết máy tính cần cả phần cứng và phần mềm để hoạt động.",
              "phần cứng, phần mềm, hệ điều hành và phần mềm ứng dụng",
              "Phần cứng chạm vào được, phần mềm thì không.", "Máy tính cần cả phần cứng và phần mềm. Hệ điều hành quản lí máy, phần mềm ứng dụng làm việc cụ thể.",
              ["Hỏi: có cầm, chạm vào được không? Được là phần cứng.", "Là chương trình chạy trên máy tính thì là phần mềm."],
              [("Trình duyệt web là phần cứng hay phần mềm?", ["Trình duyệt web là chương trình.", "Không chạm vào được."], "Phần mềm.")],
              [("Cho rằng bàn phím là phần mềm.", "Bàn phím là phần cứng."), ("Cài phần mềm lạ không hỏi.", "Hỏi người lớn trước.")],
              [("Hệ điều hành là gì?", "Hệ điều hành là phần mềm quản lí phần cứng và các phần mềm khác, ví dụ Windows."),
               ("Vì sao không nên cài phần mềm lạ?", "Phần mềm lạ có thể chứa phần mềm độc hại làm hỏng máy hoặc lấy cắp thông tin.")],
              (lambda K: K.P(HS4, FQ, BQ), lambda K: K.G(HS4_G), lambda K: K.G(HW3_G)),
              ((HS4_T, HS4_F, "phần cứng và phần mềm"), (HW3_T, HW3_F, "máy tính")),
              lambda K: [(K.P(HW3, FQ, BQ), 10), (K.G(HS4_G, pos="Ví dụ nào là {g}?", neg="Ví dụ nào không phải là {g}?"), 10)],
              ["Khái niệm", "Phần cứng hay phần mềm", "Thiết bị vào và ra", "Ôn tập"]),
            U("C", "tim-kiem-thong-tin-tren-internet", "Tìm kiếm thông tin trên Internet", "Tìm kiếm trên Internet",
              "Sử dụng máy tìm kiếm để tìm thông tin với từ khóa phù hợp; biết không phải thông tin nào trên Internet cũng đúng.",
              "trình duyệt, máy tìm kiếm, từ khóa và nguồn thông tin",
              "Từ khóa cụ thể giúp tìm thông tin chính xác hơn.", "Đọc nhiều nguồn, so sánh và ghi lại nguồn thông tin mỗi khi dùng.",
              ["Nghĩ xem em cần biết điều gì rồi chọn 2 đến 4 từ quan trọng.", "Đọc nhiều trang web, chọn nguồn tin cậy và ghi lại tên trang."],
              [("Muốn biết cách trồng rau muống, nên dùng từ khóa nào?", ["“rau” quá chung.", "Thêm từ cụ thể."], "cách trồng rau muống")],
              [("Dùng một từ quá chung.", "Thêm từ cụ thể."), ("Tin ngay kết quả đầu tiên.", "So sánh nhiều nguồn.")],
              [("Máy tìm kiếm làm việc thế nào?", "Máy tìm kiếm tìm các trang web có từ khóa của em và hiện ra danh sách đường liên kết."),
               ("Vì sao phải ghi nguồn?", "Để tôn trọng tác giả và để người khác kiểm tra được thông tin.")],
              (lambda K: K.P(WEB4, FQ, BQ), lambda K: K.G(WEB4_G), lambda K: K.P(WEB4[:8] + SAFE3[:4], FQ, BQ)),
              ((WEB4_T, WEB4_F, "tìm kiếm thông tin"), (WEB4_T, WEB4_F, "từ khóa và nguồn thông tin")),
              lambda K: [(K.G(WEB4_G, pos="Từ khóa nào là {g}?", neg="Từ khóa nào không phải là {g}?"), 10), (K.P(WEB4, FQ, BQ), 10)],
              ["Khái niệm về Internet", "Chọn từ khóa", "Internet và an toàn", "Ôn tập"]),
            U("D", "ban-quyen-va-ton-trong-san-pham", "Bản quyền và tôn trọng sản phẩm của người khác", "Bản quyền",
              "Biết tôn trọng bản quyền phần mềm và sản phẩm số; không sao chép trái phép; ghi nguồn khi dùng thông tin.",
              "bản quyền, phần mềm có bản quyền, ghi nguồn và xin phép",
              "Tôn trọng bản quyền là tôn trọng công sức của tác giả.", "Dùng phần mềm có bản quyền, ghi nguồn và xin phép khi dùng sản phẩm của người khác.",
              ["Trước khi dùng ảnh, bài viết hay phần mềm, hãy hỏi: tác giả có cho phép không?", "Nếu được dùng, hãy ghi rõ nguồn."],
              [("Em dùng một bức ảnh trên mạng cho bài thuyết trình. Em cần làm gì?", ["Xem ảnh có được phép dùng không.", "Nếu được, ghi nguồn dưới ảnh."], "Dùng ảnh được phép và ghi nguồn.")],
              [("Cài phần mềm bẻ khóa.", "Dùng phần mềm có bản quyền hoặc miễn phí."), ("Chép bài của bạn.", "Tự làm bằng lời của mình.")],
              [("Bản quyền là gì?", "Bản quyền là quyền của tác giả đối với sản phẩm mình làm ra như phần mềm, ảnh, bài hát."),
               ("Phần mềm bẻ khóa có hại gì?", "Phần mềm bẻ khóa vi phạm bản quyền và thường chứa phần mềm độc hại.")],
              (lambda K: K.P(CR4, FQ, BQ), lambda K: K.G(CR4_G), lambda K: K.G(SAFE3_G)),
              ((CR4_T, CR4_F, "bản quyền"), (SAFE3_T, SAFE3_F, "an toàn trên Internet")),
              lambda K: [(K.P(SAFE3, FQ, BQ), 10), (K.G(CR4_G, pos="Việc nào là {g}?", neg="Việc nào không phải là {g}?"), 10)],
              ["Khái niệm bản quyền", "Đúng hay sai", "An toàn trên mạng", "Ôn tập"]),
            U("F", "lap-trinh-truc-quan-voi-scratch", "Lập trình trực quan với Scratch", "Lập trình với Scratch",
              "Tạo được chương trình đơn giản trong môi trường lập trình trực quan bằng cách ghép các khối lệnh; dùng khối lặp; chạy thử và sửa lỗi.",
              "nhân vật, sân khấu, khối lệnh, khối lặp và gỡ lỗi",
              "Chương trình chạy theo thứ tự các khối từ trên xuống.", "Lặp lại 4 lần “di chuyển 50 bước, xoay phải 90 độ” thì vẽ được hình vuông.",
              ["Chương trình chạy từng khối từ trên xuống.", "Khi có lệnh lặp lại nhiều lần, dùng khối lặp rồi đếm số lần lệnh bên trong được thực hiện."],
              [("Khối lặp 3 lần chứa khối lặp 2 lần với lệnh vỗ tay. Vỗ tay mấy lần?", ["Vòng trong vỗ 2 lần.", "Vòng ngoài làm vòng trong 3 lần: 3 × 2."], "6 lần.")],
              [("Nghĩ khối lặp chỉ chạy một lần.", "Đếm số lần ghi trên khối."), ("Đặt khối ra ngoài khối lặp.", "Kiểm tra khối nằm trong khối lặp chưa.")],
              [("Scratch là gì?", "Scratch là môi trường lập trình bằng cách kéo thả và ghép các khối lệnh, phù hợp cho người mới học."),
               ("Gỡ lỗi là gì?", "Gỡ lỗi là chạy thử, xem kết quả có đúng ý muốn không, tìm khối sai và sửa lại.")],
              (lambda K: K.P(SCR, FQ, BQ), lambda K: K.G(SCR_G), lambda K: K.F(D.block_loop)),
              ((SCR_T, SCR_F, "lập trình với Scratch"), (SCR_T, SCR_F, "khối lặp")),
              lambda K: [(K.F(D.robot), 8), (K.F(D.block_debug), 4), (K.F(D.block_loop), 8)],
              ["Khái niệm lập trình", "Các nhóm khối lệnh", "Khối lặp", "Rô-bốt và gỡ lỗi"]),
        ]
    return [
        U("C", "danh-gia-thong-tin-tren-internet", "Tìm kiếm và đánh giá thông tin trên Internet", "Đánh giá thông tin",
          "Tìm kiếm thông tin trên Internet; biết đánh giá độ tin cậy, phân biệt sự thật với ý kiến và không chia sẻ tin chưa kiểm chứng.",
          "độ tin cậy, sự thật, ý kiến, tin giả và nguồn dẫn",
          "Kiểm tra tác giả, ngày đăng và nguồn dẫn trước khi tin.", "Thông tin nhiều nguồn tin cậy cùng nói thì đáng tin hơn. Ý kiến không phải là sự thật.",
          ["Hỏi: ai viết, viết khi nào, có bằng chứng gì.", "So sánh với nguồn khác. Cẩn thận với tiêu đề giật gân."],
          [("Tin “ăn loại quả này khỏi mọi bệnh” lan truyền trên mạng. Em làm gì?", ["Lời nói quá mức, không có nguồn dẫn.", "Kiểm tra ở nguồn tin cậy như Bộ Y tế."], "Không chia sẻ khi chưa kiểm chứng.")],
          [("Tin vì nhiều người chia sẻ.", "Kiểm tra nguồn."), ("Nhầm ý kiến là sự thật.", "Xem điều đó có kiểm chứng được không.")],
          [("Làm sao nhận ra tin giả?", "Tiêu đề giật gân, không có tác giả hay nguồn dẫn, lời lẽ kích động và không có ở các trang tin chính thống."),
           ("Sự thật và ý kiến khác nhau thế nào?", "Sự thật kiểm chứng được là đúng, còn ý kiến là điều mỗi người nghĩ hoặc cảm thấy.")],
          (lambda K: K.P(EVA5, FQ, BQ), lambda K: K.G(EVA5_G), lambda K: K.P(WEB4, FQ, BQ)),
          ((EVA5_T, EVA5_F, "độ tin cậy của thông tin"), (EVA5_T, EVA5_F, "tin giả")),
          lambda K: [(K.G(EVA5_G, pos="Câu nào là {g}?", neg="Câu nào không phải là {g}?"), 10), (K.G(WEB4_G), 10)],
          ["Khái niệm", "Sự thật hay ý kiến", "Tìm kiếm thông tin", "Phân biệt và chọn từ khóa"]),
        U("D", "ung-xu-van-hoa-va-an-toan-tren-mang", "Ứng xử văn hóa và an toàn trên mạng", "Ứng xử trên mạng",
          "Có ứng xử văn hóa, lịch sự khi giao tiếp trên mạng; biết bảo vệ tài khoản, quyền riêng tư và nhận biết lừa đảo trực tuyến.",
          "văn hóa ứng xử, dấu chân số, quyền riêng tư và mật khẩu mạnh",
          "Cư xử trên mạng lịch sự như ngoài đời.", "Những gì đăng lên mạng khó xóa hết. Hãy suy nghĩ trước khi đăng và bảo vệ tài khoản bằng mật khẩu mạnh.",
          ["Trước khi đăng hay bình luận, hãy hỏi: có làm ai buồn không, có lộ thông tin cá nhân không.", "Gặp điều không ổn, hãy chặn, báo cáo và nói với người lớn."],
          [("Bạn em bị chế giễu trong nhóm trò chuyện của lớp. Em nên làm gì?", ["Không hùa theo.", "Báo thầy cô và động viên bạn."], "Không tham gia, báo thầy cô.")],
          [("Bình luận chế giễu bạn.", "Dùng lời lẽ tôn trọng."), ("Dùng mật khẩu dễ đoán.", "Dùng mật khẩu mạnh.")],
          [("Dấu chân số là gì?", "Là dấu vết em để lại trên mạng như bài đăng, bình luận, ảnh. Nó có thể tồn tại rất lâu."),
           ("Mật khẩu mạnh là thế nào?", "Mật khẩu dài, có chữ hoa, chữ thường, chữ số và kí hiệu, không dùng ngày sinh hay tên.")],
          (lambda K: K.P(NET5, FQ, BQ), lambda K: K.G(NET5_G), lambda K: K.G(SAFE3_G)),
          ((NET5_T, NET5_F, "ứng xử trên mạng"), (SAFE3_T, SAFE3_F, "an toàn trên Internet")),
          lambda K: [(K.P(CR4, FQ, BQ), 10), (K.G(CR4_G), 10)],
          ["Khái niệm", "Ứng xử tốt hay chưa tốt", "An toàn hay không an toàn", "Bản quyền"]),
        U("E", "soan-thao-van-ban-va-trinh-chieu", "Soạn thảo văn bản và làm bài trình chiếu", "Soạn thảo và trình chiếu",
          "Sử dụng phần mềm soạn thảo để gõ và định dạng văn bản; tạo bài trình chiếu đơn giản có chữ và hình ảnh.",
          "định dạng chữ, căn lề, chèn ảnh, bảng và trang chiếu",
          "Chọn đúng phần mềm cho việc cần làm.", "Soạn thảo văn bản để viết bài, phần mềm trình chiếu để thuyết trình. Trang chiếu nên ngắn gọn, ghi ý chính.",
          ["Hỏi: em cần viết bài hay trình bày trước lớp?", "Định dạng vừa phải để dễ đọc: tiêu đề căn giữa, chữ rõ ràng."],
          [("Làm bài giới thiệu chuyến tham quan trước lớp nên dùng phần mềm nào?", ["Cần trình bày trước lớp.", "Dùng các trang chiếu."], "Phần mềm trình chiếu.")],
          [("Viết quá nhiều chữ trên trang chiếu.", "Chỉ ghi ý chính."), ("Quên lưu bài.", "Lưu thường xuyên.")],
          [("Căn lề có những kiểu nào?", "Căn trái, căn giữa, căn phải và căn đều hai bên."),
           ("Một trang chiếu tốt cần gì?", "Tiêu đề rõ, ít chữ, hình ảnh phù hợp và cỡ chữ đủ lớn.")],
          (lambda K: K.P(OFF5, FQ, BQ), lambda K: K.G(OFF5_G), lambda K: K.G(OFF5_G, pos="Việc nào thuộc nhóm {g}?", neg="Việc nào không thuộc nhóm {g}?")),
          ((OFF5_T, OFF5_F, "soạn thảo văn bản"), (OFF5_T, OFF5_F, "bài trình chiếu")),
          lambda K: [(K.F(D.chart), 10), (K.P(OFF5, FQ, BQ), 10)],
          ["Khái niệm", "Chọn phần mềm", "Việc dùng phần mềm", "Đọc bảng và ôn tập"]),
        U("F", "bien-va-cau-truc-re-nhanh", "Biến và cấu trúc rẽ nhánh", "Biến và rẽ nhánh",
          "Sử dụng biến và cấu trúc rẽ nhánh (nếu…thì, nếu…thì…nếu không thì) trong chương trình đơn giản; mô tả bằng sơ đồ khối.",
          "biến, điều kiện, khối nếu…thì và sơ đồ khối",
          "Khối rẽ nhánh chỉ làm nhánh ứng với điều kiện.", "Điều kiện có giá trị đúng hoặc sai. Đúng thì làm nhánh “thì”, sai thì làm nhánh “nếu không thì”.",
          ["Tìm giá trị của biến trước.", "Thay vào điều kiện, xét đúng hay sai rồi chỉ làm một nhánh."],
          [("Nếu nhiệt độ > 30 thì bật quạt, nếu không thì tắt quạt. Nhiệt độ là 25 độ.", ["25 > 30 là sai.", "Làm nhánh nếu không thì."], "Tắt quạt.")],
          [("Làm cả hai nhánh.", "Chỉ làm một nhánh."), ("Nhầm > với ≥.", "Đọc kĩ dấu so sánh.")],
          [("Biến là gì?", "Biến là nơi lưu dữ liệu có tên, giá trị có thể thay đổi khi chương trình chạy, ví dụ điểm trong trò chơi."),
           ("Sơ đồ khối có ích gì?", "Sơ đồ khối cho thấy thứ tự các bước và các nhánh lựa chọn một cách trực quan.")],
          (lambda K: K.P(VAR5, FQ, BQ), lambda K: K.F(D.block_if), lambda K: K.F(D.flow)),
          ((VAR5_T, VAR5_F, "biến"), (VAR5_T, VAR5_F, "cấu trúc rẽ nhánh")),
          lambda K: [(K.G(VAR5_G), 10), (K.F(D.seq_order), 10)],
          ["Khái niệm", "Khối nếu…thì", "Sơ đồ khối", "Biến, điều kiện và thứ tự"]),
        U("F", "cau-truc-lap-va-chuong-trinh", "Cấu trúc lặp và chương trình hoàn chỉnh", "Cấu trúc lặp",
          "Sử dụng cấu trúc lặp (lặp với số lần biết trước, lặp cho đến khi) cùng biến trong chương trình; chạy thử, phát hiện và sửa lỗi.",
          "khối lặp, lặp lồng nhau, lặp cho đến khi và gỡ lỗi",
          "Khối lặp thực hiện các lệnh bên trong nhiều lần.", "Lặp lồng nhau: số lần = vòng ngoài × vòng trong. Lặp cho đến khi dừng khi điều kiện đúng.",
          ["Ghi giá trị của biến sau mỗi vòng lặp vào bảng.", "Với lặp cho đến khi, kiểm tra điều kiện trước mỗi vòng."],
          [("Đặt x thành 2, lặp cho đến khi x > 10, mỗi lần tăng x thêm 3. Lặp mấy lần?", ["x: 2 → 5 → 8 → 11.", "11 > 10 nên dừng."], "3 lần.")],
          [("Không đặt giá trị ban đầu.", "Đặt giá trị trước vòng lặp."), ("Đếm thừa một vòng.", "Kiểm tra điều kiện trước mỗi vòng.")],
          [("Lặp với số lần biết trước và lặp cho đến khi khác nhau thế nào?", "Lặp số lần biết trước chạy đúng số lần đã ghi, còn lặp cho đến khi chạy đến khi điều kiện đúng."),
           ("Vì sao chương trình lặp mãi không dừng?", "Thường do biến trong điều kiện không thay đổi, nên điều kiện không bao giờ đúng.")],
          (lambda K: K.P(SCR, FQ, BQ), lambda K: K.F(D.block_loop), lambda K: K.G(VAR5_G)),
          ((VAR5_T, VAR5_F, "cấu trúc lặp"), (SCR_T, SCR_F, "lập trình với khối lệnh")),
          lambda K: [(K.F(D.block_if), 8), (K.F(D.block_debug), 4), (K.F(D.robot), 8)],
          ["Khái niệm lập trình", "Theo dõi vòng lặp", "Dùng biến hay điều kiện", "Rẽ nhánh, rô-bốt và gỡ lỗi"]),
    ]
