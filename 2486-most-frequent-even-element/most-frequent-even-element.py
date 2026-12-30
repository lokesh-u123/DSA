class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        even_list=[]
        for i in range(len(nums)):
            if nums[i]%2==0:
                even_list.append(nums[i])
        if len(even_list)==0:
            return -1
        best_num = even_list[0]
        max_count = 0

        for current in even_list:
            count = 0
            for item in even_list:
                if item == current:
                    count = count + 1
            
            if count > max_count or (count == max_count and current < best_num):
                max_count = count
                best_num = current

        return best_num 
        