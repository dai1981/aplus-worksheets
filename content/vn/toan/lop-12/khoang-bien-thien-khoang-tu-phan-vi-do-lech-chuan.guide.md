## Hai nhà vườn, cùng một giá trị trung bình
Hai nhà vườn đều có quả nặng trung bình 300 g. Vườn A: quả nào cũng khoảng 290 đến 310. Vườn B: có quả 200, có quả 400. Siêu thị muốn mua của ai? Số trung bình không trả lời được. Cần đo **độ phân tán**.
| Khối lượng (g) | [200; 250) | [250; 300) | [300; 350) | [350; 400) |
| Vườn A | 2 | 18 | 18 | 2 |
| Vườn B | 10 | 10 | 10 | 10 |
## Khoảng biến thiên: nhanh nhưng dễ bị lừa
R = 400 − 200 = 200 cho **cả hai** vườn. Chỉ một quả lạc loài đã kéo R ra. Hơn nữa từ bảng ghép nhóm ta chỉ biết đầu mút nhóm, nên R là số ước lượng, thường lớn hơn thật.
Nhóm đầu hoặc cuối có tần số 0 thì bỏ qua.
## Khoảng tứ phân vị: nhìn 50% ở giữa
Vườn A, n = 40. Q₁ ở vị trí 10, trong nhóm [250; 300): 250 + {10 − 2//18} · 50 ≈ 272,2. Q₃ ở vị trí 30, trong nhóm [300; 350): 300 + {30 − 20//18} · 50 ≈ 327,8. Δ_Q ≈ 55,6.
Vườn B: Q₁ = 250, Q₃ = 350, Δ_Q = 100.
!box 200 400 50 A:200,272.2,300,327.8,400 B:200,250,300,350,400 | Hộp của A hẹp hơn hẳn, dù hai râu dài như nhau.
Trong ngoặc lấy vị trí **trừ tần số tích luỹ của các nhóm trước**, không trừ tần số của chính nhóm đó.
## Phương sai và độ lệch chuẩn
::: Vườn A
? Giá trị đại diện 225; 275; 325; 375, trung bình 300.
Độ lệch: −75; −25; 25; 75.
s^2 = (2 · 5625 + 18 · 625 + 18 · 625 + 2 · 5625) : 40 = 45 000 : 40 = 1125.
= s = √1125 ≈ 33,5 g
:::
Vườn B: (10 · 5625 + 10 · 625 + 10 · 625 + 10 · 5625) : 40 = 3125, s ≈ 55,9 g. Vườn A đều quả hơn.
Có hai công thức: trung bình của bình phương độ lệch, hoặc “trung bình của x^2 trừ bình phương của trung bình”. Công thức sau ít bước hơn nhưng số lớn, dễ bấm nhầm. Phương sai ra số âm thì chắc chắn sai.
## Chọn thước đo nào?
| Tình huống | Nên dùng |
| cần một con số thật nhanh | R |
| có giá trị bất thường | Δ_Q |
| số liệu cân đối, so hai nhóm | s |
So hai nhóm khác đơn vị hoặc khác hẳn độ lớn thì độ lệch chuẩn không so trực tiếp được.
## Giá trị bất thường
Nằm ngoài [Q₁ − 1,5Δ_Q; Q₃ + 1,5Δ_Q]. Với vườn A: 272,2 − 83,4 = 188,8 và 327,8 + 83,4 = 411,2. Quả 420 g là bất thường, đáng cân lại.
## Rủi ro khi đầu tư
Hai cổ phiếu cùng lãi trung bình 1% mỗi tuần, độ lệch chuẩn 2% và 6%. Người ta gọi loại thứ hai “rủi ro” hơn: có tuần lãi nhiều, có tuần lỗ nhiều. Con số chỉ mô tả quá khứ, không hứa hẹn tương lai.
## Thời gian phản xạ
Thả thước cho bạn bắt, ghi số xăng-ti-mét 20 lần cho mỗi tay. Ghép nhóm 5 cm, tính s cho tay thuận và tay không thuận. Tay nào nhanh hơn (trung bình) và tay nào **ổn định** hơn (độ lệch chuẩn)? Hai câu trả lời có giống nhau không?
