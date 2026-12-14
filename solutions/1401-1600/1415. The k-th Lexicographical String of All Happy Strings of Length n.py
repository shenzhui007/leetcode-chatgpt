class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        if k > 3 * (1 << (n - 1)):
            return ''
        rank = k - 1
        result = []
        last = ''
        for left in range(n - 1, -1, -1):
            choices = [letter for letter in 'abc' if letter != last]
            index, rank = divmod(rank, 1 << left)
            last = choices[index]
            result.append(last)
        return ''.join(result)
