class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        new_nums=[]
        new_nums.append(nums[0])
        for i in range(1,len(nums)):
            nums[i]=nums[i]+nums[i-1]
            new_nums.append(nums[i])
        return new_nums
