class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        words = sentence.split(' ')
        for i, word in enumerate(words):
            if word.startswith('$') and word[1:].isdigit():
                cents = int(word[1:]) * (100 - discount)
                dollars, fraction = divmod(cents, 100)
                words[i] = f'${dollars}.{fraction:02d}'
        return ' '.join(words)
