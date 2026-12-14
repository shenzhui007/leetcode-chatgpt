class Solution:
    def maximumXor(self, s: str, t: str) -> str:
        a = [t.count("0"), t.count("1")]
        ans = []
        for x in map(int, s):
            y = 1-x if a[1-x] else x
            a[y] -= 1
            ans.append(str(x ^ y))
        return "".join(ans)
