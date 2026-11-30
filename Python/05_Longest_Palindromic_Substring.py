# URL: https://leetcode.com/problems/longest-palindromic-substring/description/


# Brute Force Technique: O(n^3)

class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s)<=1: return s
        max_length = 1
        max_str = s[0]
        for i in range(len(s)-1):
            for j in range(i+1, len(s)):
                if j-i+1 > max_length and s[i:j+1] == s[i:j+1][::-1]:
                    max_length = j-i+1
                    max_str = s[i: j+1]
        return max_str


# Expand Around Center: O(n^2)

class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(l:int, r:int)->str:
            while l>=0 and r<len(s) and s[l]==s[r]:
                l-=1; r+=1
            return s[l+1:r]
        max_str = s[0]
        for i in range(len(s)):
            odd = expand(i, i)
            even = expand(i, i+1)
            max_str = max(max_str, odd, even, key=len)
        return max_str
        
# Dynamic Programming Approach: O(n^2)

class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp =[[False for _ in range(len(s))] for _ in range(len(s))]
        max_length = 1
        max_str = s[0]

        for i in range(len(s)):
            dp[i][i]=True
            for j in range(i):
                if s[j]==s[i] and (i-j<=2 or dp[j+1][i-1]):
                    dp[j][i]=True
                    if i-j+1 > max_length:
                        max_length = i-j+1
                        max_str = s[j:i+1]
        return max_str
        
        
        
# Manacher Algorithm: O(n)

class Solution:
    def longestPalindrome(self, s: str) -> str:
        t = '#' + '#'.join(s) + '#'
        radius = [0]*len(t)
        center=right=best_center=0
        for i in range(len(t)):
            if i<right:
                radius[i] = min(right-i, radius[2*center-i])
            while (i-radius[i]-1>=0) and (i+radius[i]+1<len(t)) and (t[i-radius[i]-1]==t[i+radius[i]+1]):
                radius[i]+=1
            if i+radius[i] > right:
                center, right = i, i+radius[i]
            if radius[i] > radius[best_center]:
                best_center=i
        r = radius[best_center]
        return t[best_center-r : best_center+r+1].replace('#', '')