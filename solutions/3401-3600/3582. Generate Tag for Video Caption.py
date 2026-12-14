class Solution:
    def generateTag(self, caption: str) -> str:
        words = caption.split()
        if not words:
            return "#"
        return ("#" + words[0].lower() + "".join(w.capitalize() for w in words[1:]))[:100]
