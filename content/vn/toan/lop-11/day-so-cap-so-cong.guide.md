## Ghế trong rạp hát
Hàng đầu 20 ghế, mỗi hàng sau nhiều hơn hàng trước 3 ghế. Dãy 20; 23; 26; 29; … là **cấp số cộng** với công sai d = 3. Hàng 15 có bao nhiêu ghế? Từ hàng 1 tới hàng 15 chỉ có **14** bước nhảy: 20 + 14 · 3 = 62.
!jumps 20 +3 23 +3 26 +3 29 | Từ số hạng 1 đến số hạng 4 có 3 bước, không phải 4.
Vì thế u_n = u₁ + (n − 1)d. Con số n − 1 giống như đếm khoảng cách giữa các cọc rào.
## Dãy số nói chung
Dãy có thể cho bằng công thức (u_n = {n//n + 1}) hoặc bằng **truy hồi** (u₁ = 2, u_(n+1) = 3u_n − 1: 2; 5; 14; 41). Muốn biết tăng hay giảm, xét dấu của u_(n+1) − u_n.
Bị chặn: {n//n + 1} luôn lớn hơn 0 và nhỏ hơn 1, dù tăng mãi.
## Nhận ra cấp số cộng
Tính hiệu của các cặp **liên tiếp**. u_n = 5n − 2 có hiệu luôn bằng 5: hệ số của n chính là d. u_n = n^2 có hiệu 3; 5; 7: không phải.
Ba số a, b, c lập thành cấp số cộng khi 2b = a + c, b là trung bình cộng.
## Tính tổng như cậu bé Gauss
1 + 2 + … + 100: ghép 1 với 100, 2 với 99, mỗi cặp 101, có 50 cặp: 5050. Tổng quát S_n = {n(u₁ + u_n)//2}: số số hạng nhân trung bình của số đầu và số cuối.
::: Tổng số ghế
? Rạp trên có 15 hàng. Có bao nhiêu ghế?
u₁ = 20; u₁₅ = 62.
15 · (20 + 62) : 2.
= 615 ghế
:::
Phân biệt **u₁₅** (một hàng) với **S₁₅** (cả rạp). Đọc câu hỏi hai lần.
## Tìm u₁ và d
::: Hai dữ kiện
? u₃ = 11, u₈ = 31.
Từ số hạng 3 đến 8 có 5 bước: 5d = 20, d = 4.
u₁ = 11 − 2 · 4.
= u₁ = 3; d = 4
:::
Cách khác là lập hệ, nhưng đếm bước nhanh hơn.
## Tìm n
Dãy 7; 11; 15; … có số 203 không? 7 + (n − 1) · 4 = 203, n − 1 = 49, n = 50. Có, ở vị trí 50. Nếu n không phải số nguyên dương thì số đó không nằm trong dãy.
S_n = 100 với 1 + 3 + 5 + …: n^2 = 100, n = 10. Phương trình bậc hai có thể cho nghiệm âm, loại.
## Trả góp và khoan giếng
Khoan giếng: mét đầu 100 nghìn, mỗi mét sau đắt thêm 20 nghìn. 25 mét: u₂₅ = 580, S = 25 · 680 : 2 = 8500 nghìn đồng, tức 8,5 triệu.
## Kế hoạch tập luyện
Tuần đầu chạy 1500 m mỗi buổi, mỗi tuần thêm 200 m. Sau bao nhiêu tuần thì chạy được 5 km? Tổng quãng đường sau 12 tuần (3 buổi mỗi tuần)? Vẽ các điểm (n; u_n): chúng thẳng hàng, vì sao? Tự lập kế hoạch thật cho một thói quen em muốn có.
