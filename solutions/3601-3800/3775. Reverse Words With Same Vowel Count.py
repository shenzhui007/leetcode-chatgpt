class Solution:
    def reverseWords(self, s: str) -> str:
        def vowels(w):
            return sum(c in "aeiou" for c in w)

        words = s.split()
        k = vowels(words[0])
        return " ".join(w[::-1] if i and vowels(w) == k else w for i, w in enumerate(words))
