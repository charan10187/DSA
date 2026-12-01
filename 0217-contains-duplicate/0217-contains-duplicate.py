class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # for num in nums:
        #     if nums.count(num)>1:
        #         return True
        # return False

        if len(set(nums))!=len(nums):
            return True
        return False