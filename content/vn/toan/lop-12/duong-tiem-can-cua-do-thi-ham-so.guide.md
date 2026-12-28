## Hàng rào vô hình
Chia đều chi phí 100 triệu cho x sản phẩm, mỗi sản phẩm tốn thêm 20 nghìn vật liệu. Giá thành mỗi cái {100 000//x} + 20 (nghìn đồng). Làm càng nhiều, giá thành càng gần 20 nhưng không bao giờ xuống tới 20. Đường y = 20 là **tiệm cận ngang**: hàng rào mà đồ thị áp sát.
!fn -4 8 -4 8 2 2 (2*x+1)/(x-2)@-4:1.9 (2*x+1)/(x-2)@2.1:8 ~2 x=2 | y = {2x + 1//x − 2}: hàng rào đứng x = 2, hàng rào ngang y = 2.
## Ba loại
| Loại | Tìm bằng | Dạng đáp số |
| đứng | giới hạn khi x → x₀ là vô cực | x = x₀ |
| ngang | giới hạn khi x → ±∞ là số L | y = L |
| xiên | f(x) − (ax + b) → 0 khi x → ±∞ | y = ax + b |
“Đứng” thì phương trình bắt đầu bằng **x =**. Đơn giản nhưng vẫn bị viết ngược.
## Mẫu bằng 0 chưa chắc có tiệm cận đứng
y = {x^2 − 1//x − 1}: tại x = 1 tử cũng bằng 0. Rút gọn y = x + 1, đồ thị chỉ thủng một lỗ, không có tiệm cận nào ở đó.
::: Đếm tiệm cận
? y = {x − 2//x^2 − 4}
Mẫu bằng 0 tại 2 và −2. Rút gọn {1//x + 2}, x ≠ 2.
Chỉ x = −2 cho vô cực. Bậc tử nhỏ hơn bậc mẫu: y → 0.
= 1 tiệm cận đứng (x = −2), 1 tiệm cận ngang (y = 0)
:::
## Tiệm cận xiên: chia đa thức
y = {x^2 + 3x + 4//x + 1}. Chia: x^2 + 3x + 4 = (x + 1)(x + 2) + 2. Vậy y = x + 2 + {2//x + 1}. Phần dư tiến tới 0, nên tiệm cận xiên là y = **x + 2**.
!fn -6 5 -6 8 1 2 (x^2+3*x+4)/(x+1)@-6:-1.1 (x^2+3*x+4)/(x+1)@-0.9:5 ~x+2 x=-1 | Đồ thị áp sát đường chéo y = x + 2 ở hai đầu xa.
Lấy x^2 : x = x rồi trả lời y = x là quên phần b = 2.
Hàm bậc hai trên bậc nhất có tiệm cận xiên thì không có tiệm cận ngang.
## Hai đầu có thể khác nhau
y = {x//√(x^2 + 1)}: x → +∞ thì y → 1, x → −∞ thì y → −1. Hai tiệm cận ngang. Luôn xét **cả hai** phía.
## Đọc từ bảng biến thiên
Mũi tên chạy tới một con số ở cột ±∞: ngang. Mũi tên chạy tới ±∞ ở một vạch đôi: đứng.
## Tham số
y = {mx + 1//x − 3} có tiệm cận ngang y = 2 khi m = 2. Kiểm tra trường hợp suy biến: 2x + 1 và x − 3 không tỉ lệ, đồ thị thật sự là đường cong. Với m = −{1/3} hàm thành hằng số.
## Nồng độ thuốc
Nồng độ C(t) = {5t//t^2 + 4}. Tiệm cận ngang C = 0: lâu ngày thuốc hết. Nồng độ cao nhất tại t = 2 (giờ), 1,25. Tìm trong nhà em một đại lượng có “hàng rào”: nước trong tủ lạnh nguội dần, pin sạc chậm dần gần 100%. Đo vài điểm, vẽ và đoán đường tiệm cận.
