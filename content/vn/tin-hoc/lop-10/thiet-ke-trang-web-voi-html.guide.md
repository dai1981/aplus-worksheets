## Bộ xương của trang web
HTML không nói trang **đẹp** thế nào. Nó nói mỗi phần **là gì**: đây là tiêu đề, đây là đoạn văn, đây là danh sách. Trình đọc màn hình cho người khiếm thị và máy tìm kiếm dựa vào đúng những lời nói ấy.

## Khung tối thiểu
```html
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <title>Gốm Chu Đậu</title>
</head>
<body>
  <h1>Gốm Chu Đậu</h1>
  <p>Một làng gốm cổ ở Hải Dương cũ.</p>
</body>
</html>
```

- **head** là phần hậu trường: người xem không thấy, trừ title trên thẻ trình duyệt.
- **body** là sân khấu.
- Thiếu dòng `charset="utf-8"`, chữ “gốm” có thể biến thành những kí tự kì lạ.

## Thẻ lồng nhau như hộp trong hộp
Mở sau thì đóng trước.

| Viết | Đúng? |
| &lt;p&gt;Rất &lt;b&gt;đẹp&lt;/b&gt;&lt;/p&gt; | đúng |
| &lt;p&gt;Rất &lt;b&gt;đẹp&lt;/p&gt;&lt;/b&gt; | sai, hai hộp cắt nhau |

Trình duyệt cố đoán ý bạn và thường vẫn hiện ra. Vì thế lỗi này sống rất lâu mà không ai biết.

## Danh sách và bảng
```html
<ol>
  <li>Nhào đất</li>
  <li>Tạo hình</li>
  <li>Vẽ men, nung</li>
</ol>
```

Dùng **ol** khi thứ tự quan trọng, **ul** khi không. Trong bảng, **tr** là một hàng, **th** là ô tiêu đề, **td** là ô thường. Đếm số td trong mỗi tr: phải bằng nhau.

## Liên kết và ảnh
```html
<a href="lienhe.html">Liên hệ</a>
<img src="anh/binhgom.jpg" alt="Bình gốm men lam">
```

::: Vì sao ảnh không hiện?
? Trang ở thư mục web, ảnh ở web/anh/BinhGom.JPG. Em viết src="binhgom.jpg". Có mấy chỗ sai?
Thiếu thư mục: phải là anh/…
Tên khác chữ hoa: BinhGom khác binhgom trên nhiều máy chủ.
Đuôi .JPG khác .jpg cũng vì lí do ấy.
= Ba chỗ; nên đặt tên tệp toàn chữ thường, không dấu
:::

**alt** là lời thay cho ảnh khi ảnh không tải được hoặc người đọc không nhìn thấy. Hãy viết điều bức ảnh cho thấy, đừng viết “ảnh 1”.

## Đừng dùng tiêu đề để làm chữ to
h1 đến h6 là **cấp bậc**, giống chương – mục – tiểu mục. Mỗi trang nên có một h1. Muốn chữ to, đó là việc của CSS. Nhảy từ h1 xuống h4 làm người nghe bằng trình đọc màn hình bị lạc.

!pic vnd-trangweb

## Trang giới thiệu quê em
Vẽ trước trên giấy: đâu là h1, đâu là danh sách, ảnh nào, liên kết nào. Rồi viết hai trang nối với nhau: “Món ngon” và “Đường đi”. Cuối cùng tắt ảnh trong trình duyệt và đọc lại trang: người không nhìn thấy ảnh có hiểu được không? Mọi ảnh phải do em chụp hoặc được phép dùng, có ghi nguồn.
