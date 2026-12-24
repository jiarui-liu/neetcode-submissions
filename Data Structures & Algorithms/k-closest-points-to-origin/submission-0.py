class Solution:
    def helper(self, dists, start, end, k):
        
        pivot = dists[end]
        left_index = start
        for index in range(start, end):
            if dists[index][0] < pivot[0]:
                dists[left_index], dists[index] = dists[index], dists[left_index]
                left_index += 1
        
        dists[left_index], dists[end] = dists[end], dists[left_index]

        if left_index > k-1:
            return self.helper(dists, start, left_index-1, k)
        elif left_index < k-1:
            return self.helper(dists, left_index+1, end, k)
        else:
            return dists[:left_index+1]


    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dists = [(point[0]**2 + point[1]**2, point) for point in points]
        topk_points = self.helper(dists, 0, len(dists)-1, k)
        return [point for dist, point in topk_points]