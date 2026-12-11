class Solution:
    def countPalindromes(self, s: str) -> int:
        right = [0] * 10
        suffix = [0] * 100
        for char in s:
            digit = int(char)
            for earlier in range(10):
                suffix[10 * digit + earlier] += right[earlier]
            right[digit] += 1

        left = [0] * 10
        prefix = [0] * 100
        answer = 0
        for char in s:
            digit = int(char)
            right[digit] -= 1
            for later in range(10):
                suffix[10 * later + digit] -= right[later]
            answer += sum(a * b for a, b in zip(prefix, suffix))
            for earlier in range(10):
                prefix[10 * earlier + digit] += left[earlier]
            left[digit] += 1
        return answer % (10**9 + 7)
