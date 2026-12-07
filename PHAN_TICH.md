# Phân tích và thiết kế: hàng chờ đơn ở bếp trung tâm

## 1. Input / Output

| Thao tác | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `KitchenQueue(capacity)` | `capacity`: `int` (`>= 1`) | Khởi tạo hàng chờ rỗng với `_data = [None] * capacity`, `_front = 0`, `_size = 0` | `capacity <= 0`, `float`, `str`, `bool`: ném `ValueError("Sức chứa phải là số nguyên dương")` |
| `enqueue(code)` | `code`: mã đơn (thường là `str`) | Thêm `code` vào cuối hàng, trả về `True` | Bẫy 1 (hàng đầy): trả `False`, hàng giữ nguyên. Bẫy 2 (trống ở đầu `_data`): ghi vào đầu vùng `_data` theo vòng. Bẫy 3 (1 chỗ): ghi vào ô `0` |
| `dequeue()` | Không có | Lấy đơn ở `_front`, đặt ô đó về `None`, trả về `code` | Bẫy 1 (hàng rỗng): trả `None`. Bẫy 4 (lấy hết): toàn bộ `_data` trở về `None`. Bẫy 5 (200.000 lượt): `O(1)`, `< 1s` |
| `peek()`, `size()`, `is_full()`, `to_list()` | Không có | `peek()` → đơn đầu hàng; `size()` → `int`; `is_full()` → `bool`; `to_list()` → `list` từ đầu đến cuối | Khi rỗng: `peek()` → `None`, `size()` → `0`, `is_full()` → `False`, `to_list()` → `[]`. Bẫy 2 (sau khi quay vòng): `to_list()` vẫn giữ đúng thứ tự cũ trước mới sau |

## 2. Thông tin cần lưu thêm; vùng lưu trữ qua từng bước của bẫy 2

- Để biết đơn đầu hàng và vị trí ghi đơn mới mà không dồn phần tử, ta lưu thêm 2 biến nguyên:
  - `_front`: chỉ số của đơn đứng đầu hàng (khởi tạo `0`).
  - `_size`: số đơn hiện đang chờ (khởi tạo `0`).

Minh họa vùng lưu trữ 3 ô qua từng bước của **Bẫy 2** (`capacity = 3`):

| Bước | _data | Đầu hàng (`_front`) | Số đơn (`_size`) |
|---|---|---|---|
| Khởi tạo `KitchenQueue(3)` | `[None, None, None]` | `0` | `0` |
| `enqueue('A')`, `enqueue('B')`, `enqueue('C')` | `['A', 'B', 'C']` | `0` | `3` |
| `dequeue()` → `'A'` | `[None, 'B', 'C']` | `1` | `2` |
| `dequeue()` → `'B'` | `[None, None, 'C']` | `2` | `1` |
| `enqueue('D')` → ghi vào `(2 + 1) % 3 = 0` | `['D', None, 'C']` | `2` | `2` |
| `enqueue('E')` → ghi vào `(2 + 2) % 3 = 1` | `['D', 'E', 'C']` | `2` | `3` |

Khi gọi `to_list()`, duyệt `i = 0, 1, 2` theo `(2 + i) % 3` (các ô `2, 0, 1`) sẽ thu được `['C', 'D', 'E']` — đúng thứ tự cũ trước, mới sau.

## 3. Công thức ô ghi và ô đầu hàng

- **Ô ghi đơn mới (`enqueue`)**:
  `rear = (self._front + self._size) % capacity`
- **Ô đầu hàng sau khi lấy (`dequeue`)**:
  `self._front = (self._front + 1) % capacity`
- **Cách "quay về đầu vùng" khi chạm ô cuối**: phép chia lấy dư `% capacity` tự động đưa chỉ số `capacity` về `0`, `capacity + 1` về `1`, v.v. (ví dụ với `capacity = 3`, khi `_front = 2` và cộng `1`, `(2 + 1) % 3 = 0`).
- **Nếu sau này muốn hàng tự mở rộng (như mảng động) khi đầy**:
  - Không thể chép nguyên si `_data` sang mảng mới kích thước `2 * capacity` vì nếu `_front != 0`, thứ tự vật lý bị gãy (`['D', 'E', 'C']` sẽ thành `['D', 'E', 'C', None, None, None]`).
  - Phải chép lần lượt `i` từ `0` đến `_size - 1` theo thứ tự logic: `new_data[i] = self._data[(self._front + i) % capacity]`, sau đó đặt lại `self._front = 0`. Khi đó mảng mới sẽ chứa `['C', 'D', 'E', None, None, None]` đúng thứ tự đầu-đến-cuối.

## 4. So với list và pop(0)

- Khi lấy `200.000` đơn từ hàng chờ `50` chỗ bằng `list.pop(0)`, mỗi lần lấy phải dịch chuyển tối đa `49` tham chiếu còn lại lên 1 ô.
- Tổng số tham chiếu phải dịch là khoảng `200.000 × 49 ≈ 9.800.000` lượt dịch chuyển (với hàng chờ dài `k` thì tốn `O(k)` mỗi lần lấy).
- Với hàng chờ vòng (`KitchenQueue`), cả `enqueue` và `dequeue` đều tốn **`0` lượt dịch chuyển** (`O(1)`), chỉ cập nhật chỉ số `_front` và `_size` (thực tế chạy 200.000 đơn hết `~0.06` giây).

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `KitchenQueue(0)`, `KitchenQueue(-3)`, `KitchenQueue("3")` | Đều ném `ValueError("Sức chứa phải là số nguyên dương")` | Ném đúng `ValueError` với thông báo như trên |
| `q = KitchenQueue(2)`: `dequeue()`, `enqueue('A')`, `enqueue('B')`, `enqueue('C')` | `None`, `True`, `True`, `False`; `to_list() == ['A', 'B']` | `None`, `True`, `True`, `False`; `['A', 'B']` |
| Bẫy 2 (`capacity = 3`): đầy `A,B,C` → lấy 2 → thêm `D,E` | `_data == ['D', 'E', 'C']`, `to_list() == ['C', 'D', 'E']` | `_data == ['D', 'E', 'C']`, `to_list() == ['C', 'D', 'E']` |
| Bẫy 3 (`capacity = 1`): thêm `X0`..`X4`, chèn `'NO'` khi đầy, lấy xen kẽ | Thêm lần 1 `True`, lần 2 `False`, lấy ra đúng `X0`..`X4`, `size() == 0` | Khớp hoàn toàn |
| Bẫy 4: lấy hết toàn bộ phần tử khỏi `q` | Toàn bộ `_data` là `[None, None, None]` | `[None, None, None]` |
| Bẫy 5 (`capacity = 50`): 200.000 lượt `enqueue`/`dequeue` | Xong `< 1` giây, `served = 199960`, `size = 40`, `peek = 'GF199960'` | Xong trong `0.0609` giây, `served = 199960`, `size = 40`, `peek = 'GF199960'` |

## 6. Độ phức tạp

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `size()` | `O(1)` | `O(1)` |
| `is_full()` | `O(1)` | `O(1)` |
| `enqueue(code)` | `O(1)` | `O(1)` (dùng vùng `_data` cấp sẵn kích thước `capacity`) |
| `dequeue()` | `O(1)` | `O(1)` |
| `peek()` | `O(1)` | `O(1)` |
| `to_list()` | `O(size)` (tối đa `O(capacity)`) | `O(size)` (list kết quả trả về) |

Tổng bộ nhớ phụ của đối tượng `KitchenQueue` là **O(capacity)** (vùng `_data` cố định `capacity` ô, không bao giờ cấp phát thêm khi `enqueue`/`dequeue`).
