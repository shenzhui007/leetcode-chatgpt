class Solution:
    def minMaxDifference(self, num: int) -> int:
        s = str(num)
        first = next((digit for digit in s if digit != "9"), "9")
        return int(s.replace(first, "9")) - int(s.replace(s[0], "0"))
