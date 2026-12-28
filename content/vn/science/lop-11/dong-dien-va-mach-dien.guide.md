## Electron bò như ốc sên
Trong dây đèn, electron trôi chưa tới 1 mm mỗi giây. Vậy sao bật công tắc đèn sáng ngay? Vì **điện trường** lan khắp dây gần bằng tốc độ ánh sáng, đẩy mọi electron cùng lúc. Giống vòi nước đã đầy sẵn: mở van là chảy.

::: Tính tốc độ trôi
? I = 1 A, S = 1 mm², đồng có n = 8,5 · 10^28 electron/m³.
v = I : (n · S · e) = 1 : (8,5 · 10^28 · 10^−6 · 1,6 · 10^−19).
= Khoảng 7 · 10^−5 m/s, tức là 0,07 mm/s
:::

## Pin cũ: điện áp đủ mà đèn không sáng
Đo pin cũ khi **hở mạch** vẫn 1,4 V. Lắp vào đèn thì tụt còn 0,8 V. Thủ phạm là **điện trở trong** r đã lớn lên.

!fn 0 10 0 14 2 2 12-1*x .Đo_hở_mạch,0,12 | Trục ngang: I (A). Trục đứng: U hai cực (V). Độ dốc là −r

::: Tìm E và r từ hai lần đo
? R = 4 Ω thì I = 2 A. R = 10 Ω thì I = 1 A.
E = 2 · (4 + r) = 1 · (10 + r).
8 + 2r = 10 + r.
= r = 2 Ω; E = 12 V
:::

## Công suất mạch ngoài lớn nhất
!fn 0 12 0 20 2 4 144*x/(x+2)^2@0.01:12 .R_=_r,2,18 | Trục ngang: R (Ω). Trục đứng: P (W), nguồn 12 V, r = 2 Ω

P lớn nhất khi **R = r**, nhưng lúc ấy hiệu suất chỉ 50%. Loa và ăng-ten cần P lớn; lưới điện cần hiệu suất cao nên R phải lớn hơn r rất nhiều.

Mỗi giá trị P dưới đỉnh ứng với **hai** giá trị R, tích của chúng bằng r².

## Kim loại nóng cản nhiều, bán dẫn nóng cản ít
| | Nhiệt độ tăng | Dùng làm |
| kim loại | R tăng | dây tóc, nhiệt kế platinum |
| nhiệt điện trở NTC | R **giảm** | cảm biến trong tủ lạnh, pin điện thoại |

Bóng đèn sợi đốt hay cháy đúng lúc **bật**: dây tóc lạnh có R nhỏ, dòng ban đầu lớn gấp khoảng mười lần.

## Ghép nguồn
Nối tiếp: E cộng, r cộng (đèn pin). Song song các nguồn giống nhau: E giữ nguyên, r chia nhỏ, dùng lâu hơn. Lắp ngược một viên pin thì E của nó bị **trừ**, và nó có thể phồng, chảy nước.

## Đọc pin điện thoại
**5000 mAh** là điện lượng: 5 A · 3600 s = 18 000 C. Nhân điện áp 3,85 V được khoảng 69 000 J, tức là 19 Wh. Sạc dự phòng trên 100 Wh thường không được mang lên máy bay nếu không xin phép.

## Khám sức khoẻ cho pin
Với một pin, một biến trở, vôn kế và ampe kế, đo 6 cặp (I, U). Vẽ đường thẳng, kéo dài để đọc E và tính r. Làm với pin mới và pin sắp hết. Đại lượng nào thay đổi nhiều hơn? Viết một câu khuyên người thân cách thử pin cho đúng.
