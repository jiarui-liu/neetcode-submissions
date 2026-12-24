class Solution:
    def get_time(self, piles, k):
        time = 0
        for i in piles:
            tmp = i // k
            time += tmp
            if i - k * tmp > 0:
                time += 1 
        return time


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        start = 1
        max_val = sum(piles) # 27
        end = max_val

        while start <= end:

            mid = (start+end) // 2
            if self.get_time(piles, mid) <= h:
                end = mid - 1
                if (mid == 1) or (mid > 1 and self.get_time(piles, mid - 1) > h):
                    return mid
            else:
                start = mid + 1
                if mid < max_val-1 and self.get_time(piles, mid+1) <= h:
                    return mid+1
        
        return -1