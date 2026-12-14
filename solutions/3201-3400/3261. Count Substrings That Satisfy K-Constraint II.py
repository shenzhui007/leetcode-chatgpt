from typing import List


class Solution:
    def countKConstraintSubstrings(self, s: str, k: int, queries: List[List[int]]) -> List[int]:
        end = [len(s)] * len(s)
        prefix = [0]
        left = 0
        counts = [0, 0]
        for right, ch in enumerate(s):
            counts[int(ch)] += 1
            while min(counts) > k:
                end[left] = right
                counts[int(s[left])] -= 1
                left += 1
            prefix.append(prefix[-1] + right - left + 1)
        answer = []
        for a, b in queries:
            cut = min(b + 1, end[a])
            width = cut - a
            answer.append(width * (width + 1) // 2 + prefix[b + 1] - prefix[cut])
        return answer
