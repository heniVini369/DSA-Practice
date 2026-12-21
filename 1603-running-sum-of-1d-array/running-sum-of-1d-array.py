class Solution: 
    def runningSum(self, nums: list[int]) -> list[int]:
        sum=0
        display=[]
        for i in range(len(nums)):
            sum+=nums[i]
            display.append(sum)    
        return display 
               
