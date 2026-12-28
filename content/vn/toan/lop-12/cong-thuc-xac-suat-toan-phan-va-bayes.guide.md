## Hai con đường tới cùng một kết quả
Xưởng có hai máy. Máy I làm 70% sản phẩm, lỗi 2%. Máy II làm 30%, lỗi 5%. Lấy một sản phẩm, xác suất lỗi bao nhiêu? Sản phẩm lỗi đi tới tay em theo **một trong hai đường**. Tính từng đường rồi cộng.
!ptree I:0.7 II:0.3 ; Lỗi:0.02 Tốt:0.98 ; Lỗi:0.05 Tốt:0.95 | Hai lá “Lỗi”: 0,014 và 0,015.
P(lỗi) = 0,7 · 0,02 + 0,3 · 0,05 = 0,029. Đó là **công thức xác suất toàn phần**.
Lấy (2% + 5%) : 2 = 3,5% là sai, vì hai máy không làm số lượng bằng nhau. 2,9% gần 2% hơn vì máy I làm nhiều hơn.
## Đi ngược: thủ phạm là ai?
Cầm một sản phẩm lỗi, khả năng nó do máy II là bao nhiêu?
P(II │ lỗi) = {0,015//0,029} ≈ 0,517. Trước khi biết lỗi: 0,3. Sau khi biết: hơn một nửa. Manh mối đã đổi niềm tin. Đó là **công thức Bayes**: nhánh cần tìm chia cho tổng các nhánh.
## Nghĩ bằng số người thật
Tưởng tượng 1000 sản phẩm. Máy I 700 cái, lỗi 14. Máy II 300 cái, lỗi 15. Tổng 29 cái lỗi, 15 cái của máy II. {15/29}. Không cần nhớ công thức.
| | Lỗi | Tốt | Tổng |
| Máy I | 14 | 686 | 700 |
| Máy II | 15 | 285 | 300 |
| Tổng | 29 | 971 | 1000 |
## Xét nghiệm dương tính có đáng sợ không?
::: Bệnh hiếm
? Một bệnh có 1% người mắc. Xét nghiệm phát hiện 95% người bệnh, và báo nhầm 4% người khoẻ. Một người dương tính, xác suất thật sự mắc bệnh?
10 000 người: 100 người bệnh, 95 dương tính. 9900 người khoẻ, 396 dương tính nhầm.
95 : (95 + 396) = 95 : 491.
= Khoảng 19,3%
:::
Kết quả làm nhiều người giật mình. Bệnh hiếm nên nhóm khoẻ rất đông, 4% của nhóm đông vẫn nhiều hơn 95% của nhóm ít. Vì vậy bác sĩ cho **xét nghiệm lại**. Đây là bài toán với số giả định. Kết quả thật của ai thì phải hỏi bác sĩ.
## Hai con số không được lẫn
P(dương tính │ bệnh) = 95% và P(bệnh │ dương tính) ≈ 19%. Báo chí và cả người lớn thường lẫn hai câu này.
## Khung làm bài
1. Đặt tên biến cố bằng lời. 2. Vẽ cây, ghi xác suất từng nhánh (tổng mỗi chùm bằng 1). 3. Nhân dọc, cộng các lá cần tìm. 4. Nếu đề hỏi ngược thì chia.
Nhiều hơn hai trường hợp cũng làm thế: ba máy thì ba nhánh.
## Khi có thêm manh mối
Xét nghiệm lần hai cũng dương tính (độc lập với lần một): lấy 19,3% làm xác suất ban đầu mới. {0,193 · 0,95//0,193 · 0,95 + 0,807 · 0,04} ≈ 0,85. Niềm tin được cập nhật từng bước. Bộ lọc thư rác làm đúng như vậy với từng từ trong thư.
## Thám tử thư rác
Lấy 40 tin nhắn cũ của em, đếm: bao nhiêu tin rác, bao nhiêu tin có chữ “trúng thưởng” hoặc “miễn phí” trong mỗi nhóm. Lập bảng 2 × 2. Tính P(rác │ có chữ ấy). Chữ nào là manh mối mạnh nhất? Xoá tên và số điện thoại trước khi cho người khác xem.
