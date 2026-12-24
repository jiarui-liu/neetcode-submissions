class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        bucket = {0: 0, 1: 0, 2:0}
        for i in nums:
            bucket[i] += 1
        
        nums[:bucket[0]] = [0] * bucket[0]
        nums[bucket[0]:bucket[0]+bucket[1]] = [1] * bucket[1]
        nums[bucket[0]+bucket[1]:] = [2] * bucket[2]