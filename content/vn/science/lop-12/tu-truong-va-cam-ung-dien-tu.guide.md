## Sức hút trong phòng chụp MRI
Máy MRI có từ trường khoảng 1,5–3 T, mạnh hơn từ trường Trái Đất hàng chục nghìn lần. Người ta từng thấy bình oxygen thép bay vào máy. Trước khi chụp phải bỏ hết đồ kim loại là vì thế.

## Lực từ: góc nào, tay nào?
!draw 340 150 ; o 40 30 7 W ; o 40 30 2 K ; o 90 30 7 W ; o 90 30 2 K ; o 140 30 7 W ; o 140 30 2 K ; o 40 110 7 W ; o 40 110 2 K ; o 90 110 7 W ; o 90 110 2 K ; o 140 110 7 W ; o 140 110 2 K ; > 14,70 166,70 R "I" ; > 90,72 90,98 G ; t 106 92 "F" 14 G ; t 256 50 "B hướng ra ngoài" 13 K ; t 256 74 "I sang phải" 13 R ; t 256 98 "F xuống dưới" 13 G

**Bàn tay trái**: B xuyên lòng bàn tay, bốn ngón theo I, ngón cái là F. Góc θ trong F = BIl sin θ là góc giữa **dây và B**; còn α trong Φ = BS cos α là góc giữa **pháp tuyến và B**. Đề hay cho góc với *mặt phẳng*: phải lấy phụ nhau.

::: Khung dây nghiêng
? Khung 100 vòng, S = 20 cm², B = 0,5 T hợp với **mặt phẳng** khung góc 30°. Từ thông qua khung?
α = 90° − 30° = 60°.
100 · 0,5 · 0,002 · 0,5 = 0,05.
= 0,05 Wb
:::

## Lenz: bản tính chống đối
Đưa nam châm vào, cuộn dây biến thành nam châm **đẩy** ra. Rút ra, nó **hút** lại. Nếu ngược lại, nam châm sẽ tự tăng tốc mãi: năng lượng từ hư không.

::: Suất điện động
? Khung trên quay cho từ thông về 0 trong 0,02 s. e trung bình?
0,05 : 0,02 = 2,5.
= 2,5 V
:::

Thả nam châm trong ống đồng: rơi chậm như trong mật ong. Phanh điện từ của tàu cao tốc dùng đúng hiệu ứng này.

## Xoay chiều: số ghi và đỉnh
220 V là giá trị **hiệu dụng**. Đỉnh: 220 · √2 ≈ 311 V. Vật cách điện phải chịu được đỉnh. Công suất trung bình tính bằng giá trị hiệu dụng, như dòng một chiều.

## Từ Sơn La về Hà Nội
!flow turbine=máy_phát:_15_kV ; storm=tăng_lên_500_kV ; nest=hạ_dần ; house=220_V

::: Hao phí trên đường dây
? Tải 100 MW bằng 500 kV, dây 10 Ω. Hao phí? Nếu tải bằng 50 kV thì sao?
I = 10^8 : (5 · 10^5) = 200 A.
200² · 10 = 400 000 W, tức là 0,4%.
50 kV: I gấp 10, hao phí gấp 100: 40 MW.
= 0,4% và 40%
:::

Máy biến áp lí tưởng: U lên thì I **xuống** cùng tỉ lệ. Lõi ghép lá mỏng để giảm dòng Foucault.

## Đúng hay sai?
- “Dây dẫn song song với B chịu lực lớn nhất.” → **Sai**, bằng 0.
- “Từ thông lớn thì suất điện động lớn.” → **Sai**, phải *biến thiên* nhanh. Lúc Φ cực đại thì e = 0.
- “Máy biến áp làm đổi tần số.” → **Sai**.
- “Điện từ trường lan truyền thành sóng, không cần môi trường.” → **Đúng**.

## Cuộn dây nhảy
Quấn cuộn dây trên lõi sắt, nối nguồn xoay chiều **6 V** của phòng thí nghiệm. Lồng vòng nhôm vào, bật: vòng nảy lên. Thử vòng có **khe hở**, vòng đồng, vòng nhựa. Giải thích từng trường hợp bằng định luật Lenz trong ba câu.
