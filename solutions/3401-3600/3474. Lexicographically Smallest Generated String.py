class Solution:
    def generateString(self, str1: str, str2: str) -> str:
        m = len(str2)
        text = ["a"]*(len(str1)+m-1)
        fixed = [False]*len(text)
        for i, flag in enumerate(str1):
            if flag == "T":
                for j, c in enumerate(str2, i):
                    if fixed[j] and text[j] != c:
                        return ""
                    text[j] = c
                    fixed[j] = True
        pattern = list(str2)
        for i, flag in enumerate(str1):
            if flag == "F" and text[i:i+m] == pattern:
                for j in range(i+m-1, i-1, -1):
                    if not fixed[j]:
                        text[j] = "b"
                        fixed[j] = True
                        break
                else:
                    return ""
        return "".join(text)
