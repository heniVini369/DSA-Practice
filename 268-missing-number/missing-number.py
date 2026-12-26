class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        a={}
        for i in nums:
            a[i]=4
        for i in range(len(nums)+1):
            if i not in a:
                return i
                break
        
        