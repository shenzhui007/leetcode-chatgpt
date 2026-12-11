from typing import List

class Solution:
    def sumPrefixScores(self, words: List[str]) -> List[int]:
        order = sorted(range(len(words)), key=words.__getitem__)
        adjacent = []
        for j in range(1, len(order)):
            common = 0
            for a, b in zip(words[order[j - 1]], words[order[j]]):
                if a != b:
                    break
                common += 1
            adjacent.append(common)

        scores = [len(word) for word in words]

        def accumulate(positions, overlaps):
            stack = []
            total = 0
            for i, common in zip(positions, overlaps):
                count = 1
                while stack and stack[-1][0] >= common:
                    previous, repetitions = stack.pop()
                    total -= previous * repetitions
                    count += repetitions
                total += common * count
                stack.append((common, count))
                scores[i] += total

        accumulate(order[1:], adjacent)
        accumulate(reversed(order[:-1]), reversed(adjacent))
        return scores
