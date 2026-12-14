from collections import defaultdict
from heapq import heapify, heappop, heappush
from typing import List

class MovieRentingSystem:

    def __init__(self, n: int, entries: List[List[int]]):
        self.price = {}
        self.version = {}
        self.available = defaultdict(list)
        self.rented = []
        for shop, movie, price in entries:
            key = (shop, movie)
            self.price[key] = price
            self.version[key] = 0
            self.available[movie].append((price, shop, movie, 0))
        for heap in self.available.values():
            heapify(heap)

    def _best(self, heap):
        selected = []
        while heap and len(selected) < 5:
            entry = heappop(heap)
            _, shop, movie, version = entry
            if self.version[shop, movie] == version:
                selected.append(entry)
        for entry in selected:
            heappush(heap, entry)
        return selected

    def search(self, movie: int) -> List[int]:
        return [shop for _, shop, _, _ in self._best(self.available[movie])]

    def rent(self, shop: int, movie: int) -> None:
        key = (shop, movie)
        self.version[key] += 1
        heappush(self.rented, (self.price[key], shop, movie, self.version[key]))

    def drop(self, shop: int, movie: int) -> None:
        key = (shop, movie)
        self.version[key] += 1
        heappush(self.available[movie], (self.price[key], shop, movie, self.version[key]))

    def report(self) -> List[List[int]]:
        return [[shop, movie] for _, shop, movie, _ in self._best(self.rented)]
