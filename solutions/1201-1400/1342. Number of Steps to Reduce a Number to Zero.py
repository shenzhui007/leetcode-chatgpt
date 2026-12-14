class Solution:
    def numberOfSteps(self, num: int) -> int:
        return num.bit_length()-1+num.bit_count() if num else 0
