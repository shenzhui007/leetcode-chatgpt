class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        mod = 10**9 + 7
        ways = [1] + [0] * len(pressedKeys)
        for i, key in enumerate(pressedKeys):
            limit = 4 if key in '79' else 3
            count = 0
            for j in range(i, max(-1, i - limit), -1):
                if pressedKeys[j] != key:
                    break
                count += ways[j]
            ways[i + 1] = count % mod
        return ways[-1]
