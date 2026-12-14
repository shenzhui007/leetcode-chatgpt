class Solution:
    def convertDateToBinary(self, date: str) -> str:
        return "-".join(format(int(x), "b") for x in date.split("-"))
