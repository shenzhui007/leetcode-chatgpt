class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        n = len(word)
        prefix = [0] * n
        for i in range(1, n):
            j = prefix[i - 1]
            while j and word[i] != word[j]:
                j = prefix[j - 1]
            if word[i] == word[j]:
                j += 1
            prefix[i] = j

        # Try proper borders from longest to shortest.
        length = prefix[-1]
        while length:
            if (n - length) % k == 0:
                return (n - length) // k
            length = prefix[length - 1]
        return (n + k - 1) // k
