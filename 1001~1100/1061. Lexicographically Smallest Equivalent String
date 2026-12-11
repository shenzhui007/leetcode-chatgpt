class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        parent = list(range(26))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for a,b in zip(s1,s2):
            x,y = find(ord(a)-97),find(ord(b)-97)
            parent[max(x,y)] = min(x,y)
        return "".join(chr(find(ord(ch)-97)+97) for ch in baseStr)
