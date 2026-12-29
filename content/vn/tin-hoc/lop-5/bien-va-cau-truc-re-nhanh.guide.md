## Chiếc hộp có dán nhãn
Trong trò chơi bắt táo, máy phải nhớ bạn bắt được mấy quả. Nó cất con số ấy trong một **biến** tên là *điểm*. Hãy nghĩ tới chiếc hộp có dán nhãn, mỗi lúc chỉ chứa **một** số.

| Khối | Trong hộp trước | Trong hộp sau |
| đặt điểm thành 5 | bất kì | 5 |
| thay đổi điểm một lượng 2 | 5 | 7 |
| đặt điểm thành 2 | 7 | 2 |

**Đặt** là vứt số cũ, bỏ số mới vào. **Thay đổi** là cộng thêm vào số cũ. Nhầm hai khối này là lỗi hay gặp nhất khi làm trò chơi: điểm cứ mãi là 1.

## Ngã rẽ
Đến ngã ba, bạn chỉ đi được **một** đường. Khối rẽ nhánh cũng thế.

```blocks
khi bấm vào lá cờ
đặt nhiệt độ thành 34
nếu nhiệt độ > 30 thì
  nói “Bật quạt”
nếu không thì
  nói “Mở cửa sổ”
nói “Xong”
| 34 > 30 là đúng nên chỉ nói “Bật quạt”, rồi “Xong”.
```

Câu “Xong” nằm ngoài nên lúc nào cũng được nói.

## Đúng tại ranh giới
Nhiệt độ bằng đúng 30 thì sao? 30 > 30 là **sai**. Vậy quạt không bật.

| Viết | 29 | 30 | 31 |
| nhiệt độ > 30 | sai | sai | đúng |
| nhiệt độ ≥ 30 | sai | đúng | đúng |

Mỗi khi viết điều kiện, hãy thử ba số: ngay dưới, ngay đúng, ngay trên ranh giới.

::: Vé vào khu vui chơi
? Trẻ cao **từ 1 mét trở lên** phải mua vé. Bé An cao đúng 100 cm. Dùng dấu nào cho đúng?
“Từ 1 mét trở lên” tính cả 100 cm.
Với dấu >, số 100 bị bỏ sót. Với dấu ≥, số 100 được tính.
= Dùng ≥, bé An phải mua vé
:::

## Hỏi rồi nhớ
```blocks
khi bấm vào lá cờ
hỏi “3 × 8 bằng mấy?” và đợi
nếu trả lời = 24 thì
  thay đổi điểm một lượng 1
  nói “Giỏi quá!”
nếu không thì
  nói “Thử lại nhé”
```

*trả lời* cũng là một biến, do máy tự cất khi bạn gõ xong. Hỏi câu thứ hai thì câu trả lời cũ bị ghi đè. Muốn giữ, hãy chép nó sang biến khác trước.

## Hai điều kiện cùng lúc
- **và**: cả hai phải đúng. “Có vé **và** đủ tuổi”.
- **hoặc**: chỉ cần một điều đúng. “Trời mưa **hoặc** nắng gắt thì mang ô”.
- **không phải**: đổi đúng thành sai.

## Đừng quên đặt về 0
Chơi lần thứ hai mà điểm bắt đầu từ 14? Vì hộp vẫn còn số của lần trước. Ngay dưới lá cờ, luôn thêm **đặt điểm thành 0**.

## Trò “Máy bán kem” trên giấy
Một bạn làm máy, ba bạn làm khách. Máy có biến *tiền* bắt đầu từ 0 và *số kem* bắt đầu từ 5. Khách đưa một tờ giấy ghi số tiền. Máy phải nói to điều kiện: “Nếu tiền ≥ 8000 và số kem > 0 thì…”. Mỗi lần bán, sửa số trong hai chiếc hộp giấy. Khi hết kem, máy nói gì? Viết nhánh **nếu không thì** cho thật lịch sự.
