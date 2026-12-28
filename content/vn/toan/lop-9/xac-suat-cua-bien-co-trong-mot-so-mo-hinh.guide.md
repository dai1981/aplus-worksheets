## Tên gọi mới cho việc cũ
Tung đồng xu, rút thẻ, gieo xúc xắc: mỗi việc như thế là một **phép thử ngẫu nhiên**. Ta không biết trước kết quả nhưng liệt kê được mọi khả năng. Tập hợp mọi khả năng là **không gian mẫu** Ω.
| Phép thử | Ω | Số phần tử |
| tung một đồng xu | &#123;S; N&#125; | 2 |
| tung hai đồng xu | &#123;SS; SN; NS; NN&#125; | 4 |
| gieo hai xúc xắc | (1; 1), (1; 2), …, (6; 6) | 36 |
| tung xu rồi gieo xúc xắc | (S; 1), …, (N; 6) | 12 |
Hai xúc xắc cho 6 · 6 = 36 cặp, không phải 6 + 6 = 12.
## SN khác NS
Tưởng tượng một đồng xu vàng, một đồng xu bạc. Vàng sấp bạc ngửa và vàng ngửa bạc sấp là hai chuyện. Nếu gộp lại, ba kết quả “hai sấp, một sấp, không sấp” không còn đồng khả năng nữa. P(đúng một sấp) = {2/4} = {1/2}, không phải {1/3}.
## Bảng cho hai bước, cây cho nhiều bước
!ptree A:1/3 B:1/3 C:1/3 ; X:1/2 Y:1/2 ; X:1/2 Y:1/2 ; X:1/2 Y:1/2 | Chọn một trong ba áo A, B, C rồi một trong hai quần X, Y: 6 kết quả.
Tổng hai xúc xắc, đọc từ bảng 36 ô:
| Tổng | 2 | 3 | 4 | 5 | 6 | 7 |
| Số ô | 1 | 2 | 3 | 4 | 5 | 6 |
Từ 8 trở đi giảm dần 5; 4; 3; 2; 1. P(tổng 7) = {6/36} = {1/6}.
## Có hoàn lại hay không?
Túi có 3 viên bi đỏ, xanh, vàng. Lấy một viên, **trả lại**, lấy viên nữa: 3 · 3 = 9 kết quả. Lấy **không** trả lại: 3 · 2 = 6 kết quả, không có cặp trùng màu. Lấy cùng lúc hai viên thì không kể thứ tự: 3 kết quả. Đọc kĩ từng chữ của đề.
## Quy trình
::: Hai thẻ số
? Hộp có 4 thẻ ghi 1; 2; 3; 4. Rút lần lượt hai thẻ không hoàn lại. Tính xác suất để số thứ nhất lớn hơn số thứ hai.
n(Ω) = 4 · 3 = 12, các kết quả đồng khả năng.
Thuận lợi: (2; 1), (3; 1), (3; 2), (4; 1), (4; 2), (4; 3).
= {6/12} = {1/2}
:::
Đáp số còn suy ra được bằng lí lẽ: vai trò hai lần rút như nhau, không có trường hợp bằng nhau.
Câu “các kết quả đồng khả năng” cần được **viết ra** trong bài làm.
## “Ít nhất một”
Tung hai đồng xu, P(ít nhất một sấp): các kết quả SS, SN, NS, tức {3/4}. Hoặc lấy 1 trừ P(không sấp) = 1 − {1/4}. Với ba, bốn đồng xu thì cách thứ hai nhanh hơn hẳn.
## Ghép với đại số
Có m bi đỏ và 6 bi xanh, P(đỏ) = {2/5}: {m//m + 6} = {2/5}. Nhân chéo và chuyển vế, được 3m bằng 12, vậy m = 4.
## Oẳn tù tì có công bằng không?
Lập bảng 3 × 3 cho hai người chơi. Tính P(em thắng), P(hoà), P(bạn thắng). Rồi thêm một “chiêu” thứ tư do em đặt luật, lập bảng 4 × 4. Luật mới có còn công bằng không? Chơi 40 ván và so kết quả với tính toán.
