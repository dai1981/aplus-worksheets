## Hai câu chuyện khác nhau
**Chia quà**: 24 chiếc bánh và 36 cái kẹo, chia đều vào nhiều đĩa nhất. Số đĩa phải là ước của cả 24 và 36, và lớn nhất: đó là **ƯCLN** = 12.
**Hẹn gặp**: xe A cứ 12 phút có một chuyến, xe B cứ 18 phút một chuyến, cùng xuất bến lúc 7 giờ. Lần cùng xuất bến kế tiếp là sau một số phút chia hết cho cả 12 và 18, và bé nhất: **BCNN** = 36.
| Chữ trong đề | Tìm |
| chia đều, cắt thành các phần bằng nhau, nhiều nhất, lớn nhất | ƯCLN |
| cùng lúc, lặp lại, gặp lại, vừa đủ, ít nhất | BCNN |
Kiểm tra bằng cảm giác: ƯCLN không vượt quá số bé, BCNN không bé hơn số lớn.
## Nhìn bằng thừa số
!hang Số mũ_của_2 mũ_của_3 / 24 3 1 / 36 2 2 | Mỗi cột: lấy số mũ nhỏ cho ƯCLN, số mũ lớn cho BCNN.
ƯCLN(24, 36) = 2^2 · 3 = 12. BCNN(24, 36) = 2^3 · 3^2 = 72.
Vì sao ƯCLN lấy số mũ **nhỏ**? Vì nó phải nằm vừa trong **cả hai** số. Số 36 chỉ có hai thừa số 2, lấy ba cái thì 36 không chia hết.
## Khi một số chia hết cho số kia
48 chia hết cho 16: ƯCLN là 16, BCNN là 48. Không cần phân tích gì cả. Luôn kiểm tra trường hợp này trước.
Khi hai số không có thừa số chung, như 8 và 15, ƯCLN bằng 1: hai số **nguyên tố cùng nhau**, BCNN là tích 120. Bản thân 8 và 15 không cần là số nguyên tố.
## Mối liên hệ đẹp
ƯCLN(a, b) · BCNN(a, b) = a · b. Với 24 và 36: 12 · 72 = 864 và 24 · 36 = 864. Dùng để thử lại hoặc tìm nhanh số còn thiếu.
## Bài toán đội văn nghệ
::: Xếp hàng
? Đội có 48 nam và 72 nữ, chia thành các tổ có số nam như nhau, số nữ như nhau. Nhiều nhất mấy tổ? Mỗi tổ có mấy nam, mấy nữ?
48 = 2^4 · 3; 72 = 2^3 · 3^2.
ƯCLN = 2^3 · 3 = 24.
48 : 24 = 2; 72 : 24 = 3.
= 24 tổ, mỗi tổ 2 nam và 3 nữ
:::
Đừng dừng ở con số 24 khi đề còn hỏi mỗi tổ.
## “Thừa 1” thì sao?
Số học sinh xếp hàng 6, hàng 8 đều thừa 1 người, từ 40 đến 60. Bớt 1 người thì số đó là bội chung của 6 và 8: 24, 48, 72… Chọn 48, vậy có 49 học sinh.
## Dùng trong phân số
Rút gọn một lần cho tối giản: chia tử và mẫu cho ƯCLN. Quy đồng gọn nhất: lấy mẫu chung là BCNN. Hai kĩ năng này theo em suốt chương phân số.
## Đèn nháy trang trí
Gõ nhịp hai người: một người vỗ tay mỗi 4 nhịp đếm, người kia dậm chân mỗi 6 nhịp. Đếm to từ 1. Lần đầu cả hai cùng kêu là nhịp thứ mấy? Đổi thành 5 và 8, đoán trước rồi thử. Ghi các cặp số và BCNN vào một bảng.
