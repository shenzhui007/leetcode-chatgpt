from typing import List


class Solution:
    def countPalindromePaths(self, parent: List[int], s: str) -> int:
        children = [[] for _ in parent]
        for i in range(1, len(parent)):
            children[parent[i]].append(i)

        bits = [1 << i for i in range(26)]
        counts = {}
        answer = 0
        stack = [(0, 0)]
        while stack:
            node, mask = stack.pop()
            # A valid partner differs in zero or one letter parity.
            same = counts.get(mask, 0)
            answer += same
            for bit in bits:
                answer += counts.get(mask ^ bit, 0)
            counts[mask] = same + 1
            for child in children[node]:
                bit = bits[ord(s[child]) - ord("a")]
                stack.append((child, mask ^ bit))
        return answer
