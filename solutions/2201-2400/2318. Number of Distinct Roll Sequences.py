from math import gcd

class Solution:
    def distinctSequences(self, n: int) -> int:
        if n == 1:
            return 6

        mod = 10**9 + 7
        states = [(a, b) for a in range(1, 7) for b in range(1, 7)
                  if a != b and gcd(a, b) == 1]
        indices = {pair: i for i, pair in enumerate(states)}
        transitions = []
        for a, b in states:
            transitions.append([indices[(b, c)] for c in range(1, 7)
                                if c != a and (b, c) in indices])

        counts = [1] * len(states)
        for _ in range(2, n):
            following = [0] * len(states)
            for i, value in enumerate(counts):
                for target in transitions[i]:
                    following[target] += value
            counts = [value % mod for value in following]
        return sum(counts) % mod
