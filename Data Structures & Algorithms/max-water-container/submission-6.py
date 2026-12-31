class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        using the two pointer method and only moving the smaller one
        """

        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right:
            x = right - left
            y = min(heights[left], heights[right])
            area = x * y
            max_area = max(area, max_area)
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
                
        return max_area

