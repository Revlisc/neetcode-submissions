class Solution {
    /**
     * @param {number} prices
     * @return {number}
     */
    maxProfit(prices) {

        let profit = 0
        let high = 1
        let low = 0

        while (high < prices.length) {
            let current = prices[high] - prices[low]
            if (current > profit) {
                profit = current
            } else if (prices[low] < prices[high]) {
                high = Math.max(high, current)
            } else {
                low = high
            }
            high++
        }
        return profit
    }
}
