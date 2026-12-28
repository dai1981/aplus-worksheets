## Đỉnh đồi chưa chắc cao nhất
Trong công viên có một ngọn đồi, nhưng cổng phía bắc lại nằm trên sườn núi còn cao hơn. Muốn biết chỗ **cao nhất công viên** thì phải so đỉnh đồi với các cổng. Trên đoạn [a; b], các “cổng” là hai đầu mút.
!fn -2 4 -6 6 1 1 (x^3-3*x^2+4)/2@-1.5:3.5 .C,0,2 .D,2,0 | Trên [−1,5; 3,5], cực đại C(0; 2) không phải giá trị lớn nhất, đầu mút phải còn cao hơn.
## Cách làm trên một đoạn
1. Tính f′, giải f′ = 0, giữ nghiệm **trong** (a; b).
2. Tính f tại các nghiệm ấy và tại a, b.
3. So sánh.
Không cần lập bảng biến thiên, không cần biết đâu là cực đại.
::: Có nghiệm nằm ngoài
? f(x) = x^3 − 6x^2 + 9x + 1 trên [2; 5]
f′ = 3(x − 1)(x − 3), chỉ giữ x = 3.
f(2) = 3; f(3) = 1; f(5) = 21.
= Lớn nhất 21, nhỏ nhất 1
:::
x = 1 không thuộc [2; 5], tính f(1) = 5 là thừa và có thể gây nhầm.
## Trên khoảng hay nửa khoảng
Không có đầu mút để thử, **phải** lập bảng biến thiên và tính giới hạn. y = x + {4/x} trên (0; +∞): cực tiểu tại x = 2, giá trị 4, đó là nhỏ nhất. Không có giá trị lớn nhất vì y tiến ra +∞.
y = {1/x} trên (0; 1] có giá trị nhỏ nhất 1, không có lớn nhất.
## Mô hình hoá: phần được nhiều điểm nhất
!flow Đặt_ẩn,_điều_kiện ; Viết_hàm_một_biến ; Đạo_hàm,_bảng ; Trả_lời_có_đơn_vị | Bước hai là bước khó nhất.
::: Chiếc hộp từ tấm bìa
? Tấm bìa vuông cạnh 24 cm, cắt bốn góc bốn hình vuông cạnh x rồi gập lên. x bằng bao nhiêu thì hộp không nắp có thể tích lớn nhất?
V = x(24 − 2x)^2, 0 < x < 12.
V′ = (24 − 2x)(24 − 6x) = 0: x = 4 (loại x = 12).
V(4) = 4 · 256.
= x = 4 cm; V = 1024 cm³
:::
Cắt **hai** góc trên mỗi cạnh nên phải là 24 − 2x, không phải 24 − x.
::: Lon nước tiết kiệm
? Lon hình trụ 330 cm³, muốn vỏ ít nhất.
h = {330//πr^2}. S = 2πr^2 + {660//r}.
S′ = 4πr − {660//r^2} = 0, r^3 = {165//π}.
= r ≈ 3,74 cm; h ≈ 7,5 cm = 2r
:::
Hai biến r, h phải rút còn **một** nhờ điều kiện thể tích.
## Lợi nhuận
Doanh thu trừ chi phí. Chỗ lợi nhuận lớn nhất là chỗ doanh thu cận biên bằng chi phí cận biên. Nếu x là số sản phẩm mà nghiệm lẻ như 37,6 thì so f(37) với f(38).
## Kiểm tra bằng bảng giá trị
Lấy vài giá trị quanh đáp số: V(3) = 972, V(4) = 1024, V(5) = 980. Yên tâm.
## Phát từ bờ sông tới hồ
Người cứu hộ chạy trên cát 6 m/giây, bơi 2 m/giây. Vẽ một bãi biển trên giấy: người cứu hộ cách mép nước 0 m, nạn nhân cách bờ 40 m và lệch 60 m dọc bờ. Đặt x là chỗ nhảy xuống nước. Lập hàm thời gian, tìm x. So thời gian với đường bơi thẳng ngay. Vì sao chạy nhiều hơn lại nhanh hơn?
