class Solution:
    def smallestNumber(self, pattern: str) -> str:
        pending = []
        answer = []
        for i in range(len(pattern) + 1):
            pending.append(str(i + 1))
            if i == len(pattern) or pattern[i] == 'I':
                answer.extend(reversed(pending))
                pending.clear()
        return ''.join(answer)
