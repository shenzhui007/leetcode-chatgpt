class Solution:
    def concatHex36(self, n: int) -> str:
        x = n**3
        s = ""
        while x:
            x, r = divmod(x, 36)
            s = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[r]+s
        return format(n*n, "X")+s
