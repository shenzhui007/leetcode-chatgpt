from typing import List

class Solution:
    def unhappyFriends(self, n: int, preferences: List[List[int]], pairs: List[List[int]]) -> int:
        partner = [0] * n
        for a, b in pairs:
            partner[a], partner[b] = b, a

        ranks = [[0] * n for _ in range(n)]
        for person, friends in enumerate(preferences):
            for rank, friend in enumerate(friends):
                ranks[person][friend] = rank

        unhappy = 0
        for person, friends in enumerate(preferences):
            for friend in friends:
                if friend == partner[person]:
                    break
                if ranks[friend][person] < ranks[friend][partner[friend]]:
                    unhappy += 1
                    break
        return unhappy
