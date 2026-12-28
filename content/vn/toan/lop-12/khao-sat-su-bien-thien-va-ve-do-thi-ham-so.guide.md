## Hồ sơ của một hàm số
Khảo sát giống như lập hồ sơ: nơi ở (tập xác định), tính nết (tăng giảm), điểm nổi bật (cực trị), chuyện ở xa (giới hạn, tiệm cận), rồi mới vẽ chân dung. Làm đúng thứ tự thì hình vẽ tự hiện ra.
!cycle Tập_xác_định ; Đạo_hàm_và_cực_trị ; Giới_hạn,_tiệm_cận ; Bảng_biến_thiên_và_vẽ | Hình vẽ xong quay lại đối chiếu với tập xác định.
## Ba gia đình trong chương trình
| Hàm | Số cực trị | Dấu ấn |
| ax^3 + bx^2 + cx + d | 0 hoặc 2 | tâm đối xứng tại y″ = 0 |
| {ax + b//cx + d} | 0 | hai tiệm cận, tâm là giao của chúng |
| {ax^2 + bx + c//px + q} | 0 hoặc 2 | tiệm cận đứng và xiên |
Hàm bậc ba không bao giờ có đúng **một** cực trị.
## Vẽ một hàm bậc ba
::: y = −x^3 + 3x + 1
? Khảo sát và vẽ.
y′ = −3x^2 + 3 = 0: x = ±1. Dấu: −, +, −.
Cực tiểu (−1; −1), cực đại (1; 3).
y″ = −6x = 0: tâm I(0; 1).
Thêm điểm (−2; 3), (2; −1).
= Đi từ góc trên trái xuống góc dưới phải
:::
!fn -3 3 -4 6 1 1 -x^3+3*x+1 .I,0,1 .C,1,3 .T,-1,-1 | Quay hình 180° quanh I(0; 1) thì đồ thị trùng với chính nó.
Kiểm tra bằng đối xứng: trung điểm của hai điểm cực trị phải là I: ((−1 + 1) : 2; (−1 + 3) : 2) = (0; 1). Khớp.
## Nhận dạng từ hình trong 20 giây
- Nhánh phải đi lên: a > 0. Đi xuống: a < 0.
- Cắt Oy phía trên: d > 0.
- Hai điểm cực trị khác phía với Oy: x₁x₂ < 0, a và c trái dấu.
- Tổng hoành độ hai cực trị dương: −{2b//3a} > 0, a và b trái dấu.
Với phân thức: tiệm cận trước, rồi giao với Ox và Oy.
## Đếm nghiệm bằng đường ngang
Phương trình −x^3 + 3x + 1 = m. Kéo đường y = m từ dưới lên:
| m | Số nghiệm |
| m < −1 | 1 |
| m = −1 | 2 |
| −1 < m < 3 | 3 |
| m = 3 | 2 |
| m > 3 | 1 |
Đề cho x^3 − 3x + k = 0? Chuyển thành −x^3 + 3x + 1 = k + 1 rồi dùng đồ thị đã có.
Với f(|x|): giữ phần bên phải Oy, lấy đối xứng qua Oy. Với |f(x)|: giữ phần trên Ox, lật phần dưới lên.
## Ứng dụng: đọc một hình đã vẽ
Đồ thị nhiệt độ, số ca bệnh, doanh thu: cực đại nói **khi nào** đỉnh điểm, điểm uốn nói khi nào tốc độ tăng bắt đầu chậm lại. Tin tức hay gọi điểm uốn là “đã qua giai đoạn tăng nhanh nhất”.
## Trò giấu công thức
Dùng một ứng dụng vẽ đồ thị, chọn hàm trong ba gia đình trên, che công thức. Bạn em phải viết lại công thức từ hình, được hỏi toạ độ tối đa bốn điểm. Với hàm bậc ba, vì sao bốn điểm là vừa đủ? Với {ax + b//cx + d} thì cần mấy điểm?
