# URL: https://leetcode.com/problems/valid-anagram/description/


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        anagram = set(s)

        for letter in anagram:
            if s.count(letter) != t.count(letter):
                return False
        return True