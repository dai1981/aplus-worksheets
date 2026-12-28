## Từ đếm đến đo
P(A) = {n(A)//n(Ω)}. Định nghĩa **cổ điển** đòi hỏi hai điều: số kết quả hữu hạn và các kết quả đồng khả năng. Bài học trước dạy đếm, bài này chỉ chia hai lần đếm.
## Cùng một thước đo cho tử và mẫu
::: Hai cách, một đáp số
? Lớp có 5 nam, 4 nữ, chọn 2 bạn. Tính xác suất cả hai là nữ.
Không thứ tự: C_4^2 : C_9^2 = 6 : 36.
Có thứ tự: A_4^2 : A_9^2 = 12 : 72.
= {1/6}
:::
Trộn C ở tử với A ở mẫu thì ra {6/72}, sai. Chọn một kiểu và giữ tới cuối.
## Xúc xắc: nhìn bằng bảng
| Biến cố (gieo hai lần) | Số ô trong 36 | Xác suất |
| tổng bằng 7 | 6 | {1/6} |
| hai mặt giống nhau | 6 | {1/6} |
| tổng ít nhất 11 | 3 | {1/12} |
| có ít nhất một mặt 6 | 11 | {11/36} |
Dòng cuối: 6 ô hàng, 6 ô cột, trùng một ô (6; 6). Không phải 12.
## Biến cố đối: đường tắt
P(Ā) = 1 − P(A). Gặp “ít nhất”, “không đồng thời”, “khác nhau” thì thử đường này trước.
::: Ít nhất một bóng hỏng
? Hộp có 10 bóng đèn, 3 bóng hỏng. Lấy 2 bóng. Tính xác suất có ít nhất một bóng hỏng.
Không có bóng hỏng: C_7^2 : C_10^2 = 21 : 45 = {7/15}.
= 1 − {7/15} = {8/15}
:::
Đối của “ít nhất một” là “không có cái nào”, không phải “có đúng một”.
Đối của “cả ba đều đỏ” là “có ít nhất một viên không đỏ”.
## Sơ đồ cây khi có nhiều giai đoạn
!ptree Đ:3/5 X:2/5 ; Đ:2/4 X:2/4 ; Đ:3/4 X:1/4 | Hộp 3 đỏ, 2 xanh, lấy lần lượt hai viên không hoàn lại. Mẫu số lần hai là 4.
Hai viên khác màu: {3/5} · {2/4} + {2/5} · {3/4} = {3/5}. Đếm bằng tổ hợp: (3 · 2) : C_5^2 = 6 : 10. Khớp.
## Hai câu nên cảnh giác
“Xổ số có trúng hoặc không trúng, vậy xác suất {1/2}.” Hai kết quả ấy không đồng khả năng.
“Biến cố có xác suất 0,001 thì không bao giờ xảy ra.” Có một nghìn lần thử thì chuyện đó khá bình thường. SGK gọi **nguyên lí xác suất bé**: trong *một* phép thử, coi như nó sẽ không xảy ra.
## Kiểm tra bằng cảm giác
Kết quả phải trong [0; 1]. Tổng xác suất các trường hợp chia ra phải bằng 1. Lấy 2 viên từ hộp nhiều đỏ thì P(có đỏ) phải lớn. Ra con số nhỏ xíu thì xem lại.
## Ngày sinh trùng nhau
Trong một lớp 40 người, xác suất có hai người trùng ngày sinh khoảng 89%, cao hơn mọi người tưởng nhiều. Hãy hỏi lớp em. Tính bằng biến cố đối cho nhóm 5 người: 1 − {365 · 364 · 363 · 362 · 361//365^5}. Với bao nhiêu người thì vượt một nửa?
