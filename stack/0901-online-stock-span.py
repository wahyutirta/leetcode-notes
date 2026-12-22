# 901. Online Stock Span (Medium)
# https://leetcode.com/problems/online-stock-span/
#
# Problem (in my words):
#   I make a class. next(price) gives the price of one more day. For each
#   day, I return the span: the number of days in a row, back from today,
#   with a price less than or equal to today's price. Today counts.
#   Example: next(100) -> 1, next(80) -> 1, next(60) -> 1, next(70) -> 2, next(60) -> 1,
#            next(75) -> 4, next(85) -> 6
#   Limits: 1 <= price <= 10^5
#           a maximum of 10^4 calls to next
#
# Keywords -> what to loop:
#   "span", "back from today"  -> a stack: each price waits until a bigger price comes.
#   "in a row"                 -> each stack item keeps the span that it covers. One pop
#                                 jumps over many days.
#   "next(price)" calls        -> design a class: the stack is a field. The pops are O(1)
#                                 on average.

# 901. Online Stock Span: Python version of 0901-online-stock-span.java (same approach)


class StockSpanner:
    def __init__(self):
        # each item: (price, span). The span counts the days that the item covers.
        self.ad = []

    def next(self, price: int) -> int:
        # today counts
        count_day = 1
        while self.ad:
            price_last_item, num_days_last_item = self.ad[-1]
            # a price that is less than or equal to today's price: its days join today's span
            if price_last_item <= price:
                count_day = num_days_last_item + count_day
                self.ad.pop()
            else:
                break
        self.ad.append((price, count_day))
        return count_day


if __name__ == "__main__":
    def run(prices):
        s = StockSpanner()
        return [s.next(p) for p in prices]

    # LeetCode example
    assert run([100, 80, 60, 70, 60, 75, 85]) == [1, 1, 1, 2, 1, 4, 6]
    # an equal price continues the span
    assert run([5, 5, 5]) == [1, 2, 3]
    # higher each day
    assert run([1, 2, 3]) == [1, 2, 3]
    # lower each day
    assert run([3, 2, 1]) == [1, 1, 1]
    print("901 Online Stock Span: all tests passed")
