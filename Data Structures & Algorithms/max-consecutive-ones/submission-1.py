class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_num = 0
        running_num = 0
        for i in nums:
            if i == 1:
                running_num += 1
            else:
                if running_num > max_num:
                    max_num = running_num
                running_num = 0
        if running_num > max_num:
            max_num = running_num
        return max_num
        