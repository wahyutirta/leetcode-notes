/*
 * 901. Online Stock Span (Medium)
 * https://leetcode.com/problems/online-stock-span/
 *
 * Problem (in my words):
 *   I make a class. next(price) gives the price of one more day. For each
 *   day, I return the span: the number of days in a row, back from today,
 *   with a price less than or equal to today's price. Today counts.
 *   Example: next(100) -> 1, next(80) -> 1, next(60) -> 1, next(70) -> 2, next(60) -> 1,
 *            next(75) -> 4, next(85) -> 6
 *   Limits: 1 <= price <= 10^5
 *           a maximum of 10^4 calls to next
 *
 * Keywords -> what to loop:
 *   "span", "back from today"  -> a stack: each price waits until a bigger price comes.
 *   "in a row"                 -> each stack item keeps the span that it covers. One pop
 *                                 jumps over many days.
 *   "next(price)" calls        -> design a class: the stack is a field. The pops are O(1)
 *                                 on average.
 */

class StockSpanner {
    // List<List<Integer> storage;
    // each item: [price, span]. The span counts the days that the item covers.
    ArrayDeque<int[]> ad;
    public StockSpanner() {
        // storage = new ArrayList<>();
        ad = new ArrayDeque<>();
    }
    
    public int next(int price) {
        // today counts
        int countDay = 1;

        while(!ad.isEmpty()){
            int[] lastItem = ad.peek();
            int priceLastItem = lastItem[0];
            int numDaysLastItem = lastItem[1];

            // a price that is less than or equal to today's price: its days join today's span
            if (priceLastItem <= price){
                countDay = numDaysLastItem + countDay;
                ad.pop();
            } else {
                break;
            }
        }
        int[] dayInfo = new int[] {price, countDay};
        
        ad.push(dayInfo);

        return countDay;
    }
}

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner obj = new StockSpanner();
 * int param_1 = obj.next(price);
 */
