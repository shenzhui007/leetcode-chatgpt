class Solution:
    def shortestMatchingSubstring(self, s: str, p: str) -> int:
        from bisect import bisect_left

        def starts(part):
            if not part:
                return list(range(len(s)+1))
            text = part + "#" + s
            pi = [0]*len(text)
            hits = []
            for i in range(1, len(text)):
                j = pi[i-1]
                while j and text[i] != text[j]:
                    j = pi[j-1]
                pi[i] = j + (text[i] == text[j])
                if pi[i] == len(part):
                    hits.append(i-2*len(part))
            return hits

        a, b, c = p.split("*")
        middle, end = starts(b), starts(c)
        best = len(s)+1
        for i in starts(a):
            j = bisect_left(middle, i+len(a))
            if j == len(middle):
                break
            k = bisect_left(end, middle[j]+len(b))
            if k == len(end):
                break
            best = min(best, end[k]+len(c)-i)
        return best if best <= len(s) else -1
