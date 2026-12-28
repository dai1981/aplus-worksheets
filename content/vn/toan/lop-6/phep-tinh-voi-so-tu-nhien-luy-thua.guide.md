## Bàn cờ và những hạt thóc
Ô thứ nhất đặt 1 hạt, ô sau gấp đôi ô trước: 1, 2, 4, 8, 16… Ô thứ 11 có 2 · 2 · 2 · … (mười số 2) hạt. Viết như thế quá dài, nên ta viết 2^10. Số 2 là **cơ số**, số 10 là **số mũ**: đếm có mấy thừa số.
!trend 0 100 600 ô_7:64 ô_8:128 ô_9:256 ô_10:512 | Mỗi ô gấp đôi ô trước nên đường đi lên rất nhanh.
Bảng nên thuộc: 2^5 = 32, 2^6 = 64, 2^10 = 1024, 3^4 = 81, 5^3 = 125, các bình phương từ 1 đến 15.
## Đừng nhầm hai cặp này
| Viết | Nghĩa | Giá trị |
| 2^3 | 2 · 2 · 2 | 8 |
| 2 · 3 | 2 + 2 + 2 | 6 |
| 3^2 | 3 · 3 | 9 |
Chỉ có 2^2 và 2 · 2 tình cờ bằng nhau, nên ví dụ với số 2 mũ 2 không giúp em phát hiện lỗi.
## Quy tắc số mũ từ việc đếm
3^4 · 3^2 là bốn thừa số 3 rồi thêm hai thừa số 3: tất cả sáu. Nên 3^4 · 3^2 = 3^6. **Cộng** số mũ vì ta đang đếm gộp.
7^5 : 7^3: bỏ bớt ba thừa số, còn 7^2. Khi hai số mũ bằng nhau, thương là 1, vì vậy quy ước a^0 = 1 (a khác 0).
Hai điều quy tắc này **không** nói:
- 2^3 + 2^4 không phải 2^7. Tính ra 8 + 16 = 24.
- 2^3 · 5^2 không gộp được vì khác cơ số. Tính 8 · 25 = 200.
## Thứ tự thực hiện
!steps cộng, trừ ; nhân, chia ; lũy thừa ; ngoặc | Càng cao càng làm trước.
::: Nhiều tầng ngoặc
? 80 − [130 − (12 − 4)^2]
12 − 4 = 8; 8^2 = 64.
130 − 64 = 66.
= 80 − 66 = 14
:::
Ngoặc tròn trước, rồi ngoặc vuông, sau cùng ngoặc nhọn. Mỗi dòng chỉ làm một tầng.
Chú ý 2 · 5^2 = 2 · 25 = 50. Số mũ chỉ thuộc về số 5. Muốn cả tích được bình phương phải viết (2 · 5)^2 = 100.
## Tìm x
Bài 3^x = 81: viết 81 thành lũy thừa của 3, 3^x = 3^4, vậy x = 4. Bài (x − 5) · 6 = 42: x − 5 = 7, x = 12. Luôn thay lại vào đề.
## Số rất lớn, viết rất gọn
Khoảng cách từ Trái Đất đến Mặt Trời khoảng 150 000 000 km, bằng 15 · 10^7 km. Đếm số chữ số 0 là ra số mũ của 10.
## Gấp giấy bao nhiêu lần?
Gấp đôi một tờ giấy: 2 lớp, 4 lớp, 8 lớp… Đoán xem gấp được mấy lần rồi thử. Tính số lớp ở lần thứ 7. Nếu tờ giấy dày 0,1 mm thì sau 10 lần gấp sẽ dày bao nhiêu xăng-ti-mét?
