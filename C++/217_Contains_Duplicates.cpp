// Problem URL: https://leetcode.com/problems/contains-duplicate/description/
// author:  asmmonirulislam
// created: 16.12.2026 16:43:41

class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        for(int i=1; i<(int)nums.size(); i++) {
            if(nums[i-1]==nums[i]) return true;
        }
        return false;
    }
};