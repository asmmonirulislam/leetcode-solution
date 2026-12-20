// URL: https://leetcode.com/problems/valid-anagram/description/

class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.length()!=t.length()) return false;
        vector<int>cnt(26, 0);
        for(int i=0; i<(int)s.size(); i++) {
            cnt[s[i]-'a']++;
            cnt[t[i]-'a']--;
        }
        return count(cnt.begin(), cnt.end(), 0) == 26;
    }
};