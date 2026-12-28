## Đồng hồ tốc độ chỉ gì?
Đi 60 km trong 2 giờ thì vận tốc **trung bình** 30 km/giờ. Nhưng kim đồng hồ lúc này chỉ 45. Đó là vận tốc **tức thời**. Làm sao tính từ quãng đường? Lấy khoảng thời gian ngắn, ngắn nữa, ngắn mãi.
Vật rơi s = 5t^2. Quanh t = 2:
| Từ 2 đến | 3 | 2,1 | 2,01 | 2,001 |
| vận tốc trung bình (m/s) | 25 | 20,5 | 20,05 | 20,005 |
Dãy số tiến tới 20. Đó là đạo hàm tại t = 2.
## Độ dốc của tiếp tuyến
!fn -2 4 -2 8 1 1 x^2 ~2*x-1 .M,1,1 | Phóng to parabol quanh M(1; 1), nó gần như trùng với tiếp tuyến y = 2x − 1. Hệ số góc 2 là đạo hàm tại x = 1.
Tính bằng định nghĩa: {(1 + h)^2 − 1//h} = 2 + h, cho h → 0 còn 2.
## Bảng nhỏ cần thuộc
| Hàm | Đạo hàm | Hàm | Đạo hàm |
| x^n | nx^(n−1) | sin x | cos x |
| √x | {1//2√x} | cos x | **−**sin x |
| {1/x} | −{1//x^2} | tan x | {1//cos^2 x} |
| e^x | e^x | ln x | {1/x} |
Đạo hàm của hằng số bằng 0. 5x^3 thành 15x^2: hằng số nhân đi theo. √x = x^(1/2) và {1/x} = x^(−1) cũng theo quy tắc đầu tiên.
## Quy tắc tích, thương
(uv)′ = u′v + uv′. Kiểm chứng rằng (uv)′ không phải là u′v′: với u = v = x, uv = x^2 có đạo hàm 2x, còn u′v′ = 1.
::: Thương
? y = {2x − 1//x + 3}
Tử: 2(x + 3) − (2x − 1) · 1 = 7.
= y′ = {7//(x + 3)^2}
:::
Thứ tự ở tử là u′v **trừ** uv′. Đổi chỗ là sai dấu.
## Hàm hợp: bóc từng lớp
y = (3x^2 + 1)^5. Lớp ngoài: (…)^5 → 5(…)^4. Lớp trong: 3x^2 + 1 → 6x. **Nhân** lại: 30x(3x^2 + 1)^4.
sin 2x → 2cos 2x. e^(−x) → −e^(−x). ln(x^2 + 1) → {2x//x^2 + 1}. Quên nhân đạo hàm lớp trong là lỗi phổ biến nhất ở phần này.
## Viết tiếp tuyến
::: Tại một điểm
? y = x^3 − 3x + 1 tại x₀ = 2.
y₀ = 8 − 6 + 1 = 3. y′ = 3x^2 − 3, y′(2) = 9.
y = 9(x − 2) + 3.
= y = 9x − 15
:::
Ba thứ cần có: x₀, y₀, f′(x₀). Đề cho **hệ số góc** k thì giải f′(x) = k để tìm x₀. Tiếp tuyến song song với y = 9x + 1 thì k = 9, nhớ loại đường trùng.
## Đạo hàm cấp hai
s′(t) là vận tốc, s″(t) là gia tốc. s = t^3 − 6t^2 + 9t: v = 3t^2 − 12t + 9, a = 6t − 12. Vật dừng khi v = 0: t = 1 và t = 3. Gia tốc bằng 0 lúc t = 2, khi ấy v = −3: vật vẫn đang chạy (ngược chiều).
## Bản đồ độ dốc
Ghi quãng đường đi bộ hoặc đi xe của em mỗi 30 giây trong 5 phút bằng ứng dụng đo. Vẽ đồ thị s(t). Ước lượng vận tốc tức thời ở ba thời điểm bằng cách kẻ tiếp tuyến bằng thước. Vẽ đồ thị v(t) từ các số ấy. Đoạn nào s(t) nằm ngang, và lúc ấy em đang làm gì?
