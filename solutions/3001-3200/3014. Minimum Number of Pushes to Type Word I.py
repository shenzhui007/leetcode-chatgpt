class Solution:
    def minimumPushes(self, word: str) -> int:
        groups, rest = divmod(len(word), 8)
        return 8 * groups * (groups + 1) // 2 + rest * (groups + 1)
