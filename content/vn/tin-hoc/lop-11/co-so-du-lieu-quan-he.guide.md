## Khi bảng tính bắt đầu đau đầu
Thư viện ghi mọi lần mượn vào một bảng tính. Bạn Hà mượn 12 lần, nên họ tên, lớp, số điện thoại của Hà bị gõ 12 lần. Hà đổi số. Người thủ thư sửa được 9 dòng, sót 3. Bây giờ Hà có **hai số điện thoại** và không ai biết số nào đúng.

Ý tưởng của cơ sở dữ liệu quan hệ: **mỗi sự thật chỉ ghi một lần**, ở đúng một nơi.

## Tách thành ba bảng
Bảng **DocGia**:

| MaDG | HoTen | DienThoai |
| D07 | Hà | 09xx 111 |
| D08 | Tuấn | 09xx 222 |

Bảng **MuonTra**:

| MaPhieu | MaDG | MaSach | NgayMuon |
| 501 | D07 | S3 | 4/1 |
| 502 | D07 | S9 | 6/1 |
| 503 | D08 | S3 | 9/1 |

Bảng thứ ba, Sach, có MaSach, TenSach, TacGia. Hà đổi số thì sửa **một ô** trong DocGia.

## Khoá chính và khoá ngoài
!pic vnd-haibang

- **Khoá chính**: phân biệt từng hàng. Không trùng, không trống.
- **Khoá ngoài**: trường trỏ sang khoá chính của bảng khác. MaDG trong MuonTra được trùng, vì một người mượn nhiều lần.

::: Chọn khoá chính
? Bảng DiemDanh có MaHS, Ngay, CoMat. Trường nào làm khoá chính?
MaHS lặp lại mỗi ngày.
Ngay lặp lại với mỗi học sinh.
Cặp (MaHS, Ngay) thì chỉ xuất hiện một lần.
= Khoá gồm hai trường: MaHS và Ngay
:::

## Một – nhiều, nhiều – nhiều
Một tác giả viết nhiều sách: quan hệ **một – nhiều**, đặt khoá ngoài ở phía “nhiều”. Một học sinh vào nhiều câu lạc bộ, một câu lạc bộ có nhiều học sinh: **nhiều – nhiều**, cần thêm một bảng ở giữa. MuonTra chính là bảng ở giữa của DocGia và Sach.

## Hệ quản trị canh gác giúp ta
| Bạn thử | Nó phản ứng |
| thêm độc giả trùng mã D07 | từ chối |
| ghi phiếu cho mã D99 không có thật | từ chối |
| xoá Hà khi còn phiếu mượn | từ chối hoặc hỏi lại |
| gõ chữ vào trường ngày | từ chối |

Đó gọi là **ràng buộc toàn vẹn**. Bảng tính thường không ngăn bạn làm những điều này.

## Chọn kiểu dữ liệu
Số điện thoại nên lưu bằng **chữ**: số 0 ở đầu sẽ biến mất nếu lưu bằng số, và chẳng ai cộng hai số điện thoại với nhau. Tuổi thì đừng lưu, hãy lưu **ngày sinh**: tuổi sai sau một năm, ngày sinh thì không.

## Ai được làm gì?
Học sinh tra cứu sách, thủ thư ghi phiếu, quản trị viên tạo tài khoản. Cấp quyền theo vai trò giúp một cú bấm nhầm không xoá cả thư viện. Và luôn có bản sao lưu hằng ngày.

## Thiết kế cho một quán trà sữa
Phỏng vấn một người từng bán hàng: họ cần biết điều gì vào cuối ngày? Vẽ các bảng: món, đơn hàng, chi tiết đơn… Gạch chân khoá chính, vẽ mũi tên khoá ngoài. Rồi thử phá: một đơn có ba món thì ghi ở đâu? Giá món tăng vào tháng sau, đơn cũ có bị đổi giá theo không? Sửa thiết kế cho đến khi trả lời được cả hai.
