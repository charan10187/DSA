class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current = best = nums[0]
        
        # for i in range(1, len(nums)):
        #     current = max(nums[i], current + nums[i])
        #     best = max(best, current)

        for num in nums[1:]:
            current=max(num,current+num)
            if best<current:
                best=current
        return best

