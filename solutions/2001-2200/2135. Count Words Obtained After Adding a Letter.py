from typing import List

class Solution:
    def wordCount(self, startWords: List[str], targetWords: List[str]) -> int:
        def letter_mask(word):
            mask = 0
            for char in word:
                mask |= 1 << (ord(char) - ord('a'))
            return mask

        start_masks = {letter_mask(word) for word in startWords}
        answer = 0
        for word in targetWords:
            mask = letter_mask(word)
            bits = mask
            while bits:
                bit = bits & -bits
                if mask ^ bit in start_masks:
                    answer += 1
                    break
                bits ^= bit
        return answer
