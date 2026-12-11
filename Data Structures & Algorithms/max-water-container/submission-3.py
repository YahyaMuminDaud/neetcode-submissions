class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        res = 0

        l = 0
        r = len(heights) - 1

        while l < r:

            height = min(heights[l], heights[r])

            length = r - l

            a = height * length

            if a > res:
                res = a

            if heights[l] > heights[r]:
                r -= 1
            elif heights[r] > heights[l]:
                l += 1
            else:
                l += 1

        return res