# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Với list ban đầu `["A", "B", "C", "D", "E", "F"]` (`n = 6`, chỉ số từ 0 đến 5):

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| pop(0) | B, C, D, E, F dồn sang trái 1 ô (B→0, C→1, D→2, E→3, F→4) | 5 | 6 |
| pop(5) | Không có (xóa F ở cuối) | 0 | 1 |
| insert(0, x) | A, B, C, D, E, F dồn sang phải 1 ô (A→1, B→2, C→3, D→4, E→5, F→6) | 6 | 5 |
| insert(6, x) | Không có (chèn x vào cuối, chỉ số 6) | 0 | -1 |

Minh họa hướng dịch của các tham chiếu:

- `pop(0)`: `[A, B, C, D, E, F]` -> bỏ A, kéo `B <- C <- D <- E <- F` sang trái -> `[B, C, D, E, F]` (5 tham chiếu).
- `pop(5)`: `[A, B, C, D, E, F]` -> bỏ F ở cuối, A..E giữ nguyên -> `[A, B, C, D, E]` (0 tham chiếu).
- `insert(0, x)`: `[A, B, C, D, E, F]` -> đẩy `A -> B -> C -> D -> E -> F` sang phải, đặt x vào ô 0 -> `[x, A, B, C, D, E, F]` (6 tham chiếu).
- `insert(6, x)`: `[A, B, C, D, E, F]` -> A..F giữ nguyên, đặt x vào ô 6 -> `[A, B, C, D, E, F, x]` (0 tham chiếu).

So với công thức trong mã hiện tại: mã cũ bị ngược công thức giữa hai thao tác. Với `pop(i)`, mã cũ tính `n - i` (luôn dư 1), đúng phải là `n - i - 1`. Với `insert(i, x)`, mã cũ tính `n - i - 1` (luôn thiếu 1), đúng phải là `n - i`.

## 2. pop(-1)

- Với `n = 6` và `i = -1`, mã hiện tại kiểm tra `-6 <= -1 < 6` thấy hợp lệ, nhưng không đổi `i` sang chỉ số dương mà thay thẳng `i = -1` vào công thức sai `n - i`, nên ra `6 - (-1) = 7`. Kết quả này sai vì lớn hơn cả số phần tử của list.
- Trước khi áp công thức, chỉ số âm `i` phải đổi thành `i + n`. Với `n = 6`, chỉ số `-1` đổi thành `-1 + 6 = 5` (phần tử cuối `"F"`). Thay `i = 5` vào công thức đúng `n - i - 1` ta được `6 - 5 - 1 = 0`.

## 3. insert(99, x)

- Với `n = 6` và `i = 99`, mã hiện tại có kẹp `if i > n: i = n` nên `i` thành `6`, nhưng sau đó lại tính theo công thức sai `n - i - 1` nên ra `6 - 6 - 1 = -1` (số âm).
- Sau khi kẹp `i = 99` về `n = 6` rồi áp công thức đúng `n - i`, kết quả là `6 - 6 = 0` tham chiếu phải dịch (chèn vào cuối list không cần đẩy phần tử nào).

## 4. queue_cost: vì sao gấp đôi; công thức đóng

- Mã hiện tại tính `k * shift_cost("pop", n, 0)`. Nó sai ở chỗ coi cả `k` lần `pop(0)` đều tốn chi phí như lúc hàng còn đủ `n` người, trong khi thực tế mỗi lần phục vụ xong hàng ngắn đi 1 người (lần đầu dịch `n - 1`, lần sau `n - 2`, ..., lần cuối khi phục vụ hết chỉ dịch `0`, trung bình khoảng `n / 2`). Ngoài ra `shift_cost("pop", n, 0)` cũ lại trả `n` thay vì `n - 1`, nên khi `k = n` mã cũ tính thành `n * n = n^2` (`40.000.000.000` với `n = 200.000`), lớn hơn gấp đôi thực tế.
- Mã cũ cũng chưa xử lý trường hợp `k > n` (chỉ phục vụ tối đa `n` người).
- Công thức đóng khi phục vụ hết hàng (`k = n`):
  `(n - 1) + (n - 2) + ... + 1 + 0 = n * (n - 1) / 2`
  Với `n = 200.000`: `200.000 * 199.999 / 2 = 19.999.900.000`.

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()

- Cách 1 (phục vụ hết bằng `pop(0)`):
  - Tổng số tham chiếu phải dịch: `200.000 * 199.999 / 2 = 19.999.900.000` (gần 20 tỉ tham chiếu).
  - Big-O: `O(n^2)`.
- Cách 2 (đảo ngược hàng một lần bằng `reverse()` rồi phục vụ hết bằng `pop()`):
  - Đảo list 200.000 phần tử cần hoán đổi 100.000 cặp đầu-cuối (di chuyển khoảng 200.000 tham chiếu). Sau khi đảo, mỗi lần `pop()` lấy phần tử ở cuối không dịch tham chiếu nào (`0` tham chiếu).
  - Tổng số tham chiếu phải di chuyển: khoảng `200.000` (riêng bước `pop()` dịch `0` tham chiếu).
  - Big-O: `O(n)` (đảo list `O(n)` + `n` lần `pop()` mỗi lần `O(1)`).
- So sánh: Cách đảo một lần rồi `pop()` ít thao tác dịch hơn cách dùng `pop(0)` khoảng 100.000 lần và nhanh hơn rất nhiều khi hàng có 200.000 đơn.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| List rỗng (`n = 0`): `shift_cost("pop", 0, 0)`, `shift_cost("insert", 0, 0)`, `queue_cost(0, 3)` | `pop` báo `ValueError("chỉ số không hợp lệ")`, `insert` trả `0`, `queue_cost` trả `0` | Đúng: báo `ValueError`, trả `0`, trả `0` |
| Chỉ số `-n`: `shift_cost("pop", 6, -6)` và `shift_cost("insert", 6, -6)` | `pop` trả `5`, `insert` trả `6` | Đúng: `5` và `6` |
| `insert` với chỉ số rất âm: `shift_cost("insert", 6, -99)` | Kẹp về chỉ số `0`, trả `6` | Đúng: `6` |
| `k` lớn hơn `n`: `queue_cost(5, 9)` | Chỉ phục vụ 5 người, trả `4 + 3 + 2 + 1 + 0 = 10` | Đúng: `10` |
