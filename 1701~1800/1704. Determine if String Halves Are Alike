class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = set('aeiouAEIOU')
        middle = len(s) // 2
        return sum(s[i] in vowels for i in range(middle)) == sum(
            s[i] in vowels for i in range(middle, len(s)))
