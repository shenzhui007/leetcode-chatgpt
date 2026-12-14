class Fancy:
    MOD = 10**9 + 7

    def __init__(self):
        self.values = []
        self.scale = 1
        self.offset = 0

    def append(self, val: int) -> None:
        inverse = pow(self.scale, -1, self.MOD)
        self.values.append((val - self.offset) * inverse % self.MOD)

    def addAll(self, inc: int) -> None:
        self.offset = (self.offset + inc) % self.MOD

    def multAll(self, m: int) -> None:
        self.scale = self.scale * m % self.MOD
        self.offset = self.offset * m % self.MOD

    def getIndex(self, idx: int) -> int:
        if idx >= len(self.values):
            return -1
        return (self.values[idx] * self.scale + self.offset) % self.MOD
