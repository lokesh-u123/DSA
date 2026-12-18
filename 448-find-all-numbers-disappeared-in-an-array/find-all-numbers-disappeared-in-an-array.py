class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        a=[]
        b=set(nums)
        for i in range(1,len(nums)+1):
            if i not in b:
                a.append(i)
        return a
        