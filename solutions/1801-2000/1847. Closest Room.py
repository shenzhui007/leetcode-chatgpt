from bisect import bisect_left
from typing import List

class Solution:
    def closestRoom(self, rooms: List[List[int]], queries: List[List[int]]) -> List[int]:
        ids = sorted(room for room, _ in rooms)
        ranks = {room: i + 1 for i, room in enumerate(ids)}
        n = len(ids)
        tree = [0] * (n + 1)

        def add(index):
            while index <= n:
                tree[index] += 1
                index += index & -index

        def count(index):
            result = 0
            while index:
                result += tree[index]
                index -= index & -index
            return result

        def kth(rank):
            index = 0
            bit = 1 << (n.bit_length() - 1)
            while bit:
                candidate = index + bit
                if candidate <= n and tree[candidate] < rank:
                    rank -= tree[candidate]
                    index = candidate
                bit >>= 1
            return ids[index]

        rooms = sorted(rooms, key=lambda room: room[1], reverse=True)
        order = sorted(range(len(queries)), key=lambda i: queries[i][1], reverse=True)
        answer = [-1] * len(queries)
        added = 0
        for i in order:
            preferred, minimum = queries[i]
            while added < n and rooms[added][1] >= minimum:
                add(ranks[rooms[added][0]])
                added += 1
            before = count(bisect_left(ids, preferred))
            candidates = []
            if before:
                candidates.append(kth(before))
            if before < added:
                candidates.append(kth(before + 1))
            if candidates:
                answer[i] = min(candidates, key=lambda room: (abs(room - preferred), room))
        return answer
