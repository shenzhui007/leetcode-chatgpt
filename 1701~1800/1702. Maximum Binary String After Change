class Solution:
    def maximumBinaryString(self, binary: str) -> str:
        first = binary.find('0')
        if first == -1:
            return binary
        zero = first + binary.count('0') - 1
        return '1' * zero + '0' + '1' * (len(binary) - zero - 1)
