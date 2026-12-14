class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        if n < 3:
            return ""
        cost = [float("inf")] * n + [0]
        first = [""] * (n+1)
        runs = [0] * (n+1)
        parts = [""] * n
        for i in range(n-3, -1, -1):
            choices = []
            for size in (3, 4, 5):
                j = i+size
                if j > n or cost[j] == float("inf"):
                    continue
                group = sorted(caption[i:j])
                c = group[(size-1)//2]
                value = cost[j] + sum(abs(ord(x)-ord(c)) for x in group)
                length = size + (runs[j] if first[j] == c else 0)
                order = length if first[i+length] < c else 2*n-length
                choices.append((value, c, order, c*size))
            cost[i], first[i], order, parts[i] = min(choices)
            runs[i] = min(order, 2*n-order)
        ans = []
        i = 0
        while i < n:
            ans.append(parts[i])
            i += len(parts[i])
        return "".join(ans)
