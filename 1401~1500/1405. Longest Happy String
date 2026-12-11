from heapq import heapify, heappop, heappush

class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        counts = [(-count, letter) for count, letter in zip((a, b, c), 'abc') if count]
        heapify(counts)
        result = []
        while counts:
            remaining, letter = heappop(counts)
            if len(result) >= 2 and result[-1] == result[-2] == letter:
                if not counts:
                    break
                alternative = heappop(counts)
                heappush(counts, (remaining, letter))
                remaining, letter = alternative
            result.append(letter)
            if remaining < -1:
                heappush(counts, (remaining + 1, letter))
        return ''.join(result)
