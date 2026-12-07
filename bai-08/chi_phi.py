"""Ước lượng chi phí thao tác trên hàng đơn GrabFood trước khi chạy."""
def shift_cost(op, n, i=None):
    if op in ("append", "pop_end"):
        return 0
    if op == "pop":
        if not -n <= i < n:
            raise ValueError("chỉ số không hợp lệ")
        if i < 0:
            i = i + n
        return n - i - 1
    if op == "insert":
        if i < 0:
            i = i + n
        if i < 0:
            i = 0
        if i > n:
            i = n
        return n - i
    raise ValueError("thao tác không hỗ trợ")


def queue_cost(n, k):
    if k > n:
        k = n
    if k <= 0:
        return 0
    tong = 0
    for t in range(k):
        tong += n - t - 1
    return tong


if __name__ == "__main__":
    print("pop(0) trên 6 phần tử:", shift_cost("pop", 6, 0))
    print("pop(-1) trên 6 phần tử:", shift_cost("pop", 6, -1))
    print("insert(2, x) trên 6 phần tử:", shift_cost("insert", 6, 2))
    print("insert(-2, x) trên 6 phần tử:", shift_cost("insert", 6, -2))
    print("insert(99, x) trên 6 phần tử:", shift_cost("insert", 6, 99))
    print("Phục vụ 3 người đầu hàng 5 người:", queue_cost(5, 3))
    print("Phục vụ hết hàng 200.000 người:", queue_cost(200000, 200000))
