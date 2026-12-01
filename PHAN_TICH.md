
# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

## 1. Phân tích Input/Output

### 1.1. discounted_price(price, percent)

- Input:
  - price: số nguyên, giá sản phẩm.
  - percent: số nguyên từ 1 đến 90.
- Output: số nguyên, giá sau giảm.
- Nếu percent không hợp lệ: báo ValueError với thông báo:
  "Phần trăm giảm phải từ 1 đến 90."
- Giá sau giảm không thấp hơn 1.000 đồng.

### 1.2. apply_discount_in_place(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: số nguyên từ 1 đến 90.
- Output: None.
- Thay đổi trực tiếp các phần tử trong list ban đầu.
- Nếu percent sai: báo ValueError trước khi thay đổi list.
- List rỗng: trả về None, không xảy ra lỗi.

### 1.3. discounted_copy(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: số nguyên từ 1 đến 90.
- Output: list mới chứa giá sau giảm.
- Giữ nguyên list ban đầu và thứ tự sản phẩm.
- Nếu percent sai: báo ValueError.
- List rỗng: trả về [].

### 1.4. total_after_discount(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: số nguyên từ 1 đến 90.
- Output: số nguyên là tổng giá sau giảm.
- Không tạo list mới.
- Nếu percent sai: báo ValueError khi xử lý sản phẩm.
- List rỗng: trả về 0.

## 2. Thiết kế giải pháp

### 2.1. Công thức làm tròn xuống

Giá sau giảm:

    price * (100 - percent) / 100

Làm tròn xuống nghìn đồng bằng phép chia nguyên:

    new_price = price * (100 - percent) // 100
    new_price = new_price // 1000 * 1000

Đảm bảo giá sàn:

    new_price = max(new_price, 1000)

Kiểm tra với mức giảm 15%:

- 259.000đ:
  259000 * 85 // 100 = 220150
  220150 // 1000 * 1000 = 220000

- 99.000đ:
  99000 * 85 // 100 = 84150
  84150 // 1000 * 1000 = 84000

- 1.500đ:
  1500 * 85 // 100 = 1275
  1275 // 1000 * 1000 = 1000

Kết quả lần lượt: 220.000đ, 84.000đ và 1.000đ.

### 2.2. apply_discount_in_place

Duyệt từng phần tử và cập nhật trực tiếp bằng chỉ số.

Trước khi duyệt, kiểm tra percent để tránh trường hợp list bị thay đổi một phần khi dữ liệu không hợp lệ.

Sơ đồ bộ nhớ:

Trước khi gọi:

    prices ──────> [259000, 99000, 1490000, 1500]

Sau khi gọi:

    prices ──────> [220000, 84000, 1266000, 1000]

Có 1 list trong bộ nhớ.
Không tạo list mới. Các phần tử được thay đổi trực tiếp.

Hàm trả về None.

### 2.3. discounted_copy

Tạo list result mới, duyệt prices và thêm giá sau giảm vào result.

Sơ đồ bộ nhớ:

    prices ──────> [259000, 99000, 1490000, 1500]

    result ──────> [220000, 84000, 1266000, 1000]

Có 2 list trong bộ nhớ.
List prices không thay đổi.
List result chứa các giá mới theo đúng thứ tự.

### 2.4. total_after_discount

Dùng biến total để cộng giá sau giảm của từng sản phẩm.

Sơ đồ bộ nhớ:

    prices ──────> [259000, 99000, 1490000, 1500]

    total = 1571000

Chỉ có 1 list trong bộ nhớ.
Không tạo list mới, chỉ sử dụng một biến tổng.

## 3. Phân tích kiểm tra percent

Hàm discounted_price kiểm tra percent ở đầu mỗi lần gọi.

Với 200.000 sản phẩm, discounted_copy gọi discounted_price 200.000 lần, nên phép kiểm tra percent cũng chạy 200.000 lần.

Việc kiểm tra này không làm thay đổi Big-O vì mỗi lần kiểm tra chỉ mất O(1).

Nếu percent sai, apply_discount_in_place kiểm tra trước khi duyệt nên không có sản phẩm nào bị giảm giá một phần.

## 4. Phân tích độ phức tạp

Gọi n là số sản phẩm trong gian hàng.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

Giải thích:

- discounted_price: chỉ thực hiện một số phép tính và kiểm tra.
- apply_discount_in_place: duyệt n sản phẩm và sửa trực tiếp list.
- discounted_copy: duyệt n sản phẩm và tạo list mới gồm n phần tử.
- total_after_discount: duyệt n sản phẩm và cộng vào một biến tổng.

Với 200.000 sản phẩm, discounted_copy tạo thêm 200.000 phần tử trong list mới.

Màn hình Áp dụng không dùng discounted_copy rồi gán đè vì cách đó tạo thêm một list lớn, tốn bộ nhớ không cần thiết.

Sử dụng apply_discount_in_place giúp cập nhật trực tiếp dữ liệu, tiết kiệm bộ nhớ.

## 5. Kết luận

Giải pháp đáp ứng các yêu cầu:

- Làm tròn xuống đến nghìn đồng bằng phép tính số nguyên.
- Giá không thấp hơn 1.000 đồng.
- Kiểm tra phần trăm giảm hợp lệ.
- Xem trước không làm thay đổi giá gốc.
- Áp dụng trực tiếp không tạo list mới.
- Tính tổng không tạo list mới.
- Xử lý được gian hàng rỗng.
