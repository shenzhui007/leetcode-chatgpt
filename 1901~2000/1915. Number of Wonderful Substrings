class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        counts = [0] * 1024
        counts[0] = 1
        mask = answer = 0
        for char in word:
            mask ^= 1 << (ord(char) - 97)
            answer += counts[mask]
            for bit in range(10):
                answer += counts[mask ^ (1 << bit)]
            counts[mask] += 1
        return answer
