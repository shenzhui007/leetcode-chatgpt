import heapq


class ExamRoom:
    def __init__(self, n: int):
        self.n = n
        self.left = {}
        self.right = {}
        self.heap = []
        self._add_interval(-1, n)

    def _add_interval(self, left, right):
        self.left[right] = left
        self.right[left] = right
        if right - left <= 1:
            return
        if left == -1:
            seat, distance = 0, right
        elif right == self.n:
            seat, distance = self.n - 1, self.n - 1 - left
        else:
            seat = (left + right) // 2
            distance = (right - left) // 2
        heapq.heappush(self.heap, (-distance, seat, left, right))

    def seat(self) -> int:
        while self.heap:
            _, seat, left, right = heapq.heappop(self.heap)
            if self.right.get(left) == right and self.left.get(right) == left:
                self._add_interval(left, seat)
                self._add_interval(seat, right)
                return seat

    def leave(self, p: int) -> None:
        left = self.left.pop(p)
        right = self.right.pop(p)
        self._add_interval(left, right)
