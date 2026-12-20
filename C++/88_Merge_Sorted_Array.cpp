// URL: https://leetcode.com/problems/merge-sorted-array/

class Solution {
public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        vector<int>ans;
        for(int i=0; i<m; i++) ans.push_back(nums1[i]);
        ans.insert(ans.end(), nums2.begin(), nums2.end());
        sort(ans.begin(), ans.end());
        nums1.clear();
        nums1.insert(nums1.end(), ans.begin(), ans.end());
    }
};