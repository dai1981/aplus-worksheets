## Đi chợ với 200 nghìn
Cam 40 nghìn một cân, táo 50 nghìn một cân. Mua x cân cam, y cân táo: 40x + 50y ≤ 200. Mỗi **điểm** (x; y) là một cách mua. Những cách mua đủ tiền tạo thành cả một vùng.
!fn 0 6 0 5 1 1 <4-0.8*x | Đường thẳng 4x + 5y = 20: dùng hết đúng 200 nghìn. Phần tô là những cách mua đủ tiền.
## Ba bước vẽ miền nghiệm
1. Vẽ đường ax + by = c. Có dấu bằng thì nét **liền**, không có thì nét **đứt**.
2. Chọn điểm thử không nằm trên đường, thường là O(0; 0).
3. Đúng thì lấy nửa mặt phẳng chứa điểm thử, sai thì lấy nửa kia.
Với 2x − y > 0, đường thẳng đi qua O nên phải thử điểm khác, ví dụ (1; 0): 2 > 0, đúng.
Đừng đoán “dấu < thì phía dưới”. Với x − 2y < 4, thử O: 0 < 4 đúng, và O nằm phía **trên** đường thẳng.
## Hệ: giao các miền
Miền nghiệm của hệ là phần chung. Quy ước SGK: gạch bỏ phần **không** là nghiệm, phần còn trắng là đáp án. Hãy ghi chú rõ em gạch hay tô phần nào.
Bài toán thực tế thường có x ≥ 0, y ≥ 0. Quên hai điều này thì miền chạy sang số âm.
## Bài toán tối ưu
F = ax + by đạt giá trị lớn nhất và nhỏ nhất tại **đỉnh** của miền đa giác. Vì sao? Dịch đường F = hằng số song song với chính nó, chỗ cuối cùng còn chạm miền là một đỉnh (hoặc cả một cạnh).
::: Xưởng bánh
? Mỗi hộp bánh dẻo cần 2 giờ công, 1 kg bột, lãi 40 nghìn. Mỗi hộp bánh nướng cần 1 giờ công, 1 kg bột, lãi 30 nghìn. Có 10 giờ công, 7 kg bột. Làm bao nhiêu để lãi nhiều nhất?
Ràng buộc: 2x + y ≤ 10; x + y ≤ 7; x, y ≥ 0.
Đỉnh: (0; 0), (5; 0), (3; 4), (0; 7).
F = 40x + 30y: 0; 200; 240; 210.
= 3 hộp dẻo, 4 hộp nướng, lãi 240 nghìn đồng
:::
Đỉnh (3; 4) là giao của hai đường: giải hệ 2x + y = 10 và x + y = 7.
Lập bảng “mỗi hộp tốn gì” trước khi viết bất phương trình. Mỗi nguồn lực cho một dòng.
| | Dẻo | Nướng | Có |
| giờ công | 2 | 1 | 10 |
| bột (kg) | 1 | 1 | 7 |
| lãi (nghìn) | 40 | 30 | |
Dòng lãi không phải ràng buộc, nó là F.
## Khi nghiệm phải là số nguyên
Đỉnh có toạ độ lẻ như (2,5; 4,2) mà x là số hộp thì phải xét các điểm nguyên gần đó trong miền. Làm tròn bừa có thể rơi ra ngoài.
## Thực đơn 100 nghìn
Chọn hai món ăn vặt có ghi giá và năng lượng trên bao bì. Đặt x, y là số gói. Viết ràng buộc: tiền tối đa 100 nghìn, năng lượng ít nhất 800 kcal, mỗi loại không quá 6 gói. Vẽ miền nghiệm và tìm cách mua rẻ nhất. Điểm nào trong miền em thật sự muốn chọn, và vì sao toán chưa nói hết?
