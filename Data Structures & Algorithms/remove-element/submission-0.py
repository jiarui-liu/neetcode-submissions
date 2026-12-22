class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        new_nums = []
        cnt = 0
        for i in nums:
            if i == val:
                cnt += 1
            else:
                new_nums.append(i)
        nums[:] = new_nums
        return len(new_nums)