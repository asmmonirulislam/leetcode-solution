# URL: https://leetcode.com/problems/majority-element/description/

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dic = {}

        for num in nums:
            if num in dic:
                dic[num]+=1
            else: dic[num]=1
        
        for key, val in dic.items():
            if val > (len(nums)/2):
                return key
        