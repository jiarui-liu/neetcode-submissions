class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        lenNums=len(nums)
        for i in range(lenNums):
            nums.append(nums[i])
        return nums