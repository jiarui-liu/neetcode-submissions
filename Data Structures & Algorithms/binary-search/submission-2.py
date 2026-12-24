class Solution:
    def search(self, nums: List[int], target: int) -> int:
        found = False
        mid = len(nums) // 2
        start = 0
        end = len(nums)-1
        while not found:

            if nums[mid] == target:
                return mid
            
            if start >= end:
                return -1

            elif nums[mid] < target:
                start = mid+1
                mid = (start + end) // 2
            else:
                end = mid-1
                mid = (start + end) // 2
            


