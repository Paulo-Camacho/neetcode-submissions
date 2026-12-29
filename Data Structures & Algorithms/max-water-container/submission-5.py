class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # do we only care about the biggest existing bars?
        """
        if so we can set the init max width as our anchor from the first and last bar and move
        left or right pointer is respects to the anchor such that we find the max width here
        this is under the assumption that we do not care about inner bars if the outer bars are larger
        we treat these bars as ghosts when calculating larger outer bars area
        i can just have it say of the two i will move the smaller one
        """
        left = 0
        right = len(heights) - 1 
        max_size = 0
        while left <= right:
            distance = right - left
            height = min(heights[left], heights[right])
            area = height*distance
            max_size = max(area, max_size)
            # print(f'{heights[left]} {heights[right]} area: {area} d: {distance} left: {left} leftvalue: {heights[left]} right: {right} rightvalue: {heights[right]} max_s: {max_size}')
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        return max_size


        