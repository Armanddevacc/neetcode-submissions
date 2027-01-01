class VisitedNode:
    def __init__(self, url, prev = None, next = None):
        self.url  = url
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = VisitedNode(homepage)

    def visit(self, url: str) -> None:
        self.history.next = VisitedNode(url, self.history)
        self.history = self.history.next

    def back(self, steps: int) -> str:
        i = 0
        while self.history.prev and i < steps:
            self.history = self.history.prev
            i+=1
        return self.history.url

    def forward(self, steps: int) -> str:
        i = 0
        while self.history.next and i < steps:
            self.history = self.history.next
            i+=1
        return self.history.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)