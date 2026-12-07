# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `busiest_window_v1(trips, k)` | `trips`: `list[int]`; `k`: `int` | Tuple `(start, total)` với `start` là giờ bắt đầu và `total` là tổng chuyến lớn nhất | Bẫy 1 (bằng nhau): chọn khung sớm hơn. Bẫy 2 (`k == len(trips)`): `(0, sum(trips))`. Bẫy 3 (`k <= 0`, `k > len(trips)`, `[]`): `None`. Bẫy 4: `trips` giữ nguyên |
| `busiest_window_v2(trips, k)` | `trips`: `list[int]`; `k`: `int` | Tuple `(start, total)` giống hệt `busiest_window_v1` | Giống `busiest_window_v1`; Bẫy 5 (175.200 giờ, `k = 1000`): hoàn thành trong `< 2s` |
| `window_message(trips, k)` | `trips`: `list[int]`; `k`: `int` | `"Cao điểm <k> giờ: từ giờ thứ <start> đến giờ thứ <end>, <total> chuyến."` | Bẫy 3 (`k <= 0`): `"Độ dài khung giờ phải lớn hơn 0."`; (`k > len(trips)` hoặc `[]`): `"Chưa đủ dữ liệu: cần ít nhất <k> giờ."` |

## 2. Giải pháp 1

Ý tưởng: Duyệt từng giờ bắt đầu `start` có thể (`0` đến `n - k`). Với mỗi `start`, dùng vòng lặp cộng lại đúng `k` phần tử liên tiếp để lấy tổng của khung đó, cập nhật kết quả tốt nhất nếu tổng mới lớn hơn hẳn (`>`) tổng tốt nhất hiện tại (để giữ khung sớm hơn khi bằng nhau).

Minh họa trên ví dụ ở mục 1 (`day`, `k = 3`):
- Khung `start = 0`: `12 + 8 + 5 = 25` → tạm giữ `(0, 25)`
- Khung `start = 1`: `8 + 5 + 4 = 17` (`< 25`) → giữ `(0, 25)`
- ...
- Khung `start = 15`: `31 + 47 + 66 = 144` → giữ `(15, 144)`
- Khung `start = 16`: `47 + 66 + 58 = 171` (`> 144`) → cập nhật `(16, 171)`
- Khung `start = 17`..`21`: không khung nào vượt `171` → kết quả `(16, 171)`.

Mã giả:

```text
HÀM busiest_window_v1(trips, k):
    NẾU k <= 0 HOẶC k > len(trips): TRẢ VỀ None
    best_start ← 0, best_sum ← None
    CHO start TỪ 0 ĐẾN len(trips) - k:
        window_sum ← 0
        CHO offset TỪ 0 ĐẾN k - 1:
            window_sum ← window_sum + trips[start + offset]
        NẾU best_sum LÀ None HOẶC window_sum > best_sum:
            best_sum ← window_sum
            best_start ← start
    TRẢ VỀ (best_start, best_sum)
```

## 3. Giải pháp 2

Ý tưởng: Dùng kỹ thuật **cửa sổ trượt (Sliding Window)**. Tính tổng khung đầu tiên `[0 .. k - 1]` một lần, sau đó khi dịch khung sang phải 1 giờ, chỉ cần lấy tổng hiện tại cộng phần tử mới đi vào ở bên phải (`trips[start + k - 1]`) và trừ phần tử cũ vừa rời khỏi bên trái (`trips[start - 1]`) mà không cộng lại từ đầu.

Minh họa trên ví dụ ở mục 1 (`day`, `k = 3`):
- Khung đầu `start = 0`: `window_sum = 12 + 8 + 5 = 25` → `best = (0, 25)`
- Trượt sang `start = 1`: `window_sum = 25 + 4 - 12 = 17`
- ...
- Trượt từ `start = 15` (`144`) sang `start = 16`: `window_sum = 144 + 58 - 31 = 171` (`> 144`) → cập nhật `best = (16, 171)`
- Các bước còn lại không vượt `171` → kết quả `(16, 171)`.

Mã giả:

```text
HÀM busiest_window_v2(trips, k):
    NẾU k <= 0 HOẶC k > len(trips): TRẢ VỀ None
    window_sum ← tổng k phần tử đầu trips[0 .. k-1]
    best_sum ← window_sum, best_start ← 0
    CHO start TỪ 1 ĐẾN len(trips) - k:
        window_sum ← window_sum + trips[start + k - 1] - trips[start - 1]
        NẾU window_sum > best_sum:
            best_sum ← window_sum
            best_start ← start
    TRẢ VỀ (best_start, best_sum)
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| `n = 20.000, k = 100` | 0.0506 | 0.00123 | 1.990.100 | 39.900 |
| `n = 20.000, k = 1.000` | 0.5059 | 0.00110 | 19.001.000 | 39.000 |
| `n = 40.000, k = 100` | 0.0946 | 0.00239 | 3.990.100 | 79.900 |
| `n = 40.000, k = 1.000` | 1.0632 | 0.00231 | 39.001.000 | 79.000 |
| `n = 80.000, k = 100` | 0.1896 | 0.00479 | 7.990.100 | 159.900 |
| `n = 80.000, k = 1.000` | 2.2398 | 0.00455 | 79.001.000 | 159.000 |

*(Số thao tác GP1 tính bằng `(n - k + 1) * k` phép cộng; số thao tác GP2 tính bằng `k + 2 * (n - k)` phép cộng/trừ.)*

Phiên bản Python và máy đo: Python 3.13.13 (Windows)

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n · k)` | `O(n)` (không phụ thuộc `k`) |
| Bộ nhớ phụ (Big-O) | `O(1)` | `O(1)` |
| Kết quả đo | Tăng tuyến tính theo cả `n` và `k` (`2.24s` ở `n = 80.000, k = 1.000`) | Cực nhanh, chỉ `~4.5 ms` ở `n = 80.000` dù `k = 100` hay `k = 1.000` |
| Dễ đọc, dễ bảo trì | Rất dễ đọc, hai vòng lặp lồng nhau đơn giản | Gọn gàng, dễ bảo trì, chỉ cần chú ý chỉ số vào/ra của cửa sổ |
| Phù hợp với bối cảnh | Không phù hợp cho dữ liệu 20 năm (175.200 giờ, `k = 1.000` sẽ vượt ngưỡng 2 giây) | Hoàn toàn phù hợp: xử lý 175.200 giờ chỉ trong vài mili-giây |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (`busiest_window_v2`)** cho `window_message`, vì trong bảng so sánh, Giải pháp 2 đạt độ phức tạp `O(n)` với bộ nhớ phụ `O(1)` và thời gian chạy độc lập với `k` (nhanh hơn gần **500 lần** ở `n = 80.000, k = 1.000`), đảm bảo báo cáo 20 năm hoàn thành tức thì dưới ngưỡng 2 giây.

## 6. Chạy tay

Chạy tay trên `[3, 1, 4, 1, 5, 9]` với `k = 3` (có `6 - 3 + 1 = 4` khung):

| Khung | Giải pháp 1: tổng, số phép cộng | Giải pháp 2: tổng, số phép cộng/trừ |
|---|---|---|
| `0..2` (`[3, 1, 4]`) | `3 + 1 + 4 = 8` (3 phép cộng) | `3 + 1 + 4 = 8` (3 phép cộng) |
| `1..3` (`[1, 4, 1]`) | `1 + 4 + 1 = 6` (3 phép cộng) | `8 + 1 - 3 = 6` (1 cộng, 1 trừ = 2 phép) |
| `2..4` (`[4, 1, 5]`) | `4 + 1 + 5 = 10` (3 phép cộng) | `6 + 5 - 1 = 10` (1 cộng, 1 trừ = 2 phép) |
| `3..5` (`[1, 5, 9]`) | `1 + 5 + 9 = 15` (3 phép cộng) | `10 + 9 - 4 = 15` (1 cộng, 1 trừ = 2 phép) |

- Tổng kết quả đều là `(3, 15)`.
- Tổng số phép tính: Giải pháp 1 thực hiện `12` phép cộng; Giải pháp 2 thực hiện `3 + 2 + 2 + 2 = 9` phép cộng/trừ.
