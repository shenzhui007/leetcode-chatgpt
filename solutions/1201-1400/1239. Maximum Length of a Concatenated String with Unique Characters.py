from typing import List


class Solution:
    def maxLength(self, arr: List[str]) -> int:
        states={0}
        for word in arr:
            if len(set(word))!=len(word):
                continue
            mask=sum(1<<(ord(ch)-97) for ch in word)
            states|={old|mask for old in states if old&mask==0}
        return max(state.bit_count() for state in states)
