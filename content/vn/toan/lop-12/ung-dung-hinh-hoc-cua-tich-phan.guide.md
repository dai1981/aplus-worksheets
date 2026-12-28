## Diện tích chiếc lá
Hai mép lá là hai đường cong. Cắt lá thành các dải mỏng đứng: mỗi dải cao (mép trên − mép dưới), rộng dx. Cộng lại: S = ∫(trên − dưới) dx.
!fn -1 4 -2 6 1 1 4*x-x^2 ~x .O,0,0 .A,3,3 | Miền giữa y = 4x − x^2 (trên) và y = x (dưới), từ x = 0 đến x = 3.
::: Hai đường cong
? Diện tích miền trên hình.
4x − x^2 = x: x = 0; x = 3.
∫₀³ (3x − x^2) dx = {27//2} − 9.
= {9/2}
:::
Công thức viết |f − g| để em khỏi lo ai ở trên. Ra số âm là đã lấy ngược.
## Khi hai đường đổi chỗ
y = x^3 và y = x cắt nhau tại −1; 0; 1. Bên trái x^3 ở trên, bên phải x ở trên. Tính một lần từ −1 đến 1 được **0**, vô lí. Phải tách: {1/4} + {1/4} = {1/2}.
Vì thế luôn tìm **hết** giao điểm trong đoạn, kể cả khi đề đã cho hai cận.
| Miền giới hạn bởi | Cận |
| y = f(x), trục hoành | nghiệm f(x) = 0 |
| hai đồ thị | nghiệm f = g |
| thêm x = a, x = b | a, b và các giao điểm nằm giữa |
## Thể tích: cộng những lát tròn
Quay miền dưới y = f(x) quanh Ox. Mỗi lát là một đồng xu bán kính f(x), dày dx, thể tích πf(x)^2 dx.
::: Chiếc phễu
? Quay y = √x, 0 ≤ x ≤ 4 quanh Ox.
V = π∫₀⁴ x dx = π · 8.
= 8π
:::
Ba lỗi: quên π, quên **bình phương**, bình phương sai (√x bình phương thành x).
Hai đường cong: vật có lỗ rỗng. V = π∫(f^2 − g^2), không phải π∫(f − g)^2. Giống diện tích vành khuyên π(R^2 − r^2).
## Lát cắt không tròn
Biết diện tích lát cắt S(x) thì V = ∫S(x) dx. Bánh mì cắt lát, cái lều có mái cong: lát cắt là hình vuông, tam giác, nửa hình tròn đều được.
::: Chứng minh lại công thức hình chóp
? Đáy S₀, cao h. Ở khoảng cách x từ đỉnh, lát cắt đồng dạng tỉ số {x//h}.
S(x) = S₀ · {x^2//h^2}.
V = {S₀//h^2} · {h^3//3}.
= {1/3}S₀h
:::
Con số {1/3} em học thuộc từ lớp 8, bây giờ đã biết vì sao.
## Bài toán cổng và lều
Cổng parabol rộng 8 m, cao 6 m: đặt gốc ở giữa chân cổng, y = 6 − {3//8}x^2. Diện tích = 2∫₀⁴ (6 − {3//8}x^2) dx = 2(24 − 8) = 32 m². Mẹo: bằng {2/3} hình chữ nhật 8 × 6. Đặt trục ở giữa giúp dùng tính đối xứng.
## Bình gốm của em
Đặt một chai hoặc bình nằm ngang trên giấy, vẽ đường viền. Đo bán kính tại mỗi 2 cm. Tính π · r^2 · 2 cho từng lát rồi cộng. So với thể tích đo bằng nước. Sai lệch bao nhiêu phần trăm, và phần thành bình dày ảnh hưởng thế nào? Thử lát 1 cm.
