class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        sorted_nums=sorted(set(nums))
        if len(sorted_nums)>=3:
            return sorted_nums[-3]
        return sorted_nums[-1]