class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        from collections import Counter
        count = Counter(s)
        keys = sorted(count)
        i = 0
        while i < len(s) and count[target[i]]:
            count[target[i]] -= 1
            i += 1
        while i >= 0:
            if i < len(s):
                for c in keys:
                    if c > target[i] and count[c]:
                        count[c] -= 1
                        return target[:i]+c+"".join(x*count[x] for x in keys)
            i -= 1
            if i >= 0:
                count[target[i]] += 1
        return ""
