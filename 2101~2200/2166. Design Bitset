class Bitset:
    def __init__(self, size: int):
        self.bits = bytearray(size)
        self.inverted = 0
        self.ones = 0

    def fix(self, idx: int) -> None:
        if self.bits[idx] == self.inverted:
            self.bits[idx] ^= 1
            self.ones += 1

    def unfix(self, idx: int) -> None:
        if self.bits[idx] != self.inverted:
            self.bits[idx] ^= 1
            self.ones -= 1

    def flip(self) -> None:
        self.inverted ^= 1
        self.ones = len(self.bits) - self.ones

    def all(self) -> bool:
        return self.ones == len(self.bits)

    def one(self) -> bool:
        return self.ones > 0

    def count(self) -> int:
        return self.ones

    def toString(self) -> str:
        return ''.join('1' if bit ^ self.inverted else '0' for bit in self.bits)
