from typing import List


class Solution:
    def spellchecker(self, wordlist: List[str], queries: List[str]) -> List[str]:
        def devowel(word):
            return "".join("*" if c in "aeiou" else c for c in word.lower())

        exact = set(wordlist)
        case = {}
        vowels = {}
        for word in wordlist:
            case.setdefault(word.lower(), word)
            vowels.setdefault(devowel(word), word)

        answer = []
        for query in queries:
            if query in exact:
                answer.append(query)
            elif query.lower() in case:
                answer.append(case[query.lower()])
            else:
                answer.append(vowels.get(devowel(query), ""))
        return answer
