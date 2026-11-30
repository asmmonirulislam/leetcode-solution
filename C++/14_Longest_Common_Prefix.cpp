class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        sort(strs.begin(), strs.end());
        string first=strs[0], last=strs[strs.size()-1];
        int n = min(first.size(), last.size());
        string ans = "";
        for(int i=0; i<n; i++) {
            if(first[i] != last[i]) {
                return ans;
            }
            ans += first[i];
        }
        return ans;
    }
};