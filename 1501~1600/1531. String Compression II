from functools import cache

class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:
        size = len(s)

        @cache
        def shortest(start, deletions):
            if size - start <= deletions:
                return 0

            best = size
            if deletions:
                best = shortest(start + 1, deletions - 1)
            count = removed = 0
            for end in range(start, size):
                if s[end] == s[start]:
                    count += 1
                else:
                    removed += 1
                    if removed > deletions:
                        break
                encoded = 1 if count == 1 else 1 + len(str(count))
                best = min(best, encoded + shortest(end + 1, deletions - removed))
            return best

        return shortest(0, k)
