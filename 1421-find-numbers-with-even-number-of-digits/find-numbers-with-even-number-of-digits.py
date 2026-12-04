class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for i in range(len(nums)):
            digit_count=0
            num=nums[i]
            while num>0:
                num=num//10
                digit_count+=1
            if digit_count%2==0:
                count+=1
        return count
               

       
        