class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        i1,i2 = 0, 0

        while i2 < n:
            if i1 - i2 >= m:
                break
            
            if nums1[i1] < nums2[i2]:
                i1 += 1
            else:
                for index in range(i2+m, i1, -1):
                    nums1[index] = nums1[index-1]

                nums1[i1] = nums2[i2]
                i2 += 1

        if i2 == n:
            return
        for index in range(i1, m+n):
            nums1[index] = nums2[i2+index-i1]