class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)
        masks = [(1 << n) - 1,
                 sum(1 << i for i in range(n) if i % 2),
                 sum(1 << i for i in range(n) if not i % 2),
                 sum(1 << i for i in range(n) if not i % 3)]
        states = set()
        for subset in range(16):
            count = subset.bit_count()
            if count <= presses and (presses - count) % 2 == 0:
                state = 0
                for j in range(4):
                    if subset >> j & 1:
                        state ^= masks[j]
                states.add(state)
        return len(states)
