## Cộng những lát mỏng
Xe chạy vận tốc thay đổi. Chia thời gian thành từng lát rất mỏng, trong mỗi lát vận tốc gần như không đổi, quãng đường là v · Δt: một hình chữ nhật gầy. Cộng lại hết, cho lát mỏng mãi, được đúng **diện tích dưới đồ thị**. Kí hiệu ∫ là chữ S kéo dài, S của “tổng”.
!fn 0 5 0 8 1 1 -0.5*x^2+2*x+4 .A,1,5.5 .B,4,4 | Diện tích dưới đường cong từ x = 1 đến x = 4 là ∫₁⁴ f(x) dx.
## Cầu nối kì diệu
Newton và Leibniz: không cần cộng vô số lát, chỉ cần một nguyên hàm F, rồi lấy F(b) − F(a). Trên trừ dưới.
::: Tính trực tiếp
? ∫₁³ (3x^2 − 2x) dx
F(x) = x^3 − x^2.
F(3) = 27 − 9 = 18; F(1) = 0.
= 18
:::
Không cần C: C − C triệt tiêu. Đặt F(a) trong **ngoặc** khi trừ, nhất là khi F(a) âm.
Kết quả là một số, không còn x.
## Các luật
| Luật | Lời |
| ∫ₐᵃ f = 0 | không đi đâu cả |
| ∫ₐᵇ f = −∫ᵇₐ f | đổi cận, đổi dấu |
| ∫₁⁵ = ∫₁³ + ∫₃⁵ | ghép hai chặng |
| ∫(2f − 3g) = 2∫f − 3∫g | tách tổng, đưa số ra ngoài |
Không có luật cho tích f · g.
::: Chỉ dùng luật
? ∫₀⁶ f = 10, ∫₀⁴ f = 7. Tính ∫₄⁶ (2f(x) + 1) dx.
∫₄⁶ f = 10 − 7 = 3.
2 · 3 + (6 − 4) · 1.
= 8
:::
∫₄⁶ 1 dx bằng **độ dài** đoạn, 2, không phải 1.
## Tích phân có thể âm
∫₀² (x − 2) dx = −2. Đồ thị nằm dưới Ox nên tích phân âm. ∫ từ 0 đến 2π của sin x bằng 0: phần trên và phần dưới triệt tiêu. Muốn diện tích thì cần giá trị tuyệt đối, bài sau sẽ nói.
::: Có giá trị tuyệt đối
? ∫₀³ |x − 1| dx
Tách tại x = 1. Từ 0 đến 1: ∫(1 − x) = 0,5. Từ 1 đến 3: ∫(x − 1) = 2.
= 2,5
:::
Kiểm tra bằng hai tam giác: {1/2} · 1 · 1 + {1/2} · 2 · 2 = 2,5.
## Mẹo dùng hình học
∫₀² √(4 − x^2) dx là diện tích {1/4} hình tròn bán kính 2: π. Có khi vẽ hình nhanh hơn tính.
## Ý nghĩa: tích phân của tốc độ là lượng thay đổi
Nếu f là tốc độ (lít/phút), ∫ₐᵇ f là **lượng thay đổi** từ a đến b (lít), chưa phải lượng nước đang có. Muốn lượng đang có thì cộng lượng ban đầu. Đơn vị: đơn vị của f nhân đơn vị của x.
## Đếm ô vuông
Vẽ y = {1//4}x^2 với 0 ≤ x ≤ 4 trên giấy kẻ ô nhỏ. Đếm ô dưới đường cong (ô bị cắt tính nửa). So với ∫₀⁴ {1//4}x^2 dx = {16/3} ≈ 5,33. Rồi chia thành 4, 8, 16 hình chữ nhật và tính tổng bằng bảng tính. Sai số giảm theo quy luật nào?
