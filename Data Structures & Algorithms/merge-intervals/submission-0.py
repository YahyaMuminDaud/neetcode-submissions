class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        
        intervals.sort()  

        intervals2 = []
        for val in intervals:
            new = []
            for i in range(val[0], val[1] + 1):
                new.append(i)
            intervals2.append(new)

        res = []
        for a in intervals2:
            if len(res) == 0:
                res.append([a[0], a[-1]])
                continue

            b = res[-1]
            if a[0] <= b[1]:
                b[1] = max(b[1], a[-1])
            else:
                res.append([a[0], a[-1]])

        return res