class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 1

        for j in range(1, len(nums)):
            if nums[j] != nums[i - 1]:
                nums[i] = nums[j]
                i += 1
        
        return i


        # nums.sort()
        # k=0
        # for i in range(len(nums)):
        #     if nums[i]!=nums[i+1]:
        #         k=k+1
        #     else:
        #         nums.remove(nums[i])
        # return k


        
        