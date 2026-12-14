class Solution:
    def countCompleteSubstrings(self, word: str, k: int) -> int:
        letters = [ord(c) - ord("a") for c in word]
        n = len(letters)
        total = start = 0
        for end in range(1, n + 1):
            if end < n and abs(letters[end] - letters[end - 1]) <= 2:
                continue
            # Every adjacent pair in [start, end) meets the distance limit.
            for distinct in range(1, min(26, (end - start) // k) + 1):
                width = distinct * k
                counts = [0] * 26
                matched = 0
                for i in range(start, end):
                    x = letters[i]
                    matched -= counts[x] == k
                    counts[x] += 1
                    matched += counts[x] == k
                    if i - start >= width:
                        y = letters[i - width]
                        matched -= counts[y] == k
                        counts[y] -= 1
                        matched += counts[y] == k
                    total += matched == distinct
            start = end
        return total
