## Đường nhựa rộng và ngõ hẹp
Giờ tan tầm, ngõ hẹp ít xe qua được, đường lớn thì nhiều. **Điện trở** là độ “chật” của dây dẫn, hiệu điện thế là lực thúc xe chạy, cường độ là số xe qua mỗi giây. Thúc mạnh gấp đôi thì dòng gấp đôi; ngõ chật gấp đôi thì dòng còn một nửa.

## Đọc đồ thị U – I
!fn 0 12 0 1.5 2 0.25 x/10 x/20 .A,6,0.6 .B,6,0.3 | Trục ngang: U (V). Trục đứng: I (A)

Đường thẳng qua gốc: R không đổi. Đường **dốc hơn** cho nhiều dòng hơn, nên điện trở **nhỏ hơn**. Tại A: 6 : 0,6 = 10 Ω. Tại B: 6 : 0,3 = 20 Ω.

## Điện trở của một sợi dây
R = ρ · l : S. Dài gấp đôi thì R gấp đôi. **Đường kính** gấp đôi thì tiết diện gấp bốn, R còn một phần tư: chỗ này nhiều bạn mất điểm.

::: Dây đồng từ trụ điện vào nhà
? Dây đồng (ρ = 1,7 · 10^−8 Ω·m) dài 100 m, tiết diện 2 mm². Tính R.
S = 2 · 10^−6 m².
R = 1,7 · 10^−8 · 100 chia cho 2 · 10^−6.
= 0,85 Ω
:::

## Hai kiểu mắc, đoán trước khi tính
| | Nối tiếp | Song song |
| R tương đương | **lớn hơn** cái lớn nhất | **nhỏ hơn** cái nhỏ nhất |
| giống như | ngõ dài thêm | mở thêm ngõ |
| U chia | theo tỉ lệ R | không chia |
| I chia | không chia | ngược với R |

Tính ra kết quả trái với hai dòng đầu thì chắc chắn sai.

::: Mạch hỗn hợp
? R₁ = 4 Ω nối tiếp với cụm R₂ = 6 Ω song song R₃ = 12 Ω. Nguồn 12 V. Tìm I qua mỗi điện trở.
Cụm song song: 6 · 12 : 18 = 4 Ω.
Toàn mạch: 4 + 4 = 8 Ω.
I = 12 : 8 = 1,5 A, cũng là dòng qua R₁.
U cụm: 1,5 · 4 = 6 V.
I₂ = 6 : 6 = 1 A. I₃ = 6 : 12 = 0,5 A.
= 1,5 A; 1 A; 0,5 A. Kiểm tra: 1 + 0,5 = 1,5
:::

Trình tự luôn là: gom từ **trong ra ngoài** để tìm I tổng, rồi đi **từ ngoài vào trong** để tìm từng nhánh.

## Biến trở ở khắp nhà
Núm âm lượng, đèn mờ sáng, cần ga xe điện đều đổi điện trở để đổi dòng. Khi kéo con chạy, hỏi: *đoạn dây có dòng đi qua dài thêm hay ngắn lại?*

## Đoản mạch
Nối tắt hai cực bằng dây: R gần 0, I cực lớn, dây nóng đỏ. Đây là nguyên nhân của rất nhiều vụ cháy nhà. Aptomat sẽ nhảy; đừng bật lại khi chưa tìm ra chỗ chập.

## Ruột bút chì làm biến trở
Chuốt bút chì hai đầu, nối với pin 4,5 V và đèn LED qua kẹp cá sấu. Kẹp một đầu cố định, trượt đầu kia. Ghi độ sáng theo **chiều dài** ruột chì có dòng qua. Rồi vẽ thật đậm một vệt chì trên giấy: nó có dẫn điện được không?
