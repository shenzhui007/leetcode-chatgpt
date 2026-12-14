from collections import deque


class Solution:
    def kSimilarity(self, s1: str, s2: str) -> int:
        queue = deque([(s1, 0)])
        seen = {s1}
        while queue:
            current, steps = queue.popleft()
            if current == s2:
                return steps

            i = next(i for i, c in enumerate(current) if c != s2[i])
            for j in range(i + 1, len(current)):
                # Fix the first mismatch without breaking any correct position.
                if current[j] != s2[i] or current[j] == s2[j]:
                    continue
                chars = list(current)
                chars[i], chars[j] = chars[j], chars[i]
                candidate = "".join(chars)
                if candidate not in seen:
                    seen.add(candidate)
                    queue.append((candidate, steps + 1))
        return -1
