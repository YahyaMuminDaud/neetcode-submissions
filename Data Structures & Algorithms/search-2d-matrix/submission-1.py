class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        l = 0

        r = len(matrix) - 1

         
        while l <= r:

            m = (l + r) // 2

            a = matrix[m]

            b = min(a)
            c = max(a)

            if target < b:
                r = m - 1
            elif target > c:
                l = m + 1
            else:

                if target in a:
                    return True
                else:
                    break
                
        return False
