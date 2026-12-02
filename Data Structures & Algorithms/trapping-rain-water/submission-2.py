class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        l = 0
        r = len(height) - 1
        max_l = height[l]
        max_r = height[r]

        out = 0

        while l < r:
            if height[l] < height[r]:
                l += 1
                max_l = max(max_l, height[l])
                out += max_l - height[l]
            else:
                r -= 1
                max_r = max(max_r, height[r])
                out += max_r - height[r]
        return out
