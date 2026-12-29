## Nói điều muốn, không nói cách làm
Trong Python bạn dặn từng bước: đi hết danh sách, nếu… thì… Trong SQL bạn chỉ mô tả **kết quả**: “cho tôi tên các bạn lớp 11A1 có điểm từ 8”. Hệ quản trị tự tìm cách nhanh nhất.

Bảng HocSinh dùng cho cả bài:

| MaHS | HoTen | Lop | Diem |
| 1 | An | 11A1 | 8.5 |
| 2 | Bích | 11A2 | 7 |
| 3 | Cường | 11A1 | 6.5 |
| 4 | Dung | 11A2 | 9 |
| 5 | Em | 11A1 | 8 |

## Viết một đằng, chạy một nẻo
```sql
SELECT HoTen, Diem
FROM HocSinh
WHERE Lop = '11A1'
ORDER BY Diem DESC
```

Bạn viết SELECT trước, nhưng hãy **đọc** theo thứ tự: FROM (lấy bảng), WHERE (giữ hàng 1, 3, 5), SELECT (giữ hai cột), ORDER BY (xếp 8.5, 8, 6.5).

Kết quả: An 8.5; Em 8; Cường 6.5.

## WHERE: những cái bẫy nhỏ
| Muốn | Viết |
| đúng lớp 11A2 | Lop = ’11A2’ |
| tên bắt đầu bằng C | HoTen LIKE ’C%’ |
| điểm từ 7 đến 8 | Diem BETWEEN 7 AND 8 |
| chưa có điểm | Diem IS NULL |

Chữ có nháy đơn, số không nháy. BETWEEN **gồm cả hai đầu**. Viết `Diem = NULL` thì không bao giờ tìm được gì.

::: AND với OR không có ngoặc
? WHERE Lop = ’11A1’ OR Lop = ’11A2’ AND Diem >= 8 cho ra ai?
AND được xét trước: lớp 11A2 và điểm từ 8, chỉ có Dung.
OR thêm vào **mọi** bạn 11A1, kể cả Cường 6.5.
= An, Cường, Dung, Em
:::

Muốn điểm từ 8 áp dụng cho cả hai lớp, phải viết (Lop = ’11A1’ OR Lop = ’11A2’) AND Diem >= 8.

## Đếm và gom nhóm
```sql
SELECT Lop, COUNT(*), AVG(Diem)
FROM HocSinh
GROUP BY Lop
```

11A1: 3 bạn, trung bình (8,5 + 6,5 + 8) : 3 ≈ 7,67. 11A2: 2 bạn, trung bình 8. GROUP BY gom các hàng cùng lớp thành **một** hàng kết quả. Vì vậy không thể lấy thêm HoTen: ba bạn thì hiện tên ai?

## Nối hai bảng
```sql
SELECT DocGia.HoTen, Sach.TenSach
FROM MuonTra
INNER JOIN DocGia ON MuonTra.MaDG = DocGia.MaDG
INNER JOIN Sach ON MuonTra.MaSach = Sach.MaSach
```

Quên ON là mỗi phiếu ghép với **mọi** độc giả: 100 phiếu và 50 độc giả thành 5000 dòng vô nghĩa.

## Ba lệnh thay đổi dữ liệu
```sql
UPDATE HocSinh SET Diem = 7.5 WHERE MaHS = 2
```

Bỏ WHERE đi thì cả trường được 7,5 điểm. Thói quen cứu mạng: viết `SELECT * … WHERE …` trước, xem có đúng hàng mình định sửa không, rồi mới đổi thành UPDATE hay DELETE.

## Vì sao không ghép chuỗi người dùng gõ vào câu lệnh?
Có người gõ vào ô tìm kiếm một mẩu SQL thay vì tên. Nếu chương trình ghép thẳng vào, câu lệnh lạ sẽ chạy. Đó là lỗi *SQL injection*. Lập trình viên dùng **tham số** để dữ liệu mãi chỉ là dữ liệu.

## Phỏng vấn cơ sở dữ liệu
Tạo bảng 12 hàng về phim, cầu thủ hoặc món ăn. Viết năm câu hỏi bằng tiếng Việt, từ dễ đến khó, câu cuối phải cần GROUP BY. Trao cho bạn: bạn viết SQL, bạn khác đoán kết quả bằng tay, rồi mới chạy. Câu nào ba người ra ba đáp án? Thường đó là câu tiếng Việt **chưa rõ**, chứ không phải SQL sai.
