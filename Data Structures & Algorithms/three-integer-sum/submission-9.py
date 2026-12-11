class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        i = 0
        res = []
        while i < len(nums):

            l = i + 1
            r = len(nums) - 1

            while l < r:

                target = nums[l] + nums[r] + nums[i]

                if target > 0:
                    r -= 1
                elif target < 0:
                    l += 1
                else:
                    a = [nums[l], nums[r], nums[i]]
                    if a in res:
                        pass
                    else:
                        res.append([nums[l], nums[r], nums[i]])
                    l += 1

            i += 1

        return res
            

        #[-4, -1, -1, 0, , 1, 2]
        # i                  r