class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        position ={}

        for i in range(len(nums)):
            position[nums[i]]=i
        for key,value in operations:
            if key in position:
                idx=position[key]
                nums[idx]=value
                position[value]=idx
                del position[key]
        return nums