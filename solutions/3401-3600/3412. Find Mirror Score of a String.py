class Solution:
    def calculateScore(self, s: str) -> int:
        stacks = [[] for _ in range(26)]
        score = 0
        for i, c in enumerate(s):
            x = ord(c)-97
            if stacks[25-x]:
                score += i - stacks[25-x].pop()
            else:
                stacks[x].append(i)
        return score
