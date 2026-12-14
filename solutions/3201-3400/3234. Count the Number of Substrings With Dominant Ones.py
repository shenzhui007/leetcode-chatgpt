class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        n = len(s)
        zeros = [i for i, ch in enumerate(s) if ch == "0"] + [n]
        total = first = 0
        for left in range(n):
            total += zeros[first] - left
            j = first
            while zeros[j] < n:
                count = j - first + 1
                earliest = left + count * (count + 1) - 1
                if earliest >= n:
                    break
                total += max(0, zeros[j + 1] - max(zeros[j], earliest))
                j += 1
            first += s[left] == "0"
        return total
