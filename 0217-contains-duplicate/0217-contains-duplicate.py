class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # for num in nums:
        #     if nums.count(num)>1:
        #         return True
        # return False
        
        # duplicate=set(nums)
        # if len(duplicate)==len(nums):
            # return False
        # return True

        if len(set(nums))==len(nums):
            return False
        return True

