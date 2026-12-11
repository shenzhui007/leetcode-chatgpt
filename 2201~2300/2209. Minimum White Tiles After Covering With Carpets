class Solution:
    def minimumWhiteTiles(self, floor: str, numCarpets: int, carpetLen: int) -> int:
        length = len(floor)
        if numCarpets * carpetLen >= length:
            return 0

        white = [int(tile) for tile in floor]
        previous = [0] * (length + 1)
        for i in range(length - 1, -1, -1):
            previous[i] = previous[i + 1] + white[i]
        for _ in range(numCarpets):
            current = [0] * (length + 1)
            for i in range(length - 1, -1, -1):
                after_carpet = min(length, i + carpetLen)
                current[i] = min(white[i] + current[i + 1], previous[after_carpet])
            previous = current
        return previous[0]
