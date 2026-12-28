## Thông tin mới làm thay đổi con số
Gieo xúc xắc, xác suất ra 6 là {1/6}. Một người nhìn trộm và nói: “Ra số chẵn”. Bây giờ chỉ còn 2; 4; 6, xác suất thành {1/3}. Đồ vật không đổi, **điều em biết** đã đổi.
!cells 1 2* 3 4* 5 6* noidx | Biết “chẵn” rồi thì chỉ còn ba ô tô màu, trong đó một ô là 6.
P(A │ B) đọc là “xác suất của A khi biết B”. Điều kiện nằm **sau** vạch.
## Thu hẹp bảng
100 học sinh:
| | Đeo kính | Không | Tổng |
| Nam | 18 | 32 | 50 |
| Nữ | 24 | 26 | 50 |
| Tổng | 42 | 58 | 100 |
- P(đeo kính) = 0,42: chia cho tất cả.
- P(đeo kính │ nữ) = {24/50} = 0,48: chỉ nhìn **hàng** nữ.
- P(nữ │ đeo kính) = {24/42} ≈ 0,57: chỉ nhìn **cột** đeo kính.
- P(nữ và đeo kính) = 0,24: chia cho tất cả.
Cùng số 24 mà bốn câu hỏi, các mẫu số khác nhau. Mẫu số chính là phần “biết rằng”.
## Công thức
P(A │ B) = {P(AB)//P(B)}. Từ đó P(AB) = P(B) · P(A │ B): nhân dọc theo nhánh cây.
!ptree T:4/10 V:6/10 ; T:3/9 V:6/9 ; T:4/9 V:5/9 | Hộp 4 bi trắng, 6 bi vàng, lấy lần lượt hai viên. Số ở tầng hai là xác suất **có điều kiện**.
P(cả hai trắng) = {4/10} · {3/9} = {2/15}.
## Từ khoá trong đề
“Biết rằng”, “trong số những người…”, “nếu đã… thì”, “của những…”: có điều kiện. “Và”, “đồng thời”, “cả hai”: giao.
::: Đọc kĩ
? 60% học sinh thích bóng đá, 25% học sinh thích cả bóng đá và cờ. Trong số các bạn thích bóng đá, bao nhiêu phần trăm thích cờ?
P(cờ │ bóng đá) = 0,25 : 0,6.
= Khoảng 41,7%
:::
## Độc lập nói bằng ngôn ngữ mới
A và B độc lập khi P(A │ B) = P(A): biết B cũng chẳng giúp gì. Ở bảng trên, 0,48 ≠ 0,42 nên giới tính và việc đeo kính không độc lập **trong nhóm này**.
Không suy ra nữ đeo kính *vì* là nữ. Số liệu của 100 người chỉ nói về liên hệ.
## Đảo điều kiện là đổi câu hỏi
P(có mây │ mưa) gần bằng 1. P(mưa │ có mây) thì nhỏ hơn nhiều. “Đa số vụ tai nạn xảy ra gần nhà” không có nghĩa là gần nhà nguy hiểm hơn: người ta đi gần nhà nhiều hơn.
## Ba cánh cửa
Trò chơi: sau một trong ba cửa có quà. Em chọn một cửa. Người dẫn (biết chỗ quà) mở một cửa **trống** trong hai cửa còn lại và hỏi: đổi không? Chơi 30 lần với ba chiếc cốc: 30 lần giữ, 30 lần đổi. Ghi tần số thắng. Lập sơ đồ cây để giải thích vì sao đổi thì thắng khoảng {2/3}.
