class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        last_vowel = dict.fromkeys('aeiou', -1)
        last_consonant = -1
        answer = 0
        for i, char in enumerate(word):
            if char in last_vowel:
                last_vowel[char] = i
                answer += max(0, min(last_vowel.values()) - last_consonant)
            else:
                last_consonant = i
        return answer
