class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        new_nums=[]
        new_nums.append(nums[0])
        
        for i in range(1,len(nums)):
            new_element=nums[i]+new_nums[i-1]
            new_nums.append(new_element)
        return new_nums