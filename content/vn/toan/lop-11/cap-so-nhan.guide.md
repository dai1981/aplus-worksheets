## Tin đồn lan nhanh cỡ nào?
Một người kể cho 3 người, mỗi người kể cho 3 người mới. Các đợt: 1; 3; 9; 27; 81; 243… Mỗi số bằng số trước **nhân** 3: cấp số nhân với công bội q = 3. Đợt thứ 13 đã hơn nửa triệu người (3^12 = 531 441).
u_n = u₁ · q^(n−1): từ số hạng 1 đến n có n − 1 lần nhân.
## Tìm công bội
Chia số sau cho số **trước**: 12; −6; 3; … có q = −6 : 12 = −{1/2}. Công bội âm làm dấu đan xen. Chia ngược ra −2 là sai.
| Dãy | Quan hệ | Loại |
| 5; 8; 11 | +3 | cộng |
| 5; 15; 45 | ×3 | nhân |
| 1; 4; 9 | không đều | không phải hai loại trên |
| 7; 7; 7 | +0 và ×1 | cả hai |
Ba số khác 0: b^2 = ac. Từ a = 4, c = 9 thì b = **±6**.
## Tổng: mẹo nhân q rồi trừ
S = 1 + 3 + 9 + 27. Nhân 3: 3S = 3 + 9 + 27 + 81. Trừ: 2S = 81 − 1, S = 40. Mọi số ở giữa biến mất.
Tổng quát S_n = {u₁(1 − q^n)//1 − q}. Số mũ ở đây là **n**, không phải n − 1.
::: Hạt thóc trên bàn cờ
? Ô đầu 1 hạt, mỗi ô sau gấp đôi, 64 ô.
S = {1 − 2^64//1 − 2} = 2^64 − 1.
= Khoảng 1,8 · 10^19 hạt
:::
## Cộng mãi mà không vượt quá
{1/2} + {1/4} + {1/8} + … Tô nửa hình vuông, rồi nửa phần còn lại, rồi lại nửa nữa. Không bao giờ quá cả hình: tổng bằng 1. Khi |q| < 1: S = {u₁//1 − q}.
::: Số thập phân tuần hoàn
? Viết 0,(27) dưới dạng phân số.
0,27 + 0,0027 + …: u₁ = 0,27, q = 0,01.
S = 0,27 : 0,99.
= {27/99} = {3/11}
:::
Với |q| ≥ 1 thì không có tổng hữu hạn, đừng thay vào công thức.
## Lãi kép
Gửi 20 triệu, lãi 6% một năm, lãi nhập gốc: mỗi năm nhân 1,06. Sau 5 năm 20 · 1,06^5 ≈ 26,76 triệu. Tiền ban đầu là năm **0**, nên số mũ là 5 chứ không phải 4. Kiểm tra kĩ cách đánh số.
Lãi đơn cộng đều 1,2 triệu mỗi năm (cấp số cộng), được 26 triệu. Càng lâu, khoảng cách càng lớn.
## Thuốc trong máu
Mỗi 6 giờ cơ thể thải một nửa lượng thuốc. Uống 200 mg một lần: 200; 100; 50; 25… Nếu cứ 6 giờ lại uống thêm 200 mg, lượng ngay sau khi uống tiến tới 200 : (1 − {1/2}) = 400 mg. Đây là lí do bác sĩ dặn uống đúng giờ và đúng liều.
## Gấp giấy lên Mặt Trăng
Tờ giấy dày 0,1 mm. Gấp đôi n lần thì dày 0,1 · 2^n mm. Bao nhiêu lần thì cao bằng em? Bằng quãng đường tới Mặt Trăng (384 000 km)? Đoán trước khi tính. Rồi thử gấp thật: em dừng ở lần thứ mấy, vì sao?
