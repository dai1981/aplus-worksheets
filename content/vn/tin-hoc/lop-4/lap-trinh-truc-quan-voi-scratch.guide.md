## Sân khấu và diễn viên
Trong Scratch, màn hình là **sân khấu**. Chú mèo là **nhân vật**. Bạn là đạo diễn: bạn ghép các khối lệnh thành kịch bản, nhân vật làm theo.

Khối bao giờ cũng bắt đầu bằng một **sự kiện**, thường là khi bấm vào lá cờ xanh. Quên khối này thì bấm cờ mãi nhân vật vẫn đứng yên.

```blocks
khi bấm vào lá cờ
nói “Xin chào!”
di chuyển 50 bước
nói “Tạm biệt!”
| Chạy từ trên xuống, từng khối một.
```

## Vẽ hình vuông: cách dài và cách ngắn
Cách dài cần tám khối: đi, xoay, đi, xoay, đi, xoay, đi, xoay. Nhìn kĩ thì thấy một cặp lặp lại bốn lần.

```blocks
khi bấm vào lá cờ
đặt bút xuống
lặp lại 4 lần
  di chuyển 50 bước
  xoay phải 90 độ
```

!draw 220 150 ; - 60,30 160,30 160,120 60,120 60,30 B 4 ; o 60 30 5 R ; t 110 18 "50 bước" 12 K ; t 190 40 "xoay 90°" 12 O ; > 160,46 160,70 O | Sau bốn lần, nhân vật về đúng chỗ xuất phát và nhìn đúng hướng cũ.

Muốn hình vuông to hơn, bạn đổi **mấy con số**? Chỉ một: 50. Với cách dài thì phải sửa bốn chỗ.

## Vì sao xoay 90 độ mà không phải số khác?
Đi hết một vòng quanh hình, nhân vật quay tổng cộng đúng một vòng tròn: 360 độ. Bốn góc thì mỗi lần xoay 360 : 4 = 90 độ.

::: Tam giác đều
? Vẽ tam giác có ba cạnh bằng nhau thì mỗi lần xoay bao nhiêu độ?
Có 3 lần xoay, tổng là 360 độ.
360 : 3 = 120
= 120 độ
:::

Nhiều bạn xoay 60 độ vì nhớ góc của tam giác là 60 độ. Thử chạy sẽ thấy: 60 độ cho ra hình sáu cạnh chưa vẽ xong!

## Lặp trong lặp
```blocks
khi bấm vào lá cờ
lặp lại 3 lần
  nói “Vòng mới”
  lặp lại 2 lần
    vỗ tay
| “Vòng mới” được nói 3 lần, vỗ tay 6 lần.
```

Hãy lấy ngón tay chỉ vào khối và đọc to. Hết vòng trong mới sang vòng ngoài tiếp theo.

## Bên trong hay bên ngoài?
| Đặt khối “nói Xong” | Kết quả |
| bên trong khối lặp 4 lần | nói 4 lần |
| bên dưới khối lặp | nói 1 lần, lúc cuối |

Khi chương trình làm việc gì đó quá nhiều hoặc quá ít lần, đây là chỗ đầu tiên nên nhìn.

## Khi mèo làm sai
Máy không sai, nó làm đúng những gì bạn ghép. Hãy thử:

1. Chạy chậm lại bằng cách thêm khối **đợi 1 giây**.
2. Đọc to từng khối khi nhân vật làm.
3. Dừng ở khối đầu tiên khác với ý bạn.

## Vườn hoa của em
Vẽ một cánh hoa bằng vài khối, rồi đặt tất cả vào khối lặp 6 lần, mỗi lần xoay 60 độ. Đổi thành 8 lần thì phải xoay bao nhiêu độ để hoa vẫn tròn? Đặt tên bông hoa của bạn, lưu lại, và cho một bạn khác đoán chương trình chỉ bằng cách nhìn hình.
