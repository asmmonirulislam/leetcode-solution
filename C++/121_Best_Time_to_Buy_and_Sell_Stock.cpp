// URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/

class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int buy = prices[0];
        int profit = 0;
        for(auto &price: prices) {
            profit = max(profit, price-buy);
            buy = min(buy, price);
        }
        return profit;
    }
};