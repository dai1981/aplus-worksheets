## Đến rất gần
Đi nửa đoạn đường tới cửa, rồi nửa đoạn còn lại, rồi lại nửa. Khoảng cách còn lại {1/2}; {1/4}; {1/8}… Không bao giờ bằng 0, nhưng nhỏ hơn **bất kì** số dương nào em nghĩ ra, nếu đủ nhiều bước. Ta nói giới hạn của khoảng cách là 0.
Giới hạn nói về nơi đang **tiến tới**, không phải nơi đang đứng.
## Dãy số: ai mạnh nhất khi n rất lớn?
| n | 10 | 100 | 10 000 |
| {3n + 5//n + 1} | 3,18 | 3,02 | 3,0002 |
Khi n lớn, số 5 và số 1 chẳng đáng kể. Chia cả tử và mẫu cho **luỹ thừa cao nhất** của n là cách viết điều đó ra giấy.
::: Bậc hai trên bậc hai
? lim {4n^2 − n + 1//2n^2 + 3}
Chia cho n^2: {4 − {1/n} + 1/n^2//2 + 3/n^2}.
= {4/2} = 2
:::
| Bậc tử so với bậc mẫu | Giới hạn |
| nhỏ hơn | 0 |
| bằng nhau | tỉ số hai hệ số cao nhất |
| lớn hơn | +∞ hoặc −∞ |
q^n → 0 khi |q| < 1. Với {2^n + 3^n//3^n}: chia cho 3^n, được 1.
## Hàm số: thay thử trước
Bước đầu tiên luôn là **thay** x₀ vào. Ra một số bình thường thì đó là đáp số. Ra {0/0} thì chưa có câu trả lời, phải biến đổi. Ra số khác 0 chia 0 thì giới hạn là vô cực (xét dấu từng phía).
::: Dạng 0/0 với đa thức
? Giới hạn của {x^2 + x − 6//x − 2} khi x → 2
Tử (x − 2)(x + 3). Rút gọn, vì x ≠ 2.
= 2 + 3 = 5
:::
Hàm không xác định tại x = 2, nhưng giới hạn vẫn có. Đồ thị là đường thẳng y = x + 3 bị thủng một lỗ.
!fn -2 5 -1 8 1 1 x+3 o,2,5 | Lỗ thủng ở (2; 5): giới hạn bằng 5 dù f(2) không tồn tại.
::: Có căn thì nhân liên hợp
? Giới hạn của {√(x + 1) − 2//x − 3} khi x → 3
Nhân cả tử và mẫu với √(x + 1) + 2: tử thành x − 3.
Còn {1//√(x + 1) + 2}.
= {1/4}
:::
## Hai phía
Giới hạn tồn tại khi giới hạn trái và giới hạn phải **bằng nhau**. Với {1/x} tại 0: bên phải +∞, bên trái −∞, không có giới hạn.
## Bẫy khi x → −∞
√(x^2) = |x| = **−x** khi x âm. Giới hạn của {√(x^2 + 1)//x} khi x → −∞ là −1, không phải 1.
Các dạng ∞ − ∞, {∞//∞}, {0/0} đều “vô định”: đừng tự ý viết ∞ − ∞ = 0.
## Đo diện tích hình tròn bằng đa giác
Tính diện tích đa giác đều n cạnh nội tiếp đường tròn bán kính 1: S = {n//2} sin {360°//n}. Lập bảng n = 4; 6; 12; 24; 96; 1000. Dãy số tiến tới đâu? Người xưa đã tìm ra gần đúng số nào bằng cách này?
