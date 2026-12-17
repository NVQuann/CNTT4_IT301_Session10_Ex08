# Phân tích lỗi: băng chuyền đóng gói cài bằng list đổi đầu cuối

## 1. _items sau bốn lần enqueue; peek đọc chỉ số nào

Sau bốn lần enqueue, `_items = ['TK204', 'TK203', 'TK202', 'TK201']`
Đơn đứng đầu hàng là TK201, nằm ở chỉ số cuối (-1, tức chỉ số 3)
`peek` đang đọc `_items[0]` là TK204, đơn vừa vào, nên sai

## 2. take_batch khi còn ít đơn

Lần gọi thứ hai chỉ còn 1 đơn nhưng vòng `for` vẫn `pop()` đủ 3 lần, lần `pop()` thứ hai trên list rỗng gây `IndexError`
Sửa: lặp `while len(batch) < k and self._items`, nên lấy tối đa k đơn, rỗng hoặc k = 0 trả list rỗng

## 3. Chi phí enqueue; số đo

Mỗi lần `insert(0, x)` dịch toàn bộ n tham chiếu hiện có, tức O(n)
Thêm 200.000 đơn dịch khoảng 200.000 × 199.999 / 2 ≈ 2 × 10^10 tham chiếu, tức O(n^2)

| Số đơn | Thời gian thêm (giây) |
|--------|-----------------------|
| 20.000 | 0,034 |
| 40.000 | 0,123 |
| 80.000 | 0,486 |

Số đơn gấp đôi thì thời gian tăng khoảng 4 lần, đúng với O(n^2)

Phiên bản Python và máy đo: Python 3.12.3, Linux x86_64

## 4. Cách lưu mới; phương thức phải viết lại

Dùng `collections.deque`: `append` ở cuối để thêm, `popleft` ở đầu để lấy, cả hai O(1), `peek` đọc `_items[0]` cũng O(1)
Phải viết lại: `__init__`, `enqueue`, `dequeue`, `peek`, `take_batch`; `size` giữ nguyên vì `len` dùng được cho deque
Đầu hàng chuyển từ cuối list sang đầu deque nên mọi chỗ đọc đầu hàng phải đổi theo

## 5. Big-O của take_batch

O(min(k, n)) với n là số đơn đang chờ, vì mỗi đơn lấy ra tốn O(1)

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---------|------------------|-------------|
| Băng chuyền rỗng: `peek()`, `dequeue()`, `take_batch(3)` | `None`, `None`, `[]` | Đúng |
| Lô lớn hơn số đơn: có A, B rồi `take_batch(3)` | `['A', 'B']`, còn 0 đơn | Đúng |
| Lô bằng 0: có A, B rồi `take_batch(0)` | `[]`, còn 2 đơn | Đúng |
| Thêm xen kẽ lấy: thêm A, B, lấy 1, thêm C, `take_batch(5)` | `'A'` rồi `['B', 'C']` | Đúng |

## 7. Giữ list, thêm ở cuối và lấy bằng pop(0)

`append` thành O(1) nhưng `pop(0)` dịch cả dãy, O(n), nên chi phí chuyển từ lúc thêm sang lúc lấy, tổng vẫn O(n^2) khi lấy hết n đơn
Hai cách đều không đạt vì cả hai đều có một đầu phải dịch toàn bộ list
