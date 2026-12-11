from collections import defaultdict
from heapq import heapify, heappop, heappush
from typing import List

class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.foods = {}
        self.cuisines = defaultdict(list)
        for food, cuisine, rating in zip(foods, cuisines, ratings):
            self.foods[food] = (cuisine, rating)
            self.cuisines[cuisine].append((-rating, food))
        for heap in self.cuisines.values():
            heapify(heap)

    def changeRating(self, food: str, newRating: int) -> None:
        cuisine, old_rating = self.foods[food]
        if old_rating != newRating:
            self.foods[food] = (cuisine, newRating)
            heappush(self.cuisines[cuisine], (-newRating, food))

    def highestRated(self, cuisine: str) -> str:
        heap = self.cuisines[cuisine]
        while self.foods[heap[0][1]][1] != -heap[0][0]:
            heappop(heap)
        return heap[0][1]
