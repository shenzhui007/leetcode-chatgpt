class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        def at_least(limit):
            freq = dict.fromkeys("aeiou", 0)
            left = total = consonants = kinds = 0
            for ch in word:
                if ch in freq:
                    kinds += freq[ch] == 0
                    freq[ch] += 1
                else:
                    consonants += 1
                while kinds == 5 and consonants >= limit:
                    x = word[left]
                    left += 1
                    if x in freq:
                        freq[x] -= 1
                        kinds -= freq[x] == 0
                    else:
                        consonants -= 1
                total += left
            return total
        return at_least(k) - at_least(k + 1)
