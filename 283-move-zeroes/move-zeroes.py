class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        num = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[num] = nums[num], nums[i]
                num += 1
                
        