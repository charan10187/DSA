class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        left=1
        right=max(nums)
        while left<=right:
            total=0
            mid=(left+right)//2
            for num in nums:
                current=(num+mid-1)//mid
                total+=current
            if total<=threshold:
                right=mid-1
            else:
                left=mid+1
        return left