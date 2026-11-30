class Solution:
    def longestPalindrome(self, s: str) -> str:
        t = "#" + "#".join(s) + "#"
        radius = [0] * len(t)
        center = right = 0
        best_center = 0                      # where the longest palindrome is centered in t

        for i in range(len(t)):
            if i < right:
                radius[i] = min(right - i, radius[2 * center - i])
            while (i - radius[i] - 1 >= 0 and i + radius[i] + 1 < len(t)
                   and t[i - radius[i] - 1] == t[i + radius[i] + 1]):
                radius[i] += 1
            if i + radius[i] > right:
                center, right = i, i + radius[i]
            if radius[i] > radius[best_center]:
                best_center = i              # just remember the index, which is O(1)

        r = radius[best_center]
        return t[best_center - r : best_center + r + 1].replace("#", "")   # slice once