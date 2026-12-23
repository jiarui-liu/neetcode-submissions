class Solution:
    def climbStairs(self, n: int) -> int:
        sols = [1, 2]
        if n == 1:
            return 1
        if n == 2:
            return 2
        
        curr = 2+1
        while curr <= n:
            sols.append(sols[-1] + sols[-2])
            curr += 1
        return sols[-1]