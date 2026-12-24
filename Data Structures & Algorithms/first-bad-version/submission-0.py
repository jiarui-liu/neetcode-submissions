# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

# [0,0,0,1,1,1,1,1,1]

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start = 1
        end = n

        while start <= end:
            mid = (start+end) // 2

            if isBadVersion(mid):
                end = mid - 1
                if mid == 1 or (mid > 1 and not isBadVersion(mid-1)):
                    return mid
            else:
                start = mid + 1
                if mid < n and isBadVersion(mid+1):
                    return mid+1
        
        return -1
            
