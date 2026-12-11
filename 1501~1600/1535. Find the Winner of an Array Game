from typing import List

class Solution:
    def getWinner(self, arr: List[int], k: int) -> int:
        champion = arr[0]
        wins = 0
        for i in range(1, len(arr)):
            opponent = arr[i]
            if opponent > champion:
                champion, wins = opponent, 1
            else:
                wins += 1
            if wins == k:
                break
        return champion
