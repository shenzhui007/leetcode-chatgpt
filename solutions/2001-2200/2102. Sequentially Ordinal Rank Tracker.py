from heapq import heappop, heappush, heappushpop

class _ReverseRank:
    def __init__(self, rank):
        self.rank = rank

    def __lt__(self, other):
        return self.rank > other.rank

class SORTracker:
    def __init__(self):
        self.selected = []
        self.remaining = []

    def add(self, name: str, score: int) -> None:
        rank = (-score, name)
        overflow = heappushpop(self.selected, _ReverseRank(rank))
        heappush(self.remaining, overflow.rank)

    def get(self) -> str:
        rank = heappop(self.remaining)
        heappush(self.selected, _ReverseRank(rank))
        return rank[1]
