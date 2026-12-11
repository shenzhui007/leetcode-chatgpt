class Solution:
    def countPoints(self, rings: str) -> int:
        color_bit = {'R': 1, 'G': 2, 'B': 4}
        masks = [0] * 10
        for i in range(0, len(rings), 2):
            masks[int(rings[i + 1])] |= color_bit[rings[i]]
        return masks.count(7)
