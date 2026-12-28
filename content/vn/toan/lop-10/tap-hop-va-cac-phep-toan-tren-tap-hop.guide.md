## Hai câu lạc bộ, bốn kiểu học sinh
Câu lạc bộ cờ (A) và câu lạc bộ bóng (B). Mỗi học sinh thuộc đúng một trong bốn vùng: chỉ A, chỉ B, cả hai, không cái nào.
| Phép | Đọc | Vùng |
| A ∩ B | A **và** B | cả hai |
| A ∪ B | A **hoặc** B | chỉ A, chỉ B, cả hai |
| A ∖ B | thuộc A, không thuộc B | chỉ A |
| phần bù của A | không thuộc A | chỉ B, không cái nào |
Chữ “hoặc” trong toán gồm luôn trường hợp cả hai.
## Đếm không trùng
::: Bài toán hai câu lạc bộ
? Lớp 40 bạn, 18 bạn chơi cờ, 25 bạn chơi bóng, 9 bạn chơi cả hai. Bao nhiêu bạn không chơi môn nào?
Hợp: 18 + 25 − 9 = 34.
40 − 34 = 6.
= 6 bạn
:::
Cộng thẳng 18 + 25 = 43 vượt cả sĩ số, vì 9 bạn bị đếm hai lần. Khi vẽ biểu đồ Ven, điền vùng giao **trước**: 9, rồi 9 bạn chỉ cờ, 16 bạn chỉ bóng.
## Khoảng, đoạn: ngoặc biết nói
!ineq -2 8 >= 1 | [1; +∞): ngoặc vuông nên lấy số 1, chấm đặc.
| Kí hiệu | Nghĩa |
| [1; 5] | 1 ≤ x ≤ 5 |
| (1; 5) | 1 < x < 5 |
| [1; 5) | 1 ≤ x < 5 |
| (−∞; 5] | x ≤ 5 |
Bên cạnh ∞ luôn là ngoặc tròn. (1; 5) là tập vô số số thực, còn &#123;1; 5&#125; chỉ có hai phần tử.
## Tìm giao và hợp trên trục số
A = [1; 5), B = (3; 7]. Vẽ hai thanh song song bên dưới trục số.
!draw 340 120 ; - 20,30 320,30 K 2 ; t 60 20 "1" 14 K ; t 140 20 "3" 14 K ; t 220 20 "5" 14 K ; t 300 20 "7" 14 K ; - 60,55 220,55 G 8 ; - 140,85 300,85 O 8 ; t 30 60 "A" 15 G ; t 30 90 "B" 15 O | Phần hai thanh nằm trên nhau: từ 3 đến 5.
Giao (3; 5): số 3 không thuộc B, số 5 không thuộc A. Hợp [1; 7]. A ∖ B = [1; 3]: số 3 **được giữ lại** vì nó không thuộc B. Đầu mút của hiệu là chỗ sai nhiều nhất.
## Tập con và số tập con
Tập n phần tử có 2^n tập con, vì mỗi phần tử có hai lựa chọn: có mặt hoặc vắng mặt. Tập 3 phần tử có 8 tập con, gồm cả ∅ và chính nó.
∅ ⊂ A luôn đúng, nhưng ∅ ∈ A thì không. Kí hiệu ⊂ dành cho tập với tập, ∈ dành cho phần tử với tập.
## Bài có tham số
A = (m; m + 3), B = [2; 8]. A ⊂ B khi m ≥ 2 và m + 3 ≤ 8, tức là 2 ≤ m ≤ 5. Thử đầu mút m = 2: (2; 5) nằm trong [2; 8], nhận được.
## Bản đồ sở thích
Hỏi 20 người ba câu có/không: thích cà phê, thích trà, thích nước ép. Vẽ biểu đồ Ven ba vòng, tám vùng. Kiểm tra công thức |A ∪ B ∪ C| = tổng ba tập, trừ ba giao đôi, cộng giao ba. Vùng nào trống? Điều đó nói gì?
