class Solution:
    def get_index(self, val, m, n):
        return val//n, val%n
    
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        # [[]
        # []
        # []]

        start = 0
        end = m*n-1
        while start <= end:
            mid = (start + end) // 2

            row, col = self.get_index(mid, m, n)
            tmp_val = matrix[row][col]
            if tmp_val == target:
                return True

            if tmp_val < target:
                start = mid+1
            else:
                end = mid-1

        return False