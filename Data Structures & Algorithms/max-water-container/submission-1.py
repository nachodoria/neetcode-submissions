class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxW = 0
        while l < r:
            diff = min(heights[r], heights[l]) * (r - l)

            maxW = max(maxW, diff)
            
            if heights[r] >= heights[l]:
                l += 1

            else:
                r -= 1
        return maxW