class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        result=0
        for num in nums:
            # result^=num
            if nums.count(num)<=1:
                return num
        

                    