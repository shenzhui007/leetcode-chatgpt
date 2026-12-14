class Solution:
    def specialPalindrome(self, n: int) -> int:
        target = str(n)
        best = 10**18
        for mask in range(16):
            even = [2*i+2 for i in range(4) if mask >> i & 1]
            for odd in (0, 1, 3, 5, 7, 9):
                length = sum(even)+odd
                if not len(target) <= length <= 17:
                    continue
                mid = str(odd) if odd else ""
                counts = {str(x): x//2 for x in even+[odd]}
                keys = sorted(counts)

                def search(s, larger):
                    if len(s) == length//2:
                        v = int(s+mid+s[::-1])
                        return v if v > n else None
                    for c in keys:
                        if counts[c] and (larger or c >= target[len(s)]):
                            counts[c] -= 1
                            v = search(s+c, larger or c > target[len(s)])
                            counts[c] += 1
                            if v is not None:
                                return v
                    return None

                v = search("", length > len(target))
                if v is not None:
                    best = min(best, v)
        return best
