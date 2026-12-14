from typing import List

class Solution:
    def countPairs(self, nums: List[int], low: int, high: int) -> int:
        bits = max(high, max(nums)).bit_length()
        children = [[-1, -1]]
        counts = [0]

        def insert(value):
            node = 0
            for shift in range(bits - 1, -1, -1):
                bit = value >> shift & 1
                if children[node][bit] == -1:
                    children[node][bit] = len(children)
                    children.append([-1, -1])
                    counts.append(0)
                node = children[node][bit]
                counts[node] += 1
            counts[0] += 1

        def below(value, bound):
            if bound >= 1 << bits:
                return counts[0]
            node = answer = 0
            for shift in range(bits - 1, -1, -1):
                if node == -1:
                    break
                bit = value >> shift & 1
                if bound >> shift & 1:
                    same = children[node][bit]
                    if same != -1:
                        answer += counts[same]
                    node = children[node][bit ^ 1]
                else:
                    node = children[node][bit]
            return answer

        result = 0
        for value in nums:
            result += below(value, high + 1) - below(value, low)
            insert(value)
        return result
