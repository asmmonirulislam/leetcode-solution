// URL: https://leetcode.com/problems/valid-parentheses/description/

class Solution {
public:
    bool isValid(string s) {
        unordered_map<char, char>mp = {
            {'(', ')'},
            {'{', '}'},
            {'[', ']'}
        };
        stack<char>st;
        for(char &ch:s) {
            if(!st.empty() and ch == mp[st.top()]) {
                st.pop();
            }else {
                st.push(ch);
            }
        }
        return st.empty();
    }
};