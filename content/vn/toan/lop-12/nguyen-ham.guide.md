## Đi ngược đường đạo hàm
Biết vận tốc, tìm quãng đường. Biết tốc độ nước chảy vào, tìm lượng nước trong bể. Đó là câu hỏi ngược: hàm nào có đạo hàm bằng f? Hàm ấy gọi là **nguyên hàm** của f.
2x là đạo hàm của x^2, cũng của x^2 + 5, của x^2 − 100. Nguyên hàm không phải một hàm mà cả một **họ**: x^2 + C.
!fn -3 3 -3 7 1 1 x^2 ~x^2+2 x^2-2 | Ba nguyên hàm của 2x: tại cùng một x, cả ba có cùng độ dốc.
Quên C là quên cả gia đình, chỉ kể một người.
## Bảng cần thuộc
| f(x) | Nguyên hàm (thêm C) | f(x) | Nguyên hàm (thêm C) |
| x^n (n ≠ −1) | {x^(n+1)//n + 1} | cos x | sin x |
| {1/x} | ln\|x\| | sin x | **−**cos x |
| e^x | e^x | {1//cos^2 x} | tan x |
| a^x | {a^x//ln a} | {1//sin^2 x} | −cot x |
Vì sao n = −1 bị loại? Công thức sẽ chia cho 0. Lúc đó ln|x| thay chỗ.
## Nâng mũ, rồi chia cho số mũ **mới**
::: Từng hạng tử
? ∫(6x^2 − 4x + 5) dx
6 · {x^3//3} − 4 · {x^2//2} + 5x.
= 2x^3 − 2x^2 + 5x + C
:::
Kiểm tra bằng đạo hàm: 6x^2 − 4x + 5. Mất năm giây, bắt được gần hết các lỗi.
Hằng số 5 có nguyên hàm **5x**, không phải 0.
## Viết lại trước khi tính
Không có quy tắc cho tích và thương. Phải biến đổi thành tổng.
- (x + 1)(x − 3) = x^2 − 2x − 3.
- {x^3 + 2//x} = x^2 + {2/x}: nguyên hàm {x^3//3} + 2 ln|x| + C.
- √x = x^(1/2): nguyên hàm {2//3}x√x + C.
- cos^2 x = {1 + cos 2x//2}.
- {1//x^2} = x^(−2): nguyên hàm −{1/x} + C.
Lấy nguyên hàm tử và mẫu riêng rồi chia là sai.
## Tìm đúng một nguyên hàm
::: Có điều kiện
? F′(x) = 2x + e^x, F(0) = 4. Tìm F(x).
F(x) = x^2 + e^x + C. F(0) = 0 + 1 + C = 4, C = 3.
= F(x) = x^2 + e^x + 3
:::
e^0 = 1, không phải 0. Rất nhiều bạn viết C = 4.
## Chuyển động
v(t) = 20 − 5t (m/s): xe đang phanh. s(t) = 20t − {5t^2//2} + C, lấy s(0) = 0 thì C = 0. Xe dừng khi v = 0, t = 4 giây, s(4) = 80 − 40 = 40 m. Gia tốc → vận tốc → quãng đường: lấy nguyên hàm hai lần, mỗi lần cần một điều kiện ban đầu.
## Mưa rơi vào xô
Đặt một xô thẳng đứng dưới vòi mở rồi vặn nhỏ dần theo ba mức, mỗi mức 30 giây. Đo tốc độ dâng nước ở mỗi mức (cm/giây). Vẽ đồ thị tốc độ, rồi vẽ đồ thị mực nước từ đó. Mực nước đầu tiên trong xô đóng vai C. Đổ sẵn 5 cm nước vào thì đồ thị nào thay đổi, đồ thị nào không?
