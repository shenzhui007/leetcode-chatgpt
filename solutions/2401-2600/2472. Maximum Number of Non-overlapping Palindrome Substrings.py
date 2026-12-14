class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        first_available = 0
        answer = 0
        for end in range(k, len(s) + 1):
            for length in (k, k + 1):
                start = end - length
                if start >= first_available:
                    segment = s[start:end]
                    if segment == segment[::-1]:
                        answer += 1
                        first_available = end
                        break
        return answer
