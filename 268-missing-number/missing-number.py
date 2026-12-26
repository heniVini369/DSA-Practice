class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        a=set(nums)
        n=len(nums)

        for i in range(len(nums)+1):
            if i not in a:
                return i
                break
        
        