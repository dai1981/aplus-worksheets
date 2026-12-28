## Chọn a hay chọn b trong mỗi ngoặc
(a + b)^4 = (a + b)(a + b)(a + b)(a + b). Khai triển là: ở mỗi ngoặc, chọn a hoặc b, nhân lại. Muốn có a^2b^2 thì chọn b ở 2 trong 4 ngoặc: C_4^2 = 6 cách. Vì thế hệ số là số tổ hợp.
## Tam giác Pascal
!draw 320 190 ; t 160 25 "1" 16 K ; t 140 55 "1" 16 K ; t 180 55 "1" 16 K ; t 120 85 "1" 16 K ; t 160 85 "2" 16 K ; t 200 85 "1" 16 K ; t 100 115 "1" 16 K ; t 140 115 "3" 16 K ; t 180 115 "3" 16 K ; t 220 115 "1" 16 K ; t 80 145 "1" 16 K ; t 120 145 "4" 16 K ; t 160 145 "6" 16 O ; t 200 145 "4" 16 K ; t 240 145 "1" 16 K ; t 60 175 "1" 16 K ; t 100 175 "5" 16 K ; t 140 175 "10" 16 K ; t 180 175 "10" 16 K ; t 220 175 "5" 16 K ; t 260 175 "1" 16 K ; - 142,120 154,134 O 2 ; - 178,120 166,134 O 2 | Mỗi số bằng tổng hai số ở ngay trên nó: 3 + 3 = 6.
Dòng thứ n (đếm từ 0) là hệ số của (a + b)^n. Chương trình lớp 10 dùng n = 4 và n = 5.
## Ba quy luật kiểm tra
- (a + b)^n có **n + 1** số hạng.
- Số mũ của a giảm dần, của b tăng dần, tổng luôn bằng n.
- Tổng các hệ số khi a = b = 1 là 2^n. Với n = 5: 1 + 5 + 10 + 10 + 5 + 1 = 32.
## Khi trong ngoặc có hệ số và dấu
::: (2x − 3)^4
? Khai triển đầy đủ.
a = 2x, b = −3. Hệ số 1; 4; 6; 4; 1.
(2x)^4 = 16x^4; 4 · (2x)^3 · (−3) = −96x^3.
6 · (2x)^2 · 9 = 216x^2; 4 · 2x · (−27) = −216x; (−3)^4 = 81.
= 16x^4 − 96x^3 + 216x^2 − 216x + 81
:::
(2x)^4 = 16x^4, không phải 2x^4. Đặt ngoặc quanh 2x và −3 trong **mọi** dòng.
Dấu đan xen + − + − + vì số mũ của −3 lần lượt chẵn, lẻ.
Thử x = 1: vế trái (−1)^4 = 1, vế phải 16 − 96 + 216 − 216 + 81 = 1. Khớp.
## Chỉ tìm một số hạng
::: Hệ số của x^3 trong (3x + 2)^5
? Không khai triển hết.
Số hạng tổng quát: C_5^k · (3x)^(5−k) · 2^k. Cần 5 − k = 3, k = 2.
10 · 27 · 4.
= 1080
:::
“Hệ số của x^3” là 1080, “số hạng chứa x^3” là 1080x^3. Đọc đề kĩ.
## Hai khai triển cùng lúc
(x + 2)^4 + (x − 2)^4: các số hạng có số mũ lẻ của 2 triệt tiêu, còn 2(x^4 + 24x^2 + 16). Nếu là hiệu thì các số hạng chẵn triệt tiêu.
## Tính gần đúng
1,02^5 = (1 + 0,02)^5 ≈ 1 + 5 · 0,02 + 10 · 0,0004 = 1,104. Máy cho 1,10408. Hai số hạng đầu thường đã đủ dùng. Đây là cách ước lượng lãi kép 2% trong 5 năm: tăng khoảng 10,4%.
## Tô màu tam giác Pascal
Viết 16 dòng tam giác Pascal, chỉ cần ghi chẵn hay lẻ. Tô đen mọi số lẻ. Hình hiện ra rất nổi tiếng: tam giác Sierpinski. Thử tô các số chia hết cho 3 xem sao. Cộng từng dòng, cộng theo đường chéo xiên: em gặp dãy số quen nào?
