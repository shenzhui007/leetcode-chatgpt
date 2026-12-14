class BrowserHistory:
    def __init__(self, homepage: str):
        self.pages = [homepage]
        self.index = 0

    def visit(self, url: str) -> None:
        del self.pages[self.index + 1:]
        self.pages.append(url)
        self.index += 1

    def back(self, steps: int) -> str:
        self.index = max(0, self.index - steps)
        return self.pages[self.index]

    def forward(self, steps: int) -> str:
        self.index = min(len(self.pages) - 1, self.index + steps)
        return self.pages[self.index]
