"""Băng chuyền đóng gói ở kho Tiki: hàng đợi cài bằng deque."""
from collections import deque


class PackingLine:
    def __init__(self):
        self._items = deque()

    def enqueue(self, order):
        self._items.append(order)

    def dequeue(self):
        if not self._items:
            return None
        return self._items.popleft()

    def peek(self):
        if not self._items:
            return None
        return self._items[0]

    def take_batch(self, k):
        batch = []
        while len(batch) < k and self._items:
            batch.append(self._items.popleft())
        return batch

    def size(self):
        return len(self._items)


line = PackingLine()
for code in ("TK201", "TK202", "TK203", "TK204"):
    line.enqueue(code)
print("Đơn tiếp theo:", line.peek())
print("Lô 3 đơn:", line.take_batch(3))
print("Lô 3 đơn tiếp:", line.take_batch(3), "| còn:", line.size())
big = PackingLine()
for k in range(200000):
    big.enqueue(f"TK{k}")
print("200.000 đơn, đơn tiếp theo:", big.peek(), "| lô 2 đơn:", big.take_batch(2))