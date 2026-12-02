class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        max_num=nums[0]
        for i in range(1,len(nums)):
            if nums[i]>max_num:
                max_num=nums[i]
        
        max_index=nums.index(max_num)
        for i in range(len(nums)):
            if i==max_index:
                continue
            if nums[i]*2>max_num:
                return -1
        return max_index
