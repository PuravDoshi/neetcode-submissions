class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_arr = [0] * n
        right_arr = [0] * n
        left = 0
        right = 0
        for i in range(n):
            left_arr[i] = max(left_arr[i], left)
            if height[i] > left:
                left = height[i]
        for i in range(n-1,-1,-1):
            right_arr[i] = max(right_arr[i], right)
            if height[i] > right:
                right = height[i]
        rain = 0
        for i in range(n):
            water = min(left_arr[i], right_arr[i]) - height[i]
            if water > 0:
                rain = rain + water
        return rain