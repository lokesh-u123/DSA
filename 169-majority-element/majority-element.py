class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # k=len(nums)/2
        freq={}
        res=maj=0
        for num in nums:
            freq[num]=freq.get(num,0)+1
            if freq[num]>maj:
                res=num
                maj=freq[num]
        return res
            
        