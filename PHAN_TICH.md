# Phân tích lỗi chèn giá Flash Sale

## 1. Chạy tay mã cũ

### Chèn 89 vào [49, 79, 99, 99, 149]

Sau `append`, bảng là `[49, 79, 99, 99, 149, 89]`, `j = 4`.

| j | So sánh trong mã cũ | Thao tác |
|---|---|---|
| 4 | `149 >= 89` đúng | Chép ô 4 sang ô 5, giảm j xuống 3 |
| 3 | `99 >= 89` đúng | Chép ô 3 sang ô 4, giảm j xuống 2 |
| 2 | `99 >= 89` đúng | Chép ô 2 sang ô 3, giảm j xuống 1 |
| 1 | `79 >= 89` sai | Dừng |

Đặt 89 vào ô `j + 1 = 2`. Bảng thành `[49, 79, 89, 99, 99, 149]` nhưng hàm trả về 1.

### Chèn 29

Với bảng ban đầu, lần lượt dịch 149 từ ô 4 sang 5, 99 từ ô 3 sang 4 và 99 từ ô 2 sang 3, 79 từ ô 1 sang 2. Lúc này `j = 0`. Điều kiện `j > 0` sai nên vòng lặp dừng trước khi xét 49 ở ô 0. Giá 29 được đặt vào ô 1, tạo bảng `[49, 29, 79, 99, 99, 149]`.

Trong kịch bản chạy thử, 89 đã được chèn trước đó. Khi ấy các phần tử cần dịch còn có 89 và kết quả là `[49, 29, 79, 89, 99, 99, 99, 149]`.

### Chèn 99 khi đã có hai giá 99

Ví dụ bảng `[49, 99, 99, 149]` cho kết quả đặt món mới vào ô 1. Món mới phải ở ô 3, sau hai món 99 cũ. Điều kiện `board[j] >= price` dịch cả giá bằng giá mới. Trong kịch bản đầy đủ, sau khi thêm 89, mã cũ đặt 99 mới ở ô 3 thay vì ô 5.

### Chỉ số trả về

Dòng `return j` trả về ô ngay trước ô vừa ghi. Dòng gán dùng `board[j + 1] = price` nên phải trả về `j + 1`. Với bảng rỗng, sau khi thêm tạm, `j = -1`. Vòng lặp không chạy, giá được ghi ở ô 0 nhưng mã cũ trả về -1.

## 2. Tổng cộng ba lỗi

Các ví dụ nhỏ nhất dưới đây xét từng lỗi độc lập. Với lỗi so sánh bằng, ví dụ giả sử đã sửa điều kiện biên để thấy rõ tác động của phép so sánh.

| Lỗi | Dữ liệu tối thiểu | Kết quả cần có | Cách sửa |
|---|---|---|---|
| Bỏ qua ô 0 | `[49]`, thêm 29 | `[29, 49]`, vị trí 0 | Dùng `j >= 0` |
| Dịch cả giá bằng nhau | `[99]`, thêm 99 | Món mới ở vị trí 1 | Dùng `board[j] > price` |
| Trả sai chỉ số | `[]`, thêm 59 | `[59]`, vị trí 0 | Trả về `j + 1` |

Với mã cũ nguyên vẹn, lỗi dịch giá bằng nhau có thể bị lỗi biên che khuất ở bảng một phần tử. Ví dụ nhỏ nhất làm lộ lỗi này trong mã cũ là `[49, 99]`, thêm 99. Món mới được đặt ở ô 1 thay vì ô 2.

## 3. Số phép so sánh

Chỉ đếm phép so sánh giá `board[j] > price`, không tính kiểm tra chỉ số.

- Với n = 0, cần 0 phép so sánh giá.
- Với n > 0, ít nhất 1 phép khi giá mới lớn hơn hoặc bằng giá cuối bảng.
- Với n > 0, nhiều nhất n phép khi giá mới nhỏ hơn mọi giá có sẵn.

Nếu thêm vào cuối rồi chạy Insertion sort từ đầu, thuật toán thông thường vẫn duyệt n phần tử sau phần tử đầu. Với n ≥ 1, phần đã xếp tốn thêm n − 1 phép so sánh giá trước lượt chèn cuối. Tổng là n − 1 cộng số phép so sánh của lượt chèn mới. Chèn một lượt bỏ được phần duyệt lại này. Cả hai cách đều có thời gian xấu nhất O(n) khi tiền tố đã được sắp xếp.

## 4. Năm bộ thử đã chạy

Kết quả thật được ghi sau khi chạy hàm đã sửa. Mỗi bộ kiểm tra cả bảng và chỉ số trả về.

| Trường hợp | Bảng ban đầu | Giá | Mong đợi | Thực tế |
|---|---|---:|---|---|
| Trống | `[]` | 59 | `[59]`, 0 | `[59]`, 0 |
| Rẻ nhất | `[49, 79, 99]` | 29 | `[29, 49, 79, 99]`, 0 | `[29, 49, 79, 99]`, 0 |
| Đắt nhất | `[49, 79, 99]` | 199 | `[49, 79, 99, 199]`, 3 | `[49, 79, 99, 199]`, 3 |
| Trùng giá | `[49, 99, 99, 149]` | 99 | `[49, 99, 99, 99, 149]`, 3 | `[49, 99, 99, 99, 149]`, 3 |
| Ở giữa | `[49, 79, 99, 149]` | 89 | `[49, 79, 89, 99, 149]`, 2 | `[49, 79, 89, 99, 149]`, 2 |

`python flash_sale.py` cho đúng năm dòng kết quả trong đề. `pytest -q` báo 5 passed. Tệp kiểm thử được bổ sung vì thư mục làm việc ban đầu trống.
