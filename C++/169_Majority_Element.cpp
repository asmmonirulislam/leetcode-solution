// URL: https://leetcode.com/problems/majority-element/description/

class Solution {
public:
    int majorityElement(vector<int>& nums) {
        unordered_map<int, int>freq;
        for(auto &i:nums) {
            freq[i]++;
        }
        int n = nums.size()/2, ans=-1;
        for(auto &[num, val]:freq) {
            if(val>n) {
                ans=num;
                break;
            }
        }
        return ans;
    }
};