# URL: https://leetcode.com/problems/median-of-two-sorted-arrays/submissions/2089993415/

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        merged = nums1+nums2
        merged.sort()
        n = len(merged)
        mid = n//2
        median = merged[mid] if n%2!=0 else (merged[mid-1]+merged[mid])/2
        return median 