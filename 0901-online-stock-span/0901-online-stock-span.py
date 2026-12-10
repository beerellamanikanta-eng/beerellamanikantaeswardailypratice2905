
class StockSpanner:

    def __init__(self):
        self.prices = []
        self.spans = []
        self.indexStack = []

    def next(self, price):
        self.prices.append(price)
        i = len(self.prices) - 1

        self.spans.append(1)

        for j in range(i, i + 1):

            while self.indexStack and self.prices[self.indexStack[-1]] <= price:
                self.indexStack.pop()

            if not self.indexStack:
                self.spans[i] = i + 1
            else:
                self.spans[i] = i - self.indexStack[-1]

            self.indexStack.append(i)

        return self.spans[i]
