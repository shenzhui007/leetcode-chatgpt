class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        white = sum(blocks[i] == 'W' for i in range(k))
        best = white
        for i in range(k, len(blocks)):
            white += (blocks[i] == 'W') - (blocks[i - k] == 'W')
            best = min(best, white)
        return best
