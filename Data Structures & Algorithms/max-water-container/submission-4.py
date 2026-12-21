class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if not heights:
            return 0
        n = len(heights)
        maxPani = 0
        l = 0
        r = n - 1
        while l<r:
            h = min(heights[l], heights[r])
            b = r - l
            maxPani = max(maxPani, h*b)
            
            if(heights[l] <= heights[r]):
                l += 1
            else:
                r -= 1

        return maxPani