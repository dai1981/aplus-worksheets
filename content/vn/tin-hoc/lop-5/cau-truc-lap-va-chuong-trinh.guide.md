## Ba kiểu lặp trong đời thường
!pics bell=12_tiếng spoon=đến_khi_tan duck=mãi_mãi

- “Gõ **mười hai** tiếng chuông”: biết trước số lần.
- “Khuấy **cho đến khi** đường tan”: chưa biết mấy lần, nhưng biết lúc nào dừng.
- “Vịt cứ bơi **mãi**”: không dừng, cho đến khi ta tắt chương trình.

| Khối | Dùng khi |
| lặp lại … lần | đếm được trước |
| lặp cho đến khi … | có dấu hiệu dừng |
| lặp mãi | nhân vật nền, nhạc, kiểm tra va chạm |

## Bảng theo dõi: vũ khí bí mật
```blocks
đặt x thành 3
lặp lại cho đến khi x > 12
  thay đổi x một lượng 4
nói x
```

| Vòng | x > 12 ? | x sau vòng |
| 1 | 3: chưa | 7 |
| 2 | 7: chưa | 11 |
| 3 | 11: chưa | 15 |
| – | 15: rồi, dừng | |

Kết quả nói ra là 15, **không phải 12**. Vòng lặp không dừng ở số ta viết, mà dừng ở số đầu tiên vượt qua nó.

## Kiểm tra trước, làm sau
Máy hỏi điều kiện **ở đầu mỗi vòng**. Nếu ngay từ đầu x đã là 20 thì khối bên trong không chạy lần nào. Điều này nhiều người quên.

::: Con ếch dưới giếng
? Ếch ở độ sâu 10 mét. Mỗi lần nhảy lên 3 mét. Nhảy mấy lần thì ra khỏi giếng?
Độ sâu: 10, sau lần 1 còn 7, lần 2 còn 4, lần 3 còn 1.
Lần 4: chỉ cần 1 mét là ra.
= 4 lần
:::

## Lồng nhau: kim giờ và kim phút
Kim phút quay hết một vòng thì kim giờ mới nhích một nấc. Vòng trong chạy **xong hẳn** rồi vòng ngoài mới sang lượt mới.

```blocks
lặp lại 4 lần
  lặp lại 5 lần
    đóng dấu ngôi sao
    di chuyển 20 bước
  xuống hàng mới
| 4 hàng, mỗi hàng 5 ngôi sao: 20 ngôi sao.
```

## Lặp mà không bao giờ dừng
Bạn viết: lặp cho đến khi x = 10, mỗi lần tăng 3, bắt đầu từ 0. x đi qua 9 rồi 12. Nó **nhảy qua** số 10 và chạy mãi! Dùng x > 9 thì an toàn hơn.

## Ghép thành trò chơi hoàn chỉnh
Một trò chơi nhỏ thường có đủ ba cấu trúc:

1. **Tuần tự**: chuẩn bị, đặt điểm về 0, đưa nhân vật về giữa.
2. **Lặp**: chơi cho đến khi hết giờ.
3. **Rẽ nhánh**: nếu chạm táo thì thêm điểm.

Hãy làm từng phần và **chạy thử sau mỗi phần**. Đừng ghép ba mươi khối rồi mới bấm cờ.

## Nhờ người khác chơi thử
Bạn biết phải bấm phím nào, người khác thì không. Ngồi cạnh, im lặng và quan sát. Chỗ nào họ lúng túng, chỗ đó cần thêm lời hướng dẫn.

## Điệu nhảy lập trình
Viết một điệu nhảy bằng khối lệnh trên giấy: có ít nhất một khối lặp lồng nhau và một khối **nếu**. Ví dụ: nếu nghe tiếng vỗ tay thì xoay một vòng. Đưa cho nhóm khác nhảy, không được hỏi lại. Quay video và so với ý bạn. Nhóm nào nhảy sai, là do người nhảy hay do “chương trình”?
