class Solution:
    def clearStars(self, s: str) -> str:
        stacks = [[] for _ in range(26)]
        result = list(s)
        for i, ch in enumerate(s):
            if ch != "*":
                stacks[ord(ch) - ord("a")].append(i)
                continue
            result[i] = ""
            for stack in stacks:
                if stack:
                    result[stack.pop()] = ""
                    break
        return "".join(result)
