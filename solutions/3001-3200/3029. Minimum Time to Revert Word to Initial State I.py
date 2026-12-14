class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        for removed in range(k, len(word), k):
            if word.startswith(word[removed:]):
                return removed // k
        return (len(word) + k - 1) // k
