class TextEditor:
    def __init__(self):
        self.before = []
        self.after = []

    def addText(self, text: str) -> None:
        self.before.extend(text)

    def deleteText(self, k: int) -> int:
        count = min(k, len(self.before))
        del self.before[len(self.before) - count:]
        return count

    def cursorLeft(self, k: int) -> str:
        for _ in range(min(k, len(self.before))):
            self.after.append(self.before.pop())
        return ''.join(self.before[-10:])

    def cursorRight(self, k: int) -> str:
        for _ in range(min(k, len(self.after))):
            self.before.append(self.after.pop())
        return ''.join(self.before[-10:])
