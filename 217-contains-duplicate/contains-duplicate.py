class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dup=set(nums)
        my_set=list(dup)
        if len(my_set)!=len(nums) :
            return True
        else:
            return False