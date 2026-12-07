# -*- coding: utf-8 -*-
"""Việt Nam / Tin học: lớp 6–10"""
import vn_inf_gen as D
from vn_i3 import U, FQ, BQ, SAFE3, SAFE3_G, SAFE3_T, SAFE3_F, EVA5, EVA5_G, EVA5_T, EVA5_F, NET5, NET5_G, NET5_T, NET5_F, CR4, CR4_G, CR4_T, CR4_F, \
    VAR5, VAR5_G, VAR5_T, VAR5_F, SCR, SCR_T, SCR_F, HW3_G, HS4, HS4_G, HS4_T, HS4_F, WEB4, WEB4_G, WEB4_T, WEB4_F

# --------------------------------------------------------------------------- lớp 6
DATA6 = [("thông tin", "những gì đem lại hiểu biết cho con người"), ("dữ liệu", "những gì được ghi lại như chữ, số, hình ảnh, âm thanh"), ("vật mang tin", "phương tiện lưu trữ và truyền thông tin như sách, USB"),
         ("bit", "đơn vị nhỏ nhất để lưu thông tin, nhận giá trị 0 hoặc 1"), ("byte", "đơn vị gồm 8 bit"), ("KB", "khoảng một nghìn byte"), ("MB", "khoảng một nghìn KB"),
         ("GB", "khoảng một nghìn MB"), ("dãy bit", "dãy các kí hiệu 0 và 1 dùng để biểu diễn thông tin"), ("xử lí thông tin", "quá trình biến đổi thông tin vào thành thông tin ra"), ("thu nhận thông tin", "bước tiếp nhận thông tin vào để xử lí")]
DATA6_G = {"vật mang tin": ["quyển sách", "thẻ nhớ", "đĩa DVD", "tờ báo", "ổ USB"], "đơn vị đo dung lượng": ["bit", "byte", "KB", "MB", "GB"]}
DATA6_T = ["Máy tính biểu diễn thông tin bằng dãy bit.", "1 byte bằng 8 bit.", "Dữ liệu được xử lí để tạo ra thông tin.", "8 bit biểu diễn được 256 giá trị khác nhau.",
           "Quyển sách là một vật mang tin.", "1 GB lớn hơn 1 MB."]
DATA6_F = [("1 byte bằng 10 bit.", "1 byte bằng 8 bit."), ("Bit có thể nhận giá trị 2.", "Bit chỉ nhận 0 hoặc 1."),
           ("1 KB lớn hơn 1 MB.", "1 MB lớn hơn 1 KB."), ("Máy tính lưu chữ trực tiếp, không cần mã hóa.", "Chữ được mã hóa thành dãy bit.")]

NET6 = [("mạng máy tính", "các máy tính nối với nhau để chia sẻ dữ liệu"), ("mạng có dây", "mạng kết nối bằng cáp"), ("mạng không dây", "mạng kết nối bằng sóng như Wi-Fi"),
        ("Internet", "mạng kết nối các mạng máy tính trên toàn thế giới"), ("bộ định tuyến", "thiết bị chuyển dữ liệu giữa các mạng"), ("nhà cung cấp dịch vụ Internet", "công ty cung cấp đường truyền Internet"),
        ("World Wide Web", "hệ thống các trang web liên kết với nhau trên Internet"), ("trang chủ", "trang đầu tiên của một website"), ("website", "tập hợp các trang web có chung một địa chỉ"),
        ("thư điện tử", "thư gửi qua Internet"), ("máy tìm kiếm", "dịch vụ giúp tìm trang web theo từ khóa"), ("địa chỉ thư điện tử", "tên hộp thư có kí hiệu @")]
NET6_G = {"thiết bị mạng": ["bộ định tuyến", "cáp mạng", "điểm truy cập Wi-Fi", "bộ chuyển mạch", "card mạng"],
          "dịch vụ trên Internet": ["thư điện tử", "học trực tuyến", "lưu trữ đám mây", "trang tin tức", "gọi video"]}
NET6_T = ["Internet là mạng kết nối các mạng trên toàn thế giới.", "Wi-Fi là mạng không dây.", "Địa chỉ thư điện tử có kí hiệu @.", "World Wide Web là một dịch vụ trên Internet.",
          "Mạng máy tính giúp chia sẻ dữ liệu và thiết bị như máy in.", "Không nên mở tệp đính kèm từ người lạ."]
NET6_F = [("Internet và World Wide Web là một.", "World Wide Web chỉ là một dịch vụ trên Internet."), ("Thư điện tử chỉ gửi được trong nước.", "Gửi được đi khắp thế giới."),
          ("Mạng không dây cần nối cáp đến từng máy.", "Mạng không dây dùng sóng."), ("Nên mở mọi tệp đính kèm cho nhanh.", "Tệp lạ có thể chứa phần mềm độc hại.")]

ALG6 = [("thuật toán", "dãy các thao tác cần thực hiện theo thứ tự để giải quyết một vấn đề"), ("đầu vào", "thông tin cần có trước khi giải bài toán"), ("đầu ra", "kết quả nhận được"),
        ("cấu trúc tuần tự", "các bước thực hiện lần lượt từ trên xuống"), ("cấu trúc rẽ nhánh", "chọn việc thực hiện theo điều kiện"), ("cấu trúc lặp", "thực hiện lặp lại một số bước"),
        ("sơ đồ khối", "cách mô tả thuật toán bằng các hình và mũi tên"), ("hình thoi", "hình biểu diễn bước kiểm tra điều kiện"), ("hình bình hành", "hình biểu diễn bước nhập hoặc xuất"),
        ("hình chữ nhật", "hình biểu diễn bước xử lí"), ("hình elip", "hình biểu diễn bắt đầu và kết thúc")]
ALG6_G = {"cấu trúc tuần tự": ["rửa tay rồi ăn cơm", "bật máy rồi đăng nhập", "đọc đề rồi làm bài", "mua vé rồi lên tàu", "đun nước rồi pha trà"],
          "cấu trúc rẽ nhánh": ["nếu trời mưa thì mang áo mưa", "nếu đủ 5 điểm thì đạt", "nếu đèn đỏ thì dừng xe", "nếu pin yếu thì sạc", "nếu đói thì ăn"],
          "cấu trúc lặp": ["chạy 5 vòng sân", "múc nước đến khi đầy chum", "đọc từ vựng đến khi thuộc", "gõ cửa đến khi có người mở", "tưới từng cây trong vườn"]}
ALG6_T = ["Thuật toán có ba cấu trúc cơ bản: tuần tự, rẽ nhánh và lặp.", "Hình thoi trong sơ đồ khối có hai lối ra.", "Cấu trúc lặp cần có điều kiện dừng.", "Một bài toán có thể có nhiều thuật toán.",
          "Sơ đồ khối bắt đầu bằng hình elip.", "Công thức nấu ăn là một thuật toán trong đời sống."]
ALG6_F = [("Hình thoi dùng để xuất kết quả.", "Hình thoi dùng để kiểm tra điều kiện."), ("Cấu trúc lặp không cần điều kiện dừng.", "Không có điều kiện dừng sẽ lặp mãi."),
          ("Thuật toán chỉ dùng cho máy tính.", "Thuật toán có trong nhiều việc đời sống."), ("Các bước trong thuật toán có thể hiểu nhiều cách.", "Mỗi bước phải rõ ràng.")]

# --------------------------------------------------------------------------- lớp 7
OS7 = [("hệ điều hành", "phần mềm quản lí phần cứng và các phần mềm khác"), ("phần mềm ứng dụng", "phần mềm phục vụ một công việc cụ thể"), ("tệp", "đơn vị lưu trữ thông tin trên thiết bị nhớ"),
       ("thư mục", "nơi chứa các tệp và thư mục con"), ("phần mở rộng", "phần sau dấu chấm trong tên tệp cho biết loại tệp"), ("đường dẫn", "dãy tên thư mục dẫn đến một tệp"),
       ("thiết bị vào", "thiết bị đưa dữ liệu vào máy tính"), ("thiết bị ra", "thiết bị đưa kết quả ra ngoài"), ("bộ nhớ trong", "nơi lưu dữ liệu tạm thời khi máy chạy, mất khi tắt máy"),
       ("bộ nhớ ngoài", "nơi lưu dữ liệu lâu dài như ổ cứng, USB"), ("sao lưu", "tạo bản sao dữ liệu để phòng khi mất")]
OS7_G = {"thiết bị vào": ["bàn phím", "chuột", "micrô", "máy quét", "webcam"], "thiết bị ra": ["màn hình", "máy in", "loa", "tai nghe", "máy chiếu"], "bộ nhớ ngoài": ["ổ USB", "ổ cứng", "thẻ nhớ", "ổ SSD", "đĩa DVD"]}
OS7_T = ["Windows và Android là hệ điều hành.", "Dữ liệu trong bộ nhớ trong mất khi tắt máy.", "Phần mở rộng docx cho biết đó là tệp văn bản.", "Nên sao lưu dữ liệu quan trọng.",
         "Phải tắt máy tính đúng cách.", "Màn hình cảm ứng vừa là thiết bị vào vừa là thiết bị ra."]
OS7_F = [("Màn hình là thiết bị vào.", "Màn hình là thiết bị ra."), ("Dữ liệu trong bộ nhớ trong vẫn còn khi tắt máy.", "Phải lưu vào bộ nhớ ngoài."),
         ("Đổi phần mở rộng jpg thành mp3 thì ảnh thành bài hát.", "Nội dung tệp không thay đổi."), ("Phần mềm soạn thảo văn bản là hệ điều hành.", "Đó là phần mềm ứng dụng.")]

SOC7 = [("mạng xã hội", "dịch vụ trực tuyến để kết nối và chia sẻ thông tin"), ("kênh trao đổi thông tin", "cách giao tiếp qua mạng như thư điện tử, tin nhắn, diễn đàn"),
        ("tài khoản", "danh tính của em khi dùng một dịch vụ"), ("quyền riêng tư", "quyền kiểm soát ai được xem thông tin của mình"), ("nội dung độc hại", "nội dung bạo lực, lừa đảo hoặc không phù hợp"),
        ("nghiện mạng xã hội", "dùng mạng xã hội quá nhiều, ảnh hưởng học tập và sức khỏe"), ("thông tin sai lệch", "thông tin không đúng sự thật"), ("bình luận", "ý kiến viết dưới bài đăng"),
        ("báo cáo vi phạm", "thông báo cho mạng xã hội về nội dung xấu"), ("văn hóa giao tiếp", "cách ứng xử lịch sự, tôn trọng trên mạng")]
SOC7_T = ["Cần đủ tuổi theo quy định mới được lập tài khoản mạng xã hội.", "Nên cài đặt quyền riêng tư cho tài khoản.", "Không chia sẻ thông tin chưa kiểm chứng.", "Có thể báo cáo nội dung xấu trên mạng xã hội.",
          "Dùng mạng xã hội quá nhiều có thể ảnh hưởng đến sức khỏe.", "Cần tôn trọng người khác khi bình luận."]
SOC7_F = [("Kết bạn với mọi người lạ cho nhiều bạn bè.", "Chỉ kết bạn với người quen biết."), ("Thông tin trên mạng xã hội luôn đúng.", "Cần kiểm chứng."),
          ("Đăng ảnh người khác không cần xin phép.", "Phải xin phép trước."), ("Dùng mạng xã hội cả đêm không ảnh hưởng gì.", "Ảnh hưởng đến giấc ngủ và sức khỏe.")]

SHT = [("bảng tính", "phần mềm tổ chức dữ liệu theo bảng và tính toán"), ("ô tính", "giao của một hàng và một cột, ví dụ B3"), ("cột", "dãy ô theo chiều dọc, đặt tên bằng chữ cái"),
       ("hàng", "dãy ô theo chiều ngang, đặt tên bằng số"), ("công thức", "phép tính trong bảng tính, bắt đầu bằng dấu ="), ("hàm SUM", "hàm tính tổng"), ("hàm AVERAGE", "hàm tính trung bình cộng"),
       ("hàm MAX", "hàm tìm giá trị lớn nhất"), ("hàm MIN", "hàm tìm giá trị nhỏ nhất"), ("khối ô", "nhóm ô liền nhau, ví dụ A1:A4"), ("biểu đồ", "hình vẽ thể hiện dữ liệu trong bảng")]
SHT_T = ["Công thức trong bảng tính bắt đầu bằng dấu =.", "B3 là ô ở cột B, hàng 3.", "Khi sửa dữ liệu, kết quả công thức tự cập nhật.", "Hàm SUM tính tổng các ô.",
         "Biểu đồ cột thích hợp để so sánh số liệu.", "A1:A4 gồm bốn ô A1, A2, A3 và A4."]
SHT_F = [("Cột được đặt tên bằng số.", "Cột đặt tên bằng chữ cái, hàng đặt tên bằng số."), ("Công thức bắt đầu bằng dấu +.", "Công thức bắt đầu bằng dấu =."),
         ("=SUM(A1:A4) tính trung bình cộng.", "SUM tính tổng, AVERAGE tính trung bình."), ("Sửa dữ liệu thì phải gõ lại công thức.", "Kết quả tự cập nhật.")]
SHT_G = {"việc dùng bảng tính": ["tính điểm trung bình của lớp", "lập bảng thu chi", "vẽ biểu đồ kết quả khảo sát", "sắp xếp danh sách theo điểm", "tính tổng tiền mua hàng"],
         "việc dùng phần mềm soạn thảo": ["viết thư mời", "gõ bài văn", "viết báo cáo thí nghiệm", "làm thiệp chúc mừng", "soạn nội quy lớp"]}

SRCH = [("tìm kiếm tuần tự", "so sánh lần lượt từng phần tử từ đầu danh sách"), ("tìm kiếm nhị phân", "tìm trong danh sách đã sắp xếp bằng cách chia đôi phạm vi"),
        ("sắp xếp nổi bọt", "so sánh hai phần tử cạnh nhau và đổi chỗ nếu sai thứ tự"), ("sắp xếp chọn", "chọn phần tử nhỏ nhất đưa lên đầu phần chưa sắp xếp"),
        ("sắp xếp chèn", "lấy từng phần tử chèn vào đúng chỗ trong phần đã sắp xếp"), ("đổi chỗ", "hoán vị hai phần tử"), ("phần tử giữa", "vị trí được so sánh trong tìm kiếm nhị phân"),
        ("danh sách đã sắp xếp", "điều kiện cần có để tìm kiếm nhị phân"), ("chia để trị", "chia bài toán lớn thành bài toán nhỏ hơn để giải"), ("số lần so sánh", "cách đánh giá thuật toán nhanh hay chậm")]
SRCH_T = ["Tìm kiếm nhị phân chỉ dùng được với danh sách đã sắp xếp.", "Với danh sách lớn, tìm kiếm nhị phân nhanh hơn tìm kiếm tuần tự.", "Hết vòng đầu sắp xếp nổi bọt, phần tử lớn nhất ở cuối.",
          "Tìm kiếm tuần tự dùng được cả với danh sách chưa sắp xếp.", "Các thuật toán khác nhau có thể có số lần so sánh khác nhau.", "Sắp xếp chọn tìm phần tử nhỏ nhất ở mỗi vòng."]
SRCH_F = [("Tìm kiếm nhị phân dùng được với danh sách chưa sắp xếp.", "Phải sắp xếp trước."), ("Tìm kiếm tuần tự luôn nhanh nhất.", "Với danh sách lớn, tìm kiếm nhị phân nhanh hơn."),
          ("Sắp xếp nổi bọt chỉ cần một vòng là xong.", "Thường cần nhiều vòng."), ("Mọi thuật toán đều mất thời gian như nhau.", "Số lần so sánh có thể rất khác nhau.")]

# --------------------------------------------------------------------------- lớp 8
HIST8 = [("máy tính cơ học", "máy tính đầu tiên dùng bánh răng, ví dụ máy của Pascal"), ("máy tính dùng đèn điện tử", "thế hệ máy tính đầu tiên, to và tốn điện như ENIAC"),
         ("bóng bán dẫn", "linh kiện nhỏ thay đèn điện tử, làm máy tính nhỏ và bền hơn"), ("mạch tích hợp", "nhiều linh kiện trên một tấm bán dẫn nhỏ"), ("bộ vi xử lí", "bộ xử lí trên một con chip"),
         ("máy tính cá nhân", "máy tính dùng cho một người"), ("điện thoại thông minh", "thiết bị cầm tay có khả năng như máy tính"), ("trí tuệ nhân tạo", "khả năng của máy tính thực hiện việc cần trí thông minh"),
         ("Internet vạn vật", "các thiết bị kết nối Internet và trao đổi dữ liệu"), ("điện toán đám mây", "dịch vụ lưu trữ và xử lí trên máy chủ qua Internet")]
HIST8_T = ["Máy tính ngày càng nhỏ, nhanh và tiết kiệm điện hơn.", "Bóng bán dẫn đã thay thế đèn điện tử.", "Mạch tích hợp chứa nhiều linh kiện trên một chip nhỏ.",
           "Điện thoại thông minh là một loại máy tính.", "Công nghệ số tạo ra nhiều nghề mới.", "Máy tính giúp con người trong nhiều lĩnh vực như y tế, giáo dục."]
HIST8_F = [("Máy tính đầu tiên nhỏ gọn như điện thoại.", "Máy tính đầu tiên rất to và nặng."), ("Đèn điện tử ra đời sau bóng bán dẫn.", "Đèn điện tử có trước."),
           ("Máy tính không làm thay đổi cuộc sống.", "Máy tính thay đổi mạnh mẽ cuộc sống và công việc."), ("Điện thoại thông minh không phải là máy tính.", "Điện thoại thông minh là một loại máy tính.")]

ETH8 = [("vi phạm bản quyền", "sử dụng, sao chép sản phẩm số khi không được phép"), ("đạo văn", "lấy bài của người khác làm của mình"), ("phần mềm độc hại", "phần mềm gây hại như virus, mã độc tống tiền"),
        ("tin giả", "thông tin sai sự thật được lan truyền"), ("lừa đảo trực tuyến", "lừa lấy tiền hoặc thông tin qua mạng"), ("thông tin cá nhân", "thông tin xác định một người như số căn cước"),
        ("giấy phép Creative Commons", "giấy phép tác giả cho phép người khác dùng theo điều kiện"), ("sản phẩm số", "phần mềm, ảnh, nhạc, video, bài viết ở dạng số"),
        ("trích dẫn", "ghi rõ nguồn khi dùng nội dung của người khác"), ("an ninh mạng", "bảo vệ hệ thống và thông tin trên không gian mạng")]
ETH8_T = ["Cần trích dẫn nguồn khi dùng nội dung của người khác.", "Lan truyền tin giả có thể vi phạm pháp luật.", "Phần mềm bẻ khóa có thể chứa mã độc.", "Số căn cước là thông tin cá nhân cần bảo vệ.",
          "Đạo văn là hành vi không trung thực.", "Có thể dùng tác phẩm có giấy phép Creative Commons theo điều kiện tác giả đặt ra."]
ETH8_F = [("Chia sẻ tin giả không có lỗi vì mình không viết ra.", "Lan truyền tin giả có thể vi phạm pháp luật."), ("Ghi nguồn rồi thì được bán sản phẩm của người khác.", "Phải được tác giả cho phép."),
          ("Ảnh trên mạng không có bản quyền.", "Phần lớn ảnh có chủ sở hữu."), ("Biết mật khẩu bạn thì được vào tài khoản của bạn.", "Truy cập trái phép tài khoản người khác là vi phạm.")]
ETH8_G = {"hành vi vi phạm": ["truy cập trái phép tài khoản của người khác", "lan truyền tin giả gây hoang mang", "bán phần mềm sao chép trái phép", "đăng số căn cước của người khác lên mạng", "phát tán mã độc"],
          "hành vi đúng": ["dùng phần mềm nguồn mở theo giấy phép", "trích dẫn nguồn trong bài báo cáo", "xin phép trước khi đăng ảnh của bạn", "mua phần mềm có bản quyền", "báo cáo tin giả cho quản trị"]}

SHT8 = [("địa chỉ tương đối", "địa chỉ ô thay đổi khi sao chép công thức, ví dụ A1"), ("địa chỉ tuyệt đối", "địa chỉ ô giữ nguyên khi sao chép, ví dụ $A$1"), ("địa chỉ hỗn hợp", "chỉ cố định hàng hoặc cột, ví dụ A$1"),
        ("sắp xếp dữ liệu", "xếp các hàng theo thứ tự tăng hoặc giảm"), ("lọc dữ liệu", "chỉ hiện các hàng thỏa mãn điều kiện"), ("biểu đồ cột", "biểu đồ so sánh số liệu giữa các nhóm"),
        ("biểu đồ đường", "biểu đồ thể hiện sự thay đổi theo thời gian"), ("biểu đồ hình tròn", "biểu đồ thể hiện tỉ lệ các phần trong tổng thể"), ("sao chép công thức", "dùng lại công thức cho các ô khác"), ("tiêu đề biểu đồ", "dòng chữ cho biết biểu đồ nói về điều gì")]
SHT8_T = ["Địa chỉ tuyệt đối có dấu $ trước tên cột và số hàng.", "Lọc dữ liệu không xóa các hàng bị ẩn.", "Biểu đồ đường phù hợp với dữ liệu theo thời gian.", "Biểu đồ hình tròn cho thấy tỉ lệ các phần.",
          "Khi sao chép công thức, địa chỉ tương đối thay đổi theo.", "Sắp xếp giúp thấy ngay giá trị lớn nhất hoặc nhỏ nhất."]
SHT8_F = [("Lọc dữ liệu xóa luôn các hàng không thỏa mãn.", "Lọc chỉ tạm ẩn các hàng."), ("Biểu đồ hình tròn hợp với dữ liệu theo thời gian.", "Biểu đồ đường hợp hơn."),
          ("$A$1 thay đổi khi sao chép.", "$A$1 giữ nguyên."), ("Biểu đồ không cần tiêu đề.", "Tiêu đề giúp người đọc hiểu biểu đồ.")]

# --------------------------------------------------------------------------- lớp 9
DIG9 = [("thiết bị thông minh", "thiết bị có bộ xử lí, tự thu thập và xử lí dữ liệu"), ("cảm biến", "thiết bị đo như nhiệt độ, ánh sáng, độ ẩm"), ("bộ điều khiển", "bộ xử lí nhận dữ liệu và ra lệnh"),
        ("thiết bị chấp hành", "thiết bị làm việc theo lệnh như động cơ, đèn"), ("Internet vạn vật (IoT)", "các thiết bị kết nối Internet và trao đổi dữ liệu"), ("nhà thông minh", "ngôi nhà điều khiển thiết bị qua mạng"),
        ("nông nghiệp thông minh", "dùng cảm biến để tưới cây, chăm sóc cây trồng"), ("ngưỡng", "giá trị dùng để ra quyết định, ví dụ độ ẩm dưới 30%"), ("dữ liệu lớn", "lượng dữ liệu rất lớn, đa dạng và tăng nhanh"),
        ("trí tuệ nhân tạo", "khả năng máy tính học từ dữ liệu và ra quyết định")]
DIG9_G = {"cảm biến": ["cảm biến nhiệt độ", "cảm biến ánh sáng", "cảm biến độ ẩm đất", "cảm biến chuyển động", "cảm biến khoảng cách"],
          "thiết bị chấp hành": ["động cơ", "đèn LED", "loa", "máy bơm", "quạt"]}
DIG9_T = ["Cảm biến gửi dữ liệu cho bộ điều khiển xử lí.", "Hệ thống tưới tự động dùng cảm biến độ ẩm đất.", "Thiết bị IoT nên đổi mật khẩu mặc định.", "Động cơ là thiết bị chấp hành.",
          "Máy tính giúp con người trong y tế, giao thông và giáo dục.", "Thiết bị thông minh có bộ xử lí bên trong."]
DIG9_F = [("Cảm biến dùng để quay động cơ.", "Cảm biến dùng để đo, thiết bị chấp hành mới làm việc."), ("Thiết bị IoT luôn an toàn, không cần cài đặt.", "Cần đổi mật khẩu và cập nhật."),
          ("IoT chỉ dùng trong nhà máy.", "IoT dùng cả ở nhà, trường học, nông nghiệp."), ("Thiết bị thông minh không cần dữ liệu.", "Thiết bị thông minh thu thập và xử lí dữ liệu.")]

LAW9 = [("Luật An ninh mạng", "luật năm 2018 về bảo vệ an ninh trên không gian mạng"), ("bảo vệ dữ liệu cá nhân", "quy định bảo vệ thông tin cá nhân của mỗi người"),
        ("quyền tác giả", "quyền của người sáng tạo đối với tác phẩm"), ("truy cập trái phép", "vào hệ thống hay tài khoản của người khác khi không được phép"), ("thông tin cá nhân", "thông tin gắn với một người cụ thể"),
        ("phần mềm nguồn mở", "phần mềm công khai mã nguồn để học và phát triển"), ("giấy phép sử dụng", "điều kiện tác giả cho phép dùng sản phẩm"), ("mã độc tống tiền", "mã độc khóa dữ liệu và đòi tiền chuộc"),
        ("xác thực hai lớp", "đăng nhập bằng mật khẩu và thêm một mã khác"), ("sao lưu dữ liệu", "tạo bản sao để khôi phục khi mất")]
LAW9_T = ["Truy cập trái phép tài khoản người khác là vi phạm pháp luật.", "Thông tin cá nhân được pháp luật bảo vệ.", "Phần mềm nguồn mở được dùng theo giấy phép của nó.", "Sao lưu dữ liệu giúp đối phó mã độc tống tiền.",
          "Xác thực hai lớp làm tài khoản an toàn hơn.", "Đăng tải thông tin sai sự thật trên mạng có thể bị xử phạt."]
LAW9_F = [("Trả tiền chuộc thì chắc chắn lấy lại dữ liệu.", "Không có gì bảo đảm, nên sao lưu trước."), ("Phần mềm nguồn mở được dùng mà không cần tuân theo giấy phép.", "Phải tuân theo giấy phép."),
          ("Biết mật khẩu của bạn thì được vào tài khoản bạn.", "Đó là truy cập trái phép."), ("Ảnh trên mạng đều thuộc phạm vi công cộng.", "Phần lớn ảnh có quyền tác giả.")]

SIM9 = [("mô phỏng", "dùng chương trình bắt chước một hiện tượng hay hệ thống thật"), ("mô hình", "cách biểu diễn hệ thống thật chỉ với những yếu tố quan trọng"), ("giả định", "điều tạm cho là đúng để xây dựng mô hình"),
        ("biến trong mô hình", "đại lượng thay đổi như số lượng cá thể"), ("bước thời gian", "mỗi lần tính trạng thái mới từ trạng thái cũ"), ("ngẫu nhiên", "giá trị không đoán trước được như gieo xúc xắc"),
        ("kiểm chứng", "so sánh kết quả mô phỏng với dữ liệu thật"), ("giá trị ban đầu", "trạng thái của hệ thống trước khi mô phỏng"), ("hạn chế của mô hình", "những điều mô hình không tính đến"), ("đồ thị kết quả", "hình thể hiện giá trị mô phỏng theo thời gian")]
SIM9_T = ["Mô phỏng giúp thử nghiệm những việc nguy hiểm hoặc tốn kém.", "Mô hình nào cũng có hạn chế.", "Nên so sánh kết quả mô phỏng với dữ liệu thật.", "Thay đổi giá trị ban đầu làm kết quả thay đổi.",
          "Dự báo thời tiết dùng mô hình trên máy tính.", "Mô phỏng có yếu tố ngẫu nhiên có thể cho kết quả khác nhau mỗi lần."]
SIM9_F = [("Mô hình giống hệt thế giới thật.", "Mô hình chỉ giữ những yếu tố quan trọng."), ("Kết quả mô phỏng luôn đúng.", "Cần kiểm chứng với dữ liệu thật."),
          ("Giá trị ban đầu không ảnh hưởng kết quả.", "Giá trị ban đầu ảnh hưởng đến kết quả."), ("Mô phỏng chỉ dùng trong môn Toán.", "Mô phỏng dùng trong nhiều lĩnh vực.")]

# --------------------------------------------------------------------------- lớp 10
PY1 = [("biến", "tên dùng để lưu giá trị trong chương trình"), ("print()", "lệnh đưa dữ liệu ra màn hình"), ("input()", "lệnh nhập dữ liệu từ bàn phím, trả về xâu"), ("int()", "lệnh chuyển dữ liệu thành số nguyên"),
       ("float()", "lệnh chuyển dữ liệu thành số thực"), ("str", "kiểu dữ liệu xâu kí tự"), ("int", "kiểu dữ liệu số nguyên"), ("float", "kiểu dữ liệu số thực"), ("bool", "kiểu dữ liệu chỉ có True hoặc False"),
       ("//", "phép chia lấy phần nguyên"), ("%", "phép chia lấy phần dư"), ("**", "phép lũy thừa")]
PY1_T = ["Trong Python, '42' là một xâu.", "input() luôn trả về xâu.", "7 // 2 bằng 3.", "7 % 2 bằng 1.", "2 ** 3 bằng 8.", "Tên biến nên có ý nghĩa."]
PY1_F = [("7 / 2 bằng 3.", "7 / 2 bằng 3.5."), ("input() trả về số nguyên.", "input() trả về xâu, cần int() để chuyển."),
         ("Tên biến có thể bắt đầu bằng chữ số.", "Tên biến không được bắt đầu bằng chữ số."), ("Dấu = dùng để so sánh bằng.", "= là phép gán, == là so sánh bằng.")]
PY1_G = {"tên biến hợp lệ": ["diem", "tong_tien", "ten2", "_dem", "tuoi_hs"], "tên biến không hợp lệ": ["2ten", "diem tb", "class", "tong-tien", "if"]}

PY2 = [("if", "lệnh thực hiện khi điều kiện đúng"), ("else", "nhánh thực hiện khi các điều kiện đều sai"), ("elif", "nhánh kiểm tra điều kiện tiếp theo"), ("for", "lệnh lặp với số lần biết trước"),
       ("while", "lệnh lặp khi điều kiện còn đúng"), ("range(5)", "dãy 0, 1, 2, 3, 4"), ("and", "phép toán đúng khi cả hai điều kiện đúng"), ("or", "phép toán đúng khi ít nhất một điều kiện đúng"),
       ("not", "phép toán phủ định"), ("thụt lề", "khoảng trống đầu dòng cho biết lệnh thuộc khối nào"), ("break", "lệnh thoát khỏi vòng lặp ngay"), ("==", "phép so sánh bằng")]
PY2_T = ["Python dùng thụt lề để xác định khối lệnh.", "Dòng if phải kết thúc bằng dấu hai chấm.", "range(1, 4) cho các số 1, 2, 3.", "while lặp khi điều kiện còn đúng.",
         "not True cho False.", "Khi một điều kiện đúng, các nhánh elif sau không được kiểm tra."]
PY2_F = [("range(5) cho các số 1 đến 5.", "range(5) cho 0 đến 4."), ("or đúng khi cả hai điều kiện đều đúng.", "or đúng khi ít nhất một điều kiện đúng."),
         ("Python chạy cả if, elif và else cùng lúc.", "Chỉ chạy nhánh đúng đầu tiên."), ("Thụt lề không ảnh hưởng đến chương trình.", "Thụt lề xác định khối lệnh.")]

PY3 = [("danh sách (list)", "kiểu dữ liệu chứa nhiều giá trị theo thứ tự"), ("chỉ số", "số thứ tự của phần tử, bắt đầu từ 0"), ("len()", "hàm cho số phần tử hoặc số kí tự"), ("append()", "lệnh thêm phần tử vào cuối danh sách"),
       ("xâu kí tự", "dãy các kí tự đặt trong dấu nháy"), ("hàm", "đoạn chương trình có tên, gọi lại được nhiều lần"), ("def", "từ khóa dùng để định nghĩa hàm"), ("tham số", "biến nhận giá trị truyền vào hàm"),
       ("return", "lệnh trả giá trị về từ hàm"), ("từ điển (dict)", "kiểu dữ liệu lưu các cặp khóa và giá trị"), ("lát cắt", "cách lấy một đoạn như t[1:4]")]
PY3_T = ["Chỉ số của danh sách bắt đầu từ 0.", "t[-1] là phần tử cuối của danh sách.", "Hàm giúp không phải viết lại các lệnh giống nhau.", "return trả giá trị về nơi gọi hàm.",
         "len('python') bằng 6.", "Từ điển truy cập giá trị bằng khóa."]
PY3_F = [("Chỉ số đầu tiên của danh sách là 1.", "Chỉ số đầu tiên là 0."), ("print và return giống nhau.", "print in ra, return trả giá trị về."),
         ("Hàm chỉ được gọi một lần.", "Hàm gọi được nhiều lần."), ("t[1:4] gồm cả phần tử có chỉ số 4.", "Không gồm chỉ số 4.")]

BUG = [("lỗi cú pháp", "viết sai quy tắc của ngôn ngữ, ví dụ thiếu dấu :", "k"), ("lỗi khi chạy", "lỗi làm chương trình dừng giữa chừng khi chạy", "k"), ("lỗi logic", "chương trình chạy được nhưng cho kết quả sai", "k"),
       ("gỡ lỗi", "tìm và sửa lỗi trong chương trình", "k"), ("bộ dữ liệu kiểm thử", "dữ liệu dùng để kiểm tra chương trình", "k"), ("giá trị biên", "dữ liệu nằm ở ranh giới điều kiện, ví dụ đúng 5 điểm", "k"),
       ("chạy tay", "thực hiện chương trình từng dòng và ghi giá trị biến", "k"),
       ("IndexError", "dùng chỉ số không có trong danh sách", "e"), ("TypeError", "dùng sai kiểu dữ liệu, ví dụ cộng xâu với số", "e"), ("SyntaxError", "viết sai cú pháp, ví dụ thiếu ngoặc đóng", "e"),
       ("NameError", "dùng tên biến chưa được tạo", "e"), ("ZeroDivisionError", "chia cho 0", "e")]
BUG_T = ["Thiếu dấu : cuối dòng if là lỗi cú pháp.", "Chương trình chạy được vẫn có thể có lỗi logic.", "Nên kiểm thử với giá trị biên.", "Chạy tay giúp tìm lỗi logic.",
         "Dùng = thay cho == trong điều kiện là lỗi.", "Dòng không thụt lề sẽ nằm ngoài vòng lặp."]
BUG_F = [("Chương trình chạy được là đúng hoàn toàn.", "Có thể vẫn còn lỗi logic."), ("Chỉ cần kiểm thử với một bộ dữ liệu.", "Cần thử nhiều trường hợp kể cả giá trị biên."),
         ("Lỗi cú pháp vẫn cho chương trình chạy.", "Lỗi cú pháp làm chương trình không chạy được."), ("Thụt lề không quan trọng trong Python.", "Thụt lề xác định khối lệnh.")]

BIN10 = [("hệ nhị phân", "hệ đếm chỉ dùng hai chữ số 0 và 1"), ("hệ thập phân", "hệ đếm dùng mười chữ số 0 đến 9"), ("hệ hexa", "hệ đếm cơ số 16 dùng 0–9 và A–F"), ("ASCII", "bảng mã kí tự tiếng Anh, chữ số và kí hiệu"),
         ("Unicode", "bảng mã chung cho chữ viết của mọi ngôn ngữ, kể cả tiếng Việt"), ("phép toán AND", "cho 1 khi cả hai đầu vào là 1"), ("phép toán OR", "cho 1 khi ít nhất một đầu vào là 1"),
         ("phép toán XOR", "cho 1 khi hai đầu vào khác nhau"), ("phép toán NOT", "đổi 0 thành 1 và 1 thành 0"), ("điểm ảnh", "điểm nhỏ nhất của ảnh số"), ("độ phân giải", "số điểm ảnh theo chiều ngang và chiều dọc")]
BIN10_T = ["Số nhị phân 101 bằng 5 trong hệ thập phân.", "8 bit biểu diễn được 256 giá trị.", "Chữ tiếng Việt có dấu được mã hóa bằng Unicode.", "1 AND 0 bằng 0.", "1 XOR 1 bằng 0.", "Ảnh màu trên màn hình được tạo từ ba màu đỏ, lục, lam."]
BIN10_F = [("Hệ nhị phân có chữ số 2.", "Chỉ có 0 và 1."), ("1 OR 0 bằng 0.", "1 OR 0 bằng 1."), ("Hệ hexa chỉ dùng chữ số 0 đến 9.", "Dùng 0–9 và A–F."), ("Độ phân giải cao thì ít điểm ảnh hơn.", "Độ phân giải cao thì nhiều điểm ảnh hơn.")]

NET10 = [("địa chỉ IP", "dãy số xác định một thiết bị trên mạng"), ("IPv4", "địa chỉ IP dài 32 bit, gồm 4 số từ 0 đến 255"), ("IPv6", "địa chỉ IP thế hệ mới dài 128 bit"), ("DNS", "hệ thống đổi tên miền thành địa chỉ IP"),
         ("tên miền", "tên dễ nhớ của website như example.vn"), ("giao thức", "quy tắc truyền dữ liệu giữa các thiết bị"), ("HTTP", "giao thức truyền trang web"), ("HTTPS", "giao thức truyền trang web có mã hóa"),
         ("gói tin", "phần nhỏ của dữ liệu được chia ra để gửi qua mạng"), ("LAN", "mạng cục bộ trong phạm vi nhỏ"), ("WAN", "mạng diện rộng"), ("máy chủ", "máy tính cung cấp dịch vụ cho máy khác")]
NET10_T = ["DNS đổi tên miền thành địa chỉ IP.", "IPv4 dài 32 bit.", "HTTPS mã hóa dữ liệu giữa trình duyệt và website.", "Dữ liệu được chia thành gói tin để gửi qua mạng.",
           "Hai thiết bị trong cùng một mạng không được trùng địa chỉ IP.", "IPv6 có nhiều địa chỉ hơn IPv4."]
NET10_F = [("Mỗi số trong IPv4 có thể đến 999.", "Mỗi số từ 0 đến 255."), ("IPv4 dài 128 bit.", "IPv4 dài 32 bit, IPv6 dài 128 bit."),
           ("HTTP an toàn hơn HTTPS.", "HTTPS có mã hóa nên an toàn hơn."), ("LAN phủ khắp cả nước.", "LAN là mạng cục bộ phạm vi nhỏ.")]

WEB10 = [("HTML", "ngôn ngữ đánh dấu dùng để tạo trang web"), ("thẻ", "kí hiệu trong cặp &lt; &gt; để đánh dấu nội dung"), ("thẻ mở và thẻ đóng", "cặp thẻ bao quanh nội dung, thẻ đóng có dấu /"),
         ("thuộc tính", "thông tin thêm cho thẻ như href, src"), ("href", "thuộc tính chỉ địa chỉ liên kết của thẻ a"), ("src", "thuộc tính chỉ nguồn ảnh của thẻ img"),
         ("CSS", "ngôn ngữ định dạng màu sắc, phông chữ, bố cục trang web"), ("trình duyệt", "phần mềm hiển thị trang web"), ("website", "tập hợp các trang web liên kết"), ("tệp HTML", "tệp chứa mã nguồn trang web, có phần mở rộng html")]
WEB10_T = ["Hầu hết thẻ HTML có thẻ mở và thẻ đóng.", "Thẻ đóng có dấu / trước tên thẻ.", "Thuộc tính href cho biết liên kết đến đâu.", "CSS dùng để định dạng trang web.",
           "Trình duyệt đọc mã HTML và hiển thị trang web.", "Thẻ img dùng thuộc tính src để chỉ nguồn ảnh."]
WEB10_F = [("HTML là ngôn ngữ lập trình để tính toán.", "HTML là ngôn ngữ đánh dấu."), ("CSS dùng để tạo nội dung chữ.", "CSS dùng để định dạng."),
           ("Thẻ đóng không có dấu /.", "Thẻ đóng có dấu /."), ("Thuộc tính src dùng cho thẻ liên kết a.", "href dùng cho thẻ a, src dùng cho thẻ img.")]


def UNITS(grade):
    if grade == "lop-6":
        return [
            U("A", "thong-tin-va-du-lieu", "Thông tin, dữ liệu và biểu diễn bằng bit", "Thông tin và dữ liệu",
              "Phân biệt thông tin và dữ liệu; biết thông tin được biểu diễn bằng dãy bit; biết các đơn vị đo dung lượng thông tin.",
              "thông tin, dữ liệu, vật mang tin, bit, byte và đơn vị đo",
              "Máy tính biểu diễn mọi thông tin bằng dãy bit 0 và 1.", "1 byte = 8 bit; 1 KB ≈ 1000 byte; 1 MB ≈ 1000 KB; 1 GB ≈ 1000 MB.",
              ["Xác định đâu là dữ liệu được ghi lại, đâu là hiểu biết rút ra từ đó.", "Đổi đơn vị: nhân hoặc chia cho 8 giữa bit và byte, cho 1000 giữa các bậc."],
              [("Một tệp 4 MB có khoảng bao nhiêu KB?", ["1 MB ≈ 1000 KB.", "4 × 1000."], "Khoảng 4000 KB.")],
              [("Cho rằng 1 byte = 10 bit.", "1 byte = 8 bit."), ("Nhầm thông tin với vật mang tin.", "Vật mang tin là phương tiện như sách, USB.")],
              [("Bit là gì?", "Bit là đơn vị nhỏ nhất để lưu thông tin, chỉ nhận một trong hai giá trị 0 hoặc 1."),
               ("Vì sao máy tính dùng hệ nhị phân?", "Vì mạch điện có hai trạng thái có điện và không có điện, dễ biểu diễn bằng 1 và 0.")],
              (lambda K: K.P(DATA6, FQ, BQ), lambda K: K.G(DATA6_G), lambda K: K.F(D.unidades)),
              ((DATA6_T, DATA6_F, "thông tin và dữ liệu"), (DATA6_T, DATA6_F, "bit và byte")),
              lambda K: [(K.F(D.bases), 10), (K.F(D.texto), 10)],
              ["Khái niệm", "Vật mang tin và đơn vị đo", "Đổi đơn vị", "Số nhị phân và mã kí tự"]),
            U("B", "mang-may-tinh-va-internet", "Mạng máy tính và Internet", "Mạng máy tính và Internet",
              "Nêu được mạng máy tính là gì, các thành phần chính; phân biệt mạng có dây, không dây; biết Internet và lợi ích của Internet.",
              "mạng có dây, không dây, thiết bị mạng và Internet",
              "Mạng máy tính giúp chia sẻ dữ liệu và thiết bị.", "Internet kết nối các mạng trên toàn thế giới; dữ liệu được chia thành gói tin để truyền đi.",
              ["Phân loại thiết bị theo chức năng: kết nối, truyền dẫn hay dịch vụ.", "Thời gian truyền = dung lượng tính bằng bit : tốc độ (1 MB = 8 Mb)."],
              [("Truyền tệp 10 MB qua đường truyền 20 Mbps mất bao lâu?", ["10 MB = 80 Mb.", "80 : 20 = 4."], "4 giây.")],
              [("Nhầm Internet với World Wide Web.", "Web chỉ là một dịch vụ trên Internet."), ("Quên nhân 8 khi đổi MB sang Mb.", "1 byte = 8 bit.")],
              [("Bộ định tuyến làm gì?", "Bộ định tuyến chuyển dữ liệu giữa các mạng, ví dụ giữa mạng trong nhà và Internet."),
               ("Vì sao dữ liệu được chia thành gói tin?", "Để nhiều người cùng dùng mạng, và nếu một gói bị mất chỉ cần gửi lại gói đó.")],
              (lambda K: K.P(NET6, FQ, BQ), lambda K: K.G(NET6_G), lambda K: K.F(D.speed)),
              ((NET6_T, NET6_F, "mạng máy tính"), (NET6_T, NET6_F, "Internet")),
              lambda K: [(K.F(D.packet), 10), (K.G(WEB4_G), 10)],
              ["Khái niệm mạng", "Thiết bị hay dịch vụ", "Thời gian truyền dữ liệu", "Gói tin và từ khóa"]),
            U("C", "web-may-tim-kiem-va-thu-dien-tu", "World Wide Web, máy tìm kiếm và thư điện tử", "Web và thư điện tử",
              "Sử dụng trình duyệt để xem trang web, dùng máy tìm kiếm với từ khóa phù hợp; biết sử dụng thư điện tử an toàn.",
              "website, trang chủ, siêu liên kết, máy tìm kiếm và thư điện tử",
              "Chọn từ khóa cụ thể để tìm thông tin nhanh và đúng.", "Thư điện tử có địa chỉ dạng ten@ten_mien; không mở tệp đính kèm từ người lạ.",
              ["Nghĩ xem cần tìm gì rồi chọn từ khóa quan trọng.", "Kiểm tra địa chỉ người gửi trước khi mở thư hay tệp đính kèm."],
              [("Địa chỉ thư nào viết đúng: an.nguyen@example.vn hay an.nguyen.example.vn?", ["Địa chỉ thư cần kí hiệu @.", "Phần sau @ là tên miền."], "an.nguyen@example.vn")],
              [("Mở tệp đính kèm lạ.", "Kiểm tra người gửi."), ("Dùng từ khóa quá chung.", "Thêm từ cụ thể.")],
              [("Website và trang web khác nhau thế nào?", "Trang web là một trang, còn website là tập hợp nhiều trang web có chung địa chỉ."),
               ("Thư rác là gì?", "Thư rác là thư quảng cáo hoặc lừa đảo gửi hàng loạt mà người nhận không mong muốn.")],
              (lambda K: K.P(WEB4, FQ, BQ), lambda K: K.G(WEB4_G), lambda K: K.P(NET6, FQ, BQ)),
              ((WEB4_T, WEB4_F, "tìm kiếm thông tin"), (NET6_T, NET6_F, "thư điện tử và web")),
              lambda K: [(K.G(NET6_G, pos="Ví dụ nào là {g}?", neg="Ví dụ nào không phải là {g}?"), 10), (K.G(EVA5_G), 10)],
              ["Tìm kiếm trên web", "Chọn từ khóa", "Mạng và dịch vụ", "Ôn tập"]),
            U("D", "an-toan-thong-tin-tren-internet", "An toàn thông tin trên Internet", "An toàn thông tin",
              "Nhận biết một số tác hại và nguy cơ khi dùng Internet; biết bảo vệ thông tin cá nhân, mật khẩu và nhờ giúp đỡ khi cần.",
              "mật khẩu mạnh, lừa đảo, phần mềm độc hại và bắt nạt trên mạng",
              "Dùng mật khẩu mạnh, không chia sẻ thông tin cá nhân.", "Mật khẩu dài hơn thì số khả năng tăng gấp nhiều lần; cẩn thận với đường liên kết lạ.",
              ["Mật khẩu tốt: dài, có chữ hoa, chữ thường, chữ số, kí hiệu.", "Số mật khẩu có thể = số kí tự được chọn mũ độ dài."],
              [("Mã PIN 4 chữ số có bao nhiêu khả năng?", ["Mỗi chữ số có 10 khả năng.", "10 × 10 × 10 × 10."], "10000 khả năng.")],
              [("Dùng ngày sinh làm mật khẩu.", "Dùng mật khẩu khó đoán."), ("Nhập mật khẩu theo đường liên kết trong tin nhắn.", "Tự vào trang chính thức.")],
              [("Lừa đảo giả mạo là gì?", "Là lừa người dùng nhập mật khẩu hay thông tin qua thư, tin nhắn hoặc trang web giả."),
               ("Xác thực hai lớp giúp gì?", "Dù người khác biết mật khẩu, họ vẫn không vào được nếu không có mã thứ hai gửi về điện thoại.")],
              (lambda K: K.P(NET5, FQ, BQ), lambda K: K.G(SAFE3_G), lambda K: K.F(D.password)),
              ((NET5_T, NET5_F, "an toàn trên mạng"), (SAFE3_T, SAFE3_F, "thông tin cá nhân")),
              lambda K: [(K.G(NET5_G), 10), (K.P(SAFE3, FQ, BQ), 10)],
              ["Khái niệm", "An toàn hay không an toàn", "Đếm số mật khẩu", "Ứng xử và ôn tập"]),
            U("F", "thuat-toan-va-cau-truc-dieu-khien", "Thuật toán và các cấu trúc điều khiển", "Thuật toán",
              "Mô tả thuật toán đơn giản bằng ngôn ngữ tự nhiên hoặc sơ đồ khối; nhận biết cấu trúc tuần tự, rẽ nhánh và lặp.",
              "thuật toán, đầu vào, đầu ra, sơ đồ khối và ba cấu trúc điều khiển",
              "Thuật toán có ba cấu trúc: tuần tự, rẽ nhánh, lặp.", "Sơ đồ khối: elip bắt đầu/kết thúc, hình bình hành nhập/xuất, chữ nhật xử lí, hình thoi điều kiện.",
              ["Xác định đầu vào và đầu ra trước.", "Chạy thử sơ đồ khối với dữ liệu cụ thể để kiểm tra."],
              [("Thuật toán nhập n = 4 rồi cộng từ 1 đến n. Kết quả là bao nhiêu?", ["1 + 2 + 3 + 4.", "Lặp đến khi i > 4."], "10.")],
              [("Dùng hình thoi để xuất kết quả.", "Dùng hình bình hành."), ("Lặp không có điều kiện dừng.", "Xác định rõ điều kiện dừng.")],
              [("Thuật toán là gì?", "Thuật toán là dãy các thao tác cần làm theo thứ tự để giải quyết một vấn đề."),
               ("Cấu trúc rẽ nhánh dùng khi nào?", "Khi cần chọn việc làm tùy theo điều kiện đúng hay sai.")],
              (lambda K: K.P(ALG6, FQ, BQ), lambda K: K.G(ALG6_G), lambda K: K.F(D.flow)),
              ((ALG6_T, ALG6_F, "thuật toán"), (ALG6_T, ALG6_F, "sơ đồ khối")),
              lambda K: [(K.F(D.seq_order), 10), (K.F(D.robot), 10)],
              ["Khái niệm và sơ đồ khối", "Ba cấu trúc điều khiển", "Chạy thử sơ đồ khối", "Thứ tự các bước và rô-bốt"]),
        ]
    if grade == "lop-7":
        return [
            U("A", "thiet-bi-he-dieu-hanh-va-tep", "Thiết bị vào ra, hệ điều hành và quản lí tệp", "Hệ điều hành và tệp",
              "Nhận biết thiết bị vào, ra, bộ nhớ; nêu được chức năng của hệ điều hành; biết tổ chức, đặt tên và sao lưu tệp.",
              "thiết bị vào ra, bộ nhớ, hệ điều hành, tệp, thư mục và phần mở rộng",
              "Hệ điều hành quản lí phần cứng và phần mềm.", "Bộ nhớ trong mất dữ liệu khi tắt máy, bộ nhớ ngoài lưu lâu dài; phần mở rộng cho biết loại tệp.",
              ["Phân loại thiết bị theo việc đưa dữ liệu vào, đưa kết quả ra hay lưu trữ.", "Đọc phần mở rộng sau dấu chấm để biết loại tệp."],
              [("Tệp baitap.docx là loại tệp gì?", ["Phần mở rộng là docx.", ".docx là tệp văn bản."], "Tệp văn bản.")],
              [("Tắt máy bằng cách rút điện.", "Tắt máy đúng cách."), ("Không sao lưu dữ liệu.", "Sao lưu định kì.")],
              [("Hệ điều hành làm gì?", "Hệ điều hành quản lí thiết bị, tệp và các phần mềm, tạo môi trường để người dùng làm việc."),
               ("Bộ nhớ trong và bộ nhớ ngoài khác nhau thế nào?", "Bộ nhớ trong nhanh nhưng mất dữ liệu khi tắt máy, bộ nhớ ngoài lưu lâu dài.")],
              (lambda K: K.P(OS7, FQ, BQ), lambda K: K.G(OS7_G), lambda K: K.G(HS4_G)),
              ((OS7_T, OS7_F, "hệ điều hành và tệp"), (HS4_T, HS4_F, "phần cứng và phần mềm")),
              lambda K: [(K.P(HS4, FQ, BQ), 10), (K.F(D.unidades), 10)],
              ["Khái niệm", "Thiết bị vào, ra và lưu trữ", "Phần cứng hay phần mềm", "Phần mềm và dung lượng"]),
            U("D", "mang-xa-hoi-va-van-hoa-giao-tiep", "Mạng xã hội và văn hóa giao tiếp trên mạng", "Mạng xã hội",
              "Nêu được lợi ích và tác hại của mạng xã hội; giao tiếp có văn hóa; nhận biết và tránh thông tin sai lệch, nội dung độc hại.",
              "mạng xã hội, quyền riêng tư, thông tin sai lệch và văn hóa giao tiếp",
              "Dùng mạng xã hội có trách nhiệm và có văn hóa.", "Cài đặt quyền riêng tư, kiểm chứng trước khi chia sẻ, dùng lời lẽ tôn trọng và cân đối thời gian.",
              ["Trước khi đăng hay chia sẻ: thông tin có đúng không, có làm tổn thương ai không.", "Gặp nội dung xấu: không tương tác, báo cáo và nói với người lớn."],
              [("Thấy tin gây hoang mang chưa rõ nguồn, em làm gì?", ["Kiểm tra ở trang tin chính thống.", "Không chia sẻ khi chưa rõ."], "Không chia sẻ, kiểm chứng trước.")],
              [("Kết bạn với người lạ.", "Chỉ kết bạn người quen."), ("Chia sẻ tin chưa kiểm chứng.", "Kiểm chứng trước.")],
              [("Mạng xã hội có lợi ích gì?", "Giúp kết nối bạn bè, học hỏi, chia sẻ thông tin hữu ích nếu dùng đúng cách."),
               ("Làm sao tránh nghiện mạng xã hội?", "Đặt giới hạn thời gian, tắt thông báo không cần thiết và dành thời gian cho các hoạt động khác.")],
              (lambda K: K.P(SOC7, FQ, BQ), lambda K: K.G(NET5_G), lambda K: K.G(EVA5_G)),
              ((SOC7_T, SOC7_F, "mạng xã hội"), (EVA5_T, EVA5_F, "thông tin trên mạng")),
              lambda K: [(K.P(EVA5, FQ, BQ), 10), (K.G(CR4_G), 10)],
              ["Khái niệm", "Ứng xử tốt hay chưa tốt", "Sự thật hay ý kiến", "Độ tin cậy và bản quyền"]),
            U("E", "bang-tinh-dien-tu", "Bảng tính điện tử: công thức và hàm", "Bảng tính điện tử",
              "Nhập dữ liệu, dùng công thức và các hàm SUM, AVERAGE, MAX, MIN để tính toán; trình bày bảng tính.",
              "ô tính, công thức, khối ô và các hàm SUM, AVERAGE, MAX, MIN",
              "Công thức bắt đầu bằng dấu =, kết quả tự cập nhật.", "SUM tính tổng, AVERAGE tính trung bình, MAX lớn nhất, MIN nhỏ nhất; A1:A4 là khối ô từ A1 đến A4.",
              ["Xác định đúng khối ô cần tính.", "Chọn hàm phù hợp với yêu cầu rồi tính từ các giá trị trong khối."],
              [("A1 đến A4 có 5, 8, 2, 10. =SUM(A1:A4) cho kết quả bao nhiêu?", ["SUM tính tổng.", "5 + 8 + 2 + 10."], "25.")],
              [("Quên dấu = đầu công thức.", "Công thức bắt đầu bằng =."), ("Dùng SUM để tính trung bình.", "Dùng AVERAGE.")],
              [("Vì sao nên dùng địa chỉ ô trong công thức?", "Vì khi sửa dữ liệu trong ô, kết quả tự tính lại, không phải sửa công thức."),
               ("Khối ô là gì?", "Khối ô là nhóm ô liền nhau, viết bằng ô đầu và ô cuối, ví dụ B2:B10.")],
              (lambda K: K.P(SHT, FQ, BQ), lambda K: K.F(D.sheet), lambda K: K.G(SHT_G)),
              ((SHT_T, SHT_F, "bảng tính"), (SHT_T, SHT_F, "công thức và hàm")),
              lambda K: [(K.F(D.chart), 10), (K.F(D.stats), 10)],
              ["Khái niệm", "Công thức và hàm", "Chọn phần mềm", "Đọc bảng và thống kê"]),
            U("F", "tim-kiem-tuan-tu-va-nhi-phan", "Thuật toán tìm kiếm tuần tự và tìm kiếm nhị phân", "Thuật toán tìm kiếm",
              "Mô tả và thực hiện được thuật toán tìm kiếm tuần tự và tìm kiếm nhị phân; so sánh số lần so sánh của hai thuật toán.",
              "tìm kiếm tuần tự, tìm kiếm nhị phân, phần tử giữa và số lần so sánh",
              "Tìm kiếm nhị phân nhanh nhưng cần danh sách đã sắp xếp.", "Tìm kiếm tuần tự so sánh từng phần tử; tìm kiếm nhị phân mỗi lần loại bỏ một nửa danh sách.",
              ["Tìm kiếm tuần tự: so sánh lần lượt từ đầu đến khi gặp.", "Tìm kiếm nhị phân: so sánh với phần tử giữa, bỏ nửa không chứa giá trị cần tìm."],
              [("Tìm kiếm nhị phân trong danh sách 1000 phần tử đã sắp xếp cần tối đa bao nhiêu lần so sánh?", ["Mỗi lần còn một nửa.", "2¹⁰ = 1024 nên khoảng 10 lần."], "10 lần.")],
              [("Dùng tìm kiếm nhị phân với danh sách chưa sắp xếp.", "Sắp xếp trước."), ("Đếm sai vị trí do bắt đầu từ 0.", "Đếm số lần so sánh từ 1.")],
              [("Vì sao tìm kiếm nhị phân nhanh?", "Vì mỗi lần so sánh loại bỏ được một nửa số phần tử còn lại."),
               ("Khi nào nên dùng tìm kiếm tuần tự?", "Khi danh sách ngắn hoặc chưa được sắp xếp.")],
              (lambda K: K.P(SRCH, FQ, BQ), lambda K: K.F(D.search), lambda K: K.G(ALG6_G)),
              ((SRCH_T, SRCH_F, "tìm kiếm"), (ALG6_T, ALG6_F, "thuật toán")),
              lambda K: [(K.F(D.flow), 10), (K.F(D.seq_order), 10)],
              ["Khái niệm", "Tìm kiếm tuần tự và nhị phân", "Cấu trúc điều khiển", "Sơ đồ khối và thứ tự"]),
            U("F", "thuat-toan-sap-xep", "Thuật toán sắp xếp nổi bọt, chọn và chèn", "Thuật toán sắp xếp",
              "Mô tả và thực hiện được các thuật toán sắp xếp nổi bọt, sắp xếp chọn; giải thích được ý nghĩa của việc chia bài toán thành bài toán nhỏ hơn.",
              "sắp xếp nổi bọt, sắp xếp chọn, sắp xếp chèn và đổi chỗ",
              "Mỗi thuật toán sắp xếp có cách làm riêng.", "Nổi bọt: so sánh hai phần tử cạnh nhau. Chọn: đưa phần tử nhỏ nhất lên đầu. Chèn: chèn từng phần tử vào đúng chỗ.",
              ["Làm từng vòng và ghi lại danh sách sau mỗi vòng.", "Đếm số lần đổi chỗ để so sánh các thuật toán."],
              [("Sắp xếp nổi bọt tăng dần [5, 2, 4]. Sau vòng đầu danh sách là gì?", ["5 > 2 đổi chỗ: [2, 5, 4].", "5 > 4 đổi chỗ: [2, 4, 5]."], "[2, 4, 5]")],
              [("Nhầm sắp xếp chọn với nổi bọt.", "Chọn tìm phần tử nhỏ nhất, nổi bọt so sánh phần tử cạnh nhau."), ("Quên đổi chỗ.", "Ghi lại danh sách sau mỗi bước.")],
              [("Vì sao cần sắp xếp dữ liệu?", "Để tìm kiếm nhanh hơn và dễ nhận ra giá trị lớn nhất, nhỏ nhất."),
               ("Thuật toán sắp xếp nào tốt nhất?", "Tùy dữ liệu; sắp xếp chèn tốt khi danh sách gần như đã sắp xếp.")],
              (lambda K: K.P(SRCH, FQ, BQ), lambda K: K.F(D.bubble), lambda K: K.F(D.selection)),
              ((SRCH_T, SRCH_F, "sắp xếp"), (SRCH_T, SRCH_F, "các thuật toán sắp xếp và tìm kiếm")),
              lambda K: [(K.F(D.insertion), 12), (K.F(D.search), 8)],
              ["Khái niệm", "Sắp xếp nổi bọt", "Sắp xếp chọn", "Sắp xếp chèn và tìm kiếm"]),
        ]
    if grade == "lop-8":
        return [
            U("A", "lich-su-may-tinh-va-cong-nghe-so", "Lịch sử máy tính và ảnh hưởng của công nghệ số", "Lịch sử máy tính",
              "Trình bày sơ lược lịch sử phát triển máy tính; nêu ảnh hưởng của công nghệ số đến đời sống và các nghề nghiệp.",
              "máy tính cơ học, đèn điện tử, bóng bán dẫn, mạch tích hợp và bộ vi xử lí",
              "Máy tính ngày càng nhỏ, nhanh và mạnh hơn.", "Từ máy cơ học, đèn điện tử, bóng bán dẫn, mạch tích hợp đến bộ vi xử lí, máy tính đã thay đổi cuộc sống.",
              ["Sắp xếp các phát minh theo thứ tự thời gian.", "Liên hệ mỗi công nghệ với ảnh hưởng của nó đến đời sống."],
              [("Linh kiện nào thay thế đèn điện tử, làm máy tính nhỏ hơn?", ["Đèn điện tử to và tốn điện.", "Linh kiện nhỏ hơn ra đời sau."], "Bóng bán dẫn.")],
              [("Đảo thứ tự các thế hệ máy tính.", "Đèn điện tử → bóng bán dẫn → mạch tích hợp → vi xử lí."), ("Nghĩ máy tính chỉ là máy để bàn.", "Điện thoại thông minh cũng là máy tính.")],
              [("ENIAC là gì?", "ENIAC là một trong những máy tính điện tử đầu tiên, dùng hàng nghìn đèn điện tử và nặng hàng chục tấn."),
               ("Công nghệ số tạo ra nghề nào?", "Ví dụ lập trình viên, chuyên gia an ninh mạng, nhà phân tích dữ liệu, thiết kế đồ họa.")],
              (lambda K: K.P(HIST8, FQ, BQ), lambda K: K.G(OS7_G), lambda K: K.P(OS7, FQ, BQ)),
              ((HIST8_T, HIST8_F, "lịch sử máy tính"), (HIST8_T, HIST8_F, "công nghệ số")),
              lambda K: [(K.G(DIG9_G), 10), (K.G(HS4_G), 10)],
              ["Các mốc phát triển", "Thiết bị vào, ra và lưu trữ", "Máy tính ngày nay", "Ôn tập"]),
            U("D", "dao-duc-va-phap-luat-trong-moi-truong-so", "Đạo đức và pháp luật trong môi trường số", "Đạo đức trong môi trường số",
              "Nhận biết hành vi vi phạm đạo đức, pháp luật khi sử dụng công nghệ số như vi phạm bản quyền, lan truyền tin giả; biết sử dụng sản phẩm số đúng cách.",
              "bản quyền, đạo văn, tin giả, thông tin cá nhân và giấy phép",
              "Dùng sản phẩm số đúng pháp luật và tôn trọng tác giả.", "Trích dẫn nguồn, dùng phần mềm hợp pháp, không lan truyền tin giả và bảo vệ thông tin cá nhân.",
              ["Hỏi: sản phẩm này của ai, mình có được phép dùng không.", "Trước khi chia sẻ: thông tin có thật không, có gây hại cho ai không."],
              [("Em chép nguyên bài trên mạng nộp làm bài của mình. Đó là hành vi gì?", ["Lấy bài người khác làm của mình.", "Không trích dẫn nguồn."], "Đạo văn.")],
              [("Nghĩ chia sẻ tin giả không có lỗi.", "Có thể vi phạm pháp luật."), ("Dùng phần mềm bẻ khóa.", "Dùng phần mềm hợp pháp.")],
              [("Giấy phép Creative Commons là gì?", "Là giấy phép tác giả cho phép người khác dùng tác phẩm theo điều kiện như ghi tên tác giả, không dùng thương mại."),
               ("Lan truyền tin giả có bị xử lí không?", "Có. Đăng tải, chia sẻ thông tin sai sự thật trên mạng có thể bị xử phạt theo quy định của pháp luật.")],
              (lambda K: K.P(ETH8, FQ, BQ), lambda K: K.G(ETH8_G), lambda K: K.G(CR4_G)),
              ((ETH8_T, ETH8_F, "đạo đức trong môi trường số"), (CR4_T, CR4_F, "bản quyền")),
              lambda K: [(K.P(CR4, FQ, BQ), 10), (K.G(EVA5_G), 10)],
              ["Khái niệm", "Vi phạm hay đúng", "Bản quyền", "Ôn tập"]),
            U("E", "bang-tinh-dia-chi-sap-xep-va-bieu-do", "Bảng tính: địa chỉ ô, sắp xếp, lọc và biểu đồ", "Địa chỉ ô và biểu đồ",
              "Sử dụng địa chỉ tương đối, tuyệt đối khi sao chép công thức; sắp xếp, lọc dữ liệu; tạo biểu đồ phù hợp.",
              "địa chỉ tương đối, tuyệt đối, sắp xếp, lọc và các loại biểu đồ",
              "Địa chỉ tuyệt đối có dấu $ và giữ nguyên khi sao chép.", "Chọn biểu đồ cột để so sánh, biểu đồ đường cho dữ liệu theo thời gian, biểu đồ tròn cho tỉ lệ.",
              ["Khi sao chép công thức, địa chỉ tương đối dịch theo, phần có $ giữ nguyên.", "Chọn loại biểu đồ theo mục đích trình bày."],
              [("C1 có =A1*$B$1. Sao chép xuống C2 được công thức nào?", ["A1 dịch thành A2.", "$B$1 giữ nguyên."], "=A2*$B$1")],
              [("Quên dấu $ khi cần cố định ô.", "Dùng địa chỉ tuyệt đối."), ("Dùng biểu đồ tròn cho dữ liệu theo thời gian.", "Dùng biểu đồ đường.")],
              [("Lọc dữ liệu có xóa dữ liệu không?", "Không. Lọc chỉ tạm ẩn các hàng không thỏa mãn điều kiện, bỏ lọc là hiện lại."),
               ("Địa chỉ hỗn hợp là gì?", "Là địa chỉ chỉ cố định cột hoặc hàng, ví dụ $A1 hoặc A$1.")],
              (lambda K: K.P(SHT8, FQ, BQ), lambda K: K.F(D.sheet), lambda K: K.P(SHT, FQ, BQ)),
              ((SHT8_T, SHT8_F, "địa chỉ ô và biểu đồ"), (SHT_T, SHT_F, "bảng tính")),
              lambda K: [(K.F(D.chart), 10), (K.G(SHT_G), 10)],
              ["Khái niệm", "Công thức và địa chỉ ô", "Bảng tính cơ bản", "Biểu đồ và ứng dụng"]),
            U("F", "lap-trinh-bien-va-re-nhanh", "Lập trình trực quan: biến, biểu thức và rẽ nhánh", "Biến và rẽ nhánh",
              "Sử dụng biến, biểu thức và cấu trúc rẽ nhánh trong môi trường lập trình trực quan để giải quyết bài toán đơn giản.",
              "biến, biểu thức, phép so sánh và cấu trúc rẽ nhánh",
              "Biến lưu dữ liệu, rẽ nhánh chọn việc theo điều kiện.", "Điều kiện chỉ đúng hoặc sai; khối nếu…thì…nếu không thì chỉ thực hiện một nhánh.",
              ["Theo dõi giá trị của biến sau mỗi khối lệnh.", "Thay giá trị vào điều kiện rồi xét nhánh được thực hiện."],
              [("Nếu số chia 2 dư 0 thì nói “chẵn”, nếu không thì nói “lẻ”. Số là 17.", ["17 chia 2 dư 1.", "Điều kiện sai."], "Nói “lẻ”.")],
              [("Thực hiện cả hai nhánh.", "Chỉ một nhánh."), ("Quên đặt giá trị ban đầu cho biến.", "Đặt trước khi dùng.")],
              [("Biểu thức là gì?", "Biểu thức là sự kết hợp các giá trị, biến và phép toán, ví dụ điểm + 10."),
               ("Điều kiện được tạo thế nào?", "Dùng phép so sánh như &gt;, &lt;, = và có thể kết hợp bằng và, hoặc, không.")],
              (lambda K: K.P(VAR5, FQ, BQ), lambda K: K.F(D.block_if), lambda K: K.F(D.flow)),
              ((VAR5_T, VAR5_F, "biến và biểu thức"), (ALG6_T, ALG6_F, "cấu trúc điều khiển")),
              lambda K: [(K.G(VAR5_G), 10), (K.G(ALG6_G), 10)],
              ["Khái niệm", "Khối rẽ nhánh", "Sơ đồ khối", "Biến, điều kiện và cấu trúc"]),
            U("F", "lap-trinh-cau-truc-lap", "Lập trình trực quan: cấu trúc lặp và gỡ lỗi", "Cấu trúc lặp",
              "Sử dụng cấu trúc lặp trong môi trường lập trình trực quan; chạy thử, phát hiện và sửa lỗi chương trình.",
              "lặp với số lần biết trước, lặp với điều kiện, lặp lồng nhau và gỡ lỗi",
              "Khối lặp thực hiện các lệnh bên trong nhiều lần.", "Lặp lồng nhau: số lần = vòng ngoài × vòng trong. Lặp với điều kiện cần biến thay đổi để dừng.",
              ["Lập bảng theo dõi biến qua từng vòng lặp.", "Khi kết quả sai, chạy thử từng khối để tìm chỗ sai."],
              [("Đặt điểm thành 0, lặp 5 lần, mỗi lần tăng điểm thêm 3. Điểm cuối cùng là bao nhiêu?", ["Cộng 3 năm lần.", "5 × 3."], "15.")],
              [("Đặt lại biến bên trong vòng lặp.", "Đặt giá trị ban đầu trước vòng lặp."), ("Điều kiện dừng không bao giờ đúng.", "Biến trong điều kiện phải thay đổi.")],
              [("Khi nào dùng lặp với số lần biết trước?", "Khi biết trước số lần cần lặp, ví dụ vẽ hình vuông lặp 4 lần."),
               ("Gỡ lỗi thế nào cho hiệu quả?", "Chạy thử từng phần, theo dõi giá trị biến, sửa một lỗi rồi chạy lại.")],
              (lambda K: K.P(SCR, FQ, BQ), lambda K: K.F(D.block_loop), lambda K: [(K.F(D.block_debug), 6), (K.F(D.robot), 14)]),
              ((SCR_T, SCR_F, "lập trình với khối lệnh"), (VAR5_T, VAR5_F, "cấu trúc lặp")),
              lambda K: [(K.F(D.block_if), 10), (K.F(D.flow), 10)],
              ["Khái niệm", "Theo dõi vòng lặp", "Sửa lỗi và điều khiển rô-bốt", "Rẽ nhánh và sơ đồ khối"]),
        ]
    if grade == "lop-9":
        return [
            U("A", "the-gioi-ki-thuat-so-va-iot", "Thế giới kĩ thuật số và Internet vạn vật", "Thế giới kĩ thuật số",
              "Nhận biết thiết bị thông minh, Internet vạn vật; nêu vai trò của máy tính và hệ thống tự động trong đời sống, sản xuất.",
              "thiết bị thông minh, cảm biến, bộ điều khiển, thiết bị chấp hành và IoT",
              "Cảm biến đo, bộ điều khiển quyết định, thiết bị làm việc.", "Hệ thống IoT nhận dữ liệu từ cảm biến, xử lí theo ngưỡng rồi điều khiển thiết bị và gửi dữ liệu qua Internet.",
              ["Xác định đâu là đầu vào (cảm biến) và đâu là hành động (thiết bị chấp hành).", "Đặt ngưỡng trong điều kiện, ví dụ độ ẩm dưới 30% thì tưới."],
              [("Nếu độ ẩm đất dưới 30 thì bật máy bơm. Đo được 22. Máy bơm có chạy không?", ["22 &lt; 30 là đúng.", "Thực hiện bật máy bơm."], "Có.")],
              [("Nhầm cảm biến với thiết bị chấp hành.", "Cảm biến đo, thiết bị chấp hành làm việc."), ("Giữ mật khẩu mặc định của thiết bị.", "Đổi mật khẩu ngay.")],
              [("IoT được dùng ở đâu?", "Trong nhà thông minh, nông nghiệp thông minh tưới cây tự động, đo chất lượng không khí, giao thông."),
               ("Thiết bị thông minh khác thiết bị thường thế nào?", "Thiết bị thông minh có bộ xử lí, tự thu thập, xử lí dữ liệu và có thể kết nối mạng.")],
              (lambda K: K.P(DIG9, FQ, BQ), lambda K: K.G(DIG9_G), lambda K: K.F(D.sensor)),
              ((DIG9_T, DIG9_F, "Internet vạn vật"), (HIST8_T, HIST8_F, "công nghệ số")),
              lambda K: [(K.F(D.block_if), 10), (K.F(D.packet), 10)],
              ["Khái niệm", "Cảm biến hay thiết bị chấp hành", "Chương trình điều khiển bằng cảm biến", "Điều kiện và truyền dữ liệu"]),
            U("D", "phap-luat-va-an-toan-thong-tin", "Pháp luật, bản quyền và an toàn thông tin", "Pháp luật và an toàn thông tin",
              "Nêu được một số quy định pháp luật liên quan đến sử dụng thông tin và sản phẩm số; biết bảo vệ dữ liệu, phòng chống mã độc và lừa đảo.",
              "Luật An ninh mạng, dữ liệu cá nhân, quyền tác giả, mã độc và mật mã",
              "Sử dụng thông tin đúng pháp luật và bảo vệ dữ liệu của mình.", "Truy cập trái phép, lan truyền tin sai sự thật là vi phạm; sao lưu và xác thực hai lớp giúp bảo vệ dữ liệu.",
              ["Hỏi: hành vi có được phép không, có xâm phạm quyền của người khác không.", "Bảo vệ dữ liệu: mật khẩu mạnh, cập nhật phần mềm, sao lưu định kì."],
              [("Mã hóa CAT bằng mật mã Caesar khóa 3.", ["C → F, A → D, T → W.", "Dịch mỗi chữ về sau 3 vị trí."], "FDW")],
              [("Trả tiền chuộc cho mã độc tống tiền.", "Sao lưu dữ liệu từ trước."), ("Dùng một mật khẩu cho mọi tài khoản.", "Dùng mật khẩu khác nhau.")],
              [("Luật An ninh mạng ra đời năm nào?", "Luật An ninh mạng được Quốc hội thông qua năm 2018 và có hiệu lực từ năm 2019."),
               ("Mật mã Caesar có an toàn không?", "Không. Chỉ có 25 khóa nên rất dễ thử hết; nó chỉ dùng để hiểu ý tưởng của mã hóa.")],
              (lambda K: K.P(LAW9, FQ, BQ), lambda K: K.G(ETH8_G), lambda K: K.F(D.caesar)),
              ((LAW9_T, LAW9_F, "pháp luật trong môi trường số"), (ETH8_T, ETH8_F, "đạo đức trong môi trường số")),
              lambda K: [(K.F(D.password), 10), (K.P(ETH8, FQ, BQ), 10)],
              ["Khái niệm", "Vi phạm hay đúng", "Mật mã Caesar", "Mật khẩu và đạo đức số"]),
            U("E", "bang-tinh-ham-dieu-kien", "Bảng tính: hàm điều kiện IF, COUNTIF và SUMIF", "Hàm điều kiện",
              "Sử dụng các hàm có điều kiện như IF, COUNTIF, SUMIF để xử lí dữ liệu trong bảng tính và giải quyết bài toán thực tế.",
              "hàm IF, COUNTIF, SUMIF, địa chỉ ô và biểu đồ",
              "Hàm điều kiện cho kết quả khác nhau tùy điều kiện.", "IF chọn một trong hai giá trị; COUNTIF đếm ô thỏa mãn điều kiện; SUMIF tính tổng các ô thỏa mãn điều kiện.",
              ["Viết điều kiện trước, rồi xác định giá trị khi đúng và khi sai.", "Với COUNTIF, xét từng ô trong khối xem có thỏa điều kiện không."],
              [("A2 có điểm 7. =IF(A2&gt;=5,\"Đạt\",\"Chưa đạt\") cho kết quả gì?", ["7 ≥ 5 là đúng.", "Lấy giá trị khi đúng."], "Đạt")],
              [("Đảo thứ tự giá trị đúng và sai.", "IF(điều kiện, khi đúng, khi sai)."), ("Quên dấu nháy kép quanh chữ.", "Văn bản phải đặt trong dấu nháy kép.")],
              [("COUNTIF và SUMIF khác nhau thế nào?", "COUNTIF đếm số ô thỏa điều kiện, còn SUMIF cộng giá trị các ô thỏa điều kiện."),
               ("IF lồng nhau dùng khi nào?", "Khi có nhiều hơn hai trường hợp, ví dụ xếp loại Tốt, Khá, Đạt, Chưa đạt.")],
              (lambda K: K.F(D.sheet_if), lambda K: K.F(D.sheet), lambda K: K.P(SHT8, FQ, BQ)),
              ((SHT8_T, SHT8_F, "bảng tính"), (SHT_T, SHT_F, "công thức và hàm")),
              lambda K: [(K.F(D.chart), 10), (K.P(SHT, FQ, BQ), 10)],
              ["Hàm IF", "Công thức và hàm", "Địa chỉ ô và biểu đồ", "Đọc bảng và ôn tập"]),
            U("F", "giai-quyet-van-de-va-mo-phong", "Giải quyết vấn đề và mô phỏng bằng máy tính", "Giải quyết vấn đề và mô phỏng",
              "Biết quy trình giải quyết vấn đề với sự trợ giúp của máy tính; nêu được ví dụ về phần mềm mô phỏng và ứng dụng của mô phỏng.",
              "mô hình, mô phỏng, giá trị ban đầu, bước thời gian và kiểm chứng",
              "Mô phỏng dùng máy tính bắt chước hệ thống thật.", "Mô hình chỉ giữ yếu tố quan trọng; mọi mô hình đều có hạn chế và cần kiểm chứng với dữ liệu thật.",
              ["Xác định vấn đề, đầu vào, đầu ra, rồi xây dựng mô hình và thuật toán.", "Chạy mô phỏng, so sánh với thực tế và điều chỉnh."],
              [("Số cá thể ban đầu 100, mỗi năm tăng gấp đôi. Sau 3 năm là bao nhiêu?", ["100 → 200 → 400 → 800.", "100 × 2³."], "800.")],
              [("Nghĩ mô hình giống hệt thật.", "Nêu hạn chế của mô hình."), ("Quên giá trị ban đầu.", "Xác định trước khi mô phỏng.")],
              [("Mô phỏng dùng để làm gì?", "Ví dụ dự báo thời tiết, mô phỏng giao thông, thí nghiệm ảo, luyện lái máy bay."),
               ("Vì sao mô phỏng có yếu tố ngẫu nhiên cho kết quả khác nhau?", "Vì mỗi lần chạy giá trị ngẫu nhiên khác nhau; nên chạy nhiều lần và xem xu hướng chung.")],
              (lambda K: K.P(SIM9, FQ, BQ), lambda K: K.F(D.block_loop), lambda K: K.F(D.flow)),
              ((SIM9_T, SIM9_F, "mô phỏng"), (ALG6_T, ALG6_F, "thuật toán")),
              lambda K: [(K.G(ALG6_G), 10), (K.F(D.seq_order), 10)],
              ["Khái niệm", "Theo dõi vòng lặp", "Sơ đồ khối", "Cấu trúc điều khiển và thứ tự"]),
        ]
    return [
        U("F", "python-bien-kieu-du-lieu-va-phep-toan", "Python: biến, kiểu dữ liệu và phép toán", "Biến và kiểu dữ liệu",
          "Viết chương trình Python đơn giản sử dụng biến, các kiểu dữ liệu số nguyên, số thực, xâu, lôgic, lệnh nhập xuất và các phép toán.",
          "biến, int, float, str, bool, input, print và phép toán",
          "Mỗi kiểu dữ liệu có cách dùng riêng.", "/ cho số thực, // chia lấy phần nguyên, % lấy phần dư; input() trả về xâu nên cần int() để tính.",
          ["Đọc từng dòng lệnh và ghi giá trị biến sau mỗi dòng.", "Chú ý kiểu dữ liệu: số trong dấu nháy là xâu."],
          [("n = 17 rồi print(n // 5, n % 5) in ra gì?", ["17 : 5 = 3 dư 2.", "// cho 3, % cho 2."], "3 2")],
          [("Tính toán với input() ngay.", "Chuyển bằng int() trước."), ("Dùng = để so sánh.", "= là gán, == là so sánh.")],
          [("Quy tắc đặt tên biến?", "Gồm chữ cái, chữ số, dấu _; không bắt đầu bằng chữ số, không có dấu cách và không trùng từ khóa như if."),
           ("Vì sao 7 / 2 bằng 3.5?", "Phép / luôn cho số thực; muốn lấy phần nguyên dùng //.")],
          (lambda K: K.P(PY1, FQ, BQ), lambda K: K.F(D.tipos), lambda K: K.F(D.asigna)),
          ((PY1_T, PY1_F, "biến trong Python"), (PY1_T, PY1_F, "kiểu dữ liệu và phép toán")),
          lambda K: [(K.G(PY1_G), 10), (K.F(D.asigna), 10)],
          ["Lệnh và kiểu dữ liệu", "Kiểu của biến", "Phép gán và phép toán", "Tên biến và tính toán"]),
        U("F", "python-re-nhanh-va-vong-lap", "Python: câu lệnh rẽ nhánh và vòng lặp", "Rẽ nhánh và vòng lặp",
          "Sử dụng câu lệnh if, if-else, if-elif-else, vòng lặp for, while và các phép toán lôgic để giải quyết bài toán.",
          "if, elif, else, for, while, range và and, or, not",
          "Python chỉ chạy nhánh đầu tiên có điều kiện đúng.", "for lặp theo range hoặc danh sách; while lặp khi điều kiện còn đúng; range(a, b) không gồm b.",
          ["Thay giá trị vào điều kiện, xác định nhánh đúng đầu tiên.", "Lập bảng giá trị biến qua từng vòng lặp."],
          [("s = 0; for i in range(1, 4): s = s + i. In s được bao nhiêu?", ["range(1, 4) cho 1, 2, 3.", "1 + 2 + 3."], "6")],
          [("Nghĩ range(5) cho 1 đến 5.", "Cho 0 đến 4."), ("Quên thay đổi biến trong while.", "Vòng lặp sẽ không dừng.")],
          [("for và while khác nhau thế nào?", "for dùng khi biết số lần lặp hoặc duyệt danh sách, while dùng khi lặp đến lúc điều kiện sai."),
           ("Thụt lề quan trọng thế nào?", "Thụt lề cho biết lệnh nào thuộc khối if, else hay vòng lặp.")],
          (lambda K: K.P(PY2, FQ, BQ), lambda K: K.F(D.seleccion), lambda K: K.F(D.bucle)),
          ((PY2_T, PY2_F, "câu lệnh rẽ nhánh"), (PY2_T, PY2_F, "vòng lặp")),
          lambda K: [(K.F(D.grade_if), 8), (K.F(D.booleano), 12)],
          ["Câu lệnh và phép toán", "if, elif, else", "Vòng lặp for và while", "Xếp loại và biểu thức lôgic"]),
        U("F", "python-danh-sach-xau-va-ham", "Python: danh sách, xâu kí tự và hàm", "Danh sách, xâu và hàm",
          "Sử dụng kiểu danh sách, xâu kí tự và từ điển; định nghĩa và gọi hàm có tham số, giá trị trả về.",
          "list, chỉ số, append, len, lát cắt, xâu, def, tham số và return",
          "Danh sách và xâu bắt đầu ở chỉ số 0.", "Hàm có tên, nhận tham số và trả giá trị bằng return; gọi lại được nhiều lần.",
          ["Đếm chỉ số từ 0; t[-1] là phần tử cuối.", "Khi gọi hàm, thay tham số rồi thực hiện đến return; hàm lồng nhau thì tính trong trước."],
          [("def f(x): return 2 * x + 1; print(f(f(1))) in ra gì?", ["f(1) = 3.", "f(3) = 7."], "7")],
          [("Nhầm print với return.", "return trả giá trị về."), ("Lấy cả phần tử cuối của lát cắt.", "t[a:b] không gồm b.")],
          [("Vì sao dùng hàm?", "Để không viết lặp lại, chia chương trình thành phần nhỏ và dễ sửa."),
           ("Từ điển khác danh sách thế nào?", "Danh sách truy cập bằng chỉ số 0, 1, 2, còn từ điển truy cập bằng khóa như d['ten'].")],
          (lambda K: K.P(PY3, FQ, BQ), lambda K: K.F(D.lista), lambda K: K.F(D.funcion)),
          ((PY3_T, PY3_F, "danh sách và xâu"), (PY3_T, PY3_F, "hàm trong Python")),
          lambda K: [(K.F(D.texto_py), 10), (K.F(D.registro), 10)],
          ["Khái niệm", "Danh sách", "Hàm", "Xâu và từ điển"]),
        U("F", "kiem-thu-va-go-loi-chuong-trinh", "Kiểm thử và gỡ lỗi chương trình", "Kiểm thử và gỡ lỗi",
          "Nhận biết lỗi cú pháp, lỗi khi chạy, lỗi logic; kiểm thử chương trình với các bộ dữ liệu, tìm và sửa lỗi.",
          "lỗi cú pháp, lỗi khi chạy, lỗi logic, giá trị biên và chạy tay",
          "Có ba loại lỗi: cú pháp, khi chạy và logic.", "Kiểm thử với dữ liệu thường, giá trị biên và dữ liệu sai; chạy tay để tìm lỗi logic.",
          ["Đọc thông báo lỗi và số dòng.", "Nếu chạy được mà kết quả sai, chạy tay từng dòng và so sánh với kết quả mong muốn."],
          [("Chương trình cho đạt khi điểm &gt; 5, nhưng 5 điểm cũng phải đạt. Sửa thế nào?", ["5 &gt; 5 là sai.", "Cần lớn hơn hoặc bằng."], "Đổi thành &gt;= 5.")],
          [("Kiểm thử một bộ dữ liệu.", "Thử nhiều bộ, cả giá trị biên."), ("Sửa nhiều chỗ một lúc.", "Sửa từng chỗ rồi chạy lại.")],
          [("Giá trị biên là gì?", "Là dữ liệu nằm ở ranh giới điều kiện; nếu đạt từ 5 điểm thì giá trị biên là 4,9; 5 và 5,1."),
           ("Lỗi nào khó tìm nhất?", "Lỗi logic, vì chương trình vẫn chạy nhưng kết quả sai; cần kiểm thử và chạy tay.")],
          (lambda K: K.P(BUG, FQ, BQ), lambda K: K.F(D.depura), lambda K: [(K.F(D.seleccion), 10), (K.F(D.bucle), 10)]),
          ((BUG_T, BUG_F, "lỗi chương trình"), (BUG_T, BUG_F, "kiểm thử chương trình")),
          lambda K: [(K.F(D.asigna), 10), (K.F(D.lista), 10)],
          ["Các loại lỗi", "Tìm dòng lỗi", "Chạy tay chương trình", "Kiểm tra kết quả"]),
        U("A", "he-nhi-phan-va-phep-toan-logic", "Hệ nhị phân, mã hóa dữ liệu và phép toán lôgic", "Hệ nhị phân và lôgic",
          "Biểu diễn số trong hệ nhị phân, hexa; biết cách mã hóa văn bản, hình ảnh; thực hiện các phép toán lôgic AND, OR, NOT, XOR.",
          "hệ nhị phân, hệ hexa, ASCII, Unicode, ảnh số và phép toán lôgic",
          "Máy tính lưu mọi dữ liệu bằng dãy bit.", "n bit có 2ⁿ giá trị; AND cho 1 khi cả hai là 1, OR khi có ít nhất một 1, XOR khi hai bit khác nhau.",
          ["Đổi nhị phân sang thập phân: cộng các giá trị hàng 1, 2, 4, 8… có chữ số 1.", "Với phép toán lôgic, làm từng cặp bit."],
          [("1011₂ bằng bao nhiêu trong hệ thập phân?", ["Giá trị hàng: 8 4 2 1.", "8 + 2 + 1."], "11")],
          [("Đọc hàng nhỏ nhất ở bên trái.", "Hàng bên phải nhất có giá trị 1."), ("Nhầm OR với XOR.", "XOR cho 0 khi hai bit giống nhau.")],
          [("Tiếng Việt được lưu thế nào?", "Dùng bảng mã Unicode, mỗi chữ có dấu có một mã riêng."),
           ("Vì sao cần hệ hexa?", "Mỗi chữ số hexa ứng với 4 bit nên viết dãy bit dài ngắn gọn hơn.")],
          (lambda K: K.P(BIN10, FQ, BQ), lambda K: K.F(D.bases), lambda K: [(K.F(D.gate), 10), (K.F(D.booleano), 10)]),
          ((BIN10_T, BIN10_F, "hệ nhị phân"), (BIN10_T, BIN10_F, "phép toán lôgic")),
          lambda K: [(K.F(D.bin_add), 7), (K.F(D.imagen), 7), (K.F(D.rle), 6)],
          ["Khái niệm", "Đổi hệ đếm", "Cổng lôgic và biểu thức lôgic", "Cộng nhị phân, ảnh số và nén"]),
        U("B", "mang-dia-chi-ip-va-giao-thuc", "Mạng máy tính: địa chỉ IP và giao thức", "Địa chỉ IP và giao thức",
          "Trình bày được vai trò của địa chỉ IP, tên miền, DNS và giao thức trong mạng; tính thời gian truyền dữ liệu đơn giản.",
          "IPv4, IPv6, mặt nạ mạng, DNS, HTTP, HTTPS và gói tin",
          "IP xác định thiết bị, giao thức quy định cách truyền.", "DNS đổi tên miền thành địa chỉ IP; /24 nghĩa là 24 bit đầu là phần mạng; HTTPS có mã hóa.",
          ["Xem mặt nạ để biết bao nhiêu bit là phần mạng.", "Số thiết bị = 2^(32 − số bit mạng) − 2."],
          [("Mạng /24 có tối đa bao nhiêu thiết bị?", ["Phần máy có 8 bit.", "2⁸ − 2."], "254 thiết bị.")],
          [("Nghĩ mỗi số của IPv4 có thể lớn hơn 255.", "Mỗi số từ 0 đến 255."), ("Quên trừ 2.", "Không tính địa chỉ mạng và quảng bá.")],
          [("DNS quan trọng thế nào?", "Nhờ DNS, ta chỉ cần gõ tên miền dễ nhớ thay cho dãy số địa chỉ IP."),
           ("Vì sao có IPv6?", "Vì IPv4 chỉ có khoảng 4,3 tỉ địa chỉ, không đủ cho số thiết bị ngày càng nhiều.")],
          (lambda K: K.P(NET10, FQ, BQ), lambda K: K.F(D.ip), lambda K: K.F(D.speed)),
          ((NET10_T, NET10_F, "mạng máy tính"), (NET6_T, NET6_F, "Internet")),
          lambda K: [(K.F(D.packet), 10), (K.G(NET6_G), 10)],
          ["Khái niệm", "Địa chỉ IP", "Tốc độ truyền", "Gói tin và dịch vụ"]),
        U("E", "thiet-ke-trang-web-voi-html", "Thiết kế trang web với HTML", "Thiết kế web với HTML",
          "Tạo được trang web đơn giản bằng HTML với tiêu đề, đoạn văn, danh sách, bảng, liên kết và hình ảnh; biết vai trò của CSS.",
          "thẻ HTML, thẻ mở và đóng, thuộc tính href và src, CSS",
          "HTML tạo nội dung, CSS định dạng trang web.", "Hầu hết thẻ có thẻ mở và thẻ đóng; thẻ a dùng href để liên kết, thẻ img dùng src để chèn ảnh.",
          ["Xác định nội dung cần tạo: tiêu đề, đoạn văn, danh sách, bảng, ảnh hay liên kết.", "Chọn thẻ phù hợp và thêm thuộc tính cần thiết."],
          [("Muốn chèn ảnh anh.jpg vào trang web, viết thế nào?", ["Dùng thẻ img.", "Thuộc tính src chỉ nguồn ảnh."], "&lt;img src=\"anh.jpg\"&gt;")],
          [("Quên thẻ đóng.", "Đóng thẻ bằng &lt;/tên&gt;."), ("Dùng href cho thẻ img.", "img dùng src.")],
          [("HTML có phải ngôn ngữ lập trình không?", "Không. HTML là ngôn ngữ đánh dấu dùng để mô tả cấu trúc nội dung trang web."),
           ("CSS dùng để làm gì?", "CSS quy định màu sắc, phông chữ, khoảng cách và bố cục của trang web.")],
          (lambda K: K.P(WEB10, FQ, BQ), lambda K: K.F(D.html), lambda K: K.P(NET10, FQ, BQ)),
          ((WEB10_T, WEB10_F, "HTML"), (NET10_T, NET10_F, "giao thức web")),
          lambda K: [(K.G(NET6_G), 10), (K.P(WEB4, FQ, BQ), 10)],
          ["Khái niệm", "Các thẻ HTML", "Web và mạng", "Dịch vụ Internet và tìm kiếm"]),
    ]
