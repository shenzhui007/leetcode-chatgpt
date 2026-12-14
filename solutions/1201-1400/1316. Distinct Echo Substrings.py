class Solution:
    def distinctEchoSubstrings(self, text: str) -> int:
        n=len(text)
        answer=0
        for length in range(1,n//2+1):
            matched=0
            seen=set()
            for i in range(n-length):
                if text[i]==text[i+length]:
                    matched+=1
                else:
                    matched=0
                if matched>=length:
                    seen.add(text[i-length+1:i+1])
            answer+=len(seen)
        return answer
