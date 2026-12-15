class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:
        original_count=0
        for i in nums:
            if i==original:
                original_count=i*2
            if original not in nums:
                return original
            

            # if original_count not in nums:
            #     return original_count
            new_nums=sorted(nums)
            for i in new_nums:
                if i==original_count:
                    original_count=i*2
            
                
        return original_count        


        