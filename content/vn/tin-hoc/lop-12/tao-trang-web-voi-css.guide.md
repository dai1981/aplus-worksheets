## Một nội dung, trăm bộ áo
Cùng một tệp HTML, thay tệp CSS là trang đổi hẳn dáng vẻ. Báo điện tử có chế độ ban ngày và ban đêm nhờ vậy. Muốn đổi màu tiêu đề của 80 trang, bạn sửa **một dòng** trong một tệp dùng chung.

## Giải phẫu một quy tắc
```text
h1 {
  color: darkgreen;
  font-size: 28px;
}
```

**h1** là bộ chọn: áp cho ai? **color** là thuộc tính: đổi cái gì? **darkgreen** là giá trị: thành thế nào? Quên dấu chấm phẩy ở giữa thì dòng ấy **và dòng sau** cùng mất tác dụng.

## Ba loại bộ chọn
| Viết | Chọn | Dùng khi |
| p | mọi thẻ p | phong cách chung |
| .noibat | mọi phần tử class="noibat" | nhóm nhiều chỗ |
| \#menu | phần tử id="menu" | duy nhất trên trang |

Trong HTML viết `class="noibat"`, **không** có dấu chấm. Trong CSS mới có. Đây là lỗi khiến người mới ngồi tìm cả buổi.

## Ai thắng khi các quy tắc cãi nhau?
Một đoạn văn có cả class và id, ba quy tắc cùng đặt màu.

!steps thẻ (p) ; class (.noibat) ; id (menu) | Càng cụ thể càng thắng. Cùng mức thì quy tắc viết sau thắng.

::: Chữ màu gì?
? CSS: p &#123;color: black&#125; .chuy &#123;color: red&#125; p &#123;color: blue&#125;. Đoạn có class="chuy" hiện màu gì?
Hai quy tắc p: cái sau thắng, thành xanh.
.chuy cụ thể hơn p, dù viết trước.
= Đỏ
:::

## Mô hình hộp
!pic vnd-hopcss

Từ trong ra: nội dung, **padding** (đệm), **border** (viền), **margin** (lề). Padding có màu nền của phần tử, margin thì trong suốt.

Nội dung rộng 200px, padding 15px, viền 5px thì hộp chiếm 200 + 2 × 15 + 2 × 5 = 240px. Hai hộp như vậy không vừa trong khung 400px, dù 200 + 200 = 400. Khai báo `box-sizing: border-box` để độ rộng gồm luôn cả đệm và viền.

## Chữ dễ đọc
- Chữ nội dung khoảng 16px trở lên trên điện thoại.
- `line-height: 1.5` cho tiếng Việt, vì dấu chồng hai tầng như “ế”, “ỗ” cần chỗ thở.
- Độ tương phản đủ mạnh. Chữ xám nhạt trên nền trắng trông sang nhưng nhiều người không đọc nổi.
- Đừng chỉ dùng màu để báo lỗi: thêm chữ hoặc biểu tượng.

## Điện thoại trước đã
Phần lớn người xem dùng điện thoại. Đặt ảnh `max-width: 100%` để không tràn màn hình. Dùng *media query* để đổi bố cục khi màn hình rộng:

```text
@media (min-width: 700px) {
  .cot { width: 50%; }
}
```

## Khi CSS “không ăn”
1. Tệp có được nối bằng thẻ link không? Đúng tên không?
2. Bấm F12, chọn phần tử, xem quy tắc nào bị **gạch ngang**: nó đã thua.
3. Trình duyệt còn giữ bản cũ? Tải lại với Ctrl + F5.

## Ba bộ áo cho một bài thơ
Viết trang HTML có một bài ca dao, tên người sưu tầm và một ảnh do em chụp. Không động vào HTML nữa. Làm ba tệp CSS: “giấy dó”, “đêm khuya”, “báo tường học sinh lớp 1”. Mời năm người chọn bộ dễ đọc nhất trên **điện thoại**. Bộ em thích nhất có trùng với bộ họ chọn không?
