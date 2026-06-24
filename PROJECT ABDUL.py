import heapq

class StockMarketAnalyzer:

    def __init__(self, prices):
        self.prices = prices

    # Dynamic Programming Approach
    def max_profit(self):
        min_price = float('inf')
        max_profit = 0

        for price in self.prices:

            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit

    # Sliding Window
    def moving_average(self, window):

        result = []

        if window > len(self.prices):
            return result

        current_sum = sum(self.prices[:window])

        result.append(current_sum / window)

        for i in range(window, len(self.prices)):

            current_sum += self.prices[i]
            current_sum -= self.prices[i - window]

            result.append(current_sum / window)

        return result

    # Heap
    def top_k_prices(self, k):

        return heapq.nlargest(k, self.prices)

    # Trend Analysis
    def trend_analysis(self):

        increasing = 0
        decreasing = 0

        for i in range(1, len(self.prices)):

            if self.prices[i] > self.prices[i - 1]:
                increasing += 1

            elif self.prices[i] < self.prices[i - 1]:
                decreasing += 1

        if increasing > decreasing:
            return "UPTREND"

        elif decreasing > increasing:
            return "DOWNTREND"

        else:
            return "SIDEWAYS"


# Sample Data
stock_prices = [100, 180, 260, 310, 40, 535, 695]

analyzer = StockMarketAnalyzer(stock_prices)

print("Stock Prices:", stock_prices)

print("\nMaximum Profit:",
      analyzer.max_profit())

print("\nMoving Average (Window=3):")
print(analyzer.moving_average(3))

print("\nTop 3 Highest Prices:")
print(analyzer.top_k_prices(3))

print("\nTrend Analysis:")
print(analyzer.trend_analysis())