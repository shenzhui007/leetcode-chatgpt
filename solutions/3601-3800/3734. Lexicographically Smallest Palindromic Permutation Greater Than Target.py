class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        from collections import Counter
        count = Counter(s)
        mid = "".join(c for c in count if count[c]%2)
        if len(mid) > 1:
            return ""
        for c in count:
            count[c] //= 2
        keys = sorted(count)
        m = len(s)//2
        i = 0
        while i < m and count[target[i]]:
            count[target[i]] -= 1
            i += 1
        if i == m:
            h = target[:m]
            if h+mid+h[::-1] > target:
                return h+mid+h[::-1]
            i -= 1
            if i >= 0:
                count[target[i]] += 1
        while i >= 0:
            for c in keys:
                if c > target[i] and count[c]:
                    count[c] -= 1
                    h = target[:i]+c+"".join(x*count[x] for x in keys)
                    return h+mid+h[::-1]
            i -= 1
            if i >= 0:
                count[target[i]] += 1
        return ""
