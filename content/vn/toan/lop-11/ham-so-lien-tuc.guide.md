## Vẽ một nét, không nhấc bút
Nhiệt độ trong ngày đổi từ từ: từ 24° lên 31° thì phải đi qua 27°. Tiền gửi xe thì **nhảy**: 5 nghìn cho tới đúng 1 giờ, quá một phút là 10 nghìn. Đồ thị thứ nhất liên tục, đồ thị thứ hai gián đoạn.
Trực giác “không nhấc bút” hữu ích, nhưng khi làm bài phải dùng định nghĩa.
## Ba điều phải khớp
!flow f(x₀)_có_tồn_tại? ; Giới_hạn_tại_x₀_có_không? ; Hai_số_ấy_bằng_nhau? | Thiếu một điều là gián đoạn tại x₀.
| Kiểu hỏng | Ví dụ | Hình ảnh |
| không xác định | {1/x} tại 0 | đứt hẳn |
| giới hạn hai phía khác nhau | giá gửi xe | nhảy bậc |
| giới hạn khác f(x₀) | một điểm bị đặt sai chỗ | thủng lỗ |
## Kiểu bài tìm m
::: Lấp lỗ thủng
? f(x) = {x^2 − 5x + 4//x − 4} khi x ≠ 4, f(4) = 2m − 1. Tìm m để f liên tục tại 4.
Giới hạn: (x − 1)(x − 4) chia cho x − 4 còn x − 1, tiến tới 3.
Vậy 2m phải bằng 4.
= m = 2
:::
::: Hai nhánh
? f(x) = x^2 + a khi x < 1, f(x) = 3x + 2 khi x ≥ 1. Tìm a.
Trái: 1 + a. Phải và f(1): 5.
= a = 4
:::
Với hai nhánh, tính **riêng** từng phía. Dấu “=” của f nằm ở nhánh nào thì f(x₀) lấy ở nhánh đó.
## Hàm nào khỏi phải kiểm tra?
Đa thức, sin x, cos x liên tục trên ℝ. Phân thức, tan x, √x, log x liên tục trên từng khoảng của **tập xác định**. Tổng, hiệu, tích, thương (mẫu khác 0) của hàm liên tục vẫn liên tục. Trong bài hai nhánh, chỉ cần xét kĩ tại **chỗ nối**.
## Săn nghiệm mà không cần giải
f liên tục trên [a; b], f(a) và f(b) trái dấu thì có ít nhất một nghiệm trong (a; b): đi từ dưới lên trên mặt nước thì phải chạm mặt nước.
::: Chứng minh có nghiệm
? x^3 + x − 5 = 0
f(x) = x^3 + x − 5 là đa thức nên liên tục trên ℝ.
f(1) = −3; f(2) = 5. Tích âm.
= Có ít nhất một nghiệm trong (1; 2)
:::
Câu “f liên tục trên [1; 2]” bắt buộc phải có. Với f(x) = {1/x}: f(−1) < 0 < f(1) nhưng không có nghiệm nào, vì gián đoạn tại 0.
Hai đầu cùng dấu thì **chưa** kết luận được gì.
## Thu hẹp dần
Nghiệm trên nằm trong (1; 2). Thử 1,5: 3,375 + 1,5 − 5 = −0,125 < 0, vậy nghiệm trong (1,5; 2). Cứ chia đôi như thế, sau 10 lần khoảng chỉ còn {1/1024}. Máy tính giải phương trình khó đúng bằng ý tưởng này.
## Bảng giá quanh em
Sưu tầm ba bảng giá theo bậc: gửi xe, bưu phẩm, điện sinh hoạt. Vẽ đồ thị số tiền theo thời gian, khối lượng, số kWh. Hàm nào liên tục, hàm nào nhảy? Tiền điện tính theo bậc nhưng tổng tiền lại liên tục: vì sao?
