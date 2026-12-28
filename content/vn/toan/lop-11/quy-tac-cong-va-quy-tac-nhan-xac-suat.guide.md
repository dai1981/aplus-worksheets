## Hai câu hỏi dễ lẫn
**Xung khắc**: hai việc có thể cùng xảy ra không? **Độc lập**: việc này xảy ra có làm thay đổi khả năng của việc kia không? Đây là hai câu hỏi khác hẳn nhau.
| Cặp biến cố | Xung khắc? | Độc lập? |
| xúc xắc ra 2; ra 5 (một lần gieo) | có | không |
| xúc xắc lần một ra 2; lần hai ra 5 | không | có |
| rút hai lá không trả lại: lá đầu Át; lá sau Át | không | không |
Hai biến cố xung khắc (xác suất dương) thì **không** độc lập: biết cái này xảy ra là biết chắc cái kia không.
## Cộng: hoặc
P(A ∪ B) = P(A) + P(B) − P(AB). Xung khắc thì phần trừ bằng 0.
Rút một lá trong bộ 52 lá: P(cơ hoặc Át) = {13/52} + {4/52} − {1/52} = {16/52} = {4/13}. Lá Át cơ bị đếm hai lần nên trừ một.
## Nhân: và
Độc lập: P(AB) = P(A) · P(B). Hai bóng đèn, mỗi bóng hỏng trong năm với xác suất 0,1: cả hai cùng hỏng 0,01. Muốn kiểm tra độc lập từ bảng số liệu thì tính P(AB) và P(A) · P(B) rồi **so**.
Nếu A, B độc lập thì Ā và B, A và B̄, Ā và B̄ cũng độc lập.
## Sơ đồ cây ghi lại tất cả
!ptree T:3/5 H:2/5 ; T:7/10 H:3/10 ; T:7/10 H:3/10 | Hai xạ thủ: người một trúng 0,6, người hai trúng 0,7 (T trúng, H hụt).
Nhân dọc theo nhánh, cộng các nhánh cần lấy. Bốn nhánh: 0,42; 0,18; 0,28; 0,12. Tổng bằng 1.
::: Ba câu hỏi từ một cây
? Tính xác suất: cả hai trúng; đúng một người trúng; ít nhất một người trúng.
Cả hai: 0,6 · 0,7 = 0,42.
Đúng một: 0,18 + 0,28 = 0,46.
Ít nhất một: 1 − 0,12 = 0,88.
= 0,42; 0,46; 0,88
:::
“Đúng một” có **hai** nhánh. Tính 0,6 · 0,3 rồi dừng lại là quên nhánh thứ hai.
## Ít nhất một, lặp n lần
Mỗi lần thành công với xác suất 0,2. Sau n lần độc lập, P(ít nhất một) = 1 − 0,8^n. Muốn trên 0,9: 0,8^n < 0,1, n ≥ 11 (vì 0,8^10 ≈ 0,107 và 0,8^11 ≈ 0,086).
## Hệ thống dự phòng
Máy bay có nhiều bộ phận dự phòng: hai bộ độc lập, mỗi bộ hỏng 0,001 thì cả hai hỏng 0,000001. Chữ **độc lập** rất quan trọng: nếu cùng ngập nước thì cả hai hỏng một lượt, phép nhân không còn đúng.
## Ngộ nhận của người chơi
Tung đồng xu 5 lần đều sấp. Lần thứ sáu ngửa với xác suất bao nhiêu? Vẫn {1/2}. Đồng xu không có trí nhớ. Còn P(6 lần đều sấp) = {1/64} là câu hỏi khác, đặt **trước** khi tung.
## Hai lá thư và hai người đưa thư
Đặt ra một hệ thống trong nhà cần ít nhất một thứ hoạt động: hai chuông báo thức, hai chìa khoá, hai người nhắc lịch. Ước lượng xác suất hỏng của từng thứ, tính cho cả hệ. Các thứ ấy có thật sự độc lập không? Nêu một tình huống làm chúng hỏng cùng lúc và cách khắc phục.
