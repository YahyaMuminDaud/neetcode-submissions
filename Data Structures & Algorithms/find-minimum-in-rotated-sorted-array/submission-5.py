class Solution:
    def findMin(self, nums: List[int]) -> int:
        

        #[4, 5, 0, 1, 2, 3]
        # l     m         r  

        l, r = 0, len(nums) - 1
        while l < r:
            m = l + (r - l) // 2
            if nums[m] < nums[r]:
                r = m
            else:
                l = m + 1
        return nums[l]

