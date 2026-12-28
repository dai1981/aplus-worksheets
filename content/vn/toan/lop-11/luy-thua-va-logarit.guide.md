## Lôgarit là câu hỏi ngược
2^5 = 32. Hỏi “2 mũ 5 bằng mấy?” là luỹ thừa. Hỏi “2 mũ **mấy** bằng 32?” là lôgarit: log_2 32 = 5. Đáp số của lôgarit luôn là một **số mũ**.
!cells 1 2 4 8 16 32 64 | Hàng luỹ thừa của 2: log_2 của mỗi số là vị trí của nó, bắt đầu đếm từ 0.
log_2 8 = 3, không phải 4: không có phép chia nào ở đây.
## Số mũ âm, số mũ phân số
| Viết | Nghĩa | Ví dụ |
| a^0 | 1 | 7^0 = 1 |
| a^(−n) | nghịch đảo của a^n | 2^(−3) = {1/8} |
| a^(1/n) | căn bậc n | 27^(1/3) = 3 |
| a^(m/n) | căn trước, mũ sau | 16^(3/4) = 2^3 = 8 |
Lấy căn trước cho số nhỏ. Với số mũ không nguyên, cơ số phải **dương**.
Vì sao lại định nghĩa thế? Để quy tắc a^m · a^n = a^(m+n) còn đúng mãi: a^(1/2) · a^(1/2) phải bằng a.
## Ba quy tắc, dịch từ số mũ
| Luỹ thừa | Lôgarit |
| nhân thì cộng mũ | log(xy) = log x + log y |
| chia thì trừ mũ | log(x : y) = log x − log y |
| luỹ thừa thì nhân mũ | log(x^n) = n log x |
Không có quy tắc nào cho log(x + y). Thử: log_2(4 + 4) = 3, còn log_2 4 + log_2 4 = 4.
Điều kiện: cơ số dương khác 1, biểu thức trong log **dương**. log_3 0 và log_3(−9) không tồn tại.
## Đổi cơ số
log_a b = {log_c b//log_c a}. Tính log_8 32: {log_2 32//log_2 8} = {5/3}. Bấm máy log_5 20 = lg 20 : lg 5 ≈ 1,861.
Hệ quả hay dùng: log_a b · log_b a = 1.
::: Biểu diễn theo a, b
? log_2 3 = a, log_2 5 = b. Tính log_2 45 và log_6 45.
45 = 3^2 · 5: log_2 45 = 2a + b.
log_2 6 = 1 + a.
= 2a + b; {2a + b//1 + a}
:::
Phân tích ra thừa số nguyên tố trước, mọi thứ tự rơi vào chỗ.
## lg và ln
lg x là cơ số 10, ln x là cơ số e ≈ 2,718. Số e hiện ra khi tính lãi liên tục: (1 + {1/n})^n tiến tới e.
## Thang đo của tự nhiên
Tai và mắt cảm nhận theo tỉ lệ. Động đất hơn 1 độ thì biên độ rung gấp 10. pH = −lg [H⁺]: nước chanh pH 2, nước tinh khiết pH 7, nồng độ H⁺ chênh 10^5 lần. Âm thanh 60 dB mạnh gấp 100 lần 40 dB, vì cứ 10 dB là 10 lần.
::: Bao nhiêu chữ số?
? 2^100 có bao nhiêu chữ số?
lg 2^100 = 100 · 0,30103 ≈ 30,1.
= 31 chữ số
:::
## Thước lôgarit tự làm
Kẻ hai dải giấy, đánh dấu các số 1 đến 10 tại vị trí lg của chúng (nhân 20 cm): số 2 ở 6,02 cm, số 3 ở 9,54 cm… Trượt hai dải để nhân 2 × 3. Vì sao cộng độ dài lại ra phép nhân? Kĩ sư ngày trước dùng thước này để tính cầu, tính máy bay.
