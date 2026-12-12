class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_amount = 0

        while left < right:
            curr_left_height = heights[left]
            curr_right_height = heights[right]            
            container_height = min(curr_right_height, curr_left_height)
            container_width = right - left

            amount = container_height * container_width
            max_amount = max(max_amount, amount)

            if curr_left_height < curr_right_height:
                left += 1
            else:
                right -= 1

        return max_amount
